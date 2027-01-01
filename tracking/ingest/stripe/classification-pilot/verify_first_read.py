"""Check the saved query-only comparison without launching readers or rerunning ingestion."""
from collections import Counter
from hashlib import sha256
from math import ceil
from statistics import median

import verify_overview as prior
from verify_concurrency import peak, table, verify_calls, verify_evidence
from verify_results import HERE, data, digest, require, rows


REPORT = HERE / "runs/2026-12-20-first-read"
STAGED, PREVIOUS, NEW = "eightB", "overviewB", "firstB"


def inputs():
    items, questions, control = prior.inputs()
    prior.ingestion(items, control)
    cfg = data(REPORT / "protocol.json")
    baseline = prior.REPORT
    saved = data(baseline / "protocol.json")
    pins = REPORT / "baseline-pins.json"
    require(digest(pins) == cfg["baseline_digest"] and data(pins) == {
        str(p.relative_to(baseline)): digest(p) for p in baseline.rglob("*") if p.is_file()
    }, "Prior pipeline or staged control changed")
    require(cfg["ingestion"]["reused"] and cfg["ingestion"]["closed"] ==
            digest(baseline / PREVIOUS / "closed.json") and
            cfg["ingestion"]["index"] == digest(baseline / PREVIOUS / "api-index.json")
            and cfg["ingestion"]["snapshot_pins"] == saved["snapshots"]["paired_snapshots"],
            "Closed corpus mismatch")
    require(all(control[k] == v for k, v in cfg["settings"].items()), "Model settings changed")
    q = cfg["query"]
    require(q["rules"] == {NEW: digest(REPORT / "query-rule.md")} and q["order"] == [NEW],
            "Reader settings changed")
    for key in ("manifest", "questions", "key_questions", "seed", "slots", "per_arm", "direct"):
        require(q[key] == saved["query"][key], "Test input changed " + key)
    for name, value in q["files"].items():
        if name not in ("runtime.py", "questions.py", "replay.py", "first_read.py"):
            require(value == saved["query"]["files"][name], "Changed component " + name)
        if name in ("runtime.py", "questions.py", "replay.py", "first_read.py",
                    "overview_checks.py", "grade.py", "reader.py"):
            require(value == digest(REPORT / "method" / (name + ".txt")), "Method drift")
    return items, questions, control


def check_calls(folder, control, key):
    calls = rows(folder / "model-calls.jsonl")
    events = rows(folder / "events.jsonl")
    verify_calls(folder, calls, control)
    require(peak(calls) <= 8 and len(calls) == len({c["session_digest"] for c in calls}),
            "Call limit or session reuse")
    prompts = rows(folder / "prompt-checks.jsonl")
    require(len(calls) == len(prompts) and Counter(
        (c["kind"], c["job"], c["location"], c["prompt_sha256"]) for c in calls
    ) == Counter((c["kind"], c["job"], c["location"], c["prompt_sha256"]) for c in prompts),
            "Prompt reconstruction drift")
    require(Counter((e["kind"], e["job"], e["answer_sha256"]) for e in events
                    if e["op"] == "returned") ==
            Counter((p["kind"], p["job"], p["answer_sha256"]) for p in prompts
                    if "answer_sha256" in p), "Changed returned answer")
    t = {e["op"]: e["time"] for e in events}
    start, end = t["start_lookups"], t["end_lookups"]
    require(start < end <= t["start_grading"] < t["end_grading"], "Timing order")
    graders = [c for c in calls if c["kind"] == "scoring"]
    readers = [c for c in calls if c["kind"].startswith("lookup-")]
    require(len(readers) + len(graders) == len(calls) and
            all(start <= c["start"] < c["end"] <= end for c in readers) and
            all(t["start_grading"] <= c["start"] < c["end"] <= t["end_grading"] for c in graders),
            "Calls outside measured window")
    require({c["job"] for c in graders} == {c["job"] for c in readers} == set(key["questions"]),
            "Missing lookup or grade")
    return readers, start, end, prompts


def check_pairs(questions):
    scores = data(REPORT / "query.json")
    old = data(prior.REPORT / "query.json")
    require(all(scores[name] == old[name] for name in (STAGED, PREVIOUS)), "Prior scores changed")
    pairs = table(REPORT / "paired.csv")
    index = {(p["job_id"], p["question_id"]): p for p in pairs}
    require(len(pairs) == 48 and set(index) == set(questions), "Question set differs")
    for row in table(prior.REPORT / "paired.csv"):
        pair = index[row["job_id"], row["question_id"]]
        require(all(pair[k] == v for k, v in row.items()), "Historical answer or time changed")
    return scores[NEW], index


