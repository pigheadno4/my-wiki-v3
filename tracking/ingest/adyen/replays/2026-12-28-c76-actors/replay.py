"""C76 offline regression. Run from the wiki root. --measure writes derived outputs here."""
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
C = OUT.parents[1] / "adyen-campaign-76"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_refresh import RefreshEvidence, numbered_digest, review_draft, review_merge
from adyen_routes import resolve_routes, check_replacements
from adyen_captions import Captions
from adyen_actors import ActorChecks, shared_actors
from adyen_priority import ContributorQueue
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "2776e2da30b67dfb7dd294d10ac3fd5fc4fc813a3dda2d0522e21fcaca1c9ecd"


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
    assert len(files) == 3168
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
    assert len(drafts) == 176 and len(merges) == 37 and len(destinations) == 22
    heading_pins = read(C / "heading-pins.json")
    for key, job in jobs.items():
        assert job['route_pins'] == heading_pins[key]
        carried = {page.split("## Historical snapshot", 1)[1] for k, (_, page, _, _) in drafts.items() if k.startswith(key+"/")}
        assert len(carried) == 1
    previous = read(OUT/"control/previous.json")
    assert all(digest(previous[k]) == j["source_sha256"] for k,j in jobs.items())
    sizes = {k: sum(len(t.encode()) for t in pair) for k, pair in pairs.items()}
    assert all(sizes[k] == j["raw_bytes"] + j["previous_bytes"] for k,j in jobs.items())
    return Inputs(jobs, pairs, bases, prior, destinations, drafts, merges, previous, sizes)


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
    assert len(pages) == 126
    assert pages == {r["path"]: r["after"] for r in read(C / "promotion/plan.json")["paths"]}
    if installed_check:
        for p, v in pages.items():
            if p == "wiki/log.md":
                # Other providers can prepend entries after C76. Verify the exact prior suffix.
                prefix = "# Wiki Log\n\n"
                text = Path(p).read_text()
                marker = "## [2026-12-28] ingest | Adyen C76 website refresh"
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
    assert len(sessions) == 392
    assert [(k,list(t)) for k,t in old["plan"]] == [(e["job"], e["promoted_for"]) for e in events()
                                                    if e["op"] == "admit_owner"]
    assert not any(e["op"] == "fallback" for e in events())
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
        assert read(f / "caption-context.json") == old["packets"][key]
        assert sha(f / "caption-context.json") == order["caption_proof"]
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
            assert verdict["verdict"] == "changes_requested" and int(num) < result["attempt"] <= (4 if name in ("adyen-2821","adyen-2857") else 3)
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
    assert len(answers) == len(rows) == 200 and quotes == 499 and len(final) == 100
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
    assert len(final) == 122
    assert read(C / "verification.json")["findings"] == sha(C / "review-findings.json")
    expected = Counter((x["phase"], x["job"], x["attempt"], x["action"]) for x in read(C / "review-findings.json")
                       if x["phase"] in ("source", "merge"))
    actual = Counter((phase[:-1], key.split("/")[0], int(key.split("/")[1]), change)
                     for phase, values in reviews.items() for key, result in values.items()
                     for change in result["required_changes"])
    assert actual == expected and sum(actual.values()) == 172
    assert set(d.name for d in (C/"superseded").iterdir()) == {"adyen-"+k for k in "2821 2822 2823 2855 2857 2859".split()}
    if installed_check:
        assert all(sha(C/"queue-after"/n) == sha(C.parent/"refresh-2026-12-27"/n)
                   for n in ("remaining.csv", "progress.json"))
    exception = read(C/"exception.json")
    assert exception["authorization"] == sha(C/"authorization.json")
    assert exception["manifest"] == sha(C/"manifest.json")
    assert [k for k,rec in approved.items() if rec["attempt"] > 3] == ["adyen-2821", "adyen-2857"]
    assert all(read(Path(a["path"])/"input.json")["verified_links"] == drafts[final[a["job_id"]]][3]
               for a in audits["answers"])
    return reviews, final


def closure(data, final):
    jobs, prior, destinations, drafts, merges = data.jobs, data.prior, data.destinations, data.drafts, data.merges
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


