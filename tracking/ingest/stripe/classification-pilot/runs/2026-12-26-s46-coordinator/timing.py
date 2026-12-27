"""Counterfactual timing only. Use recorded S46 call durations and approval barriers."""

from collections import Counter

from stripe_ingest_coordinator import routing_allowance
from stripe_ingest_merge import require

CHECKS = {"coverage-review", "overlap-review"}


def trace(events):
    pending, calls = {}, []
    for event in sorted(events, key=lambda e: e["time"]):
        key = event.get("kind"), event.get("job")
        if event["op"] == "dispatch":
            require(key not in pending, "Overlapping attempts")
            pending[key] = event["time"]
        if event["op"] == "returned":
            start = pending.pop(key)
            require(start < event["time"], "Non-positive duration")
            calls.append((*key, start, event["time"]))
        require(event["op"] not in {"timeout", "backoff", "call_error", "restored"},
                "This trace requires a different retry or fallback model")
    require(not pending and len(calls) == 428, "Incomplete S46 trace")
    return calls


def peak(windows):
    points = [(t, delta) for a, b in windows for t, delta in [(a, 1), (b, -1)]]
    current = high = 0
    for _, delta in sorted(points):
        current += delta
        high = max(high, current)
    require(not current, "Unbalanced schedule")
    return high


def routing(events, calls, limit, origin, *, poll=1.5):
    """Keep early dispatches and all primary work fixed. Only reschedule ready checks.

    Time zero for the changed queue is the first tail release with room above
    the two ordinary checks. Reserve primary orders between worker and reviewer.
    """
    approved = {e["job"]: e["time"] for e in events if e["op"] == "triage_end"}
    sent = {job for role, job, a, b in calls if role == "triage"}
    require(set(approved) == sent and len(sent) == 100 and limit == 10, "S46 job set")
    last_worker = max(a for role, job, a, b in calls if role == "triage")
    audit_end = next(e["time"] for e in events if e["op"] == "triage_audit_end")
    audit_size = sum(role == "triage-audit" for role, *_ in calls)
    require(audit_size == 3 and poll >= 0, "Invalid fixed sample or delay")
    cutoff = max(last_worker, sorted(approved.values())[-(limit - 2)])
    fixed = [(a, b) for role, _, a, b in calls if role not in CHECKS]
    checks = {job: (role, a, b) for role, job, a, b in calls if role in CHECKS}
    require(len(checks) == 37 and all(approved[j] <= a for j, (_, a, _) in checks.items()),
            "Missing or premature comparison")
    proposed = {j: (a, b) for j, (_, a, b) in checks.items() if a < cutoff}
    todo = sorted(set(checks) - set(proposed), key=lambda j: (approved[j], j))
    now = cutoff
    while todo:
        remaining = sum(t > now for t in approved.values())
        running = sum(a <= now < b for a, b in proposed.values())
        active = running + sum(a <= now < b for a, b in fixed)
        room = routing_allowance(limit=limit, active=active, reviewing=running,
                                 unfinished=remaining, queued=0,
                                 audit_slots=audit_size if now < audit_end else 0)
        while room and todo and approved[todo[0]] + poll <= now:
            j = todo.pop(0)
            _, start, end = checks[j]
            proposed[j] = (now, now + (end - start))
            room -= 1
        if todo:
            # Every new approval, completed comparison or audit barrier may free capacity.
            now = min(t for t in [audit_end, *approved.values(), approved[todo[0]] + poll,
                                  *(b for a, b in proposed.values())] if t > now)
    prior = max(b for _, a, b in checks.values())
    after = max(b for a, b in proposed.values())
    saving = max(audit_end, prior) - max(audit_end, after)
    start_drafts = next(e["time"] for e in events if e["op"] == "sources_begin")
    require(max(after, audit_end) <= start_drafts - saving, "Drafting before route freeze")
    shifted = [(a - saving, b - saving) if a >= start_drafts else (a, b) for a, b in fixed]
    high = peak(shifted + list(proposed.values()))
    require(high <= limit and len(shifted) + len(proposed) == len(calls), "Shared budget")
    rows = []
    for j, (a, b) in proposed.items():
        role, original, _ = checks[j]
        require(approved[j] <= a, "Check before review")
        rows.append(dict(job=j, role=role, approved=round(approved[j]-origin, 3),
                         old_start=round(original-origin, 3), new_start=round(a-origin, 3),
                         new_end=round(b-origin, 3)))
    return dict(saving=round(saving, 3), peak=high, peak_checks=peak(proposed.values()),
                checks_moved=sum(checks[j][1] != a for j, (a, b) in proposed.items()),
                cutoff=round(cutoff-origin, 3), audit_end=round(audit_end-origin, 3),
                old_completion=round(prior-origin, 3), new_completion=round(after-origin, 3),
                readiness_delay=poll, schedule=rows)


