"""Summarize the single S40 trial. Scheduling projections launch no model calls."""
from collections import Counter, defaultdict, deque
from heapq import heappop, heappush
from math import ceil
from statistics import median


def seconds(d):
    return round(d, 3)


def peak(intervals):
    active = high = 0
    for _, sign in sorted((t, step) for a, b in intervals for t, step in [(a, 1), (b, -1)]):
        active += sign
        high = max(high, active)
    if active or high > 8:
        raise ValueError("Broken intervals or exceeded eight slots")
    return high


def replay(ids, reservations, duration, slots):
    """Staged dispatch in first-seen destination order, as in run_sources."""
    queues = defaultdict(deque)
    for job in ids:
        if job in reservations:
            queues[reservations[job]["target"].casefold()].append(job)
    ready = deque(queues)
    busy = []
    index = 0
    now = 0
    while ready or busy:
        while ready and len(busy) < slots:
            target = ready.popleft()
            job = queues[target].popleft()
            index += 1
            heappush(busy, (now + duration[job], index, target))
        now, _, key = heappop(busy)
        if queues[key]:
            ready.append(key)
    return now


def metrics(ids, events, calls, outcomes):
    def of(kind):
        return [e for e in events if e["op"] == kind]

    def stamp(kind):
        e, = of(kind)
        return e["time"]

    start, end = stamp("verification_start"), stamp("closed")
    ready = stamp("triage_audit_end")
    reserved = {e["job"]: e for e in of("reserve")}
    released = {e["job"]: e for e in of("release")}
    if set(reserved) != set(released):
        raise ValueError("Lost source job")
    duration = {j: released[j]["time"] - r["time"] for j, r in reserved.items()}
    first_source = min((e["time"] for e in reserved.values()), default=ready)
    barrier = max([ready] + [e["time"] for e in released.values()])
    before, after = ready - start, end - barrier
    total = end - start
    work = sum(c["elapsed"] for c in calls)
    service = sum(duration.values())
    stages = {}
    for role in sorted({c["kind"] for c in calls}):
        group = [c for c in calls if c["kind"] == role]
        lat = sorted(c["elapsed"] for c in group)
        stages[role] = dict(calls=len(group), service_s=seconds(sum(lat)),
                            median_s=seconds(median(lat)), p95_s=seconds(lat[ceil(.95*len(lat))-1]))
    simulated = {}
    for limit in (1, 2, 3, 4, 5, 6, 7, 8):
        t = replay(ids, reserved, duration, limit)
        wall = before + t + after
        simulated[str(limit)] = dict(source_span_s=seconds(t), elapsed_s=seconds(wall),
                                     estimate_minus_actual_s=seconds(wall-total),
                                     actual_reduction_pct=round(100*(1-total/wall), 2))
    if abs(simulated["1"]["source_span_s"] - service) > .001:
        raise ValueError("Serial replay failed to account for every reservation")
    tokens = Counter()
    for c in calls:
        tokens.update(c.get("usage", {}))
    counts = Counter(o["status"] for o in outcomes)
    resolved = len(ids) - counts["open"]
    window = lambda a,b: seconds(stamp(b)-stamp(a))
    return dict(
        measured=dict(
            elapsed_s=seconds(total), resolved=resolved, resolved_per_hour=round(3600*resolved/total, 2),
            outcome=dict(counts), total_dispatches=len(calls), call_errors=len(of("call_error")),
            phases=dict(
                setup_s=window("verification_start","pipeline_start"),
                triage_s=window("pipeline_start","triage_closed"),
                triage_audit_s=window("triage_audit_start","triage_audit_end"),
                source_span_s=seconds(max([first_source]+[e["time"] for e in released.values()])-first_source),
                before_source_barrier_s=seconds(before),
                after_source_barrier_s=seconds(after),
                source_audit_s=window("source_audit_start","source_audit_end"),
                close_s=window("close_start","closed")),
            model_peak=peak((c["start"], c["end"]) for c in calls),
            source_peak=peak((r["time"], released[j]["time"]) for j,r in reserved.items()),
            model_seconds=seconds(work), mean_active_calls=round(work/total,3),
            slot_utilization_pct=round(100*work/(8*total),2),
            source_work_s=seconds(service), source_reservations=len(reserved),
            source_destinations=len({r["target"] for r in reserved.values()}),
            overlap_s=seconds(max(0,ready-first_source)),
            provisional_jobs=sum(r["provisional"] for r in reserved.values()),
            early_source_work_s=seconds(sum(max(0,min(ready,released[j]["time"])-r["time"])
                                           for j,r in reserved.items())),
            attempts={stage:sum(o[stage+"_attempts"] for o in outcomes) for stage in ("triage","source")},
            retries={stage:sum(max(0,o[stage+"_attempts"]-1) for o in outcomes)
                     for stage in ("triage","source")},
            retry_calls=sum(1 for c in calls if c["location"].startswith("tasks/")
                            and int(c["location"].split("/")[3]) > 1),
            retry_model_s=seconds(sum(c["elapsed"] for c in calls if c["location"].startswith("tasks/")
                                      and int(c["location"].split("/")[3]) > 1)),
            roles=stages, tokens=dict(tokens)),
        staged_estimates=simulated)
