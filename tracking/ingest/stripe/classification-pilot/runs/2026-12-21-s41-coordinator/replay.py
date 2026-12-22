"""Replay only approved S41 handoffs. This script never launches jobs or promotes pages."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from dataclasses import replace
from hashlib import sha256
import heapq
from io import StringIO
import json
from pathlib import Path
import re
import statistics
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
S41 = HERE.parents[2] / "stripe-campaign-41"
GEN = S41 / "source-generation"
PROMOTE = GEN / "promotion"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(S41))
from scripts import stripe_ingest_merge as merge
from scripts.stripe_ingest_merge import digest, insert, require, section
import verify as checkpoint


def load(path):
    return json.loads(path.read_bytes())


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def group(rows, field):
    result = defaultdict(list)
    for row in rows:
        result[row[field]].append(row)
    return result


def originals(plan, backup):
    """Use verified backups or reverse insertions from the exact S41 checkpoint."""
    edits = load(HERE / "before-edits.json")
    result = {}
    for name, info in plan["changes"].items():
        if not info["before_sha256"]:
            continue
        if backup:
            text = (backup / name).read_text()
        else:
            text = (ROOT / name).read_text()
            require(digest(text) == info["after_sha256"], "need S41 backup for " + name)
            lines = text.splitlines(keepends=True)
            for start, stop, original in reversed(edits[name]):
                lines[start:stop] = original.splitlines(keepends=True)
            text = "".join(lines)
        require(digest(text) == info["before_sha256"], "baseline drift " + name)
        result[name] = text
    return result


def handoffs(entries, sessions, raws):
    accepted = {}
    for row in entries:
        key = row["job_id"]
        checkpoint.receipt(row, raws[key], sessions)
        data = load(ROOT / row["reviewed_order"])
        item = data["attempts"][str(data["accepted"])]
        accepted[key] = {**item["receipt"], "verdict": item["reviewer"]["result"]["verdict"],
                         "receipt_sha256": row["receipt_sha256"], "order": data["order"]}
    require(len(accepted) == len(entries), "duplicate job")
    return accepted


def ready(rows, receipts):
    pins = {r["job_id"]: r["receipt_sha256"] for r in rows}
    result = merge.approved_inputs(pins, receipts)
    require(result and len(result) == len(rows), "incomplete contributor set")
    return result


def raw_link(row):
    label = row["canonical_url"].split(".com/", 1)[1] + " · 2026-11-07"
    return "[[" + row["raw_path"][:-3] + "|" + label + "]]"


def legacy_scope(answer):
    """Extract explicit payment-scope instructions in S41's pre-merge triage dialect only."""
    clauses = re.findall(r"\b(?:Preserve|Retain)\b[^.]*?\b(?:scope|qualification)\b[^.]*", answer, re.I)
    terms = []
    for clause in clauses:
        words = clause.lower().replace("payment-mode", "payment mode")
        if any(t in words for t in ("one-time payment", "subscription scope", "payment mode")):
            terms.extend(t for t in ("one-time payment", "subscription", "trials", "upsells",
                                     "100%", "discounts", "payment mode") if t in words)
    return terms


def reviewed_reference(row, raw, triage, original, inventory, extras):
    key = row["job_id"]
    caption = extras["captions"].get(key)
    link, text, scope = raw_link(row), "", legacy_scope(triage["q2"])
    if caption:
        require(scope and caption["triage_phrase"] in triage["q2"], "unverified scope " + key)
        text = caption["caption"]
    prior = [s for s in section(original, merge.NAV).splitlines()
             if s.startswith("- [[" + row["raw_path"][:-3] + "|")]
    if prior:
        require(len(prior) == 1 and not caption and not row["selector"], key)
        link, _, text = prior[0][2:].partition(" — ")
    return merge.reference(row, raw, inventory, triage["order"]["variants"], link=link,
                           caption=text, required_scope=scope)


