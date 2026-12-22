"""Recompute the second Stripe scheduling comparison from the saved events and answers.

This verifier reads local files only. It does not invoke the benchmark runner or a model.
"""
from collections import Counter
from hashlib import sha256
import csv
import json
import math
from statistics import median

from parallel_sources import HOLDOUT_SHA256
from raw_only import entry
from verify_holdout import REPORT as BASE, inputs, peak, validate_calls
from verify_results import HERE, ROOT, data, digest, require, rows


REPORT = HERE / "runs/2026-12-20-concurrency"
ARMS = ("fourB", "sixB", "eightB", "pipelineB")
LIMIT = dict(zip(ARMS, (4, 6, 8, 8)))
SOURCE = {"source", "source-review"}
CLASSIFICATION = {"triage", "triage-review", "triage-audit"}


def table(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def duration(intervals):
    end = total = 0.0
    for a, b in sorted(intervals):
        require(a <= b, "Reversed interval")
        total += max(0, b - max(a, end))
        end = max(end, b)
    return total


def union(calls):
    return duration((c["start"], c["end"]) for c in calls)


def measure(root):
    """Separate time spent simultaneously on different stages from elapsed time."""
    events = rows(root / "events.jsonl")
    calls = rows(root / "model-calls.jsonl")
    source = [c for c in calls if c["kind"] in SOURCE]
    triage = [c for c in calls if c["kind"] in CLASSIFICATION]
    clocks = {e["op"]: e["time"] for e in events}
    begin, end = clocks["verification_start"], clocks["closed"]
    wall = end - begin
    reservations = [e for e in events if e["op"] == "reserve"]
    releases = [e for e in events if e["op"] == "release"]
    first = min(e["time"] for e in reservations)
    last = max(e["time"] for e in releases)
    classification = clocks["triage_audit_end"] - begin
    before_final = clocks["source_audit_start"] - begin
    final_audit = clocks["source_audit_end"] - clocks["source_audit_start"]
    span = last - first
    work = sum(c["elapsed"] for c in source)
    overlap = union(triage) + union(source) - union(triage + source)
    require(-.001 <= overlap <= min(span, classification) + .001, "Overlap accounting")
    called = {c["job"] for c in source}
    require(called <= {e["job"] for e in reservations}, "Missing source reservation")
    open_jobs = data(root / "closed.json")["unresolved"]
    earlier = [c for c in source if c["start"] < clocks["triage_audit_end"]]
    draft_calls = [c["elapsed"] for c in source if c["kind"] == "source" and not c["other_items"]]
    reviews = [c["elapsed"] for c in source if c["kind"] == "source-review" and not c["other_items"]]
    dispatch = [e for e in events if e["op"] == "dispatch"]
    require(sorted((e["order"] + "/call.json", e["time"]) for e in dispatch)
            == sorted((c["location"], c["start"]) for c in calls), "Missing dispatch")
    active = peak([{"start": r["time"], "end": next(
        s["time"] for s in releases if s["job"] == r["job"])} for r in reservations])
    return {
        "elapsed_s": round(wall, 3),
        "classification_s": round(classification, 3),
        "first_source_s": round(first - begin, 3),
        "source_span_s": round(span, 3),
        "source_call_sum_s": round(work, 3),
        "median_worker_s": round(median(draft_calls), 3),
        "median_review_s": round(median(reviews), 3),
        "client_errors": sum(e["op"] == "call_error" for e in events),
        "classification_attempts": sum(c["kind"] == "triage" for c in calls),
        "average_source_calls_during_span": round(work / span, 3),
        "source_jobs_before_triage_audit_end": len({c["job"] for c in earlier}),
        "source_jobs_before_triage_end": len({c["job"] for c in earlier if c["start"] < clocks["triage_closed"]}),
        "overlap_s": round(max(0., overlap), 3),
        "source_stage_after_triage_audit_s": round(before_final - classification, 3),
        "final_audit_s": round(final_audit, 3),
        "close_after_audit_s": round(wall - before_final - final_audit, 3),
        "total_without_active_calls_s": round(wall - union(calls), 3),
        "peak_source_reservations": active,
        "peak_model_calls": peak(calls),
        "peak_source_calls": peak(source),
        "drafts_started": len(reservations),
        "draft_attempts": sum(c["kind"] == "source" for c in source),
        "source_audits": len(data(root / "audits/source.json")),
        "triage_audits": len(data(root / "audits/triage.json")),
        "calls": len(calls),
        "open": open_jobs,
        "settled_per_hour": round((24 - len(open_jobs)) * 3600 / wall, 2)
    }


def verify_inputs():
    items, questions, previous = inputs()
    profile = data(REPORT / "protocol.json")
    pins = REPORT / "baseline-pins.json"
    require(digest(pins) == profile["baseline_digest"], "Changed baseline inventory")
    require(data(pins) == {str(p.relative_to(BASE)): digest(p) for p in BASE.rglob("*") if p.is_file()},
            "The saved four-job results have changed")
    require(profile["manifest"] == previous["manifest"] == HOLDOUT_SHA256 and
            profile["questions"] == previous["questions"], "Different pages or questions")
    require(profile["snapshots"] == previous["snapshots"], "Historical snapshots")
    require(profile["experimental_order"] == profile["reader_order"] == list(ARMS[1:]), "Order")
    require(profile["pipeline"] == "pipelineB" and profile["concurrent_calls"] == 8, "Budget")
    control = previous["settings"]["parallelB"]
    old_reader = data(BASE / "query-protocol.json")["files"]
    for name in ("reader.py", "grade.py", "raw_only.py"):
        require(profile["query"]["files"][name] == old_reader[name], "Reader or grading changes")
    for arm in ARMS[1:]:
        job = profile["per_run"][arm]
        cfg = job["config"]
        require(cfg["source_slots"] == LIMIT[arm] and cfg["pipeline"] == (arm == "pipelineB"),
                "Wrong treatment")
        for field in ("model", "worker_effort", "independent_review_effort", "slots",
                      "source_audit", "triage_audit", "refresh_audit"):
            require(control[field] == cfg[field], "Different settings for " + field)
        require(cfg["files"]["rules/query-and-synthesis.md"] == previous["query_rules"]["parallelB"]
                == profile["query"]["rules"][arm], "Query rule drift")
        for name in ("runtime.py", "triage.py", "draft.py", "close.py", "raw_only.py"):
            require(job["code"][name] == previous["files"]["parallelB/" + name], "Job logic drift")
        for name in ("parallel_sources.py", "pipeline_sources.py") if cfg["pipeline"] else ("parallel_sources.py",):
            require(job["code"][name] == digest(REPORT / "scheduling" / (name + ".txt")), "Scheduler drift")
        staged = "pipelineB" if cfg["pipeline"] else "sixB"
        require(job["code"]["phases.py"] == digest(REPORT / "scheduling" / (staged + ".py.txt")),
                "Stage implementation drift")
    return items, questions, control


def verify_reservations(root, arm, decisions, records):
    reservations = data(root / "reservations.json")
    events = rows(root / "events.jsonl")
    order = data(root / "source-order.json")
    active, finished, routed, seen = {}, set(), set(), set()
    barrier = False
    possible = data(root / "possibilities.json") if arm == "pipelineB" else {}
    if possible:
        require(next(e["possible_sha256"] for e in events if e["op"] == "pipeline_start")
                == digest(root / "possibilities.json"), "Route bounds")
    for e in events:
        op = e["op"]
        j = e.get("job")
        if op == "triage_end":
            routed.add(j)
        elif op == "triage_audit_end":
            barrier = True
        elif op == "reserve":
            require(j in routed and j not in seen and j in reservations,
                    "Unapproved or repeated reservation")
            require(decisions[j]["needs_summary"] and e["target"] == reservations[j], "Wrong route")
            path = e["target"].casefold()
            require(path not in active.values(), "Concurrent same-target drafts")
            if arm == "pipelineB":
                require(e["provisional"] == (not barrier) and e["target"] in possible[j],
                        "Unbounded provisional draft")
                for k, paths in possible.items():
                    if k == j:
                        break
                    if path in {p.casefold() for p in paths}:
                        require(k in routed, "Earlier route unresolved")
                        if reservations.get(k, "").casefold() == path:
                            require(k in finished and "approved.json" in records[k], "Predecessor")
            else:
                require(barrier, "Early staged draft")
            active[j] = path
            seen.add(j)
            require(len(active) <= LIMIT[arm], "Limit exceeded")
        elif op in ("source_start", "source_end") or (op == "dispatch" and e["kind"] in SOURCE):
            require(j in active, "Source without reservation")
        elif op == "release":
            require(active.pop(j) == e["target"].casefold(), "Wrong release")
            finished.add(j)
        elif op in ("source_audit_start", "close_start", "closed"):
            require(not active and barrier, "Incomplete review barrier")
    require(not active and seen == finished and seen <= set(reservations), "Stale reservation")
    require(set(order["jobs"]) <= set(reservations), "Unreserved destination")
    if arm == "pipelineB":
        discarded = set(data(root / "discarded.json"))
        require(discarded == set(order["discarded"]) and
                discarded <= set(data(root / "closed.json")["unresolved"]), "Invalid results used")


def verify_calls(root, calls, control):
    """Count rejected client errors but never count them as approved responses."""
    validate_calls([c for c in calls if not c["other_items"]], control)
    rejected = [c for c in calls if c["other_items"]]
    events = rows(root / "events.jsonl")
    errors = [e for e in events if e["op"] == "call_error"]
    require(len(rejected) == len(errors) and peak(calls) <= 8, "Client error count or model cap")
    for call in rejected:
        require(call["other_items"] == ["error"] and call["exit"] == 0 and
                call["model"] == control["model"], "Unexpected client activity")
        require(any(e["job"] == call["job"] and e["kind"] == call["kind"] and
                    0 <= e["time"] - call["end"] < 1 for e in errors), "Unrecorded client failure")
        require(any(c["job"] == call["job"] and c["kind"] == call["kind"] and
                    c["start"] > call["end"] and not c["other_items"] for c in calls),
                "Rejected client response without independent retry")
        parts = call["location"].split("/")
        if parts[0] == "tasks":
            records = next(t["records"] for t in rows(root / "handoffs.jsonl") if t["job_id"] == parts[1])
            require("/".join(parts[2:-1] + ["answer.json"]) not in records, "Failed call supplied an answer")
            if parts[2] == "source" and "approved.json" in records:
                require(records["approved.json"]["receipt"]["attempt"] != int(parts[3]), "Failed draft used")


def verify_ingest(arm, root, items, control):
    run = measure(root)
    calls = rows(root / "model-calls.jsonl")
    verify_calls(root, calls, control)
    require(run["peak_source_reservations"] <= LIMIT[arm], "Source limit")
    if arm != "pipelineB":
        require(run["overlap_s"] == 0, "Pipeline activity on staged run")
    closed = data(root / "closed.json")
    require(run["elapsed_s"] == round(closed["elapsed"], 3), "Elapsed time drift")
    refs = {j for j in items if j.startswith("api-")}
    require(len(refs) == 10 and all(c["job"] not in refs for c in calls), "Raw-only dispatch")
    require(not set(closed["rounds"]) & {"S10", "S12"}, "REST wiki edit")
    index = data(root / "api-index.json")
    require(index == {j: entry(ROOT, items[j]) for j in refs}, "Wrong REST index")
    decisions = data(root / "triage_done.json")
    tasks = {r["job_id"]: r["records"] for r in rows(root / "handoffs.jsonl")}
    require(set(decisions) == set(tasks) == set(items), "Lost candidate")
    verify_reservations(root, arm, decisions, tasks)
    order = data(root / "source-order.json")
    for r in closed["rounds"].values():
        require(not any(v["new"] for v in r["validation"].values()), "Validation finding")
    settled = set(refs)
    for link in data(root / "links.json"):
        j = link["job_id"]
        require(j not in settled and link["round"] == items[j]["group"], "Repeated target")
        group = closed["rounds"][link["round"]]
        require(j in group["targets"][link["target"]] and
                group["hashes"][link["target"]] == link["hash"], "Wrong approved target")
        require(all(v > 0 for v in link["reverse_links"].values()), "Unlinked destination")
        settled.add(j)
    opened = set(run["open"])
    require(settled.isdisjoint(opened) and settled | opened == set(items), "Closure mismatch")
    for j, task in tasks.items():
        t = decisions[j]
        if j in refs:
            require(t == index[j] and "approved.json" not in task and j not in order["jobs"], "REST draft")
            continue
        if not t:
            require(j in opened, "Missing decision")
            continue
        require(t == task["triage.json"], "Decision drift")
        raw = (ROOT / items[j]["raw_path"]).read_text()
        if t["mode"] == "full":
            attempt = t["attempt"]
            require(task[f"triage/{attempt}/reviewer/answer.json"]["verdict"] == "approved",
                    "Missing classification approval")
            require(3 <= len(t["quote_lines"]) <= 5 and
                    all(q["text"] in raw and q["locator"] == "L" + str(raw[:raw.index(q["text"])].count("\n") + 1)
                        for q in t["quote_lines"]), "Triage grounding")
        if j in settled and t["needs_summary"]:
            require("approved.json" in task, "Source lacks approval")
        if "approved.json" in task:
            approved = task["approved.json"]
            receipt = approved["receipt"]
            attempt = receipt["attempt"]
            require(receipt == task[f"source/{attempt}/receipt.json"] and
                    task[f"source/{attempt}/reviewer/answer.json"]["verdict"] == "approved",
                    "Approval mismatch")
            require(3 <= len(receipt["quotes"]) <= 5 and
                    all(q["text"] in raw for q in receipt["quotes"]), "Source grounding")
            if j in settled:
                group = closed["rounds"][items[j]["group"]]
                require(j in group["targets"][approved["ordered_target"]], "Wrong promotion")
        for name, rec in task.items():
            if name.endswith("/reviewer/answer.json"):
                require(rec["review_scope"] == "full", "Partial first review")
            if name.startswith(("source/", "triage/")):
                require(1 <= int(name.split("/")[1]) <= 3, "Attempts")
    for phase in ("triage", "source"):
        audit = data(root / "audits" / (phase + ".json"))
        if phase == "triage":
            available = {j for j, t in decisions.items() if t and j not in refs}
            selected = set(control["triage_audit"].values()) | {
                j for j in available if items[j]["group"] == "S05" or decisions[j]["mode"] == "directory"}
        else:
            available = {j for j in order["jobs"] if "approved.json" in tasks[j]
                         and run["open"].get(j) not in ("predecessor", "triage_audit")}
            eligible = order["jobs"]
            standard = control["triage_audit"]["standard"]
            first = [j for j in eligible if items[j]["group"] != "S05"]
            sample = []
            if first:
                largest = max(first, key=lambda j: (ROOT / items[j]["raw_path"]).stat().st_size)
                priority = [standard, largest, sorted(first)[len(first) // 2]] + first
                sample = list(dict.fromkeys(j for j in priority if j in first))[:3]
            sample += [j for j in eligible if items[j]["group"] == "S05"]
            require(sample == order["fixed"], "Source sample drift")
            selected = set(sample)
        failures = {j for j, record in audit.items() if not record or record["verdict"] != "pass"}
        require(available & selected <= set(audit) and failures <= opened, "Missing audit or promoted failure")
        if failures:
            require(available <= set(audit), "Missing expanded audit")
    return run, calls


def verify_evidence(answer, step, texts, route):
    require(not step.get("error"), "Reader failed")
    allowed = set(answer[route])
    for ref in step["located"]:
        path = ref["path"]
        require(path in allowed, "Unsupported location")
        if path.startswith("raw/"):
            require((ROOT / path).resolve().parent == ROOT / "raw", "Raw path traversal")
            text = (ROOT / path).read_bytes().decode()
        else:
            require(path.startswith("wiki/sources/"), "Unapproved source")
            text = texts[ref["digest"]]
        quote = ref["quote"]
        require(sha256(text.encode()).hexdigest() == ref["digest"], "Citation hash drift")
        require(quote.strip() and quote in text and
                text[:text.index(quote)].count("\n") + 1 == ref["line"], "Citation line drift")
    return len(step["located"])


def verify_queries(items, questions, control):
    root = REPORT / "retrieval"
    events = rows(root / "events.jsonl")
    key = data(root / "key.json")
    require(key["questions"] == data(BASE / "retrieval/key.json")["questions"], "Question order drift")
    require(list(key["aliases"].values()) == list(ARMS[1:]), "Wrong treatments")
    calls = rows(root / "model-calls.jsonl")
    verify_calls(root, calls, control)
    require([e["arm"] for e in events if e["op"] == "start_lookups"] == list(ARMS[1:]), "Batch order")
    rebuilt = rows(root / "prompt-checks.jsonl")
    require(len(rebuilt) == len(calls) and
            {r["location"]: r["prompt_sha256"] for r in rebuilt} ==
            {r["location"]: r["prompt_sha256"] for r in calls}, "Rebuilt prompt digest mismatch")
    returned = Counter((e["kind"], e["job"], e["answer_sha256"]) for e in events if e["op"] == "returned")
    require(returned == Counter((r["kind"], r["job"], r["answer_sha256"])
                                for r in rebuilt if "answer_sha256" in r), "Changed outputs")
    scores = [r for r in calls if r["kind"] == "scoring"]
    require({r["job"] for r in scores} == set(key["questions"]), "Missing grades")
    texts = {t["sha256"]: t["content"] for t in rows(root / "cited-summaries.jsonl")}
    pairs = table(REPORT / "paired.csv")
    index = {(r["job_id"], r["question_id"]): r for r in pairs}
    require(len(pairs) == 48 and set(index) == set(questions), "Different question set")
    for prior in table(BASE / "paired.csv"):
        pair = index[prior["job_id"], prior["question_id"]]
        for name, val in prior.items():
            if name.startswith("optimized_"):
                require(pair["fourB_" + name[len("optimized_"):]] == val, "Baseline changed")
    answers = rows(root / "answers.jsonl")
    require(len(answers) == 144, "Missing answers")
    stats = data(REPORT / "query.json")
    require(stats["fourB"] == data(BASE / "query.json")["parallelB"], "Edited four-job summary")
    same = data(REPORT / "without-client-retries.json")
    excluded = {c["job"] for c in calls if c["other_items"] and c["kind"].startswith("lookup-")}
    require(same["excluded"] == sorted(key["questions"][uid] for uid in excluded), "Retry subset")
    prior = [r for r in rows(BASE / "retrieval/answers.jsonl") if r["run"] == "parallelB"]
    for arm in ARMS:
        subset = prior if arm == "fourB" else [r for r in answers if r["run"] == arm]
        times = sorted(r["lookup"]["elapsed"] for r in subset if r["lookup"]["query"] not in excluded)
        require(same["groups"][arm] == dict(n=len(times), median_s=round(median(times), 3),
                p95_s=round(times[math.ceil(.95 * len(times)) - 1], 3), sum_s=round(sum(times), 3)),
                "Matched comparison drift")
    baseline_key = data(BASE / "retrieval/key.json")
    baseline_alias = next(k for k, v in baseline_key["aliases"].items() if v == "parallelB")
    direct = {r["job"]: r["prompt_sha256"] for r in rows(BASE / "retrieval/model-calls.jsonl")
              if r["kind"] == "lookup-direct" and r["location"].startswith("results/" + baseline_alias + "/")}
    require(len(direct) == 20 and all(direct[r["job"]] == r["prompt_sha256"]
            for r in calls if r["kind"] == "lookup-direct"), "Direct input changed")
    count = 0
    previous = 0
    for arm in ARMS[1:]:
        summary = stats[arm]
        records = [t for t in answers if t["run"] == arm]
        require(len(records) == 48 and {(r["job_id"], r["question_id"]) for r in records} == set(index),
                "Missing questions")
        times = {e["op"]: e["time"] for e in events if e.get("arm") == arm}
        start, end = times["start_lookups"], times["end_lookups"]
        require(previous < start < end, "Overlapping queries")
        previous = end
        alias = next(a for a, name in key["aliases"].items() if name == arm)
        readers = [c for c in calls if c["location"].startswith("results/" + alias + "/")]
        require(len(readers) == summary["lookup_calls"] and
                all(start <= c["start"] <= c["end"] <= end for c in readers), "Reader timing")
        latencies, passed, issues = [], 0, Counter()
        cited = 0
        for record in records:
            job = record["job_id"]
            qid = (job, record["question_id"])
            q = record["lookup"]
            pair = index[qid]
            require(q["alias"] == alias and key["questions"][q["query"]] == "_".join(qid),
                    "Anonymous key mismatch")
            require(q["question"] == questions[qid] == pair["question"] and q["topic"] == pair["topic"],
                    "Question text drift")
            require(q["index_hit"] == job.startswith("api-"), "Index route drift")
            if q["used_raw"]:
                require(items[job]["raw_path"] in q["raw_candidates"], "Incorrect raw file")
            if q["summary"] is None:
                require(q["index_hit"] and q["raw_candidates"] == [items[job]["raw_path"]] and
                        q["used_raw"] and not q["source_hits"], "Direct lookup did extra work")
            else:
                verify_evidence(q, q["summary"], texts, "source_hits")
            response = q["final"]
            found = verify_evidence(q, response, texts, "raw_candidates" if q["used_raw"] else "source_hits")
            cited += found
            grade = record["grades"]["final"]
            ok = bool(found and found == len(response["citations"]) and grade["issue"] == "none"
                      and all(grade[field] for field in ("correct", "qualified", "supported")))
            require(ok == grade["pass"] and pair[arm + "_pass"] == str(ok), "Pass mismatch")
            require(pair[arm + "_answer"] == response["answer"] and
                    pair[arm + "_judgment"] == grade["reason"] and
                    pair[arm + "_issue"] == grade["issue"], "Wrong response")
            require(float(pair[arm + "_s"]) == round(q["elapsed"], 3), "Wrong lookup time")
            require(start <= q["start"] and q["start"] + q["elapsed"] <= end + .001, "Outside batch")
            latencies.append(q["elapsed"])
            passed += ok
            issues[grade["issue"]] += 1
        require(round(median(latencies), 3) == summary["median_s"] and
                round(sorted(latencies)[math.ceil(len(latencies) * .95) - 1], 3) == summary["p95_s"] and
                round(sum(latencies), 3) == summary["sum_s"] and
                round(end - start, 3) == summary["wall_s"], "Latency totals")
        require(issues == summary["issues"] and passed == summary["passed"] and
                cited == summary["citations"], "Quality totals")
        require(summary["direct"] == sum(r["lookup"]["summary"] is None for r in records) and
                summary["raw"] == sum(r["lookup"]["used_raw"] for r in records), "Route totals")
        print(arm, passed, "of 48 passed,", cited, "located citations")
        count += cited
    require(min(r["start"] for r in scores) >= previous, "Premature grading")
    print("Checked 144 new answers and", count, "final citations. Preserved the 48 baseline records.")
    return calls


def verify_runs(items, control):
    previous = 0
    calls = []
    measures = {}
    archived = data(REPORT / "ingestion.json")
    require(archived["fourB"] == data(BASE / "ingestion.json")["parallelB"], "Ingestion baseline")
    for arm in ARMS:
        root = BASE / "parallelB" if arm == "fourB" else REPORT / arm
        m, batch = verify_ingest(arm, root, items, control)
        closed = data(root / "closed.json")
        require(previous < closed["start"] < closed["end"], "Ingestion run overlap")
        previous = closed["end"]
        recorded = archived[arm]
        require(recorded["seconds"] == m["elapsed_s"] and recorded["model_calls"] == m["calls"]
                and recorded["peak_active_jobs"] == m["peak_source_reservations"]
                and recorded["open"] == m["open"] and recorded["settled"] == 24 - len(m["open"]),
                "Ingestion summary mismatch")
        print(arm, m["elapsed_s"], "s,", m["peak_source_calls"], "peak sources,",
              m["overlap_s"], "s overlapped,", recorded["settled"], "settled")
        measures[arm] = m
        calls.extend(batch)
    return measures, calls, previous


def main():
    items, questions, control = verify_inputs()
    measured, calls, end = verify_runs(items, control)
    require(measured == data(REPORT / "schedule.json"), "Scheduling metrics drift")
    queries = verify_queries(items, questions, control)
    require(end <= min(c["start"] for c in queries), "Readers started before ingestion finished")
    all_calls = calls + queries
    require(peak(all_calls) <= 8, "Exceeded common model cap")
    require(len(all_calls) == len({c["session_digest"] for c in all_calls}), "Session reuse")


if __name__ == "__main__":
    main()
