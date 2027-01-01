"""Offline C72 regression. Use --measure to refresh only derived results."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
import time
from collections import Counter
from dataclasses import asdict
from pathlib import Path
from statistics import median

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
C = OUT.parents[1] / "adyen-campaign-72"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_ingest_checks import Evidence, check_draft, check_merge, quote_errors
from adyen_refresh import (RefreshEvidence, check_startup, numbered_digest,
                           render_callout, review_draft, review_merge)
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "f0e37063ac525d0ad7d3a5c76eedc31120108bfc04385377f42a5d16888113a2"


def read(p):
    return json.loads(Path(p).read_bytes())


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def encode(data):
    return json.dumps(data, sort_keys=True, indent=2, ensure_ascii=False) + "\n"


def verify_pins():
    pins = OUT / "control-hashes.json"
    assert sha(pins) == FROZEN
    snapshot = read(pins)
    assert len(snapshot) == 2478
    assert {str(p.relative_to(ROOT)): sha(p) for p in C.rglob("*") if p.is_file()} == snapshot
    auth = read(C / "authorization.json")
    for key in ("manifest", "baselines", "evidence"):
        assert auth[key + "_sha256"] == sha(C / (key + ".json"))
    for path, want in auth["controls"].items():
        old = OUT / "control" / (Path(path).name + ".txt")
        assert sha(old if old.exists() else path) == want, path
    assert sha(ROOT / "scripts/adyen_ingest_checks.py") == auth["controls"]["scripts/adyen_ingest_checks.py"]
    raw = read(C / "evidence.json")
    assert len(raw) == 200 and all(sha(p) == want for p, want in raw.items())
    jobs = {j["job_id"]: j for j in read(C / "manifest.json")["jobs"]}
    assert len(jobs) == 100
    for j in jobs.values():
        for k in ("raw", "previous"):
            assert raw[j[k + "_path"]] == j[k + "_sha256"]
    return jobs


def load_inputs(jobs):
    # No reviewer output, feedback, proposal reasons, later corrections or grades.
    pairs = {k: (Path(j["raw_path"]).read_text(), Path(j["previous_path"]).read_text())
             for k, j in jobs.items()}
    drafts, contexts, merges = {}, {}, {}
    for p in sorted(C.glob("merge-review/*/*/proposed.diff")):
        order, context = read(p.parent / "input.json"), read(p.parent / "context.json")
        contributors = {Path(jobs[k]["source_target"]).stem: k for k in order["jobs"]}
        assert len(contributors) == len(order["jobs"])
        assert order["earlier"] == digest(context["prior"])
        assert order["dependencies"] == sha_bytes(context["related"])
        assert order["diff"] == sha(p)
        for k in order["jobs"]:
            if jobs[k]["concept"] == order["target"]:
                assert contexts.setdefault(k, context["prior"]) == context["prior"]
        merges[f"{p.parents[1].name}/{p.parent.name}"] = contributors, p.read_text(), context
    for p in sorted(C.glob("attempts/*/*/worker/answer.json")):
        job = p.parents[2].name
        drafts[f"{job}/{p.parents[1].name}"] = read(p), (p.parents[1] / "candidate.md").read_text()
    assert (len(pairs), len(drafts), len(merges)) == (100, 147, 33)
    return jobs, pairs, drafts, merges, contexts


def sha_bytes(record):
    # Original coordinator used insertion order for the packet hash.
    return digest(json.dumps(record, indent=2, ensure_ascii=False) + "\n")


def render(draft, candidate, enhanced):
    """Replay the generated block only. All other bytes are common inputs."""
    text = draft["change"]
    assert text == text.strip()
    old = "\n".join("> " + line for line in text.splitlines())
    label = "[!warning] Contradiction" if text.lower().startswith("conflict") else "[!info] Documentation changes"
    block = "> " + label + "\n" + old
    before, marker, after = candidate.partition("## Historical snapshot")
    assert marker and before.count(block) == 1
    result = before.replace(block, render_callout(text) if enhanced else block, 1) + marker + after
    assert enhanced or result == candidate
    return result


def scan(inputs, enhanced):
    jobs, pairs, drafts, merges, contexts = inputs
    cls = RefreshEvidence if enhanced else Evidence
    evidence = {k: cls(*pair) for k, pair in pairs.items()}
    hints = {k: v.hints() for k, v in evidence.items()}
    sources, combined, renders = {}, {}, {}
    for key, (draft, candidate) in drafts.items():
        name = key.split("/")[0]
        ev = evidence[name]
        page = render(draft, candidate, enhanced)
        renders[key] = dict(sha256=digest(page), removed_spaces=len(candidate)-len(page))
        if enhanced:
            sources[key] = review_draft(ev, draft, page, contexts[name])
        else:
            assert not quote_errors(ev, draft["quotes"])
            sources[key] = [asdict(f) for f in check_draft(ev, draft)]
    for key, (contributors, diff, context) in merges.items():
        group = {slug: evidence[job] for slug, job in contributors.items()}
        if not enhanced:
            combined[key] = check_merge(group, diff)
            continue
        deps = context["related"]
        complete = set()
        if len(group) == 1:
            slug, ev = next(iter(group.items()))
            job = jobs[contributors[slug]]
            packet = numbered_digest([(job["previous_path"], ev.previous_lines), (job["raw_path"], ev.lines)])
            if "supplement_sha256" in deps:
                assert deps["supplement_sha256"] == packet, key
                complete.add(slug)
        combined[key] = review_merge(group, diff, context["prior"], deps["related"], complete)
    return dict(sources=sources, merges=combined, renders=renders, hints=hints)


def benchmark(inputs, expected):
    rows = []
    for i in range(11):
        times = {}
        for enhanced in (bool(i % 2), not bool(i % 2)):
            start = time.perf_counter_ns()
            result = scan(inputs, enhanced)
            times["new_ms" if enhanced else "old_ms"] = round((time.perf_counter_ns() - start) / 1e6, 3)
            assert result == expected[enhanced]
        times["delta_ms"] = round(times["new_ms"] - times["old_ms"], 3)
        start = time.perf_counter_ns()
        probe = check_startup()
        times["startup_ms"] = round((time.perf_counter_ns() - start) / 1e6, 3)
        rows.append(times)
    return {"runs": rows, "median": {k: median(r[k] for r in rows) for k in rows[0]},
            "probe": dict(probe, command=[Path(probe["command"][0]).name, *probe["command"][1:]])}

def verify_archive(inputs, old, new):
    jobs, _, drafts, merges, _ = inputs
    approved = read(C / "jobs.json")
    assert approved.keys() == jobs.keys()
    installed = read(C / "promotion/installed.json")
    assert installed["plan"] == sha(C / "promotion/plan.json")
    pages = installed["installed"]
    assert len(pages) == 125
    for p, v in pages.items():
        if p == "wiki/log.md":
            # Later work can prepend other campaigns to the root log. Check
            # the exact header and the complete C72 suffix against the pin.
            log = Path(p).read_bytes()
            marker = b"## [2026-12-28] ingest | Adyen C72 website refresh"
            header = b"# Wiki Log\n\n"
            assert log.startswith(header) and log.count(marker) == 1
            assert hashlib.sha256(header + log[log.index(marker):]).hexdigest() == v
        else:
            assert sha(p) == v, p
    assert read(C / "first-pass.json") == old["hints"]
    sessions = set()
    for p in C.rglob("call.json"):
        rec = read(p)
        assert rec["exit_code"] == 0 and rec["reaped"] and not rec.get("failed")
        assert rec["session_sha256"] not in sessions
        assert rec["answer_sha256"] == sha(p.parent / "answer.json")
        assert rec == read(p.parent / f"transport-{rec['transport']}.json")
        sessions.add(rec["session_sha256"])
    assert len(sessions) == 349
    answers, reviews, final, fixes = {}, {"sources": {}, "merges": {}}, {}, {}
    quotes = 0
    for key, (w, candidate) in drafts.items():
        name, num = key.split("/")
        j, result = jobs[name], approved[name]
        f = C / "attempts" / key
        order, receipt = read(f / "review-input.json"), read(f / "receipt.json")
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=int(num)), receipt)
        assert receipt["source_page"] == candidate
        assert receipt["quotes"] == [dict(location="line " + str(q["line"]), text=q["text"]) for q in w["quotes"]]
        assert order["precheck"] == read(f / "precheck.json")
        assert order["precheck"]["draft"] == sha(f / "worker/answer.json")
        assert order["precheck"]["findings"] == old["sources"][key] == []
        assert order["precheck"]["hints"] == old["hints"][name]
        assert order["precheck"]["mechanical"] == []
        for field in ("raw_sha256", "previous_sha256"):
            assert order[field] == j[field]
        for field, path in (("receipt", "receipt.json"), ("candidate", "candidate.md"), ("answers", "answers.json")):
            assert order[field + "_sha256"] == sha(f / path)
        assert old["renders"][key]["sha256"] == order["candidate_sha256"]
        page = render(w, candidate, True)
        assert page == "\n".join(">" if s == "> " else s for s in candidate.split("\n"))
        assert page.partition("## Historical snapshot")[2] == candidate.partition("## Historical snapshot")[2]
        assert new["renders"][key]["sha256"] == digest(page)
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
        if candidate != page:
            p = C / "render-review" / name
            proof = read(p / "approved.json")
            check = proof["order"]
            assert check == read(p / "1/input.json")
            assert proof["decision"] == sha(p / "1/answer.json")
            assert proof["call"] == sha(p / "1/call.json")
            assert read(p / "1/answer.json")["verdict"] == "approved"
            assert check["rendered"] == sha(p / "1/rendered.md") == digest(page)
            assert check["upstream"] == result["candidate_sha256"]
            assert check["full_review"] == result["review_sha256"]
            assert check["removed_spaces"] == len(candidate) - len(page)
            fixes[name] = check["removed_spaces"]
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
    assert len(fixes) == 19 and sum(fixes.values()) == 44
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
    assert len(final) == 121
    assert read(C / "verification.json")["findings"] == sha(C / "review-findings.json")
    expected = Counter((x["phase"], x["job"], x["attempt"], x["action"]) for x in read(C / "review-findings.json")
                       if x["phase"] in ("source", "merge"))
    actual = Counter((phase[:-1], key.split("/")[0], int(key.split("/")[1]), change)
                     for phase, values in reviews.items() for key, result in values.items()
                     for change in result["required_changes"])
    assert actual == expected and sum(actual.values()) == 102
    return reviews, final, fixes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="Time local checks and write derived results")
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT:
        raise SystemExit("Use Python without -O from the repository root")
    inputs = load_inputs(verify_pins())
    baseline, enhanced = scans = [scan(inputs, new) for new in (False, True)]
    costs = benchmark(inputs, scans) if args.measure else read(OUT / "benchmark.json")
    assert len(costs["runs"]) == 11
    assert costs["median"] == {k: median(r[k] for r in costs["runs"]) for k in costs["runs"][0]}
    assert all(round(r["new_ms"] - r["old_ms"], 3) == r["delta_ms"] for r in costs["runs"])
    reviews, approvals, fixes = verify_archive(inputs, baseline, enhanced)
    from score import grade
    from timing import compare
    counts, extra, ledger = grade(inputs, enhanced, reviews, approvals)
    results = dict(coverage=counts, timing=compare(C, costs["median"]),
                   original_prompts=sum(map(len, baseline["hints"].values())),
                   updated_prompts=sum(map(len, enhanced["hints"].values())),
                   updated_guides_with_prompts=sum(map(bool, enhanced["hints"].values())),
                   accepted_render_changes=fixes,
                   all_render_changes=sum(bool(r["removed_spaces"]) for r in enhanced["renders"].values()),
                   all_separators=sum(r["removed_spaces"] for r in enhanced["renders"].values()),
                   original=dict(first_pass_approvals=sum(k.endswith("/1") for k in approvals.values()
                                                         if k.split("/")[0] in inputs[0]),
                                 campaign_files=2478, captures=200, answers=200, quotations=500,
                                 independent_audits=3, installed=125, sessions=349))
    results["inputs"] = {str(p.relative_to(ROOT)): sha(p) for p in (
        OUT / "control-hashes.json", OUT / "replay.py", OUT / "score.py", OUT / "timing.py",
        ROOT / "rules/ingest.md", ROOT / "rules/ingest-roles.md", ROOT / "rules/psp/adyen-ingest.md",
        ROOT / "scripts/adyen_ingest_checks.py", ROOT / "scripts/adyen_qualifiers.py",
        ROOT / "scripts/adyen_refresh.py", ROOT / "tests/test_adyen_refresh.py")}
    print("Verified", results["original"])
    print("Regression", counts)
    print("Measured local medians in milliseconds", costs["median"])
    for name, value in results["timing"].items():
        if isinstance(value, dict) and "elapsed_s" in value:
            print(name, value["dispatches"], value["elapsed_s"], value["no_call_s"], value["pages_per_minute"])
    for path, value in {"benchmark.json": encode(costs), "results.json": encode(results),
                        "findings.json": encode(enhanced), "additional.json": encode(extra),
                        "detection.csv": ledger}.items():
        if args.measure:
            (OUT / path).write_text(value)
        else:
            assert (OUT / path).read_text() == value, path


if __name__ == "__main__":
    main()
