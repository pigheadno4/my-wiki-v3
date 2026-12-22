"""Verify the parallel replay's fixed baselines, source reservations and scored answers."""
from hashlib import sha256
import json

from raw_only import entry, scope
from verify_results import HERE, ROOT, REPORT as SERIAL, CONTROL, data, rows, digest, require
from verify_direct import DIRECT

REPORT = HERE / "runs/2026-12-20-parallel"
RUN = REPORT / "parallelB"


def check_ingestion():
    saved = {str(p.relative_to(HERE)): digest(p)
             for folder in (SERIAL, DIRECT, CONTROL) for p in folder.rglob("*") if p.is_file()}
    protocol = data(REPORT / "protocol.json")
    encoded = json.dumps(saved, sort_keys=True).encode()
    require(sha256(encoded).hexdigest() == protocol["baseline_inventory_sha256"], "Baseline changed")
    require(protocol["source_slots"] == 4 and protocol["slots"] == 8, "Slot policy drift")
    refs = scope(HERE / "manifest.proposed.json")
    require(data(RUN / "api-index.json") == {k: entry(ROOT, v) for k, v in refs.items()}, "Index drift")
    ordered = data(RUN / "reservations.json")
    require(set(ordered) == set(data(RUN / "source-order.json")["jobs"]), "Job drift")
    active, seen, peak = {}, set(), 0
    for e in rows(RUN / "events.jsonl"):
        op, job = e["op"], e.get("job")
        if op in ("dispatch", "reserve", "source_start", "source_end"):
            require(job not in refs, "REST dispatch")
        if op == "reserve":
            key = ordered[job].casefold()
            require(job not in seen and key not in active.values() and e["target"] == ordered[job],
                    "Invalid or overlapping source reservation")
            active[job] = key
            seen.add(job)
            peak = max(peak, len(active))
        if op == "release":
            require(active.pop(job) == e["target"].casefold(), "Release mismatch")
        if op == "dispatch" and e["kind"] in ("source", "source-review"):
            require(job in active, "Missing reservation")
        if op in ("source_audit_start", "close_start"):
            require(not active and seen == set(ordered), "Missing review barrier")
    require(not active and peak <= 4 and peak == data(REPORT / "concurrency.json")["peak_source_jobs"],
            "Source limit")
    closed = data(RUN / "closed.json")
    require(not {"S10", "S12"}.intersection(closed["rounds"]), "REST edits")
    settled = {j for group in closed["rounds"].values() for ids in group["targets"].values() for j in ids}
    require(len(settled) + len(refs) + len(closed["unresolved"]) == 24, "Missing dispositions")
    require(not settled.intersection(closed["unresolved"]), "Open candidate merged")
    receipts = {r["job_id"]: r["records"] for r in rows(RUN / "handoffs.jsonl")}
    for job in settled.intersection(ordered):
        candidate = receipts[job]["approved.json"]
        attempt = candidate["receipt"]["attempt"]
        review = receipts[job][f"source/{attempt}/reviewer/answer.json"]
        require(candidate["ordered_target"] == ordered[job] and review["verdict"] == "approved"
                and review["review_scope"] == "full" and not review["required_changes"], "Review mismatch")
    require(round(closed["end"] - closed["start"], 3) == data(REPORT / "ingestion.json")["seconds"],
            "Elapsed time mismatch")
    print(len(ordered), "source jobs,", peak, "peak concurrent jobs,", len(refs), "raw-only entries")


def check_answers():
    folder = REPORT / "retrieval"
    cited = {r["sha256"]: r["content"] for r in rows(folder / "cited-summaries.jsonl")}
    original = rows(SERIAL / "retrieval/answers.jsonl")
    saved_direct = rows(DIRECT / "answers.jsonl")
    comparison = data(REPORT / "comparison.json")
    questions = {}
    for name, records in (
        ("control", [r for r in original if r["run"] == "1A"]),
        ("serial", [r for r in original if r["run"] == "rawB" and not r["job_id"].startswith("api-")]
         + saved_direct),
        ("parallel", rows(folder / "answers.jsonl")),
    ):
        require(len(records) == len({(r["job_id"], r["question_id"]) for r in records}) == 48, "Pair count")
        for r in records:
            k = r["job_id"], r["question_id"]
            lookup = r["lookup"]
            topic = lookup["topic"], lookup["question"]
            require(questions.setdefault(k, topic) == topic, "Question drift")
            if name != "parallel":
                continue
            if k[0].startswith("api-"):
                expected = data(RUN / "api-index.json")[k[0]]["raw_path"]
                require(lookup["index_hit"] and lookup["raw_candidates"] == [expected], "API route")
            answer = lookup["final"]
            for ref in answer["located"]:
                path = ref["path"]
                if path.startswith("wiki/sources/"):
                    text = cited[ref["digest"]]
                else:
                    raw = (ROOT / path).resolve()
                    require(raw.parent == ROOT / "raw", "Unexpected evidence path")
                    text = raw.read_bytes().decode()
                require(sha256(text.encode()).hexdigest() == ref["digest"] and
                        text[:text.index(ref["quote"])].count("\n") + 1 == ref["line"], "Evidence drift")
            grade = r["grades"]["final"]
            passed = bool(all(grade[x] for x in ("correct", "qualified", "supported"))
                          and grade["issue"] == "none" and answer["located"]
                          and len(answer["located"]) == len(answer["citations"]))
            require(passed == grade["pass"], "Grade mismatch")
        metrics = comparison[name]["query"]["All"]
        require(sum(r["grades"]["final"]["pass"] for r in records) == metrics["passed"], "Quality total")
        require(round(sum(r["lookup"]["elapsed"] for r in records), 3) == metrics["total_s"], "Timing total")
        print(name, metrics["passed"], "of 48 passed using recorded judgments")
    require(len(questions) == 48, "Wrong question identities")


if __name__ == "__main__":
    check_ingestion()
    check_answers()