def qualification(refs, triage):
    selectors = [r for r in refs if r.variants]
    if not selectors:
        return ""
    note = ("The November 7, 2026 selectors below provide navigation only. They leave earlier "
            "implementation guidance unverified and establish no change or removal.")
    for ref in selectors:
        url = triage[ref.job]["canonical_url"]
        if "?" in url:
            require(url.endswith("?payment-ui=embedded-page") and len(ref.variants) == 2 and
                    all("?ui=" in v.url and not v.captured for v in ref.variants), ref.job)
            note += (" The collected `?payment-ui=embedded-page` URL is itself a selector. "
                     "Both `?ui=` destinations remain uncollected.")
        if any(v.captured for v in ref.variants):
            require([v.label for v in ref.variants if v.captured] == ["Full embedded page"], ref.job)
            note += " The full embedded page was collected separately and is cited under Raw Sources."
    return note


def source_merge(original, rows, receipts):
    """Retain each approved contribution. Two S41 targets have two dated insertions."""
    if not rows:
        return original
    approved = ready(rows, receipts)
    text = approved[0]["source_page"]
    for row, other in zip(rows[1:], approved[1:], strict=True):
        historical = original.split("\n---\n", 1)[1].lstrip().splitlines()[0]
        newer = other["source_page"].split("\n---\n", 1)[1].lstrip()
        block, marker, _ = newer.partition("\n\n" + historical + "\n")
        require(marker and block.startswith("## November 2026 · "), row["job_id"])
        head, body = text.split("\n---\n", 1)
        attachment = '  - "' + row["raw_path"][4:] + '"\n'
        head = head.replace("raw_files:\n", "raw_files:\n" + attachment, 1)
        text = head + "\n---\n\n" + block + "\n\n" + body.lstrip()
        text = insert(text, "Raw Sources", "- " + raw_link(row))
    return text


def concept_merge(original, rows, receipts):
    additions = defaultdict(list)
    for item in ready(rows, receipts):
        suggestion, = item["suggestions"]["concepts"]
        require(suggestion["target_path"] == rows[0]["concept"] and
                suggestion["update_id"] == item["job_id"], "unapproved update")
        text = suggestion["proposed_markdown"]
        additions[suggestion["anchor"]].append(text + ("\n" if "\n\n" in text else ""))
    for anchor, lines in additions.items():
        require(original.count("\n## " + anchor + "\n") == 1, "missing concept heading")
        original = insert(original, anchor, "\n".join(lines))
    return original


def catalog_pages(before, facts, receipts, extras):
    # The S41 catalog has six headings, ordered by the first new entry in each family.
    blocks = defaultdict(list)
    for row in facts:
        if row["action"] != "create":
            continue
        key = row["job_id"]
        if key.startswith("payments-checkout-"):
            family = "Checkout and subscriptions"
        elif key.startswith(("payments-currencies-", "payments-customer-balance-")):
            family = "Currencies and bank transfers"
        elif key.startswith(("payments-electronic-", "payments-elements-", "payments-external-", "payments-flexible-")):
            family = "Authentication and integration guides"
        elif key.startswith("payments-gift-cards"):
            family = "Gift cards"
        elif key.startswith("payments-machine-"):
            family = "Machine payments"
        else:
            family = "Payment methods"
        title = json.loads(receipts[key]["source_page"].split("title: ", 1)[1].splitlines()[0])
        blocks[family].append("- [[" + Path(row["target"]).stem + "]] — " + title.removeprefix("Stripe — "))
    catalog = "### Stripe documentation S41"
    for name, lines in blocks.items():
        catalog += "\n\n#### " + name + "\n\n" + "\n".join(lines)
    company, index = "wiki/companies/stripe.md", "wiki/stripe-index.md"
    count = int(re.search(r"^source_count: (\d+)$", before[company], re.M)[1])
    total = count + sum(map(len, blocks.values()))
    co = before[company].replace(f"source_count: {count}\n", f"source_count: {total}\n", 1)
    anchor = "## [2026-11-08] Stripe S01 documentation curation"
    topics = "\n".join("- [[" + Path(p).stem + "]] — " + extras["labels"][Path(p).stem]
                       for p in extras["concepts"])
    pages = {company: co.replace(anchor, catalog + "\n\n" + anchor, 1),
             index: before[index].replace("\n## Concepts\n", "\n" + catalog + "\n\n## Concepts\n\n" + topics + "\n", 1)}
    for name, content in extras["entries"].items():
        log = "## [2026-12-21] ingest | Stripe S41 documentation\n\n" + content
        pages[name] = before[name].replace("\n## [", "\n" + log + "\n\n## [", 1)
    return pages


