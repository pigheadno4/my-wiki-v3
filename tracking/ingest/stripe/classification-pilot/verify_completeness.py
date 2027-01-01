"""Validate both query-only comparisons offline, preserving the recorded grades."""
import csv
from hashlib import sha256
import json
import statistics

from verify_results import HERE, ROOT, data, rows, digest, require, CONTROL
from verify_parallel import REPORT as BEFORE, SERIAL, DIRECT


REPORT = HERE / "runs/2026-12-20-completeness"
AFTER = HERE / "runs/2026-12-20-before-after"


def read_arms():
    old = rows(SERIAL / "retrieval/answers.jsonl")
    return {
        "control": [r for r in old if r["run"] == "1A"],
        "serial": [r for r in old if r["run"] == "rawB" and not r["job_id"].startswith("api-")]
                  + rows(DIRECT / "answers.jsonl"),
        "parallel": rows(BEFORE / "retrieval/answers.jsonl"),
        "completeness": rows(REPORT / "answers.jsonl"),
    }


def verify(report, current, baseline, arms, saved, old_rules):
    cfg = data(report / "protocol.json")
    previous = data(BEFORE / "protocol.json")
    pins = {str(p.relative_to(HERE)): digest(p)
            for folder in saved for p in folder.rglob("*") if p.is_file()}
    require(sha256(json.dumps(pins, sort_keys=True).encode()).hexdigest()
            == cfg["baseline_inventory_sha256"], "Saved controls changed")
    require(cfg["reuse_closure"] == digest(BEFORE / "parallelB/closed.json"), "Wrong wiki")
    require(cfg["api_index"] == digest(BEFORE / "parallelB/api-index.json"), "Wrong API index")
    require(cfg["question_set"] == digest(HERE / "retrieval-checks.md"), "Questions changed")
    require(cfg["old_rules"] == old_rules and cfg["new_rules"] != old_rules, "Query rule version mismatch")
    require(cfg["new_ingestions"] == cfg["new_control_calls"] == 0, "Unexpected rerun")
    require(all(previous["driver_hashes"][k] == v for k, v in cfg["driver_hashes"].items()),
            "Benchmark code changed")

    metrics = data(report / "summary.json")
    with (report / "paired.csv").open(newline="") as handle:
        records = list(csv.DictReader(handle))
    pairs = {(x["job_id"], x["question_id"]): x for x in records}
    require(len(pairs) == len(records) == 48, "Missing or duplicate pairs")
    for name, records in arms.items():
        require(len(records) == 48 and {(r["job_id"], r["question_id"]) for r in records}
                == set(pairs), "Different sample")
        for r in records:
            pair = pairs[r["job_id"], r["question_id"]]
            q = r["lookup"]
            require(q["topic"] == pair["topic"] and q["question"] == pair["question"], "Question drift")
            require(str(r["grades"]["final"]["pass"]) == pair[name + "_pass"] and
                    round(q["elapsed"], 3) == float(pair[name + "_s"]), "Wrong paired result")
            if name in (baseline, current):
                require(q["final"]["answer"] == pair[name + "_answer"] and
                        r["grades"]["final"]["reason"] == pair[name + "_judgment"], "Answer drift")
        times = sorted(r["lookup"]["elapsed"] for r in records)
        grade = metrics[name]
        require(round(sum(times), 3) == grade["total_s"] and
                round(statistics.median(times), 3) == grade["median_s"] and
                round(times[45], 3) == grade["p95_s"], "Query timing mismatch")
        require(sum(r["grades"]["final"]["pass"] for r in records) == grade["passed"], "Grade total")
        require(sum(r["grades"]["final"]["issue"] == "material" for r in records)
                == grade["material"], "Material error count")
        print(name, grade["passed"], "of 48 passed,", grade["median_s"], "seconds median")

    old = {r["lookup"]["query"]: r["lookup"] for r in arms[baseline]}
    for change, passed in (("gains", True), ("losses", False)):
        count = sum(r[current + "_pass"] == str(passed) and r[baseline + "_pass"] != str(passed)
                    for r in pairs.values())
        require(count == metrics["paired"][change], "Incorrect paired " + change)
    index = data(BEFORE / "parallelB/api-index.json")
    sources = {r["sha256"]: r["content"] for r in rows(report / "cited-summaries.jsonl")}
    calls = rows(report / "model-calls.jsonl")
    timing = metrics[current]["timing"]
    events = {e["op"]: e["time"] for e in rows(report / "events.jsonl")}
    for phase, field in (("lookups", "lookup"), ("grading", "grading")):
        require(events["end_" + phase] - events["start_" + phase] == timing[field + "_wall_s"],
                "Batch timing mismatch")
    require(sum(c["kind"] == "scoring" for c in calls) == timing["grading_calls"] == 48 and
            len(calls) - 48 == timing["lookup_calls"], "Call count mismatch")
    require(all(c["kind"] in {"lookup-direct", "lookup-summary", "lookup-raw", "scoring"}
                and not c["other_items"] and c["exit"] == 0 and c["model"] == cfg["model"]
                for c in calls), "Unexpected call")
    count = 0
    for r in arms[current]:
        q = r["lookup"]
        original = old[q["query"]]
        require(q["source_hits"] == original["source_hits"] and q["index_hit"] == original["index_hit"],
                "Different first lookup")
        if r["job_id"] in index:
            require(q["index_hit"] and q["raw_candidates"] == [index[r["job_id"]]["raw_path"]],
                    "Unexpected REST route")
        kinds = [c["kind"] for c in calls if c["job"] == q["query"]]
        expected = ["lookup-direct" if q["index_hit"] else "lookup-summary", "scoring"]
        if q["used_raw"] and not q["index_hit"]:
            expected.append("lookup-raw")
        require(sorted(kinds) == sorted(expected), "Incorrect query or score calls")
        a = q["final"]
        for ref in a["located"]:
            if ref["path"].startswith("wiki/sources/"):
                text = sources[ref["digest"]]
            else:
                raw = (ROOT / ref["path"]).resolve()
                require(raw.parent == ROOT / "raw", "Unexpected raw path")
                text = raw.read_bytes().decode()
            require(sha256(text.encode()).hexdigest() == ref["digest"] and
                    text[:text.index(ref["quote"])].count("\n") + 1 == ref["line"], "Invalid citation")
            count += 1
        grade = r["grades"]["final"]
        passed = bool(a["located"] and len(a["located"]) == len(a["citations"]) and
                      all(grade[k] for k in ("correct", "qualified", "supported")) and grade["issue"] == "none")
        require(grade["pass"] == passed, "Score inconsistent with rubric")
    require(count == metrics[current]["citations"], "Citation total")
    print("Verified all 48 question pairs and", count, "new final citations using recorded judgments.")


