"""Compare paired in-memory checks and bound the C73 routing interruption."""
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


def scenarios(events, metrics, rows, timing):
    def clock(op):
        (value,) = [e["clock"] for e in events if e["op"] == op]
        return value

    start, end = ({e["order"]:e["clock"] for e in events if e["op"] == op}
                  for op in ("dispatch", "release"))
    assert start.keys() == end.keys() and len(start) == 350
    assert Counter(e["op"] for e in events)["dispatch"] == len(start)
    active = peak = 0
    for t,delta in sorted([(t,1) for t in start.values()] + [(t,-1) for t in end.values()]):
        active += delta
        peak = max(peak,active)
    assert active == 0 and peak == metrics["peak"] == 10 and metrics["fallback"] == 0
    intervals = [(t,end[k]) for k,t in start.items()]
    slots = sum(b-a for a,b in intervals)
    assert round(slots,3) == metrics["slot_seconds"]
    t0 = min(start.values())
    elapsed = clock("validation_end")-t0
    active_time = union(intervals)
    idle = elapsed-active_time
    for key,value in (("active_any_s", active_time), ("no_active_call_s", idle),
                      ("first_dispatch_to_validation_s", elapsed)):
        assert round(value,3) == metrics[key]
    drain, drained, resume = map(clock, ("route_drain", "route_drained", "route_resume"))
    before = max(t for t in end.values() if t < drained)
    after = min(t for t in start.values() if t > drained)
    assert drain < before <= drained < resume < after
    assert all(b <= before or a >= after for a,b in intervals)
    sole = [r["report"] for r in rows if r["rule"] == "route"
            and sum(x["report"] == r["report"] for x in rows) == 1]
    assert len(sole) == 3 and all(key.endswith("/2") for key in sole)
    repeats = ["attempts/"+k.split("/")[0]+"/3/"+role for k in sole for role in ("worker","reviewer")]
    costs = timing["paired_delta"]
    projected = {}
    # Keep every call, review, retry and all overlap. Charge the incremental
    # checks serially even if a live coordinator might overlap them.
    for label,saved in (("observed",0), ("no_removal",0), ("stopped_only",resume-drained),
                         ("whole_idle_gap",after-before)):
        path = 0 if label == "observed" else costs["on_path"]/1000
        extra = 0 if label == "observed" else costs["total"]/1000
        shifted = [(a,b) if b <= before else (a-saved,b-saved) for a,b in intervals]
        assert abs(union(shifted)-active_time) < 1e-5
        duration = elapsed - saved + path
        projected[label] = dict(removed_s=round(saved,4), dispatch_s=round(duration,4),
                                full_s=round(metrics["preflight_to_validation_s"]-saved+extra,4),
                                pages_per_min=round(6000/duration,5),
                                no_active_call_s=round(duration-active_time,4),
                                idle_pct=round((duration-active_time)*100/duration,4),
                                dispatch_saving_pct=round((elapsed-duration)*100/elapsed,4))
    return dict(calls=len(start), peak=peak, active_s=round(active_time,4),
                intervention_s=round(after-drain,4), overlapping_s=round(before-drain,4),
                time_after_resume_s=round(after-resume,4), sole_anchor=sole,
                repeat_slot_s=round(sum(end[k]-start[k] for k in repeats),4),
                cases=projected)
