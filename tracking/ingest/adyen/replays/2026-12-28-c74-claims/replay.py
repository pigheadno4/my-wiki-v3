"""C74 offline regression. Run from the wiki root. --measure writes derived outputs here."""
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
C = OUT.parents[1] / "adyen-campaign-74"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_refresh import RefreshEvidence, numbered_digest, review_draft, review_merge
from adyen_routes import resolve_routes, RouteError, check_replacements
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "913c817b9d5a21eb14a045994bd4e1a2789fe033da926890af7b4a64eb6a313a"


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
    assert len(files) == 2747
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
        merges[f.parent.name + "/" + f.name] = (target, p.read_text(), ctx["related"]["related"], set(complete))
    assert len(drafts) == 167 and len(merges) == 22 and len(destinations) == 14
    heading_pins = read(C / "heading-pins.json")
    for key, job in jobs.items():
        assert job['route_pins'] == heading_pins[key]
        carried = {page.split("## Historical snapshot", 1)[1] for k, (_, page, _, _) in drafts.items() if k.startswith(key+"/")}
        assert len(carried) == 1
    return jobs, pairs, bases, prior, destinations, drafts, merges


def scan(data, enhanced):
    jobs, pairs, bases, prior, destinations, drafts, merges = data
    t0 = time.perf_counter_ns()
    routes, rt = {}, []
    for p, keys in destinations.items():
        pins = {k: next(r for r in jobs[k]["route_pins"] if r["target_path"] == p) for k in keys}
        existing = [jobs[k]["source_target"] for k in keys if not pins[k].get("new")]
        resolved = resolve_routes(p, prior[p], bases[p], existing)
        for k, pin in pins.items():
            owner = jobs[k]["source_target"]
            if pin.get("new"):
                assert pin["source_target"] == owner and pin["baseline_sha256"] == bases[p]
                assert prior[p].splitlines()[pin["heading_line"]-1] == pin["heading"]
                assert "[[" + Path(owner).stem + "]]" not in prior[p]
            else:
                routes[p, k] = resolved[owner]
                assert resolved[owner].packet() == pin
            rt.append(dict(pin, job=k))
    assert len(rt) == 116 and len(routes) == 115
    t1 = time.perf_counter_ns()
    evidence = {k: RefreshEvidence(*pair, claims=enhanced) for k, pair in pairs.items()}
    hints = {k: ev.hints(drafts[k+"/1"][1].split("## Historical snapshot", 1)[1] if enhanced else "")
             for k, ev in evidence.items()}
    t2 = time.perf_counter_ns()
    sources, combined = {}, {}
    for key, (draft, page, edit, projections) in drafts.items():
        k = key.split("/")[0]
        p = jobs[k]["concept"]
        hits = review_draft(evidence[k], draft, page, prior[p])
        assert projections.count(edit) == 1 and edit["target_path"] == p and len(projections) == len(jobs[k]["route_pins"])
        for e, pin in zip(projections, jobs[k]["route_pins"], strict=True):
            dest = pin["target_path"]
            assert e["target_path"] == dest and e["anchor"] == pin["heading"]
            assert e == dict(edit, target_path=dest, anchor=pin["heading"])
            if not pin.get("new"):
                routes[dest, k].check(e)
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
    assert len(pages) == 118
    assert pages == {r["path"]: r["after"] for r in read(C / "promotion/plan.json")["paths"]}
    if installed_check:
        for p, v in pages.items():
            if p == "wiki/log.md":
                # Other providers can prepend entries after C74. Verify every byte from C74 back.
                prefix = "# Wiki Log\n\n"
                text = Path(p).read_text()
                marker = "## [2026-12-28] ingest | Adyen C74 website refresh"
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
    assert len(sessions) == 359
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
            assert replacement["reviewed"] == result and replacement["changed"] == ["caption"]
            revised = read(f.parent / str(result["attempt"]) / "worker/answer.json")
            assert [part for part in w if w[part] != revised[part]] == ["caption"]
            continue
        assert result["state"] == "approved" and result["attempt"] == int(num)
        assert result == read(C / "decisions" / (name + ".json"))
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
    assert len(answers) == len(rows) == 200 and quotes == 500 and len(final) == 100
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
        assert set(order["sources"]) == set(order["jobs"])
        for k, receipt_hash in order["sources"].items():
            if receipt_hash != approved[k]["receipt_sha256"]:
                binding = read(C / "superseded" / k / "binding.json")
                assert Path(binding["merge"]).resolve() == f and binding["original"]["receipt_sha256"] == receipt_hash
        assert order["controls"] == sha(C / "authorization.json")
        concept_output(order["target"], inputs[3][order["target"]], merges[key][1], order["output"])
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
    assert len(final) == 114
    assert read(C / "verification.json")["findings"] == sha(C / "review-findings.json")
    expected = Counter((x["phase"], x["job"], x["attempt"], x["action"]) for x in read(C / "review-findings.json")
                       if x["phase"] in ("source", "merge"))
    actual = Counter((phase[:-1], key.split("/")[0], int(key.split("/")[1]), change)
                     for phase, values in reviews.items() for key, result in values.items()
                     for change in result["required_changes"])
    assert actual == expected and sum(actual.values()) == 137
    assert set(d.name for d in (C/"superseded").iterdir()) == {"adyen-1394", "adyen-1819"}
    assert all(sha(C/"queue-after"/n) == sha(C.parent/"refresh-2026-12-27"/n)
               for n in ("remaining.csv", "progress.json")) if installed_check else True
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