def main():
    arms = read_arms()
    saved = (CONTROL, SERIAL, DIRECT, BEFORE)
    rules = data(BEFORE / "protocol.json")["files"]["rules/query-and-synthesis.md"]
    verify(REPORT, "completeness", "parallel", arms, saved, rules)
    arms["before_after"] = rows(AFTER / "answers.jsonl")
    previous = data(REPORT / "protocol.json")
    cfg = data(AFTER / "protocol.json")
    for field in ("seed", "manifest", "model", "worker_effort", "independent_review_effort",
                  "slots", "driver_hashes", "reuse_closure", "question_set", "api_index"):
        require(cfg[field] == previous[field], "Changed setting " + field)
    verify(AFTER, "before_after", "completeness", arms, saved + (REPORT,), previous["new_rules"])
    # Every reader prompt was reconstructed offline with both versions of the
    # rule. Match those hashes to the independently logged inputs of each run.
    checks = rows(AFTER / "prompt-checks.jsonl")
    for folder, field in ((REPORT, "with_previous_rules_sha256"), (AFTER, "current_sha256")):
        tickets = {(r["job"], r["kind"]): r["prompt_sha256"]
                   for r in rows(folder / "model-calls.jsonl") if r["kind"].startswith("lookup-")}
        require(len(tickets) == len(checks) and
                tickets == {(r["job"], r["kind"]): r[field] for r in checks}, "Reader prompt drift")
    print("Matched", len(checks), "reader input pairs with only the query rules changed.")


if __name__ == "__main__":
    main()