class Replay:
    def __init__(self, backup):
        self.extras = load(HERE / "coordinator-input.json")
        for path, pin in self.extras["pins"].items():
            require(file_hash(S41 / path) == pin, "control drift " + path)
        self.plan = load(PROMOTE / "plan.json")
        self.audit = load(PROMOTE / "independent-merge-audit.json")
        self.before = originals(self.plan, backup)
        self.rows = load(S41 / "routing.approved.json")["entries"]
        self.facts = load(GEN / "promotion.proposed.json")["entries"]
        self.owners = group(self.rows, "target")
        self.topics = group(self.facts, "concept")
        self.factual = group(self.facts, "target")
        require(len(self.rows) == 100 and len(self.facts) == 53 and
                [x["job_id"] for x in self.rows if x["action"] != "navigation"] ==
                [x["job_id"] for x in self.facts], "routing totals")
        self.raws = {x["job_id"]: (ROOT / x["raw_path"]).read_text() for x in self.rows}
        self.sessions = set()
        self.triage = handoffs(self.rows, self.sessions, self.raws)
        self.drafts = handoffs(self.facts, self.sessions, self.raws)
        for key, saved in load(S41 / "actual-query-answers.json").items():
            require(all(self.triage[key][k] == saved[k] for k in ("q1", "q2", "quote_lines")),
                    "triage answer drift " + key)
        gaps = load(S41 / "variant-gaps.json")
        inventory = ROOT / gaps["evidence"]
        require(file_hash(inventory) == gaps["evidence_sha256"], "inventory drift")
        self.inventory = {x["canonical_url"] for x in load(inventory)}
        self.refs, self.notes = {}, {}
        self.rules = [file_hash(ROOT / f) for f in
                      ("rules/ingest.md", "rules/psp/stripe.md", "rules/ingest-roles.md",
                       "scripts/stripe_ingest_merge.py")]
        for name, rows in self.owners.items():
            ready(rows, self.triage)
            refs = []
            for row in rows:
                k = row["job_id"]
                require(row["baseline_sha256"] == self.plan["changes"][name]["before_sha256"]
                        and digest(self.raws[k]) == row["raw_sha256"], k)
                if row["action"] == "navigation":
                    refs.append(reviewed_reference(row, self.raws[k], self.triage[k],
                                                   self.before.get(name, ""), self.inventory, self.extras))
            if refs:
                self.refs[name] = refs
                self.notes[name] = qualification(refs, self.triage)

    def build(self):
        pages = {}
        for name, rows in self.topics.items():
            seed = self.before.get(name) or self.extras["concepts"][name]
            pages[name] = concept_merge(seed, rows, self.drafts)
        for name in self.owners:
            pages[name] = source_merge(self.before.get(name, ""), self.factual.get(name, []), self.drafts)
        pages.update(catalog_pages(self.before, self.facts, self.drafts, self.extras))
        return pages

    def assemble(self, sources, stage):
        pages = sources.copy()
        for name, refs in self.refs.items():
            note = self.notes[name]
            if stage == "links":
                # The first S41 pass had raw links alone and kept older navigation intact.
                for ref in reversed(refs):
                    if ref.link not in pages[name]:
                        pages[name] = insert(pages[name], merge.NAV, "- " + ref.link)
            else:
                if stage == "variants":
                    refs = [replace(r, caption="") if r.job in self.extras["captions"] else r for r in refs]
                pages[name] = merge.prepare_references(pages[name], refs, note)
        return pages

    def findings(self, pages):
        return {name: errors for name, refs in self.refs.items()
                if (errors := merge.navigation_findings(pages[name], refs, self.notes[name]))}

    def verify_rejections(self, batches):
        """Run the structural guard first. Consult reviewer hashes only to identify specimens."""
        observed = {stage: self.findings(pages) for stage, pages in batches.items()}
        require(not observed["final"], observed["final"])
        cases, prior, passed = [], 0, 0
        for item in self.audit["groups"]:
            for decision in item["prior_reviews"]:
                matching = [stage for stage in ("links", "variants")
                            if all(digest(batches[stage][p]) == pin for p, pin in decision["paths"].items())]
                require(matching, "prior input mismatch " + item["target"])
                prior += 1
                if decision["verdict"] != "changes_requested":
                    continue
                name = decision["target"]
                stage, = matching
                findings = observed[stage].get(name, [])
                require(findings, "undetected defect " + name)
                kinds = Counter("scope" if x.endswith("scope caption") else
                                "variants" if x.endswith("query or status") else "qualification"
                                for x in findings)
                if stage == "links":
                    require(kinds["variants"] and kinds["qualification"], name)
                else:
                    require(kinds["scope"] == 2, "both discount scopes must be checked")
                cases.append(dict(target=name, stage=stage, rejected_sha256=decision["paths"][name],
                                  original_request=decision["required_changes"], findings=findings,
                                  fixed_findings=observed["final"].get(name, [])))
                passed += 1
        require(passed == 4 and len({c["target"] for c in cases}) == 4 and prior == 13, "case count")
        return cases

    def perturbations(self, pages):
        """Challenge single fields with the other content intact, without a page hash oracle."""
        counts = Counter()
        for name, refs in self.refs.items():
            note = self.notes[name]
            def reject(kind, changed):
                require(merge.navigation_findings(changed, refs, note), (kind, name))
                counts[kind] += 1
            if note:
                reject("missing_qualification", pages[name].replace(note, "", 1))
            for ref in refs:
                if ref.job in self.extras["captions"]:
                    reject("missing_scope", pages[name].replace(ref.caption, "", 1))
                    row = next(r for r in self.rows if r["job_id"] == ref.job)
                    try:
                        reviewed_reference(row, self.raws[ref.job], self.triage[ref.job],
                                           self.before[name], self.inventory, {"captions": {}})
                    except ValueError as exc:
                        require("missing approved scope" in str(exc), "wrong reason for blocking")
                        counts["missing_scope_input"] += 1
                    else:
                        raise ValueError("silent scope loss " + ref.job)
                for v in ref.variants:
                    for attr, wrong in (("label", "Wrong label"), ("url", v.url + "&extra=wrong"),
                                        ("captured", not v.captured)):
                        bad = ref.markdown().replace(v.line(), replace(v, **{attr: wrong}).line(), 1)
                        reject("incorrect_" + attr, pages[name].replace(ref.markdown(), bad, 1))
        return dict(counts)

    def validate_output(self, pages):
        require(set(pages) == set(self.plan["changes"]), "path coverage")
        mismatches = [p for p, text in pages.items()
                      if digest(text) != self.plan["changes"][p]["after_sha256"]]
        require(not mismatches, "output drift " + str(mismatches))
        require(self.audit["reviewed_paths"] == {p: digest(text) for p, text in pages.items()},
                "merge scope drift")
        sessions = self.sessions.copy()
        for g in self.audit["groups"]:
            record = g["call"]
            require(g["verdict"] == "approved" and not g["required_changes"]
                    and record["session_sha256"] not in sessions
                    and all(digest(pages[p]) == pin for p, pin in g["paths"].items()), g["target"])
            sessions.add(record["session_sha256"])
        with TemporaryDirectory(prefix="s41-replay-") as temp:
            overlay = Path(temp)
            for path, text in pages.items():
                require(path.startswith("wiki/") and ".." not in Path(path).parts, path)
                file = overlay / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(text)
            with redirect_stdout(StringIO()):
                checkpoint.verify(overlay)
        return {p: digest(text) for p, text in pages.items()}


    def decisions(self, pages):
        """Determine the new workload without reading past reviewer verdicts or after hashes."""
        decisions = {}
        for name, rows in self.owners.items():
            refs = self.refs.get(name, [])
            if not refs and len(rows) == 1:
                continue  # Single factual contribution already has its own full review.
            if name in self.factual:
                require(not refs or not merge.navigation_findings(pages[name], refs, self.notes[name]), name)
                decisions[name] = merge.merge_review(exact=True, combined_facts=True)
            else:
                blocks = [self.notes[name]] if self.notes[name] else []
                blocks += [r.markdown() for r in refs]
                proof = merge.exact_insertion(self.before[name], pages[name], merge.NAV, "\n\n".join(blocks))
                decisions[name] = merge.merge_review(exact=proof)
        for name, rows in self.topics.items():
            updates = [self.drafts[x["job_id"]]["suggestions"]["concepts"][0] for x in rows]
            prose = (name not in self.before or any(
                v["update_kind"] != "reciprocal_source_link" or v["anchor"] != "Sources"
                or not v["proposed_markdown"].startswith("- [[") or "\n" in v["proposed_markdown"]
                for v in updates))
            warning = any(v["warnings"] for v in updates)
            proof = prose or warning or merge.exact_insertion(
                self.before[name], pages[name], "Sources", "\n".join(v["proposed_markdown"] for v in updates))
            decisions[Path(name).stem] = merge.merge_review(exact=proof, new_prose=prose, warnings=warning)
        # Reused, approved log prose and catalog rows. Any new synthesis needs review.
        decisions["catalogs"] = merge.merge_review(exact=True)
        require("blocked" not in decisions.values(), [k for k, v in decisions.items() if v == "blocked"])
        return decisions

    def dependencies(self, factual_pages, pages):
        keys = {}
        for path, rows in self.owners.items():
            metadata = [(r["job_id"], r["raw_sha256"], r["canonical_url"]) for r in rows]
            shared = [(r["concept"], r["action"], r["receipt_sha256"]) for r in rows]
            shared += [(ref.job, ref.caption) for ref in self.refs.get(path, [])]
            keys[path] = merge.dependency_key(
                baseline=self.plan["changes"][path]["before_sha256"] or "new", evidence=metadata,
                rules=self.rules, destination=path, facts=digest(factual_pages[path]), shared=shared,
                navigation=section(pages[path], merge.NAV))
        return keys


