"""C73 offline regression. Run from the wiki root. --measure writes derived outputs here."""
import argparse
import csv
import hashlib
import json
import difflib
import io
import re
import sys
import time
from collections import Counter
from pathlib import Path
from statistics import median

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
C = OUT.parents[1] / "adyen-campaign-73"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_refresh import RefreshEvidence, numbered_digest, review_draft, review_merge
from adyen_routes import resolve_routes, RouteError, check_replacements
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "d9fdaade323f3b93e855ad4ac86cc582e199e9e62a8ac76b2fa5057f4c35f3f9"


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
    assert len(files) == 2556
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
        drafts[f.parent.name + "/" + f.name] = read(p), (f / "candidate.md").read_text(), edits[0]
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
        merges[f.parent.name + "/" + f.name] = (target, p.read_text(), ctx["related"]["related"], set(complete))
    assert len(drafts) == 161 and len(merges) == 25 and len(destinations) == 18
    return jobs, pairs, bases, prior, destinations, drafts, merges


def scan(data, enhanced):
    jobs, pairs, bases, prior, destinations, drafts, merges = data
    t0 = time.perf_counter_ns()
    routes = {}
    for p, keys in destinations.items():
        if enhanced:
            found = resolve_routes(p, prior[p], bases[p], [jobs[k]["source_target"] for k in keys])
            for k in keys:
                routes[p, k] = found[jobs[k]["source_target"]]
        else:
            # The original preflight verified unique list entries and a
            # conventional anchor somewhere in the page, independently.
            lines = prior[p].splitlines()
            assert any(h in lines for h in ("## Sources", "## Sources and related", "## Related"))
            for k in keys:
                row = "- [[" + Path(jobs[k]["source_target"]).stem + "]]"
                assert sum(l.startswith(row) for l in lines) == 1
    rt = [dict(job=k, **r.packet()) for (_, k), r in routes.items()]
    t1 = time.perf_counter_ns()
    evidence = {k: RefreshEvidence(*pair, consistency=enhanced) for k, pair in pairs.items()}
    hints = {k: ev.hints() for k, ev in evidence.items()}
    t2 = time.perf_counter_ns()
    sources, combined = {}, {}
    for key, (draft, page, edit) in drafts.items():
        k = key.split("/")[0]
        p = jobs[k]["concept"]
        hits = review_draft(evidence[k], draft, page, prior[p])
        if enhanced:
            route = routes[p, k]
            try:
                route.check(edit)
            except RouteError:
                hits.append(dict(rule="route", field="anchor", question="Reconcile the pinned list row and its actual heading before review.",
                                 text=edit["anchor"], **route.packet()))
        sources[key] = hits
    t3 = time.perf_counter_ns()
    for key, (p, diff, related, complete) in merges.items():
        group = {Path(jobs[k]["source_target"]).stem: evidence[k] for k in destinations[p]}
        combined[key] = review_merge(group, diff, prior[p], related, complete)
    t4 = time.perf_counter_ns()
    costs = dict(routes=t1-t0, evidence=t2-t1, sources=t3-t2, merges=t4-t3, total=t4-t0)
    return dict(routes=rt, hints=hints, sources=sources, merges=combined), costs