def estimate(events, metrics, audit, ready, origin):
    calls = trace(events)
    limit = metrics["approved_pool"]
    require(peak([(a, b) for _, _, a, b in calls]) == limit, "Original occupancy")
    route = routing(events, calls, limit, origin)
    handoff = metrics["coordinator_intervals"]["audit_to_drafting"]
    require(0 <= route["saving"] <= handoff, "Impossible routing saving")
    route["audit_to_drafting_observed"] = handoff
    route["audit_to_drafting_projected"] = round(handoff - route["saving"], 3)
    phases = metrics["phases"]
    elapsed = metrics["elapsed_seconds"]
    coordinator = metrics["coordinator_seconds"]
    merge = phases["combined_review"]["wall_seconds"]
    parts = ["initial_classification", "triage_audit_and_reroutes", "draft_and_full_review",
             "independent_source_audit", "combined_review"]
    require(abs(sum(phases[k]["wall_seconds"] for k in parts) + coordinator - elapsed) < .005,
            "Phase totals")
    waves = [e for e in events if e["op"] == "merge_review_start"]
    rejected_end = next(e["time"] for e in events if e["op"] == "merge_review_end")
    rebuild = max(e["time"] for e in events if e["op"] == "composition_start")
    require(len(waves) == 2 and rejected_end < rebuild < waves[-1]["time"], "Rework boundaries")
    repair = rebuild - rejected_end
    deadline = next(e["time"] for e in events if e["op"] == "sources_end")
    require(len(ready) == 6 and max(ready.values()) <= deadline, "Late comparison")

    # Sensitivity only. Keep both review waves and the second build/validation.
    # One coordinator processes six equal shares of the original inter-wave work.
    # All opportunities stop at draft completion, before source audit.
    def overlap(fraction):
        finish = 0
        for release in sorted(ready.values()):
            finish = max(finish, release) + repair * fraction / len(ready)
        return repair * fraction - max(0, finish - deadline)

    def totals(routing_gain, merge_gain):
        wall = elapsed - routing_gain - merge_gain
        return dict(seconds=round(wall, 3), saved=round(elapsed-wall, 3),
                    coordinator=round(coordinator-routing_gain, 3),
                    merge=round(merge-merge_gain, 3),
                    including_merge=round(coordinator+merge-routing_gain-merge_gain, 3),
                    captures_per_minute=round(6000/wall, 3), factual_per_minute=round(4380/wall, 3))

    reviewed = [g["call"]["start"] for g in audit["groups"]]
    require(len(reviewed) == 29 and len(set(reviewed)) == 29, "Missing reviews")
    roles = Counter(role for role, *_ in calls)
    require(roles["merge-review"] == 33 and roles["source"] == roles["source-review"] == 75,
            "Review volume")
    require(set(reviewed) <= {a for role, _, a, _ in calls if role == "merge-review"},
            "Decision timestamps")
    return dict(observed=totals(0, 0), routing_only=totals(route["saving"], 0),
                preparation_only_half=totals(0, overlap(.5)),
                both_half=totals(route["saving"], overlap(.5)),
                both_full=totals(route["saving"], overlap(1)),
                assumptions="Recorded service durations and both merge waves retained. Assume only outstanding comparisons delay routing. Half and full split the eligible fraction of the repair interval equally across the six issues on a single coordinator. No observed per-issue repair times.",
                repair_budget=round(repair, 3),
                second_build_and_validation=round(waves[-1]["time"]-rebuild, 3),
                available_before_drafts_end={k: round(deadline-t, 3) for k, t in ready.items()},
                held_calls=dict(roles), routing=route)