def timeline(control, audit, decisions):
    events = [json.loads(s) for s in (S41 / "events.jsonl").read_text().splitlines()]
    groups = audit["groups"]
    require(set(decisions) == {g["target"] for g in groups} | set(audit["standalone_navigation_checks"]),
            "uncovered review target")
    starts = [e["time"] for e in events if e["op"] == "merge_review_start"]
    ends = [e["time"] for e in events if e["op"] == "merge_review_end"]
    observed = ends[-1] - starts[0]
    require(round(observed, 2) == control["phases"]["combined_review"]["wall_seconds"], "timing drift")
    counts = [sum(e["op"] == "returned" and e["kind"] == "merge-review"
                  and start <= e["time"] <= end for e in events) for start, end in zip(starts, ends, strict=True)]
    require(sum(counts) == sum(1 + len(g["prior_reviews"]) for g in groups), "review count drift")

    def schedule(chosen):
        # No sleep or fresh model calls. Charge each retained independent job its observed duration.
        slots = [0.0] * control["approved_pool"]
        for g in chosen:
            heapq.heapreplace(slots, slots[0] + g["call"]["elapsed"])
        elapsed = max(slots)
        return dict(jobs=len(chosen), merge_seconds=round(elapsed, 2),
                    projected_total_seconds=round(control["elapsed_seconds"] - observed + elapsed, 2),
                    merge_reduction_percent=round((1 - elapsed / observed) * 100, 1),
                    total_reduction_percent=round((observed - elapsed) / control["elapsed_seconds"] * 100, 1))

    semantic = [g for g in groups if decisions[g["target"]] == "independent"]
    return dict(observed_total_seconds=control["elapsed_seconds"], observed_merge_seconds=round(observed, 2),
                observed_review_waves=counts, between_wave_seconds=round(observed - sum(
                    end - start for start, end in zip(starts, ends)), 2),
                single_pass_estimate=schedule(groups), selective_estimate=schedule(semantic))


