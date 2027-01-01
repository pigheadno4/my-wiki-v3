"""Counterfactuals from recorded service intervals. No inference or sleep."""
from collections import Counter
import heapq
import json
from pathlib import Path


def build_trace(campaign):
    events = [json.loads(s) for s in (campaign / "events.jsonl").read_text().splitlines()]
    assert not any(e["op"] in ("fallback", "rollback") for e in events)
    releases = {e["order"]: e["time"] for e in events if e["op"] == "release"}
    starts = sorted((e for e in events if e["op"] == "dispatch"), key=lambda x: x["time"])
    assert len(releases) == len(starts) == 131
    zero = starts[0]["time"]
    end = next(e["time"] for e in events if e["op"] == "validation_end") - zero
    trace = []
    sources, first_merge = {}, []
    for event in starts:
        key = event["order"]
        kind, label = event["phase"], event["job"]
        deps = []
        if kind == "source":
            if label in sources:
                deps.append(sources[label])
            sources[label] = key
        elif kind == "audit":
            deps = [sources[label]]
        elif kind == "merge":
            manifest = json.loads((campaign / key / "input.json").read_bytes())
            deps = [sources[n] for n in manifest["jobs"]]
            if manifest["attempt"] == 1:
                first_merge.append(key)
            else:
                deps += first_merge
        else:
            raise ValueError(kind)
        trace.append(dict(key=key, job=label, phase=kind, role=event["kind"], deps=deps,
                          start=event["time"] - zero, duration=releases[key] - event["time"]))
    assert len(sources) == 41 and len(first_merge) == 9
    return trace, end - max(t["start"] + t["duration"] for t in trace)


def run(trace, after_calls, prevented, merge_fixed=False, fit=False):
    """Keep dispatch order, ten leases, predecessor gates and measured slack.

    For an avoided retry retain the first worker and first full reviewer duration.
    A removed call inherits its predecessor's readiness but uses no time or slot.
    """
    slots = [0.0] * 10
    last = 0.0
    ready = {}
    first = set()
    scheduled = []
    for item in trace:
        key = item["key"]
        dependency = max((ready[k] for k in item["deps"]), default=0.0)
        tag = item["job"], item["role"]
        skip = ((item["phase"] == "source" and item["job"] in prevented and tag in first)
                or (item["phase"] == "merge" and merge_fixed and item["role"] == "2"))
        if skip:
            ready[key] = dependency
            continue
        first.add(tag)
        earliest = max(last, slots[0], dependency)
        if fit:
            slack = item["start"] - earliest
            assert slack >= -0.001, key
            item["gap"] = max(0.0, slack)
        start = earliest + item["gap"]
        if fit:
            assert abs(start - item["start"]) < 0.001
        finish = start + item["duration"]
        ready[key] = finish
        heapq.heapreplace(slots, finish)
        last = start
        scheduled.append((start, finish, item["phase"], item["role"]))
    phases = Counter(stage if stage != "source" else role for _, _, stage, role in scheduled)
    assert phases["audit"] == 3 and phases["merge"] >= 9 and phases["reviewer"] >= 41
    end = max(slots) + after_calls
    busy = latest = 0.0
    for a, b, _, _ in scheduled:
        busy += max(0, b - max(latest, a))
        latest = max(b, latest)
    source_end = max(b for _, b, stage, _ in scheduled if stage == "source")
    return dict(calls=len(scheduled), roles=dict(phases), elapsed_s=round(end, 3),
                source_window_s=round(source_end, 3), active_s=round(busy, 3),
                no_call_s=round(end - busy, 3), pages_per_minute=round(41 * 60 / end, 3))


def compare(campaign, flagged, measured_ms):
    trace, after_calls = build_trace(campaign)
    actual = run(trace, after_calls, set(), fit=True)
    original = json.loads((campaign / "metrics.json").read_bytes())
    assert actual["elapsed_s"] == original["first_dispatch_to_validation_s"]
    assert actual["no_call_s"] == original["no_active_call_s"]
    # Charge the whole measured extra replay cost serially even if some retries
    # would drop away or scanning can take place during a different review.
    fixed = after_calls + measured_ms / 1000
    scenarios = {"saved": actual, "unchanged_attempts": run(trace, fixed, set()),
                 "source_only": run(trace, fixed, flagged),
                 "merge_only": run(trace, fixed, set(), True),
                 "all_prevented": run(trace, fixed, flagged, True)}
    return dict(after_last_call_s=round(after_calls, 3), extra_check_ms=measured_ms,
                scenarios=scenarios)