def dispatch_plan(data):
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
        resolved = resolve_routes(p, data.prior[p], pins[keys[0]]["baseline_sha256"], existing)
        for k, owner in zip(keys, existing, strict=True):
            assert resolved[owner].packet() == pins[k]
            routes[p, k] = resolved[owner]
    assert len(routes) == 104
    t1 = time.perf_counter_ns()
    evidence = {k: RefreshEvidence(*pair) for k, pair in data.pairs.items()}
    hints = {k: ev.hints(data.previous[k]) for k, ev in evidence.items()}
    context_start = time.perf_counter_ns()
    captions = {}
    actors = {}
    if updated:
        actors = {k: ActorChecks(ev) for k, ev in evidence.items()}
    actor_cues = {k: v.hints() for k, v in actors.items() if v.current}
    actor_cost = time.perf_counter_ns() - context_start
    lines = {p: page.splitlines() for p, page in data.prior.items()}
    for k, job in data.jobs.items():
        group = [routes[p, k] for p in job["dependencies"]]
        captions[k] = Captions(evidence[k], group, lines)
    cues = {k: v.hints() for k, v in captions.items() if v.tests}
    t2 = time.perf_counter_ns()
    plan = dispatch_plan(data)
    t3 = time.perf_counter_ns()
    sources, combined, packets = {}, {}, {}
    active_costs = {}
    for key, (draft, page, edit, projections) in data.drafts.items():
        k = key.split("/")[0]
        p = data.jobs[k]["concept"]
        hits = review_draft(evidence[k], draft, page, data.prior[p])
        assert projections.count(edit) == 1 and edit["target_path"] == p
        for e, pin in zip(projections, data.jobs[k]["route_pins"], strict=True):
            dest = pin["target_path"]
            assert e == dict(edit, target_path=dest, anchor=pin["heading"])
            routes[dest, k].check(e)
        packet = captions[k].packet(projections, caption=draft["caption"])
        packets[key] = packet
        hits.extend(captions[k].review(packet, draft["overview"] + "\n" + draft["details"]))
        if updated:
            tick = time.perf_counter_ns()
            hits.extend(actors[k].draft(draft))
            active_costs["review/" + key] = time.perf_counter_ns() - tick
        sources[key] = hits
    t4 = time.perf_counter_ns()
    for key, (p, diff, related, complete, page) in data.merges.items():
        group = {Path(data.jobs[k]["source_target"]).stem: evidence[k] for k in data.destinations[p]}
        hits = review_merge(group, diff, data.prior[p], related, complete)
        lines = page.splitlines()
        for k in data.destinations[p]:
            prefix = "- [[" + Path(data.jobs[k]["source_target"]).stem + "]]"
            row, = (s for s in lines if s.startswith(prefix))
            hits.extend(captions[k].shared(p, row, lines))
        if updated:
            tick = time.perf_counter_ns()
            hits.extend(shared_actors({Path(data.jobs[k]["source_target"]).stem: actors[k] for k in data.destinations[p]}, diff))
            active_costs["merge/" + key] = time.perf_counter_ns() - tick
        combined[key] = hits
    t5 = time.perf_counter_ns()
    costs = dict(routes=t1-t0, evidence=t2-t1, queue=t3-t2, sources=t4-t3, merges=t5-t4, total=t5-t0)
    if updated:
        costs.update(context_only=actor_cost, active=active_costs)
    return dict(hints=hints, sources=sources, merges=combined, caption_hints=cues,
                actor_hints=actor_cues, packets=packets, plan=plan), costs


