"""C75 offline regression. Run from the wiki root. --measure writes derived outputs here."""
import argparse
import csv
import hashlib
import json
import difflib
import io
import re
import sys
import time
from dataclasses import dataclass
from collections import Counter
from pathlib import Path


OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
C = OUT.parents[1] / "adyen-campaign-75"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_refresh import RefreshEvidence, numbered_digest, review_draft, review_merge
from adyen_routes import resolve_routes, check_replacements
from adyen_captions import Captions
from adyen_priority import ContributorQueue
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "f36857d44f3ceec60f3b96efba314126a2a406570195180d6cd43cfdb173f4b7"


def read(p):
    return json.loads(Path(p).read_bytes())


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def encode(record, sort=True):
    return json.dumps(record, indent=2, sort_keys=sort, ensure_ascii=False) + "\n"


def pins():
    path = OUT / "control-hashes.json"
    assert sha(path) == FROZEN
    files = read(path)
    assert len(files) == 3142
    assert {str(p.relative_to(ROOT)): sha(p) for p in C.rglob("*") if p.is_file()} == files
    auth = read(C / "authorization.json")
    for field in ("manifest", "baselines", "evidence"):
        assert auth[field + "_sha256"] == sha(C / (field + ".json"))
    for p, expected in auth["controls"].items():
        control = OUT / "control" / (Path(p).name + ".txt")
        assert sha(control if control.exists() else ROOT / p) == expected, p
    evidence = read(C / "evidence.json")
    assert len(evidence) == 200 and all(sha(p) == v for p, v in evidence.items())
    jobs = {j["job_id"]: j for j in read(C / "manifest.json")["jobs"]}
    assert len(jobs) == 100
    for j in jobs.values():
        for side in ("raw", "previous"):
            assert evidence[j[side + "_path"]] == j[side + "_sha256"]
    return jobs


@dataclass
class Inputs:
    jobs: dict
    pairs: dict
    bases: dict
    prior: dict
    destinations: dict
    drafts: dict
    merges: dict
    staged: dict
    previous: dict
    sizes: dict


def inputs(jobs):
    # Only the respective submissions, pre-round baselines and their evidence.
    # Do not forward any verdict, feedback, proposal rationale or scoring key.
    bases = read(C / "baselines.json")
    destinations = read(C / "destinations.json")
    prior = {p: (OUT / "concepts" / (Path(p).name + ".txt")).read_text() for p in destinations}
    assert all(digest(s) == bases[p] for p, s in prior.items())
    pairs = {k: tuple(Path(j[side + "_path"]).read_text() for side in ("raw", "previous"))
             for k, j in jobs.items()}
    drafts, merges = {}, {}
    for p in sorted(C.glob("attempts/*/*/worker/answer.json")):
        f = p.parents[1]
        receipt = read(f / "receipt.json")
        edits = receipt["suggestions"]["concepts"]
        assert len(edits) == 1
        drafts[f.parent.name + "/" + f.name] = read(p), (f / "candidate.md").read_text(), edits[0], read(f / "verified-links.json")
    for p in sorted(C.glob("merge-review/*/*/proposed.diff")):
        f = p.parent
        order, ctx = read(f / "input.json"), read(f / "context.json")
        target = order["target"]
        assert order["diff"] == sha(p) and order["earlier"] == digest(ctx["prior"])
        assert digest(encode(ctx["related"], False)) == order["dependencies"]
        assert order["jobs"] == destinations[target] and order["baseline"] == bases[target]
        complete = order["complete"]
        assert complete == ctx["related"]["complete"]
        for k in order["jobs"]:
            j = jobs[k]
            slug = Path(j["source_target"]).stem
            if slug in complete:
                assert complete[slug] == numbered_digest([(j["previous_path"], pairs[k][1].splitlines()),
                                                           (j["raw_path"], pairs[k][0].splitlines())])
            if len(order["jobs"]) == 1:
                assert ctx["related"]["supplement_sha256"] == complete[slug]
        page = concept_output(target, prior[target], p.read_text(), order["output"])
        merges[f.parent.name + "/" + f.name] = (target, p.read_text(), ctx["related"]["related"], set(complete), page)
    assert len(drafts) == 179 and len(merges) == 40 and len(destinations) == 24
    heading_pins = read(C / "heading-pins.json")
    for key, job in jobs.items():
        assert job['route_pins'] == heading_pins[key]
        carried = {page.split("## Historical snapshot", 1)[1] for k, (_, page, _, _) in drafts.items() if k.startswith(key+"/")}
        assert len(carried) == 1
    staged = dict(prior)
    normalization = read(C / "route-normalization.json")
    target = normalization["target"]
    assert bases[target] == normalization["original"]
    staged[target] = concept_output("", prior[target], normalization["diff"], normalization["staged"], n=3)
    previous = read(OUT/"control/previous.json")
    assert all(digest(previous[k]) == j["source_sha256"] for k,j in jobs.items())
    sizes = {k: sum(len(t.encode()) for t in pair) for k, pair in pairs.items()}
    assert all(sizes[k] == j["raw_bytes"] + j["previous_bytes"] for k,j in jobs.items())
    return Inputs(jobs, pairs, bases, prior, destinations, drafts, merges, staged, previous, sizes)