def events():
    return [json.loads(s) for s in (C / "events.jsonl").read_text().splitlines()]

def as_csv(rows):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()



def closure(data, final):
    jobs, _, bases, prior, destinations, drafts, merges = data
    actual = []
    for target, keys in destinations.items():
        key = final[Path(target).stem]
        order = read(C / "merge-review" / key / "input.json")
        page = concept_output(target, prior[target], merges[key][1], order["output"])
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
        old = resolve_routes(target, prior[target], bases[target], replacements)
        reconstructed = check_replacements(prior[target], old, replacements)
        baseline_rows = resolve_routes(target, reconstructed, digest(reconstructed), replacements)
        assert all(baseline_rows[s].row == after[s].row for s in replacements)
    assert actual == read(C / "final-routes.json")["placements"]
    return dict(placements=len(actual), new=sum(r["new"] for r in actual),
                headings=Counter(r["heading"] for r in actual), verified_concepts=len(destinations))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="refresh derived replay files only")
    parser.add_argument("--archive-only", action="store_true", help="skip current wiki and queue after a later round")
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT or (args.archive_only and args.measure):
        parser.error("Use unoptimized Python from the wiki root. Measure with the installation check.")
    data = inputs(pins())
    control, _ = scan(data, False)
    updated, _ = scan(data, True)
    # Label, decision and correction text are excluded from both scanner inputs.
    from score import score
    from timing import benchmark, scenarios, summarize
    reviews, final = verify_archive(data, control, not args.archive_only)
    routes = closure(data, final)
    rows, extras, quality = score(data[0], reviews, final, control, updated)
    counts = read(C / "verification.json")["counts"]
    for field, reports, actions in [("source", 65, 124), ("merge", 8, 13)]:
        v = quality[field+"s"]
        assert v["reports"] == counts[field+"_returns"] == reports
        assert v["items"] == counts[field+"_items"] == actions
        assert v["after_complete"] == reports and v["after_items"] == actions and not v["remaining_items"], v
        v["final_before"] = sum(len(control[field+"s"][k]) for k in final.values() if k in control[field+"s"])
        v["final_after"] = sum(len(updated[field+"s"][k]) for k in final.values() if k in updated[field+"s"])
    assert read(C / "validation.json")["duplicates"] == 0
    assert set(quality["sources"]["reopens"]) == {"adyen-1394/1", "adyen-1819/1"}
    controls = [ROOT / p for p in ("rules/ingest.md", "rules/psp/adyen-ingest.md",
                                    "scripts/adyen_refresh.py", "scripts/adyen_ingest_checks.py", "scripts/adyen_routes.py",
                                    "scripts/adyen_consistency.py", "scripts/adyen_qualifiers.py", "scripts/adyen_claims.py",
                                    "tests/test_adyen_claims.py")] + [OUT / p for p in ("replay.py", "score.py", "timing.py")]
    files = {str(f.relative_to(ROOT)): sha(f) for f in controls}
    print("Verified controls and requested changes", quality, flush=True)
    trials = (benchmark(scan, data, {False:control, True:updated}) if args.measure else read(OUT / "trials-ns.json"))
    timing = summarize(trials)
    model = scenarios(events(), read(C / "metrics.json"), timing)
    assert pins() == data[0] and all(sha(p) == v for p,v in files.items())
    output = {"trials-ns.json": encode(trials), "scan.json": encode(updated), "detection.csv": as_csv(rows),
              "additional.json": encode(extras), "summary.json": encode(dict(
                  controls=files, archive=FROZEN, archive_files=len(read(OUT/"control-hashes.json")),
                  local_median_ms=timing, scenarios=model, quality=quality, placement=routes,
                  first_order_questions={k:sum(map(len, v["hints"].values())) for k,v in (("control",control),("updated",updated))},
                  retained=dict(verified_pages=118, sources=100, answers=200, quotes=500,
                                pairs=100, audits=3, source_submissions=len(data[5]), proposals=len(data[6])),
                  additional_final_orders=sorted(set(e["order"] for e in extras if e["final"] and not e["existing"]))))}
    for name, text in output.items():
        if args.measure:
            (OUT / name).write_text(text)
        else:
            assert (OUT / name).read_bytes() == text.encode(), name
    print("C74 replay verified", model["same_calls"], model["both_captions"])


if __name__ == "__main__":
    main()
