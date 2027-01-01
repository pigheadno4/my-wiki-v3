"""Measure C72 intervals once. Isolate the late formatting step without moving earlier calls."""
import json
from collections import Counter


def compare(campaign, costs):
    def read(file):
        return json.loads((campaign / file).read_bytes())

    events = sorted((json.loads(s) for s in (campaign / "events.jsonl").read_text().splitlines()),
                    key=lambda x: x["clock"])
    m = read("metrics.json")
    auth = read("authorization.json")
    start = next(x["clock"] for x in events if x["op"] == "dispatch")
    limit, peak = auth["limit"], 0
    active, failed, intervals, marks = {}, {}, [], {}
    counts, seconds, rework = Counter(), Counter(), Counter()
    drain_start = drain_end = None
    dispatches = Counter()
    for e in events:
        op, t = e["op"], e["clock"] - start
        marks.setdefault(op, []).append(t)
        if op == "fallback":
            limit = auth["fallback"]
            assert limit == e["limit"] == 8 and drain_start is None
            drain_start = t
        if op == "dispatch":
            k = e["order"]
            assert k not in active and len(active) < limit
            if e["transport"] > 1:
                assert failed.pop(k) == e["prompt_sha256"]
            active[k] = (t, e["prompt_sha256"])
            peak = max(peak, len(active))
            dispatches[limit] += 1
        if op == "release":
            k = e["order"]
            a, prompt = active.pop(k)
            if drain_start is not None and drain_end is None and len(active) <= limit:
                drain_end = t
            receipt = read(f"{k}/transport-{e['transport']}.json")
            assert receipt["reaped"] and prompt == receipt["prompt_sha256"] == e["prompt_sha256"]
            stage = "format" if k.startswith("render-review/") else e["phase"]
            if receipt.get("failed"):
                failed[k] = prompt
                stage = "transport"
            else:
                counts[e["kind"] if stage == "source" else stage] += 1
            seconds[stage] += t - a
            intervals.append((a, t, stage))
            if stage in ("source", "merge") and int(k.split("/")[2]) > 1:
                rework[stage] += t - a
    assert peak == 10 and not active and not failed and counts == m["calls"]
    assert dispatches == {10: 142, 8: 208} and round(drain_end - drain_start, 3) == m["drain_s"]
    assert len(intervals) == 350 and len(marks["fallback"]) == 1
    end, = marks["validation_end"]
    check_start, = marks["render_check_start"]
    check_end, = marks["render_check_end"]
    first_close, final_close = marks["archive_check_start"]
    assert first_close < check_start < check_end < final_close
    # No other work in the model pool may overlap the interval being removed.
    assert all((check_start <= a <= b <= check_end) if stage == "format" else b <= first_close
               for a, b, stage in intervals)
    assert round(check_end - check_start, 3) == m["render_check_s"]
    assert round(check_start - first_close, 3) == m["initial_close_through_recheck_start_s"]
    remaining = [(a, b, s) for a, b, s in intervals if s != "format"]

    def scenario(calls, delta=0, cut=0, probes=0):
        active_time = last = 0
        for a, b, _ in sorted(calls):
            active_time += max(0, b - max(last, a))
            last = max(last, b)
        elapsed = end - cut + delta
        idle = elapsed - active_time
        preflight = m["preflight_to_validation_s"] - cut + delta + probes
        return {"dispatches": len(calls), "elapsed_s": round(elapsed, 3),
                "preflight_to_validation_s": round(preflight, 3), "pages_per_minute": round(6000 / elapsed, 4),
                "active_any_s": round(active_time, 3), "no_call_s": round(idle, 3),
                "no_call_s_per_page": round(idle / 100, 4), "no_call_pct": round(100 * idle / elapsed, 3),
                "elapsed_change_pct": round(100 * (elapsed / end - 1), 3),
                "throughput_change_pct": round(100 * (end / elapsed - 1), 3),
                "no_call_change_pct": round(100 * (idle / m["no_active_call_s"] - 1), 3)}

    recorded = scenario(intervals)
    assert recorded["elapsed_s"] == m["first_dispatch_to_validation_s"]
    assert recorded["no_call_s"] == m["no_active_call_s"]
    assert recorded["active_any_s"] == m["active_any_s"]
    # One startup check before dispatch, a second after the recorded hold.
    # Charge all additional local work serially. No credit for transport,
    # host effects, a different cap or any avoided semantic return.
    probe = costs["startup_ms"] / 1000
    extra = costs["delta_ms"] / 1000 + probe
    return dict(recorded=recorded, retained=scenario(intervals, extra, probes=probe),
                format_window_only=scenario(remaining, extra, check_end - check_start, probe),
                format_and_duplicate_close=scenario(remaining, extra, check_end - first_close, probe),
                slot_seconds={k: round(v, 3) for k, v in seconds.items()},
                correction_slot_seconds={k: round(v, 3) for k, v in rework.items()},
                dispatches_by_cap={str(k): v for k, v in dispatches.items()},
                drain_s=round(drain_end - drain_start, 3), peak=peak)
