"""Compare paired in-memory checks and preserve measured concurrency."""
from collections import Counter
from statistics import median


def benchmark(scan, data, expected):
    trials = []
    for n in range(11):
        trial = {}
        for enhanced in ((True, False) if n % 2 else (False, True)):
            result, cost = scan(data, enhanced)
            assert result == expected[enhanced]
            trial["updated" if enhanced else "original"] = cost
        trials.append(trial)
    return trials


def summarize(trials):
    assert len(trials) == 11
    groups = {}
    for key in ["original", "updated", "paired_delta"]:
        rows = []
        for trial in trials:
            if key == "paired_delta":
                times = {k: ns - trial["original"][k] for k, ns in trial["updated"].items()}
            else:
                times = trial[key]
                assert all(ns > 0 for ns in times.values())
            assert times["total"] == sum(times[k] for k in ("routes", "evidence", "sources", "merges"))
            rows.append(dict(times, upfront=times["routes"]+times["evidence"],
                             on_path=times["sources"]+times["merges"]))
        groups[key] = {k: round(median(r[k] for r in rows)/1e6, 4) for k in rows[0]}
        groups[key]["total_range"] = [round(fn(r["total"] for r in rows)/1e6, 4) for fn in (min, max)]
    return groups


def union(intervals):
    length, last = 0.0, 0.0
    for a,b in sorted(intervals):
        assert a < b
        length += max(0., b-max(a,last))
        last = max(last,b)
    return length



def scenarios(events, metrics, timing):
    """Keep the measured schedule. Only model avoiding the two caption reopenings."""
    start, end = ({e["order"]: e["clock"] for e in events if e["op"] == op}
                  for op in ("dispatch", "release"))
    assert start.keys() == end.keys() and len(start) == metrics["unique_sessions"] == 359
    assert all(sum(e["op"] == op for e in events) == len(start) for op in ("dispatch", "release", "result"))
    assert metrics["peak"] == 10 and not metrics["fallback"] and not metrics["transport_failures"]
    assert all(start[k] < end[k] for k in start)
    first, last = min(start.values()), max(end.values())
    finish, = [e["clock"] for e in events if e["op"] == "validation_end"]
    assert abs(sum(end[k] - start[k] for k in start) - metrics["slot_seconds"]) < .001
    opened = {e["job"]: e["clock"] for e in events if e["op"] == "reopen"}
    assert set(opened) == {"adyen-1394", "adyen-1819"}
    spans = {k: (start[k],end[k]) for k in start}
    assert abs(finish-first-metrics["first_dispatch_to_validation_s"]) < .001
    def case(what, skip=()):
        calls = spans.copy()
        for job in skip:
            for role in ("worker","reviewer"):
                del calls[f"attempts/{job}/2/{role}"]
        # Keep the same second merge review even though one change was already
        # resolved. It still has another required correction. Preserve the gap
        # between the first return and the beginning of the recheck.
        if "adyen-1394" in skip:
            key = "merge-review/adyen-online-payments/2"
            assert start[key] > end["attempts/adyen-1394/2/reviewer"]
            shift = end["attempts/adyen-1394/2/reviewer"] - opened["adyen-1394"]
            calls[key] = start[key] - shift, end[key] - shift
            assert calls[key][0] >= end["merge-review/adyen-online-payments/1"]
        # Do not advance the other merge or assume idle capacity is filled.
        active = peak = 0
        for t, delta in sorted([(a, 1) for a,b in calls.values()] + [(b, -1) for a,b in calls.values()]):
            active += delta
            peak = max(active,peak)
        assert active == 0 and peak <= 10
        busy = union(calls.values())
        released = last-max(b for a,b in calls.values())
        cost = timing["paired_delta"]
        processing = 0 if what == "live" else cost["on_path"]/1000
        total = 0 if what == "live" else cost["total"]/1000
        elapsed = finish-first-released+processing
        idle = elapsed-busy
        assert idle > 0
        if what == "live":
            assert round(busy,3) == metrics["active_any_s"] and round(idle,3) == metrics["no_active_call_s"]
        return dict(dispatch_s=round(elapsed,4), preflight_s=round(metrics["preflight_to_validation_s"]-released+total,4),
                    calls=len(calls), peak=peak, guides_per_min=round(6000/elapsed,5),
                    active_s=round(busy,4), no_call_s=round(idle,4), no_call_pct=round(100*idle/elapsed,4),
                    summed_removed_calls_s=round(sum(end[k]-start[k] for k in spans.keys()-calls.keys()),4),
                    dispatch_saving_s=round((finish-first)-elapsed,4),
                    elapsed_before_check_savings_s=round(released,4))
    return dict(live=case("live"), same_calls=case("retained"),
                transfer_only=case("optimistic", ["adyen-1819"]),
                both_captions=case("optimistic", list(opened)))