def concept_output(p, before, diff, expected, n=2):
    """Rebuild a reviewed output in memory from its own pinned baseline."""
    src = before.splitlines(keepends=True)
    lines = diff.splitlines(keepends=True)
    assert lines[:2] == ["--- " + p + "\n", "+++ " + p + "\n"]
    out, i = [], 0
    for line in lines[2:]:
        if line.startswith("@@ "):
            match = re.match(r"@@ -(\d+)(?:,(\d+))? \+", line)
            start = int(match[1]) - (match[2] != "0")
            assert start >= i
            out.extend(src[i:start])
            i = start
            continue
        assert line[0] in " +-"
        if line[0] in " -":
            assert line[1:] == src[i]
            i += 1
        if line[0] in " +":
            out.append(line[1:])
    out.extend(src[i:])
    assert diff == "".join(difflib.unified_diff(src, out, p, p, n=n))
    result = "".join(out)
    assert digest(result) == expected
    return result


def events():
    return [json.loads(s) for s in (C / "events.jsonl").read_text().splitlines()]

def as_csv(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()



def verify_archive(data, old, installed_check=True):
    jobs, drafts, merges = data.jobs, data.drafts, data.merges
    approved = read(C / "jobs.json")
    assert approved.keys() == jobs.keys()
    installed = read(C / "promotion/installed.json")
    assert installed["plan"] == sha(C / "promotion/plan.json")
    pages = installed["installed"]
    assert len(pages) == 128
    assert pages == {r["path"]: r["after"] for r in read(C / "promotion/plan.json")["paths"]}
    if installed_check:
        for p, v in pages.items():
            if p == "wiki/log.md":
                # Other providers can prepend entries after C75. Verify the exact prior suffix.
                prefix = "# Wiki Log\n\n"
                text = Path(p).read_text()
                marker = "## [2026-12-28] ingest | Adyen C75 website refresh"
                assert text.startswith(prefix) and text.count(marker) == 1
                assert digest(prefix + text[text.index(marker):]) == v
            else:
                assert sha(p) == v, p
    assert read(C / "first-pass.json") == old["hints"]
    sessions = set()
    for p in C.rglob("call.json"):
        if "prior-corrections" in p.parts:
            continue
        rec = read(p)
        assert rec["exit_code"] == 0 and rec["reaped"] and not rec.get("failed")
        assert rec["session_sha256"] not in sessions
        assert rec["answer_sha256"] == sha(p.parent / "answer.json")
        assert rec == read(p.parent / f"transport-{rec['transport']}.json")
        sessions.add(rec["session_sha256"])
    assert len(sessions) == 402
    answers, reviews, final = {}, {"sources": {}, "merges": {}}, {}
    quotes = 0
    for key, (w, candidate, edit, _) in drafts.items():
        name, num = key.split("/")
        j, result = jobs[name], approved[name]
        f = C / "attempts" / key
        order, receipt = read(f / "review-input.json"), read(f / "receipt.json")
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=int(num)), receipt)
        assert receipt["source_page"] == candidate
        assert edit["warnings"] == [w["change"]]
        assert edit["proposed_markdown"].endswith(w["caption"])
        assert receipt["quotes"] == [dict(location="line " + str(q["line"]), text=q["text"]) for q in w["quotes"]]
        assert order["verified_links"] == drafts[key][3]
        assert order["precheck"] == read(f / "precheck.json")
        assert order["precheck"]["draft"] == sha(f / "worker/answer.json")
        assert order["precheck"]["findings"] == old["sources"][key]
        assert order["precheck"]["hints"] == old["hints"][name]
        assert order["precheck"]["mechanical"] == []
        for field in ("raw_sha256", "previous_sha256"):
            assert order[field] == j[field]
        for field, path in (("receipt", "receipt.json"), ("candidate", "candidate.md"), ("answers", "answers.json")):
            assert order[field + "_sha256"] == sha(f / path)
        pair = read(f / "answers.json")
        assert len(pair) == 2
        for i, a in enumerate(pair):
            assert a["question"] == j["questions"][i] and a["answer"] == w["answers"][i]
            assert a["owner"] == "[[" + Path(j["source_target"]).stem + "]]"
            assert a["raw"] == [j["raw_path"], j["previous_path"]] and a["canonical_url"] == j["canonical_url"]
        verdict = reviews["sources"][key] = read(f / "reviewer/answer.json")
        assert (verdict["job_id"], verdict["attempt"]) == (name, int(num))
        _validate_review_result(verdict, "full", {u["update_id"] for u in receipt["suggestions"]["concepts"]})
        if verdict["verdict"] != "approved":
            assert verdict["verdict"] == "changes_requested" and int(num) < result["attempt"] <= (4 if name == "adyen-2192" else 3)
            continue
        if int(num) != result["attempt"]:
            root = C / "superseded" / name
            saved = read(root / "binding.json")
            first = read(root / "decision.json")
            replacement = read(root / "replacement.json")
            assert first == saved["original"] and saved["decision"] == sha(root / "decision.json")
            assert first["attempt"] == int(num) and first["receipt_sha256"] == sha(f / "receipt.json")
            assert first["review_sha256"] == sha(f / "reviewer/answer.json")
            assert saved["review"] == sha(Path(saved["merge"]) / "answer.json")
            assert saved["order"] == sha(Path(saved["merge"]) / "input.json")
            assert saved["verdict"]["verdict"] == "changes_requested"
            assert replacement["reviewed"] == result and replacement["changed"]
            revised = read(f.parent / str(result["attempt"]) / "worker/answer.json")
            assert [part for part in w if w[part] != revised[part]] == replacement["changed"]
            continue
        assert result["state"] == "approved" and result["attempt"] == int(num)
        assert result == read(C / "decisions" / (name + ".json"))
        assert result["receipt_sha256"] == order["receipt_sha256"]
        assert result["candidate_sha256"] == order["candidate_sha256"]
        assert result["review_sha256"] == sha(f / "reviewer/answer.json")
        assert result["pair_sha256"] == order["answers_sha256"]
        assert pages[j["source_target"]] == digest(candidate)
        quotes += len(receipt["quotes"])
        assert name not in final
        final[name] = key
        for n, a in enumerate(pair, 1):
            answers[name, n] = dict(job_id=name, question_no=str(n), question=a["question"], answer=a["answer"],
                                    source=a["owner"], url=a["canonical_url"], current=a["raw"][0],
                                    prior=a["raw"][1], review=result["review_sha256"])
    with (C / "queries.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(answers) == len(rows) == 200 and quotes == 500 and len(final) == 100
    assert answers == {(r["job_id"], int(r["question_no"])): r for r in rows}
    audits = read(C / "source-audit.json")
    assert not audits["expanded"] and len(audits["answers"]) == 3
    assert {a["job_id"] for a in audits["answers"]} == set(read(C / "manifest.json")["sample"].values())
    for a in audits["answers"]:
        result = approved[a["job_id"]]
        assert a["verdict"] == "pass" and a["receipt_sha256"] == result["receipt_sha256"]
        audit = Path(a["path"]) / "answer.json"
        assert a["review_sha256"] == sha(audit) and all(a[k] == v for k, v in read(audit).items())
    for key in merges:
        name, num = key.split("/")
        f = C / "merge-review" / key
        order = read(f / "input.json")
        assert set(order["sources"]) == set(order["jobs"])
        for k, receipt_hash in order["sources"].items():
            if receipt_hash != approved[k]["receipt_sha256"]:
                binding = read(C / "superseded" / k / "binding.json")
                assert Path(binding["merge"]).resolve() == f and binding["original"]["receipt_sha256"] == receipt_hash
        assert order["controls"] == sha(C / "authorization.json")
        assert digest(merges[key][4]) == order["output"]
        assert order["checks"] == old["merges"][key]
        assert sha(f / "proposal.json") == order["proposal"]
        decision = reviews["merges"][key] = read(f / "answer.json")
        if decision["verdict"] == "approved":
            check = read(f.parent / "approved.json")
            assert check["order"] == order and check["call"] == sha(f / "call.json")
            assert check["decision"] == sha(f / "answer.json")
            assert pages[order["target"]] == order["output"] and name not in final
            final[name] = key
        else:
            assert decision["verdict"] == "changes_requested" and decision["required_changes"]
    assert len(final) == 124
    assert read(C / "verification.json")["findings"] == sha(C / "review-findings.json")
    expected = Counter((x["phase"], x["job"], x["attempt"], x["action"]) for x in read(C / "review-findings.json")
                       if x["phase"] in ("source", "merge"))
    actual = Counter((phase[:-1], key.split("/")[0], int(key.split("/")[1]), change)
                     for phase, values in reviews.items() for key, result in values.items()
                     for change in result["required_changes"])
    assert actual == expected and sum(actual.values()) == 222
    assert set(d.name for d in (C/"superseded").iterdir()) == {"adyen-2076", "adyen-2267", "adyen-2325", "adyen-2249"}
    if installed_check:
        assert all(sha(C/"queue-after"/n) == sha(C.parent/"refresh-2026-12-27"/n)
                   for n in ("remaining.csv", "progress.json"))
    exception = read(C/"exception.json")
    assert exception["authorization"] == sha(C/"authorization.json")
    assert exception["manifest"] == sha(C/"manifest.json")
    assert [k for k,rec in approved.items() if rec["attempt"] > 3] == ["adyen-2192"]
    assert all(read(Path(a["path"])/"input.json")["verified_links"] == drafts[final[a["job_id"]]][3]
               for a in audits["answers"])
    gap = read(C/"audit-verification.json")
    assert gap["original_partial"] == sha(C/"audits/adyen-2220/pass-3/answer.json")
    assert gap["fresh_full_pass"] == sha(C/"audits/adyen-2220/pass-3-full-routing/answer.json")
    assert gap["same_approved_content"] and len(gap["approved_placements"]) == 2
    assert "verified_links" not in read(C/"audits/adyen-2220/pass-3/input.json")
    return reviews, final



def closure(data, final):
    jobs, prior, destinations, drafts, merges = data.jobs, data.staged, data.destinations, data.drafts, data.merges
    actual = []
    for target, keys in destinations.items():
        key = final[Path(target).stem]
        order = read(C / "merge-review" / key / "input.json")
        page = merges[key][4]
        owners = [jobs[k]["source_target"] for k in keys]
        after = resolve_routes(target, page, order["output"], owners)
        replacements = {}
        for k, owner in zip(keys, owners, strict=True):
            pin, = [p for p in jobs[k]["route_pins"] if p["target_path"] == target]
            edit, = [e for e in drafts[final[k]][3] if e["target_path"] == target]
            route = after[owner]
            route.check(edit)
            assert route.row == edit["proposed_markdown"] and route.heading == pin["heading"]
            if not pin.get("new"):
                replacements[owner] = edit
            actual.append(dict(job=k, new=pin.get("new", False), **route.packet()))
        old = resolve_routes(target, prior[target], digest(prior[target]), replacements)
        reconstructed = check_replacements(prior[target], old, replacements)
        baseline_rows = resolve_routes(target, reconstructed, digest(reconstructed), replacements)
        assert all(baseline_rows[s].row == after[s].row for s in replacements)
    assert actual == read(C / "final-routes.json")["placements"]
    return dict(placements=len(actual), new=sum(r["new"] for r in actual),
                headings=Counter(r["heading"] for r in actual), verified_concepts=len(destinations))




def dispatch_plan(data, updated):
    if not updated:
        return [(k, ()) for k in sorted(data.sizes, key=lambda k: -data.sizes[k])]
    queue = ContributorQueue(data.sizes, data.destinations, limit=10)
    # All 100 owner paths are distinct, already resolved and eligible on this batch.
    assert len({job["source_target"] for job in data.jobs.values()}) == len(data.jobs)
    return [queue.take(queue.pending) for _ in data.sizes]


def scan(data, updated):
    """Independent of review outcomes. Both passes process every saved attempt."""
    t0 = time.perf_counter_ns()
    routes = {}
    for p, keys in data.destinations.items():
        pins = {k: next(r for r in data.jobs[k]["route_pins"] if r["target_path"] == p) for k in keys}
        existing = [data.jobs[k]["source_target"] for k in keys]
        resolved = resolve_routes(p, data.staged[p], pins[keys[0]]["baseline_sha256"], existing)
        for k, owner in zip(keys, existing, strict=True):
            assert resolved[owner].packet() == pins[k]
            routes[p, k] = resolved[owner]
    assert len(routes) == 113
    t1 = time.perf_counter_ns()
    evidence = {k: RefreshEvidence(*pair) for k, pair in data.pairs.items()}
    hints = {k: ev.hints(data.previous[k]) for k, ev in evidence.items()}
    context_start = time.perf_counter_ns()
    captions = {}
    if updated:
        lines = {p: page.splitlines() for p, page in data.staged.items()}
        for k, job in data.jobs.items():
            group = [routes[pin["target_path"], k] for pin in job["route_pins"]]
            captions[k] = Captions(evidence[k], group, lines)
    cues = {k: v.hints() for k, v in captions.items() if v.tests}
    t2 = time.perf_counter_ns()
    plan = dispatch_plan(data, updated)
    t3 = time.perf_counter_ns()
    sources, combined, packets = {}, {}, {}
    source_extra = shared_extra = 0
    for key, (draft, page, edit, projections) in data.drafts.items():
        k = key.split("/")[0]
        p = data.jobs[k]["concept"]
        hits = review_draft(evidence[k], draft, page, data.prior[p])
        assert projections.count(edit) == 1 and edit["target_path"] == p
        for e, pin in zip(projections, data.jobs[k]["route_pins"], strict=True):
            dest = pin["target_path"]
            assert e == dict(edit, target_path=dest, anchor=pin["heading"])
            routes[dest, k].check(e)
        if updated:
            tick = time.perf_counter_ns()
            packet = captions[k].packet(projections, caption=draft["caption"])
            packets[key] = [(row["prior"]["target_path"], row["proposed_sha256"]) for row in packet]
            hits.extend(captions[k].review(packet, draft["overview"] + "\n" + draft["details"]))
            source_extra += time.perf_counter_ns() - tick
        sources[key] = hits
    t4 = time.perf_counter_ns()
    for key, (p, diff, related, complete, page) in data.merges.items():
        group = {Path(data.jobs[k]["source_target"]).stem: evidence[k] for k in data.destinations[p]}
        hits = review_merge(group, diff, data.prior[p], related, complete)
        if updated:
            tick = time.perf_counter_ns()
            lines = page.splitlines()
            for k in data.destinations[p]:
                prefix = "- [[" + Path(data.jobs[k]["source_target"]).stem + "]]"
                row, = (s for s in lines if s.startswith(prefix))
                hits.extend(captions[k].shared(p, row, lines))
            shared_extra += time.perf_counter_ns() - tick
        combined[key] = hits
    t5 = time.perf_counter_ns()
    costs = dict(routes=t1-t0, evidence=t2-t1, queue=t3-t2, sources=t4-t3, merges=t5-t4, total=t5-t0)
    if updated:
        costs.update(context_only=t2-context_start, source_only=source_extra, shared_only=shared_extra)
    return dict(hints=hints, sources=sources, merges=combined, caption_hints=cues,
                packets=packets, plan=plan), costs


def controls():
    files = ["rules/psp/adyen-ingest.md", "rules/ingest.md", "rules/ingest-roles.md",
             "scripts/adyen_captions.py", "scripts/adyen_priority.py", "tests/test_adyen_captions.py"]
    return {str(p.relative_to(ROOT)): sha(p)
            for p in [ROOT/name for name in files] + [OUT/f for f in ("replay.py", "score.py", "timing.py")]}


def proposed_schedule(data, old, new, local):
    from timing import trace, compare
    orders = {str(p.parent.relative_to(C)): read(p) for p in C.glob("merge-review/*/*/input.json")}
    reopens = {p.parent.name: str(Path(read(p)["merge"]).resolve().relative_to(C))
               for p in C.glob("superseded/*/binding.json")}
    graph = trace(events(), orders, read(C/"jobs.json"), reopens)
    stats, calls = compare(graph, old["plan"], new["plan"], local, read(C/"metrics.json"))
    initial = {k:i for i,(k,_) in enumerate(old["plan"], 1)}
    ranks = [dict(owner=k, original_rank=initial[k], revised_rank=i, priority_for=" | ".join(why))
             for i,(k,why) in enumerate(new["plan"], 1)]
    assert len(ranks) == len(initial) == 100
    assert not any(r["priority_for"] for r in ranks[:10])
    assert all(not all(r["priority_for"] for r in ranks[i:i+3]) for i in range(len(ranks)-2))
    return stats, calls, ranks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="refresh only this replay's derived outputs")
    parser.add_argument("--archive-only", action="store_true", help="skip live page and queue checks after later edits")
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT or (args.measure and args.archive_only):
        parser.error("Use unoptimized Python from the wiki root. Measure with the installation check.")
    files = controls()
    data = inputs(pins())
    before, _ = scan(data, False)
    after, _ = scan(data, True)
    # Neither scanner takes verdicts, reviewer feedback, historical findings or expected labels.
    from score import score, answer_checks
    from timing import benchmark, summarize
    reviews, final = verify_archive(data, before, not args.archive_only)
    routes = closure(data, final)
    rows, extras, quality = score(C, data, reviews, final, before, after)
    answers = answer_checks(C, data, final)
    assert len(after["packets"]) == 179
    assert sum(len(after["packets"][final[k]]) for k in data.jobs) == routes["placements"] == 113
    assert len(after["packets"][final["adyen-2220"]]) == 2
    print("Verified 75 reports, 16 returns, 222 changes, 200 answers and all projected destinations.", flush=True)
    trials = (benchmark(scan, data, {False:before, True:after}) if args.measure
              else read(OUT/"trials-ns.json"))
    local = summarize(trials)
    model, calls, ranks = proposed_schedule(data, before, after, local)
    counts = read(C/"verification.json")["counts"]
    assert (counts["source_returns"], counts["merge_returns"], counts["verified_answers"]) == (75,16,200)
    assert controls() == files and pins() == data.jobs
    verify_archive(data, before, not args.archive_only)
    totals = dict(archive_files=3142, snapshots=len(data.pairs)*2, source_attempts=len(data.drafts),
                  shared_proposals=len(data.merges), verified_answers=len(answers), quotes=500,
                  audit_calls=4, audit_passes=3, installed=128, priority_moves=sum(bool(r["priority_for"]) for r in ranks),
                  projection_count=sum(map(len, after["packets"].values())),
                  new_cues=sum(map(len, after["caption_hints"].values())),
                  old_cues=sum(map(len, before["hints"].values())))
    summary = dict(controls=files, archive=FROZEN, counts=totals, routes=routes, quality=quality,
                   local_ms=local, model=model, additional_final_prompts=extras)
    outputs = {"trials-ns.json": encode(trials), "scan.json": encode(after),
               "findings.csv": as_csv(rows), "answers.csv": as_csv(answers),
               "schedule.csv": as_csv(calls), "priority.csv": as_csv(ranks), "summary.json": encode(summary)}
    for name, text in outputs.items():
        if args.measure:
            (OUT/name).write_text(text)
        else:
            assert (OUT/name).read_bytes() == text.encode(), name
    print("C75 replay verified", model["paired"]["paired_change_s"], model["full_gaps"]["paired_change_s"])


if __name__ == "__main__":
    main()