def verify_archive(inputs, old, installed_check=True):
    jobs, _, _, _, _, drafts, merges = inputs
    approved = read(C / "jobs.json")
    assert approved.keys() == jobs.keys()
    installed = read(C / "promotion/installed.json")
    assert installed["plan"] == sha(C / "promotion/plan.json")
    pages = installed["installed"]
    assert len(pages) == 122
    assert pages == {r["path"]: r["after"] for r in read(C / "promotion/plan.json")["paths"]}
    if installed_check:
        for p, v in pages.items():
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
    assert len(sessions) == 350
    answers, reviews, final = {}, {"sources": {}, "merges": {}}, {}
    quotes = 0
    for key, (w, candidate, edit) in drafts.items():
        name, num = key.split("/")
        j, result = jobs[name], approved[name]
        f = C / "attempts" / key
        order, receipt = read(f / "review-input.json"), read(f / "receipt.json")
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=int(num)), receipt)
        assert receipt["source_page"] == candidate
        assert edit["warnings"] == [w["change"]]
        assert edit["proposed_markdown"].endswith(w["caption"])
        assert receipt["quotes"] == [dict(location="line " + str(q["line"]), text=q["text"]) for q in w["quotes"]]
        assert order["precheck"] == read(f / "precheck.json")
        assert order["precheck"]["draft"] == sha(f / "worker/answer.json")
        assert order["precheck"]["findings"] == old["sources"][key]
        assert order["precheck"]["hints"] == old["hints"][name]
        assert order["precheck"]["mechanical"] == []
        for field in ("raw_sha256", "previous_sha256"):
            assert order[field] == j[field]
        for field, path in (("receipt", "receipt.json"), ("candidate", "candidate.md"), ("answers", "answers.json")):
            assert order[field + "_sha256"] == sha(f / path)
        page = candidate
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
            assert verdict["verdict"] == "changes_requested" and int(num) < result["attempt"] <= 3
            continue
        assert result["state"] == "approved" and result["attempt"] == int(num)
        assert result["receipt_sha256"] == order["receipt_sha256"]
        assert result["candidate_sha256"] == order["candidate_sha256"]
        assert result["review_sha256"] == sha(f / "reviewer/answer.json")
        assert result["pair_sha256"] == order["answers_sha256"]
        assert pages[j["source_target"]] == digest(page)
        quotes += len(receipt["quotes"])
        assert name not in final
        final[name] = key
        for n, a in enumerate(pair, 1):
            answers[name, n] = dict(job_id=name, question_no=str(n), question=a["question"], answer=a["answer"],
                                    source=a["owner"], url=a["canonical_url"], current=a["raw"][0],
                                    prior=a["raw"][1], review=result["review_sha256"])
    with (C / "queries.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(answers) == len(rows) == 200 and quotes == 498 and len(final) == 100
    assert answers == {(r["job_id"], int(r["question_no"])): r for r in rows}
    audits = read(C / "source-audit.json")
    assert not audits["expanded"] and len(audits["answers"]) == 3
    assert {a["job_id"] for a in audits["answers"]} == set(read(C / "manifest.json")["sample"].values())
    for a in audits["answers"]:
        result = approved[a["job_id"]]
        assert a["verdict"] == "pass" and a["receipt_sha256"] == result["receipt_sha256"]
        audit = C / "audits" / a["job_id"] / ("pass-" + str(result["attempt"])) / "answer.json"
        assert a["review_sha256"] == sha(audit) and all(a[k] == v for k, v in read(audit).items())
    for key in merges:
        name, num = key.split("/")
        f = C / "merge-review" / key
        order = read(f / "input.json")
        assert order["sources"] == {k: approved[k]["receipt_sha256"] for k in order["jobs"]}
        assert order["checks"] == old["merges"][key] == []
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
    assert len(final) == 118
    assert read(C / "verification.json")["findings"] == sha(C / "review-findings.json")
    expected = Counter((x["phase"], x["job"], x["attempt"], x["action"]) for x in read(C / "review-findings.json")
                       if x["phase"] in ("source", "merge"))
    actual = Counter((phase[:-1], key.split("/")[0], int(key.split("/")[1]), change)
                     for phase, values in reviews.items() for key, result in values.items()
                     for change in result["required_changes"])
    assert actual == expected and sum(actual.values()) == 133
    return reviews, final



def concept_output(p, before, diff, expected):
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
    assert diff == "".join(difflib.unified_diff(src, out, p, p, n=2))
    result = "".join(out)
    assert digest(result) == expected
    return result


def check_closure(data, final, new):
    jobs, pairs, bases, prior, destinations, drafts, merges = data
    pins = {(r["target_path"], r["job"]): r for r in new["routes"]}
    legacy, routes, concept_flags, verified = [], {}, {}, {}
    control = read(C / "routing/3ds-final.json")
    fixed = read(C / "routing/3ds.json")
    for p, keys in destinations.items():
        concept = Path(p).stem
        f = C / "merge-review" / concept / "approved.json"
        order = read(f)["order"]
        srcs = [jobs[k]["source_target"] for k in keys]
        original = resolve_routes(p, prior[p], bases[p], srcs)
        old_heading = next(h for h in ("## Sources", "## Sources and related", "## Related")
                           if "\n" + h + "\n" in prior[p])
        updates = {}
        for k, s in zip(keys, srcs):
            r = original[s]
            assert pins[p, k] == dict(job=k, **r.packet())
            if r.heading != old_heading:
                legacy.append(k)
            # Navigation-only simulation. No new receipt or approval.
            edit = drafts[final[k]][2]
            updates[s] = dict(edit, target_path=p, anchor=r.heading)
        nav = check_replacements(prior[p], original, updates)
        rebuilt = resolve_routes(p, nav, digest(nav), srcs)
        target, diff, _, _ = merges[final[concept]]
        assert target == p
        output = concept_output(p, prior[p], diff, order["output"])
        after = resolve_routes(p, output, order["output"], srcs)
        verified[p] = dict(navigation=digest(nav), approved=order["output"], receipt=sha(f))
        for k, s in zip(keys, srcs):
            r = after[s]
            assert r.heading == original[s].heading == rebuilt[s].heading
            assert r.row == rebuilt[s].row == drafts[final[k]][2]["proposed_markdown"]
            if k in fixed:
                pin = fixed[k]
                assert pin["target"] == p and pin["hash"] == bases[p] and pin["source"] == s
                assert pin["actual"] == r.heading
                assert order["output"] == control["output"] and sha(f) == control["review"]
                assert dict(job=k, row=digest(r.row), heading=r.heading, count=1) in control["rows"]
            if p != jobs[k]["concept"]:
                continue
            routes[k] = final[concept]
            if any(h["field"] == "concept" for h in new["sources"][final[k]]):
                w, page, _ = drafts[final[k]]
                hits = review_draft(RefreshEvidence(*pairs[k]), w, page, output)
                concept_flags[k] = [h for h in hits if h["field"] == "concept"]
    assert len(pins) == 105 and len(routes) == 100
    assert len(fixed) == len(control["rows"]) == 9
    assert len(legacy) == 8 and set(legacy) == {k for k,v in fixed.items() if v["actual"] == "## Related"}
    assert set(legacy) == {e["job"] for e in events() if e["op"] == "anchor_reconciled"}
    return dict(legacy=sorted(legacy), verified=verified, targets=routes, concept_flags=concept_flags)


def events():
    return [json.loads(s) for s in (C / "events.jsonl").read_text().splitlines()]

def as_csv(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="renew local timings and derived files")
    parser.add_argument("--archive-only", action="store_true", help="skip checking today's 122 live files")
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT or (args.archive_only and args.measure):
        parser.error("Use unoptimized Python from the wiki root. Measure with the installation check.")
    data = inputs(pins())
    original, _ = scan(data, False)
    updated, _ = scan(data, True)
    # Get the labels and review records only after the two scans.
    from score import score
    from timing import benchmark, scenarios, summarize
    reviews, final = verify_archive(data, original, not args.archive_only)
    closure = check_closure(data, final, updated)
    rows, extra, quality = score(reviews, final, closure, original, updated)
    baseline = read(C / "verification.json")["counts"]
    for phase, n in (("source", 61), ("merge", 7)):
        assert quality[phase+"s"]["reports"] == baseline[phase+"_returns"] == n
        assert quality[phase+"s"]["items"] == baseline[phase+"_items"]
    assert sum(r["rule"] == "route" for r in rows) == 9
    assert sum("anchor" in r["requested"].lower() for r in rows if r["phase"] == "sources") == 8
    assert len([k for k in final if k in data[0]]) == 100
    # Test both the passage and the dates, since other SDK sections repeat the terms.
    protocol, = [h for h in updated["sources"]["adyen-644/1"] if h["rule"] == "return_protocol"]
    assert (protocol["previous_line"], protocol["current_line"]) == (23640, 27509)
    assert read(C / "validation.json")["duplicates"] == 0
    controls = [ROOT/p for p in ("rules/ingest.md", "rules/ingest-roles.md", "rules/psp/adyen-ingest.md",
                                 "scripts/adyen_refresh.py", "scripts/adyen_ingest_checks.py",
                                 "scripts/adyen_qualifiers.py", "scripts/adyen_consistency.py",
                                 "scripts/adyen_routes.py", "tests/test_adyen_consistency.py")]
    controls += [OUT/p for p in ("replay.py", "score.py", "timing.py")]
    versions = {str(p.relative_to(ROOT)):sha(p) for p in controls}
    if args.measure:
        trials = benchmark(scan, data, (original, updated))
    else:
        trials = read(OUT / "trials-ns.json")
    timing = summarize(trials)
    model = scenarios(events(), read(C / "metrics.json"), rows, timing)
    fields = Counter(f for r in rows if r["phase"] == "sources" for f in r["fields"].split(" + "))
    surface = dict(fields)
    surface["reports_with_answers"] = len({r["report"] for r in rows if "answer_" in r["fields"]})
    surface["reports_with_history"] = len({r["report"] for r in rows if "history" in r["fields"]})
    summary = dict(control_sha256=FROZEN, versions=versions, archived=baseline,
                   removed_and_relocated_separately=sum(v["matched_fields"] for v in quality.values()),
                   quality=quality, source_surfaces=surface,
                   worker_cues=[sum(map(len,r["hints"].values())) for r in (original,updated)],
                   legacy_route_mismatches=len(closure["legacy"]), checked_routes=len(updated["routes"]),
                   combined_only=sorted({r["report"].split("/")[0] for r in rows if r["still_at_source"]}),
                   installed_at_measurement=122, capture_files=200, model_calls_made=0,
                   local_ms=timing, schedule=model)
    # Check for drift across all measurement pairs before publishing replay evidence.
    assert versions == {p: sha(p) for p in versions}
    assert pins() == data[0]
    outputs = {"trials-ns.json": encode(trials), "summary.json": encode(summary),
               "detection.csv": as_csv(rows), "additional.json": encode(extra),
               "placement.json": encode(closure), "scan.json": encode(updated)}
    for name, contents in outputs.items():
        p = OUT / name
        if args.measure:
            p.write_text(contents)
        assert p.read_text() == contents, name
    print("Verified all 61 source reports and 7 merge returns, 133 requested changes, "
          "105 placements and 200 saved answers.")
    print("Archive only." if args.archive_only else "122 live output hashes verified.")
    print("Local median ms", {k:v["total"] for k,v in timing.items()})
    print("Idle seconds", {k:v["no_active_call_s"] for k,v in model["cases"].items()})


if __name__ == "__main__":
    main()
