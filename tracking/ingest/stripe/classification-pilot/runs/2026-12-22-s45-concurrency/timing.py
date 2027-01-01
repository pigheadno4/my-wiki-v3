"""Trace-based estimates for the S45 source phase. No sleep or model dispatch."""

from collections import Counter, deque
import heapq
import math


def require(condition, label):
    if not condition:
        raise ValueError(label)


def trace(events, manifest):
    """Rebuild sequential call chains, dropping time queued behind the old limit."""
    ids = manifest["job_ids"]
    targets = {j["job_id"]: j["target"] for j in manifest["jobs"]}
    require(len(ids) == len(set(targets.values())) == len(targets) == 93, "Destination scope")
    chains = {key: [] for key in ids}
    reserved, active, released = set(), {}, set()
    for event in sorted(events, key=lambda e: e["time"]):
        op, job = event["op"], event.get("job")
        if op == "sources_begin":
            require(event["jobs"] == ids, "Dispatch order")
        if op in ("reserve", "release"):
            require(targets[job] == event["target"], "Destination drift")
            if op == "reserve":
                require(job not in reserved | released, "Repeated reservation")
                reserved.add(job)
            else:
                require(job not in active, "Premature release")
                reserved.remove(job)
                released.add(job)
        if event.get("kind") not in ("source", "source-review"):
            continue
        if op == "dispatch":
            require(job in reserved and job not in active, "Invalid admission")
            active[job] = event
        elif op in ("returned", "timeout", "call_error"):
            start = active.pop(job)
            elapsed = event["time"] - start["time"]
            require(start["kind"] == event["kind"] and elapsed > 0, "Invalid call interval")
            chains[job].append(dict(seconds=elapsed, kind=start["kind"], order=start["order"],
                                    start=start["time"], status=op, answer=event.get("answer_sha256")))
    require(not reserved and not active and released == set(ids), "Incomplete jobs")
    for job, calls in chains.items():
        for i, call in enumerate(calls):
            if call["status"] != "returned":
                require(i + 1 < len(calls) and calls[i + 1]["status"] == "returned" and
                        calls[i + 1]["order"] == call["order"] + "-connection-2", "Retry pairing " + job)
        require(calls[-1]["kind"] == "source-review" and calls[-1]["status"] == "returned",
                "No final review " + job)
    return chains


def schedule(chains, slots, *, fallback=None):
    """Keep the destination reserved through review. Give in-progress work priority."""
    require(slots > 0 and (fallback is None or 0 < fallback <= slots), "Invalid slot limit")
    require(chains and all(chains.values()), "Empty call chain")
    limit = slots
    pending = deque((job, 0) for job in chains)
    active, finishes, trace_rows = [], {}, []
    now, work, peak, dropped, drain = 0.0, 0.0, 0, None, 0.0
    while active or pending:
        while pending and len(active) < limit:
            job, index = pending.popleft()
            call = chains[job][index]
            duration = call["seconds"]
            require(math.isfinite(duration) and duration > 0, "Invalid service time")
            work += duration
            heapq.heappush(active, (now + duration, job, index))
            peak = max(peak, len(active))
            trace_rows.append((job, index, round(now, 5), round(now + duration, 5), limit))
        end, job, index = heapq.heappop(active)
        if len(active) + 1 > limit:
            drain += end - now
        now = end
        if chains[job][index]["status"] != "returned" and fallback and limit > fallback:
            limit, dropped = fallback, now
        if index + 1 < len(chains[job]):
            pending.appendleft((job, index + 1))
        else:
            finishes[job] = now
    require(set(finishes) == set(chains) and len(trace_rows) == sum(map(len, chains.values())),
            "Schedule incomplete")
    return dict(seconds=round(now, 3), approvals_per_minute=round(60 * len(chains) / now, 3),
                summed_call_seconds=round(work, 3), peak=peak, mean_busy=round(work / now, 3),
                calls=len(trace_rows), approvals=len(finishes), last_job=job, ending_limit=limit,
                reduction_at_s=round(dropped, 3) if dropped is not None else None,
                seconds_above_limit_while_draining=round(drain, 3)), trace_rows


def estimate(chains, metrics):
    phase = metrics["phases"]["draft_and_full_review"]
    other = metrics["elapsed_seconds"] - phase["wall_seconds"]
    calls = [call for steps in chains.values() for call in steps]
    counts = Counter(call["status"] for call in calls)
    require(counts == {"returned": 191, "timeout": 8, "call_error": 2}, "Call totals")
    require(sum(call["kind"] == "source" and call["status"] == "returned" for call in calls) == 96,
            "Worker total")
    require(abs(sum(c["seconds"] for c in calls) / phase["wall_seconds"] - phase["mean_occupied"]) < .001,
            "Recorded occupancy")
    runs, schedules = {}, {}
    for name, slots, backoff in (("eight", 8, None), ("ten", 10, None), ("ten_to_eight", 10, 8)):
        record, rows = schedule(chains, slots, fallback=backoff)
        record["full_round_with_other_stages_held_s"] = round(record["seconds"] + other, 3)
        record["coordinator_held_s"] = metrics["coordinator_seconds"]
        record["coordinator_including_merge_held_s"] = metrics["coordinator_including_merge_seconds"]
        schedules[name] = rows
        runs[name] = record
    # Remove only the lost transport attempts. Keep the successful retries and all corrections.
    clean = {k: [x for x in steps if x["status"] == "returned"] for k, steps in chains.items()}
    sensitivity = {str(n): schedule(clean, n)[0]["seconds"] for n in [8, 10]}
    eight, ten, reduced = (r["seconds"] for r in runs.values())
    return dict(call_outcomes=dict(counts),
                failed_slot_seconds=round(sum(x["seconds"] for x in calls if x["status"] != "returned"), 3),
                observed_source_s=phase["wall_seconds"], non_source_phases_held_s=round(other, 3),
                estimates=runs, signed_fallback_error_s=round(reduced - phase["wall_seconds"], 3),
                fixed_ten_reduction_pct=round((1 - ten / eight) * 100, 2),
                fallback_reduction_pct=round((1 - reduced / eight) * 100, 2),
                uniform_slowdown_at_ten_for_parity_pct=round((eight / ten - 1) * 100, 2),
                without_failed_attempts_s=sensitivity), schedules
