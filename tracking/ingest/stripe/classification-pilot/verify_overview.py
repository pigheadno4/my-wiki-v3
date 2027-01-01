"""Verify the isolated overview replay against the saved staged eight-job run, offline."""
from collections import Counter
from hashlib import sha256
from math import ceil
from statistics import median

from verify_results import HERE, data, digest, require, rows
from verify_concurrency import (
    REPORT as PRIOR, peak, table, verify_calls, verify_evidence, verify_ingest, verify_inputs
)

REPORT = HERE / "runs/2026-12-20-overview"
BASE, RUN = "eightB", "overviewB"


def inputs():
    items, questions, control = verify_inputs()
    profile = data(REPORT / "protocol.json")
    frozen = data(PRIOR / "protocol.json")
    pins = REPORT / "baseline-pins.json"
    require(digest(pins) == profile["baseline_digest"] and data(pins) == {
        str(p.relative_to(PRIOR)): digest(p) for p in PRIOR.rglob("*") if p.is_file()
    }, "Saved results changed")
    require(profile["baseline"] == PRIOR.name + "/" + BASE and profile["run"] == RUN, "Wrong copies")
    for field in ("manifest", "questions", "snapshots"):
        require(profile[field] == frozen[field], "Different " + field)
    original = frozen["per_run"]["pipelineB"]
    config = profile["config"]
    for field in ("model", "worker_effort", "independent_review_effort", "slots", "source_slots",
                  "pipeline", "triage_audit", "source_audit", "refresh_audit"):
        require(config[field] == original["config"][field], "Changed setting " + field)
    method = REPORT / "method"
    for name, value in profile["code"].items():
        if name in {"run.py", "overview_checks.py", "draft.py", "triage.py"}:
            require(value == digest(method / (name + ".txt")), "Changed implementation")
        else:
            require(value == original["code"][name], "Changed pipeline " + name)
    for name in ("stripe.md", "query-and-synthesis.md"):
        key = ("rules/psp/" if name == "stripe.md" else "rules/") + name
        require(digest(method / (name + ".txt")) == config["files"][key], "Changed rule")
    q = profile["query"]
    require(q["rules"] == {RUN: config["files"]["rules/query-and-synthesis.md"]} and
            q["order"] == [RUN] and q["slots"] == 8, "Wrong reader configuration")
    for name, value in q["files"].items():
        if name == "overview_checks.py":
            require(value == profile["code"][name], "Inconsistent overview checks")
        elif name in {"questions.py", "runtime.py"}:
            require(value == digest(method / ("query-" + name + ".txt")), "Reader drift")
        else:
            require(value == frozen["query"]["files"][name], "Different rubric or inputs")
    return items, questions, control


def ingestion(items, control):
    # Use exactly the same pipeline checks for both the historical and revised implementation.
    folder = REPORT / RUN
    measured, calls = verify_ingest("pipelineB", folder, items, control)
    saved = data(REPORT / "ingestion.json")
    require(saved[BASE] == data(PRIOR / "ingestion.json")[BASE], "Ingestion baseline drift")
    require(data(REPORT / "schedule.json") == {
        BASE: data(PRIOR / "schedule.json")[BASE], RUN: measured
    }, "Schedule differs from recorded events")
    actual = saved[RUN]
    require(actual["seconds"] == measured["elapsed_s"] and actual["open"] == measured["open"]
            and actual["settled"] == 24 - len(measured["open"])
            and actual["model_calls"] == len(calls) and actual["raw_only"] == 10, "Run totals")
    decisions = data(folder / "triage_done.json")
    tasks = {t["job_id"]: t["records"] for t in rows(folder / "handoffs.jsonl")}
    covered = data(REPORT / "coverage.json")
    require({c["job_id"] for c in covered} == {"disputes", "financial-connections"}, "Coverage set")
    for c in covered:
        job, old, route = c["job_id"], c["prior_text"], c["route"]
        require(sha256(old.encode()).hexdigest() == route["sha256"] and
                tasks[job]["coverage.json"] == route, "Historical source mismatch")
        decision = decisions[job]
        require(c["decision"] == decision, "Decision changed")
        if decision:
            require(decision["concept"] in route["concepts"] and
                    decision["target"] in route["sources"] + ["new"], "Unlisted choice")
            if not decision["needs_summary"]:
                require(decision["target"] == route["target"] and decision.get("coverage") and
                        all(q.strip() and q in old for q in decision["coverage"]), "Coverage missing")
    print(RUN, measured["elapsed_s"], "seconds,", actual["settled"], "settled,",
          actual["drafts_settled"], "reviewed drafts,", measured["overlap_s"], "seconds overlap")
    return calls