def benchmark(replay, repetitions):
    """Compare Python assembly on identical loaded inputs. No model time or validation included."""
    samples = defaultdict(list)
    for i in range(repetitions + 1):
        for mode in (["control", "optimized"] if i % 2 else ["optimized", "control"]):
            start = perf_counter()
            pages = replay.build()
            if mode == "control":
                # Reconstruct the three navigation passes. The last correction touched one page.
                replay.assemble(pages, "links")
                result = replay.assemble(pages, "variants")
                for name, refs in replay.refs.items():
                    if any(r.job in replay.extras["captions"] for r in refs):
                        result[name] = merge.prepare_references(pages[name], refs, replay.notes[name])
            else:
                result = replay.assemble(pages, "final")
            require(not replay.findings(result), "unexpected assembly defects")
            elapsed = (perf_counter() - start) * 1000
            if i:
                samples[mode].append(round(elapsed, 3))
            if mode == "control":
                control = result
            else:
                optimized = result
        require(control == optimized, "different outputs across assembly paths")
    return {key: dict(median_ms=round(statistics.median(values), 3), samples_ms=values)
            for key, values in samples.items()}


def replay_round(backup=None):
    start = perf_counter()
    replay = Replay(backup)
    loaded = perf_counter()
    base = replay.build()
    final = replay.assemble(base, "final")
    decisions = replay.decisions(final)
    dependencies = replay.dependencies(base, final)
    require(not replay.findings(final), "positive control")
    assembled = perf_counter()

    # Negative controls run before any comparison against final pages.
    batches = {s: replay.assemble(base, s) for s in ("links", "variants")}
    batches["final"] = final
    cases = replay.verify_rejections(batches)
    mutations = replay.perturbations(final)
    first = replay.dependencies(base, batches["links"])
    require(all(first[k]["semantic"] == v["semantic"] for k, v in dependencies.items()), "scope changed")
    require(len(replay.sessions) == 306, "non-independent source or triage work")
    challenged = perf_counter()
    hashes = replay.validate_output(final)
    verified = perf_counter()

    control = load(S41 / "metrics.json")
    result = dict(
        round="S41", mode="offline_approved_receipts", model_calls=0, wiki_writes=0,
        input_hashes={f: file_hash(HERE / f) for f in ("coordinator-input.json", "before-edits.json", "replay.py")},
        rule_and_helper_hashes=replay.rules, paths=hashes, decisions=decisions,
        independent_groups=[k for k,v in decisions.items() if v == "independent"],
        mechanical_groups=[k for k,v in decisions.items() if v == "mechanical"],
        original_rejections=cases, individual_mutations=mutations,
        qualification_changes=sum(first[k]["navigation"] != v["navigation"] for k,v in dependencies.items()),
        review_counts=dict(Counter(decisions.values())),
        quality=dict(verified_raws=len(replay.raws), reviewed_sources=len(replay.drafts),
                     navigation=sum(map(len, replay.refs.values())), matched_pages=len(hashes),
                     approved_groups=len(replay.audit["groups"]), verified_audits=sum(
                         len(load(d / "coordinator-audits.json")) for d in (S41, GEN)),
                     variant_entries=sum(len(r.variants) for refs in replay.refs.values() for r in refs),
                     defects_caught=len(cases), unexpected_final_flags=0),
        replay_seconds=dict(load_and_check=round(loaded-start, 4), assemble_and_route=round(assembled-loaded, 4),
                            defect_checks=round(challenged-assembled, 4), final_validation=round(verified-challenged, 4),
                            total=round(verified-start, 4)),
        schedule=timeline(control, replay.audit, decisions), assembly=benchmark(replay, 21))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--before", type=Path, help="Optional verified directory of original S41 preimages")
    args = parser.parse_args()
    print(json.dumps(replay_round(args.before), ensure_ascii=False, indent=2))
