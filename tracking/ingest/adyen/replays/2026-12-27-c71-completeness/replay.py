"""Replay the archived C71 drafts and merge diffs without model calls or wiki writes.

Run from the repository root. Default mode checks the archived measurement.
Use --measure to replace the derived outputs in this directory only.
"""
import argparse
import csv
import hashlib
import io
import json
from dataclasses import asdict
from pathlib import Path
import re
from statistics import median
import sys
import time
from types import SimpleNamespace

import timing

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[4]
C = OUT.parents[1] / "adyen-campaign-71"
sys.path.insert(0, str(ROOT / "scripts"))
from adyen_ingest_checks import Evidence, check_draft, check_merge, quote_errors
from ingest_pilot.coordinator import _validate_review_result
from ingest_pilot.validator import validate_worker_result

FROZEN = "61638b4a67bd5966d3d6f3e30eea3e0312fe0c932b8267bb28cfdd8b09d6f1a6"


def read(p):
    return json.loads(p.read_bytes())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def verify_inputs():
    pins = OUT / "control-hashes.json"
    assert sha(pins) == FROZEN
    original = read(pins)
    assert len(original) == 841
    assert {str(p.relative_to(ROOT)): sha(p) for p in C.rglob("*") if p.is_file()} == original
    auth = read(C / "authorization.json")
    for key in ("manifest", "baselines", "evidence"):
        assert sha(C / (key + ".json")) == auth[key + "_sha256"]
    for name, digest in auth["controls"].items():
        old = OUT / "control" / (Path(name).name + ".txt")
        assert sha(old if old.exists() else name) == digest, name
    raw = read(C / "evidence.json")
    assert len(raw) == 82
    for name, digest in raw.items():
        assert sha(name) == digest, name
    manifest = read(C / "manifest.json")
    jobs = {j["job_id"]: j for j in manifest["jobs"]}
    assert len(jobs) == 41
    for j in jobs.values():
        for prefix in ("raw", "previous"):
            assert raw[j[prefix + "_path"]] == j[prefix + "_sha256"]
    return jobs


# C71's original local reviewer checklist. Compare every value to review-input.json.
VOCAB = {
    "scope": r"\b(?:must|all|only|never|always|any|may|required|optional|eligible)\b",
    "status": r"\b(?:authorized|capture|settled|successful|approved|completed|refund|activation|unsupported|expires?)\b",
    "environment": r"\b(?:test|live|sandbox|merchant|production|company|server|client|shopper)\b",
    "values": r"\d+",
}


def load_inputs(jobs):
    pairs = {k: (Path(j["raw_path"]).read_text(), Path(j["previous_path"]).read_text())
             for k, j in jobs.items()}
    drafts = {f"{p.parents[2].name}/{p.parents[1].name}": read(p)
              for p in sorted(C.glob("attempts/*/*/worker/answer.json"))}
    merges = {}
    for p in sorted(C.glob("merge-review/*/*/proposed.diff")):
        order = read(p.parent / "input.json")
        contributors = {Path(jobs[k]["source_target"]).stem: k for k in order["jobs"]}
        assert len(contributors) == len(order["jobs"])
        merges[f"{p.parents[1].name}/{p.parent.name}"] = contributors, p.read_text()
    assert (len(drafts), len(merges)) == (59, 11)
    return pairs, drafts, merges


def scan(inputs, enhanced):
    """Use only the two captures, draft content and proposed diff with its contributors."""
    pairs, drafts, merges = inputs
    evidence = {k: Evidence(*v) if enhanced else SimpleNamespace(lines=v[0].splitlines())
                for k, v in pairs.items()}
    hints = {k: ev.hints() for k, ev in evidence.items()} if enhanced else {}
    checks, mechanical, source, merged, digests = {}, {}, {}, {}, {}
    for key, w in drafts.items():
        ev = evidence[key.split("/")[0]]
        mechanical[key] = quote_errors(ev, w["quotes"])
        if not mechanical[key]:
            text = " ".join([w["overview"], w["details"], w["change"], w["caption"], *w["answers"]])
            checks[key] = {group: sorted(set(re.findall(pattern, text, re.I)))[:20]
                           for group, pattern in VOCAB.items()}
        if enhanced:
            # Also inspect mechanically blocked drafts to test first-pass coverage.
            source[key] = [asdict(hit) for hit in check_draft(ev, w)]
    for key, (contributors, diff) in merges.items():
        digests[key] = hashlib.sha256(diff.encode()).hexdigest()
        if enhanced:
            merged[key] = check_merge({slug: evidence[k] for slug, k in contributors.items()}, diff)
    common = dict(checks=checks, mechanical=mechanical, digests=digests)
    return common, dict(hints=hints, sources=source, merges=merged)


