"""Recheck the local Stripe comparison and its citations without calling a model."""

from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path

from raw_only import entry, scope


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
REPORT = HERE / "runs/2026-12-20-raw-only"
CONTROL = HERE / "runs/2026-12-20-01/1A"
NEW = REPORT / "rawB"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def data(path):
    return json.loads(path.read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    manifest = HERE / "manifest.proposed.json"
    refs = scope(manifest)
    cases = {r["job_id"] for group in data(manifest)["rounds"] for r in group["captures"]}
    protocol = data(REPORT / "protocol.json")
    require(digest(CONTROL / "closed.json") == protocol["control_closure"], "Control changed")
    require(digest(CONTROL / "events.jsonl") == protocol["control_events"], "Control events changed")
    require(digest(HERE / "retrieval-checks.md") ==
            protocol["files"][str((HERE / "retrieval-checks.md").relative_to(ROOT))], "Question drift")
    index = data(NEW / "api-index.json")
    require(index == {k: entry(ROOT, item) for k, item in refs.items()}, "Raw index drift")
    require(set(index) == set(data(NEW / "repeats.json")), "Incomplete replay")
    require(all(r["state"] == "reuse" and r["result"] == "unchanged"
                for r in data(NEW / "repeats.json").values()), "Unexpected duplicate")
    require(all(x["classification"] == x["expected"] and not x["new_drafts"]
                for x in data(REPORT / "synthetic.json")), "Unexpected change handling")
    require(not set(data(NEW / "source-order.json")["jobs"]).intersection(refs), "API draft")
    require(not {"S10", "S12"}.intersection(data(NEW / "closed.json")["rounds"]), "API wiki edit")
    for event in rows(NEW / "events.jsonl"):
        if event["op"] in {"dispatch", "source_start", "source_end"}:
            require(event["job"] not in refs, "API entered an ingestion model queue")
    for item in rows(NEW / "handoffs.jsonl"):
        if item["job_id"] in refs:
            require(item["records"]["triage.json"] == index[item["job_id"]], "Raw disposition")
            require(not any(key == "approved.json" or key.startswith(("triage/", "source/"))
                            for key in item["records"]), "REST handoff has a draft or semantic review")

    sources = {r["sha256"]: r["content"] for r in rows(REPORT / "retrieval/cited-summaries.jsonl")}
    observed = rows(REPORT / "retrieval/answers.jsonl")
    def key(r):
        return r["run"], r["job_id"], r["question_id"]

    wanted = {(arm, job, q) for arm in ("1A", "rawB") for job in cases for q in ("1", "2")}
    require(len(observed) == 96 and set(map(key, observed)) == wanted, "Unpaired question")
    with (REPORT / "answer-review.csv").open(newline="") as stream:
        grades = {key(r): r for r in csv.DictReader(stream)}
    questions = {}
    counts = Counter()
    for r in observed:
        arm, job, question = key(r)
        lookup = r["lookup"]
        require(questions.setdefault((job, question), lookup["question"]) ==
                lookup["question"] == grades[key(r)]["question"], "Different questions")
        require(lookup["index_hit"] == (job in refs and arm == "rawB"), "Index route mismatch")
        if lookup["index_hit"]:
            require(lookup["used_raw"] and lookup["raw_candidates"] == [refs[job]["raw_path"]],
                    "Wrong dated evidence")
        for stage in ("summary", "final"):
            answer, verdict = lookup[stage], r["grades"][stage]
            for citation in answer["located"]:
                path = citation["path"]
                if path.startswith("wiki/sources/"):
                    text = sources[citation["digest"]]
                else:
                    source = (ROOT / path).resolve()
                    require(source.parent == ROOT / "raw", "Unexpected evidence path")
                    text = source.read_bytes().decode()
                require(sha256(text.encode()).hexdigest() == citation["digest"], "Evidence changed")
                line = text[:text.index(citation["quote"])].count("\n") + 1
                require(line == citation["line"], "Citation location changed")
                counts["citations"] += 1
            success = bool(answer["located"] and len(answer["located"]) == len(answer["citations"])
                           and verdict["correct"] and verdict["qualified"] and verdict["supported"]
                           and verdict["issue"] == "none")
            require(success == verdict["pass"] and str(success) == grades[key(r)][stage + "_pass"],
                    "Score mismatch")
            counts[arm, stage] += success
        counts[arm, "raw"] += lookup["used_raw"]

    for summary in data(REPORT / "summary.json"):
        arm = summary["run"]
        closed = data((CONTROL if arm == "1A" else NEW) / "closed.json")
        require(round(closed["end"] - closed["start"], 3) == summary["seconds"], "Elapsed time mismatch")
        require(summary["settled"] == len(cases) - len(closed["unresolved"]), "Open total mismatch")
        for stage, metric in (("summary", "summary_supported"), ("final", "fully_supported"), ("raw", "raw")):
            require(counts[arm, stage] == summary["retrieval"][metric], "Query total mismatch")
        print(arm, summary["seconds"], "seconds,", counts[arm, "final"], "of 48 fully supported")
    print("Verified 10 raw-only routes, 96 recorded answers and", counts["citations"],
          "citation occurrences across both stages. This check uses the recorded semantic judgments.")


if __name__ == "__main__":
    main()