def calculate(data, old, new, history, archive_only, measure):
    import runpy
    from packets import Packets
    from timing import benchmark, costs, simulate
    from score import score, answer_checks

    # Use the campaign's original checks as well as checking each live output here.
    # The latter accepts later providers' prepended log entries with the C76 suffix intact.
    verified = runpy.run_path(str(C/"verify_results.py"))["verify"](False)
    assert json.loads(encode(verified)) == read(C/"independent-verification.json")
    reviews, final = verify_archive(data, old, installed_check=not archive_only)
    routes = closure(data, final)
    if not archive_only:
        repair = read(C/"prior-corrections/installed.json")
        ch = repair["changes"]["adyen-2115"]
        assert sha(ch["target"]) == ch["after"]
        assert sha(repair["row"]["source_target"]) == repair["source_unchanged"]
        for p in (ch["target"], "wiki/companies/adyen.md", "wiki/adyen-index.md"):
            assert Path(p).read_text().splitlines().count(repair["row"]["row"]) == 1
    assert old["plan"] == new["plan"] and old["packets"] == new["packets"]
    assert old["hints"] == new["hints"] and old["caption_hints"] == new["caption_hints"]
    assert sum(len(v) for v in new["packets"].values()) == 187
    quality, records, reopens, prompts = score(C, data, reviews, final, old, new)
    answers = answer_checks(C, data, final)
    packets = Packets(C, data, history, read, sha)
    outputs = [packets.run(early)[:2] for early in (False,True)]
    assert outputs[0][0] == outputs[1][0]
    trials = (benchmark(scan, data, packets, [old,new], outputs) if measure
              else read(OUT/"trials-ns.json"))
    local, times = costs(trials)
    original, ready, starts, ends = simulate(history, packets)
    assert abs(original["elapsed"]-verified["C76"]["elapsed_s"]) < .00051
    assert abs(original["idle"]-verified["C76"]["no_call_s"]) < .00051
    assert abs(original["hold"]-verified["C76"]["recorded_hold_s"]) < .00051
    assert abs(original["first_approved"]-verified["C76"]["first_approval_for_all_s"]) < .00051
    simulations = {"baseline":original}
    lines = {order:dict(order=order, original_start=round(a,6), duration=round(ends[order]-a,6))
             for order,a in starts.items()}
    joins = {}
    for fraction, name in ((0,"measured_work"), (.25,"scenario_25"), (.5,"scenario_50")):
        stats, stages, moved, end = simulate(history, packets, times, fraction)
        simulations[name] = stats
        for order, a in moved.items():
            lines[order][name] = round(a,6)
            assert abs((end[order]-a)-(ends[order]-starts[order])) < 1e-7
        if fraction == 0:
            for key,row in stages.items():
                joins[key] = dict(order=key, **{k:round(v,6) for k,v in row.items()},
                                  original_join_ms=round(times["original/join/"+key]*1000,6),
                                  revised_join_ms=round(times["updated/join/"+key]*1000,6), **{
                                      k:v for k,v in outputs[0][0][key].items() if k!="owners"})
    assert len(joins) == 37 and len(lines) == 392
    tests = read(OUT/"tests.json")
    assert tests["focused_count"] == 70 and len(tests["same_failures"]) == 6
    ss = [v for v in reviews["sources"].values() if v["attempt"] == 1 and v["verdict"] == "approved"]
    assert len(ss) == 45
    assert quality["reopened"] == quality["flagged_initial"] == 6
    assert quality["affected_fields"] == 14 and quality["matched_initial_fields"] == 11
    assert quality["current_prompts"] == 3
    assert sum(final[k].endswith("/1") for k in data.jobs)==42
    summary = dict(campaign="C76", files=len(read(OUT/"control-hashes.json")),
                   captures=len(read(C/"evidence.json")), installed=126,
                   workload=Counter(j["category"] for j in data.jobs.values()),
                   initial_approvals=len(ss), retained_first=42, control=verified["C76"],
                   evidence_quality=quality, live_counts=read(C/"verification.json")["counts"],
                   routes=routes, checks_ms=local, trace_s=simulations,
                   control_error_s=round(original["elapsed"]-verified["C76"]["elapsed_s"],6),
                   packet_builds={"on_demand":outputs[0][1],"early":outputs[1][1]},
                   trials_sha256=digest(encode(trials)), tests_sha256=sha(OUT/"tests.json"))
    scan_record = dict(actor_hints=new["actor_hints"], original={}, updated={})
    for group in ("sources","merges"):
        scan_record["original"][group] = old[group]
        scan_record["updated"][group] = new[group]
    return {"summary.json":encode(summary), "scan.json":encode(scan_record),
            "trials-ns.json":encode(trials), "findings.csv":as_csv(records),
            "answers.csv":as_csv(answers), "reopenings.csv":as_csv(reopens),
            "prompts.csv":as_csv(prompts), "proposals.csv":as_csv(list(joins.values())),
            "schedule.csv":as_csv(list(lines.values()))}


def main():
    if not __debug__:
        raise RuntimeError("Verification requires Python assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--measure", action="store_true", help="Replace derived local trial results only")
    mode.add_argument("--archive-only", action="store_true", help="Skip mutable installed paths and rolling queue")
    args = parser.parse_args()
    jobs = pins()
    data = inputs(jobs)
    # Do not consult review results or grading keys until both scans finish.
    old, _ = scan(data, False)
    new, _ = scan(data, True)
    result = calculate(data, old, new, events(), args.archive_only, args.measure)
    assert pins() == jobs
    paths = [OUT / name for name in ("replay.py", "packets.py", "score.py", "timing.py")]
    paths += [ROOT / name for name in ("rules/psp/adyen-ingest.md","rules/ingest.md","rules/ingest-roles.md",
              "scripts/adyen_preparation.py","scripts/adyen_actors.py","tests/test_adyen_preparation.py")]
    hashes = {str(p.relative_to(ROOT)):sha(p) for p in paths}
    if args.measure:
        for name, content in result.items():
            (OUT/name).write_text(content)
        (OUT/"checksums.json").write_text(encode(dict(controls=hashes, outputs={k:digest(v) for k,v in result.items()})))
    record = read(OUT/"checksums.json")
    for path, pin in hashes.items():
        if not (args.archive_only and path.startswith("rules/")):
            assert pin == record["controls"][path],path
    for name, content in result.items():
        assert digest(content) == sha(OUT/name) == record["outputs"][name], name
    print(f"C76 verified. {len(data.drafts)} drafts, {len(data.merges)} combined submissions, "
          "70 source reports, 15 merge returns, 6 reopenings, 200 answers and 392 calls retained.")
    print("Archive only." if args.archive_only else "Installation and rolling queue verified.")


if __name__ == "__main__":
    main()