def benchmark(inputs, expected):
    runs = []
    for i in range(11):
        pair = {}
        for enhanced in (bool(i % 2), not bool(i % 2)):
            start = time.perf_counter_ns()
            result = scan(inputs, enhanced)
            elapsed = (time.perf_counter_ns() - start) / 1e6
            assert result == expected[enhanced]
            pair["enhanced_ms" if enhanced else "original_ms"] = round(elapsed, 3)
        pair["delta_ms"] = round(pair["enhanced_ms"] - pair["original_ms"], 3)
        runs.append(pair)
    return {"runs": runs, "median": {k: median(r[k] for r in runs) for k in runs[0]}}


def verify_archive(jobs, inputs, common):
    """Check model sessions, original reviews, installed bytes and the saved answer set."""
    installed = read(C / "promotion/installed.json")
    assert installed["plan"] == sha(C / "promotion/plan.json")
    assert len(installed["installed"]) == 54
    for path, digest in installed["installed"].items():
        assert sha(path) == digest, ("installed destination changed", path)
    sessions = set()
    for p in C.rglob("call.json"):
        call = read(p)
        assert call["exit_code"] == 0 and call["reaped"]
        assert call["answer_sha256"] == sha(p.parent / "answer.json")
        assert call["session_sha256"] not in sessions
        sessions.add(call["session_sha256"])
    assert len(sessions) == 131
    approved = read(C / "jobs.json")
    assert approved.keys() == jobs.keys()
    reviews, answers = {}, {}
    quotes = 0
    for key, w in inputs[1].items():
        name, number = key.split("/")
        folder = C / "attempts" / key
        if common["mechanical"][key]:
            assert common["mechanical"][key] == ["duplicate_quote"]
            assert "duplicate quote" in (folder / "feedback.txt").read_text()
            assert not (folder / "reviewer").exists()
            continue
        j, final = jobs[name], approved[name]
        rec = read(folder / "receipt.json")
        validate_worker_result(ROOT, dict(j, contract_version=2, attempt=int(number)), rec)
        assert rec["source_page"] == (folder / "candidate.md").read_text()
        assert rec["quotes"] == [dict(text=q["text"], location="line " + str(q["line"])) for q in w["quotes"]]
        order = read(folder / "review-input.json")
        assert order["checks"] == common["checks"][key]
        assert order["raw_sha256"] == j["raw_sha256"] and order["previous_sha256"] == j["previous_sha256"]
        for field, file in (("candidate", "candidate.md"), ("answers", "answers.json"), ("receipt", "receipt.json")):
            assert order[field + "_sha256"] == sha(folder / file)
        review = reviews[key] = read(folder / "reviewer/answer.json")
        assert (review["job_id"], review["attempt"]) == (name, int(number))
        _validate_review_result(review, "full", {u["update_id"] for u in rec["suggestions"]["concepts"]})
        if review["verdict"] != "approved":
            assert review["verdict"] == "changes_requested" and int(number) < final["attempt"]
            continue
        assert final["state"] == "approved" and final["attempt"] == int(number)
        assert final["receipt_sha256"] == order["receipt_sha256"]
        assert final["candidate_sha256"] == order["candidate_sha256"] == installed["installed"][j["source_target"]]
        assert final["pair_sha256"] == order["answers_sha256"]
        assert final["review_sha256"] == sha(folder / "reviewer/answer.json")
        quotes += len(rec["quotes"])
        for n, a in enumerate(read(folder / "answers.json"), 1):
            assert a["question"] == j["questions"][n-1] and a["answer"] == w["answers"][n-1]
            assert a["owner"] == "[[" + Path(j["source_target"]).stem + "]]"
            assert a["raw"] == [j["raw_path"], j["previous_path"]] and a["canonical_url"] == j["canonical_url"]
            answers[name, n] = dict(job_id=name, question_no=str(n), question=a["question"], answer=a["answer"],
                                    source=a["owner"], url=a["canonical_url"], current=a["raw"][0],
                                    prior=a["raw"][1], review=final["review_sha256"])
    with (C / "queries.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(answers) == 82 and quotes == 205 and len(reviews) == 58
    assert answers == {(r["job_id"], int(r["question_no"])): r for r in rows}
    audits = read(C / "source-audit.json")
    assert not audits["expanded"] and len(audits["answers"]) == 3
    assert {a["job_id"] for a in audits["answers"]} == set(read(C / "manifest.json")["sample"].values())
    for a in audits["answers"]:
        assert a["verdict"] == "pass"
        final = approved[a["job_id"]]
        assert a["receipt_sha256"] == final["receipt_sha256"]
        audit = C / "audits" / a["job_id"] / ("pass-" + str(final["attempt"])) / "answer.json"
        assert a["review_sha256"] == sha(audit)
        assert all(a[k] == v for k, v in read(audit).items())
    merge_reviews = {}
    for key in inputs[2]:
        folder = C / "merge-review" / key
        order = read(folder / "input.json")
        assert order["diff"] == common["digests"][key]
        assert order["sources"] == {k: approved[k]["receipt_sha256"] for k in order["jobs"]}
        review = merge_reviews[key] = read(folder / "answer.json")
        if review["verdict"] == "approved":
            approval = read(folder.parent / "approved.json")
            assert approval["order"] == order
            assert approval["decision"] == sha(folder / "answer.json")
            assert approval["call"] == sha(folder / "call.json")
            assert order["output"] == installed["installed"][order["target"]]
        else:
            assert review["verdict"] == "changes_requested"
    return approved, reviews, merge_reviews


# Retrospective scoring key, one entry per recorded required_changes item in order.
# A match needs every named field and rule, plus clearance on the approved version.
# This mapping never enters the checker or the benchmark.
SOURCE_KEY = {
    636: ["details.action_vs_outcome", "caption.framework_scope"],
    756: ["details.first_payment"],
    791: ["current.live_request"],
    1051: ["caption.capture_condition"],
    1052: ["current.missed_deadline", "caption.capture_condition"],
    1055: ["change.capture_condition", "caption.capture_condition"],
    1057: ["current.missed_deadline"],
    1058: ["change.capture_condition", "caption.capture_condition"],
    1060: ["change.capture_condition"],
    1062: ["current.refund_object"],
    1063: ["change.capture_condition caption.capture_condition",
           "details.refund_intent current.refund_object", "details.reference_owner"],
    1643: ["details.bank_vs_token"],
    1644: ["details.iban_country", "details.bank_vs_token"],
    1646: ["details.bank_vs_token details.example_coverage"],
    1649: ["details.bank_vs_token"],
    1651: ["details.bank_vs_token"],
    1654: ["details.bank_vs_token"],
}
MERGE_KEY = {"adyen-online-payments": "diff:10.capture_condition",
             "adyen-pos-shopper-engagement": "diff:10.cancel_trigger"}


def code(hit):
    return hit["field"] + "." + hit["rule"]


def match(before, after, wanted):
    expected = set(wanted.split())
    hits = [f for f in before if code(f) in expected]
    assert expected == {code(f) for f in hits}, (wanted, before)
    assert expected.isdisjoint(code(f) for f in after), (wanted, after)
    return hits


def score(jobs, inputs, common, findings, approved, reviews, merge_reviews):
    sources, merges = findings["sources"], findings["merges"]
    slugs = {Path(j["source_target"]).stem: name for name, j in jobs.items()}
    rows = []
    affected, extra, accepted_flags = set(), {}, {}
    first_attempts, merge_failures = set(), set()

    def record(kind, key, n, change, wanted, hits):
        locators, excerpts = [], []
        for h in hits:
            name = slugs[h["contributor"]] if kind == "merge" else key.split("/")[0]
            j = jobs[name]
            locators.append(j["raw_path"] + "#" + str(h["current_line"]))
            if h["previous_line"]:
                locators.append(j["previous_path"] + "#" + str(h["previous_line"]))
            excerpts.append(h["text"])
        rows.append(dict(stage=kind, submission=key, item=n, required_change=change, matched=wanted,
                         evidence=" | ".join(dict.fromkeys(locators)),
                         flagged_text=" | ".join(dict.fromkeys(excerpts)), cleared_on_approval="yes"))

    for key, review in reviews.items():
        name = key.split("/")[0]
        if review["verdict"] == "approved":
            if sources[key]:
                accepted_flags[key] = sources[key]
            continue
        affected.add(name)
        wanted = SOURCE_KEY[jobs[name]["review_id"]]
        final_key = f"{name}/{approved[name]['attempt']}"
        expected = set()
        for i, (change, codes) in enumerate(zip(review["required_changes"], wanted, strict=True), 1):
            expected.update(codes.split())
            hits = match(sources[key], sources[final_key], codes)
            record("source", key, i, change, codes, hits)
            if set(codes.split()).issubset(code(f) for f in sources[name + "/1"]):
                first_attempts.add(name)
        assert expected.issubset(code(f) for f in sources[name + "/1"]), name
        others = [f for f in sources[key] if code(f) not in expected]
        if others:
            extra[key] = others
    assert len(rows) == 24 and len(affected) == len(SOURCE_KEY) == 17
    assert affected == first_attempts == {k for k in jobs if approved[k]["attempt"] > 1}
    assert sum(v["verdict"] == "changes_requested" for v in reviews.values()) == 17
    assert sum(k.endswith("/1") and r["verdict"] == "approved" for k, r in reviews.items()) == 24
    blocked = {k: v for k, v in common["mechanical"].items() if v}
    assert blocked == {"adyen-1051/1": ["duplicate_quote"]}
    for key in blocked:
        name = key.split("/")[0]
        quotes = inputs[1][key]["quotes"]
        hits = [dict(current_line=q["line"], text=q["text"], previous_line=None)
                for q in quotes if sum(item["text"] == q["text"] for item in quotes) > 1]
        assert len(hits) == 2 and not common["mechanical"][name + "/2"]
        record("mechanical", key, 1, "duplicate quote", "duplicate_quote", hits)
    for key, review in merge_reviews.items():
        if review["verdict"] == "approved":
            assert not merges[key], key
            continue
        target = key.split("/")[0]
        assert key.endswith("/1") and len(review["required_changes"]) == 1
        wanted = MERGE_KEY[target]
        hits = match(merges[key], merges[target + "/2"], wanted)
        assert len(hits) == len(merges[key])
        record("merge", key, 1, review["required_changes"][0], wanted, hits)
        merge_failures.add(target)
    assert merge_failures == MERGE_KEY.keys() and len(rows) == 27
    summary = dict(affected_sources=len(affected), reports=17, required_changes=24,
                   flagged_in_first_draft=len(first_attempts), mechanical_blocks=blocked,
                   merge_reports=sorted(merge_failures), approved_source_prompts=accepted_flags,
                   additional_prompts_on_returned_drafts=extra, approved_merge_prompts=0,
                   archive=dict(first_attempt_approvals=24, approved_sources=len(approved),
                                approved_merges=len(merge_reviews) - len(merge_failures), independent_audits=3,
                                unchanged_answers=82, final_quotes=205, installed_files=54,
                                campaign_files=841, captures=82, sessions=131))
    buffer = io.StringIO()
    csv_out = csv.DictWriter(buffer, fieldnames=rows[0].keys(), lineterminator="\n")
    csv_out.writeheader()
    csv_out.writerows(rows)
    return affected, summary, buffer.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true")
    args = parser.parse_args()
    if not __debug__ or Path.cwd() != ROOT:
        raise SystemExit("Use Python without -O at the repository root")
    jobs = verify_inputs()
    inputs = load_inputs(jobs)
    scans = [scan(inputs, enhanced) for enhanced in (False, True)]
    common, findings = scans[True]
    assert scans[False][0] == common
    costs = benchmark(inputs, scans) if args.measure else read(OUT / "benchmark.json")
    assert len(costs["runs"]) == 11
    assert costs["median"] == {k: median(r[k] for r in costs["runs"]) for k in costs["runs"][0]}
    approved, reviews, merge_reviews = verify_archive(jobs, inputs, common)
    affected, summary, detection = score(jobs, inputs, common, findings, approved, reviews, merge_reviews)
    summary["timing"] = timing.compare(C, affected, costs["median"]["delta_ms"])
    summary["inputs"] = {str(p.relative_to(ROOT)): sha(p) for p in (
        ROOT / "scripts/adyen_ingest_checks.py", ROOT / "rules/ingest.md", ROOT / "rules/ingest-roles.md",
        ROOT / "rules/psp/adyen-ingest.md", OUT / "control-hashes.json", OUT / "replay.py", OUT / "timing.py")}
    findings["mechanical"] = common["mechanical"]
    for file, content in {"findings.json": encode(findings), "detection.csv": detection,
                          "results.json": encode(summary), "benchmark.json": encode(costs)}.items():
        if args.measure:
            (OUT / file).write_text(content)
        else:
            assert (OUT / file).read_text() == content, file
    print("Verified 841 C71 artifacts, 82 raw captures, 54 installed files and 82 reviewed answers.")
    print("Flagged 17/17 source reports, 24/24 change items, 1 duplicate and 2/2 merge reports.")
    print("Additional prompts on approved drafts:", sorted(summary["approved_source_prompts"]))
    print("Medians in milliseconds", costs["median"])
    for key, scenario in summary["timing"]["scenarios"].items():
        print(key, scenario["calls"], scenario["elapsed_s"], scenario["no_call_s"])


if __name__ == "__main__":
    main()