def queries(items, questions, control):
    root = REPORT / "retrieval"
    key = data(root / "key.json")
    require(key["questions"] == data(PRIOR / "retrieval/key.json")["questions"] and
            list(key["aliases"].values()) == [RUN], "Different workload")
    alias = next(iter(key["aliases"]))
    events = rows(root / "events.jsonl")
    calls = rows(root / "model-calls.jsonl")
    verify_calls(root, calls, control)
    prompts = rows(root / "prompt-checks.jsonl")
    require(len(prompts) == len(calls) and
            {p["location"]: p["prompt_sha256"] for p in prompts} ==
            {c["location"]: c["prompt_sha256"] for c in calls}, "Prompt reconstruction")
    require(Counter((p["kind"], p["job"], p["answer_sha256"]) for p in prompts if "answer_sha256" in p)
            == Counter((e["kind"], e["job"], e["answer_sha256"]) for e in events
                       if e["op"] == "returned"), "Changed answer hashes")
    times = {e["op"]: e["time"] for e in events if e.get("arm") == RUN}
    start, end = times["start_lookups"], times["end_lookups"]
    grades = [c for c in calls if c["kind"] == "scoring"]
    readers = [c for c in calls if c["kind"].startswith("lookup-")]
    require({c["job"] for c in grades} == set(key["questions"]) and
            min(c["start"] for c in grades) >= end, "Incomplete or early grading")
    require(all(start <= c["start"] < c["end"] <= end for c in readers), "Reader timing")
    texts = {t["sha256"]: t["content"] for t in rows(root / "cited-summaries.jsonl")}
    paired = table(REPORT / "paired.csv")
    index = {(r["job_id"], r["question_id"]): r for r in paired}
    answers = rows(root / "answers.jsonl")
    require(len(answers) == len(paired) == 48 and set(index) == set(questions) ==
            {(r["job_id"], r["question_id"]) for r in answers}, "Unmatched questions")
    for previous in table(PRIOR / "paired.csv"):
        pair = index[previous["job_id"], previous["question_id"]]
        require(all(pair[k] == v for k, v in previous.items() if k.startswith(BASE + "_")),
                "Edited baseline result")
    stats = data(REPORT / "query.json")
    require(stats[BASE] == data(PRIOR / "query.json")[BASE], "Query baseline")
    result = stats[RUN]
    latencies, passed, cited, issues = [], 0, 0, Counter()
    for record in answers:
        job = record["job_id"]
        qid = (job, record["question_id"])
        q = record["lookup"]
        pair = index[qid]
        require(record["run"] == RUN and q["alias"] == alias and
                key["questions"][q["query"]] == "_".join(qid), "Wrong question ID")
        require(q["question"] == questions[qid] == pair["question"] and
                q["topic"] == pair["topic"], "Different question")
        direct = job.startswith("api-")
        require(direct == q["index_hit"] == (q["summary"] is None), "API routing changed")
        if q["used_raw"]:
            require(items[job]["raw_path"] in q["raw_candidates"], "Incorrect raw file")
        if direct:
            require(q["used_raw"] and not q["source_hits"] and
                    q["raw_candidates"] == [items[job]["raw_path"]], "Extra API retrieval")
        else:
            verify_evidence(q, q["summary"], texts, "source_hits")
            if q.get("formal_actor_check"):
                require(q["used_raw"], "Missing raw verification")
        if qid == ("disputes", "1"):
            require(q["formal_actor_check"] and q["used_raw"], "Missed formal actor check")
        response = q["final"]
        found = verify_evidence(q, response, texts, "raw_candidates" if q["used_raw"] else "source_hits")
        grade = record["grades"]["final"]
        ok = bool(found and found == len(response["citations"]) and grade["issue"] == "none"
                  and all(grade[f] for f in ("correct", "qualified", "supported")))
        require(ok == grade["pass"] and pair[RUN + "_pass"] == str(ok), "Verdict drift")
        route = "direct API" if direct else "summary to raw" if q["used_raw"] else "summary"
        refs = " | ".join(r["path"] + "#L" + str(r["line"]) for r in response["located"])
        require(pair[RUN + "_answer"] == response["answer"] and pair[RUN + "_issue"] == grade["issue"]
                and pair[RUN + "_judgment"] == grade["reason"] and pair[RUN + "_evidence"] == refs
                and pair[RUN + "_route"] == route, "Wrong recorded response")
        require(start <= q["start"] and q["start"] + q["elapsed"] <= end + .001 and
                float(pair[RUN + "_s"]) == round(q["elapsed"], 3), "Invalid lookup time")
        issues[grade["issue"]] += 1
        latencies.append(q["elapsed"])
        passed += ok
        cited += found
    require(round(median(latencies), 3) == result["median_s"] and
            round(sorted(latencies)[ceil(len(latencies) * .95) - 1], 3) == result["p95_s"] and
            round(sum(latencies), 3) == result["sum_s"] and len(readers) == result["lookup_calls"] and
            round(end - start, 3) == result["wall_s"], "Latency totals")
    require(passed == result["passed"] and issues == result["issues"] and cited == result["citations"]
            and result["direct"] == 20 and result["summary_attempts"] == 28, "Quality totals")
    print(passed, "of 48 passed,", cited, "verified citations,", round(end - start, 3), "batch seconds")
    return calls


def main():
    items, questions, control = inputs()
    work = ingestion(items, control)
    qa = queries(items, questions, control)
    require(data(REPORT / RUN / "closed.json")["end"] <= min(c["start"] for c in qa), "Early lookup")
    require(peak(work + qa) <= 8, "Budget exceeded")
    require(len({c["session_digest"] for c in work + qa}) == len(work + qa), "Reused session")


if __name__ == "__main__":
    main()
