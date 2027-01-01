"""Check the direct API pilot against the saved results, without invoking a model."""
import csv
import json
import statistics
from pathlib import Path

from raw_only import entry, scope
from verify_results import HERE, ROOT, REPORT as SAVED, data, digest, require, rows


DIRECT = HERE / "runs/2026-12-20-direct-api"


def main():
    protocol = data(DIRECT / "protocol.json")
    for file, expected in protocol["saved"].items():
        require(digest(SAVED / file) == expected, f"Changed baseline file {file}")
    refs = scope(HERE / "manifest.proposed.json")
    index = data(SAVED / "rawB/api-index.json")
    require(index == {k: entry(ROOT, v) for k, v in refs.items()}, "Index drift")
    old = rows(SAVED / "retrieval/answers.jsonl")
    direct = rows(DIRECT / "answers.jsonl")
    summary = data(DIRECT / "summary.json")
    calls = rows(DIRECT / "model-calls.jsonl")
    require(len(direct) == 20 and len(refs) == 10, "Wrong scope")
    require(all(c["kind"] in {"lookup-direct", "scoring"} and c["exit"] == 0
                and not c["other_items"] and c["model"] == protocol["model"]
                for c in calls), "Unexpected model call")
    expected = {(job, n) for job in refs for n in ("1", "2")}
    with (DIRECT / "comparison.csv").open(newline="") as f:
        paired = {(r["topic"], r["question"]): r for r in csv.DictReader(f)}
    require(len(paired) == 20, "Incomplete paired table")
    citations = 0
    for arm in ("1A", "rawB", "direct"):
        group = [r for r in old + direct if r["run"] == arm and r["job_id"] in refs]
        require(len(group) == 20 and {(r["job_id"], r["question_id"]) for r in group}
                == expected, "Question set changed")
        metrics = summary[arm]
        times = sorted(r["lookup"]["elapsed"] for r in group)
        require(round(sum(times), 3) == metrics["total_s"]
                and round(statistics.median(times), 3) == metrics["median_s"]
                and round(times[18], 3) == metrics["p95_s"], "Time mismatch")
        require(sum(r["grades"]["final"]["pass"] for r in group) == metrics["pass"], "Score mismatch")
        for r in group:
            lookup = r["lookup"]
            grade = r["grades"]["final"]
            line = paired[lookup["topic"], lookup["question"]]
            require(str(grade["pass"]) == line[arm + "_pass"] and
                    round(lookup["elapsed"], 3) == float(line[arm + "_s"]), "Pair mismatch")
            if arm != "direct":
                continue
            hits = [v for v in index.values() if v["title"].casefold() == lookup["topic"].casefold()
                    and v["date"] == lookup["date"]]
            require(hits == [index[r["job_id"]]], "Missing or ambiguous match")
            require(all(lookup[key] == hits[0][key] for key in ("raw_path", "canonical_url", "raw_sha256")),
                    "Wrong capture")
            require(sorted(c["kind"] for c in calls if c["job"] == lookup["query"])
                    == ["lookup-direct", "scoring"], "Call count mismatch")
            text = (ROOT / lookup["raw_path"]).read_bytes().decode()
            answer = lookup["final"]
            require(answer["located"] and len(answer["located"]) == len(answer["citations"]),
                    "Incomplete locations")
            for ref in answer["located"]:
                require(ref["path"] == lookup["raw_path"] and
                        text[:text.index(ref["quote"])].count("\n") + 1 == ref["line"], "Citation mismatch")
                citations += 1
            passed = all(grade[k] for k in ("correct", "qualified", "supported")) and grade["issue"] == "none"
            require(passed == grade["pass"], "Inconsistent rating")
        print(arm, metrics["median_s"], "seconds median,", metrics["pass"], "of 20 passed")
    print("Verified all pairs and", citations, "direct citations using the recorded judgments.")


if __name__ == "__main__":
    main()