def main():
    items, questions, control = inputs()
    folder = REPORT / "retrieval"
    key = data(folder / "key.json")
    require(key["questions"] == data(prior.REPORT / "retrieval/key.json")["questions"] and
            list(key["aliases"].values()) == [NEW], "Different questions or run")
    readers, start, end, prompts = check_calls(folder, control, key)
    stats, paired = check_pairs(questions)
    answers = rows(folder / "answers.jsonl")
    historical = {r["lookup"]["query"]: r["lookup"]
                  for r in rows(prior.REPORT / "retrieval/answers.jsonl")}
    texts = {t["sha256"]: t["content"] for t in rows(folder / "cited-summaries.jsonl")}
    require(len(answers) == 48 and {(r["job_id"], r["question_id"]) for r in answers}
            == set(questions), "Missing answers")
    latencies, issues = [], Counter()
    direct = cited = passes = combined = followups = 0
    for rec in answers:
        job = rec["job_id"]
        qid = job, rec["question_id"]
        row = paired[qid]
        q = rec["lookup"]
        uid = q["query"]
        require(rec["run"] == NEW and key["aliases"][q["alias"]] == NEW and
                key["questions"][uid] == "_".join(qid) and
                q["question"] == questions[qid] == row["question"] and q["topic"] == row["topic"],
                "Question or topic drift")
        require(q["source_hits"] == historical[uid]["source_hits"], "Changed summary search")
        source_paths = q["source_hits"]
        raw_paths = q["raw_candidates"]
        if q["used_raw"]:
            require(items[job]["raw_path"] in raw_paths, "Wrong raw capture")
        require(q["index_hit"] == job.startswith("api-"), "REST routing")
        calls = [c for c in readers if c["job"] == uid]
        first = min(calls, key=lambda c: c["start"])["kind"]
        if q["index_hit"]:
            direct += 1
            require(q["summary"] is None and not source_paths and first == "lookup-direct"
                    and raw_paths == [items[job]["raw_path"]], "REST lookup drift")
            route = "direct API"
        elif q.get("combined"):
            combined += 1
            require(first == "lookup-combined" and q["formal_actor_check"] and q["used_raw"]
                    and source_paths and q["summary"] is None and
                    raw_paths == historical[uid]["raw_candidates"] == [items[job]["raw_path"]],
                    "Overview was not in first lookup")
            check = next(p for p in prompts if p["job"] == uid and p["kind"] == first)
            require(check["source_hits"] == source_paths and check["raw_path"] == raw_paths[0] and
                    check["raw_sha256"] == items[job]["raw_sha256"] == q["overview_sha256"],
                    "Combined prompt mismatch")
            route = "combined then raw" if q["follow_up"] else "summary + raw"
            if not q["follow_up"]:
                require(not q["final"]["need_raw"] and all(c["kind"] == first for c in calls) and
                        any(r["path"] in raw_paths for r in q["final"]["located"]),
                        "Combined response did not verify the primary source")
        else:
            require(first == "lookup-summary" and q["summary"] is not None, "Unexpected reader order")
            verify_evidence(q, q["summary"], texts, "source_hits")
            route = "summary to raw" if q["used_raw"] else "summary"
        followups += any(c["kind"] == "lookup-raw" for c in calls)
        response = q["final"]
        allowed = source_paths + raw_paths if q.get("combined") else (
            raw_paths if q["used_raw"] else source_paths)
        n = verify_evidence({"allowed": allowed}, response, texts, "allowed")
        grade = rec["grades"]["final"]
        ok = bool(n and n == len(response["citations"]) and grade["issue"] == "none"
                  and all(grade[f] for f in ("correct", "qualified", "supported")))
        require(ok == grade["pass"] and row[NEW+"_pass"] == str(ok) and
                row[NEW+"_route"] == route and row[NEW+"_answer"] == response["answer"] and
                row[NEW+"_judgment"] == grade["reason"] and row[NEW+"_issue"] == grade["issue"],
                "Response or grade mismatch")
        refs = " | ".join(c["path"] + "#L" + str(c["line"]) for c in response["located"])
        require(row[NEW+"_evidence"] == refs and float(row[NEW+"_s"]) == round(q["elapsed"], 3) and
                start <= q["start"] and q["start"] + q["elapsed"] <= end + .001, "Evidence or time")
        latencies.append(q["elapsed"])
        cited += n
        passes += ok
        issues[grade["issue"]] += 1
    require(direct == stats["direct"] == 20 and combined == stats["combined"] == 1 and
            followups == stats["follow_ups"] and stats["lookup_calls"] == len(readers), "Route totals")
    require(round(median(latencies), 3) == stats["median_s"] and
            round(sorted(latencies)[ceil(.95*len(latencies))-1], 3) == stats["p95_s"] and
            round(sum(latencies), 3) == stats["sum_s"] and round(end-start, 3) == stats["wall_s"],
            "Query timings")
    require(cited == stats["citations"] and passes == stats["passed"] and issues == stats["issues"],
            "Score totals")
    print("Verified 48 fresh answers,", passes, "passes,", cited, "citations,",
          combined, "combined lookup and", followups, "follow-ups.")


if __name__ == "__main__":
    main()
