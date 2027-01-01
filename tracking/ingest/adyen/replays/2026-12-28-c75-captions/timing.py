"""Compare paired in-memory checks and preserve measured concurrency."""
from collections import defaultdict
from dataclasses import dataclass
from heapq import heappush, heappop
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
    parts = ("routes", "evidence", "queue", "sources", "merges", "total")
    for key in ["original", "updated", "paired_delta"]:
        rows = []
        for trial in trials:
            if key == "paired_delta":
                times = {k: trial["updated"][k] - trial["original"][k] for k in parts}
            else:
                times = {k: trial[key][k] for k in parts}
                assert all(ns > 0 for ns in times.values())
            assert times["total"] == sum(times[k] for k in ("routes", "evidence", "queue", "sources", "merges"))
            rows.append(dict(times, upfront=times["routes"]+times["evidence"],
                             on_path=times["sources"]+times["merges"]+times["queue"]))
        groups[key] = {k: round(median(r[k] for r in rows)/1e6, 4) for k in rows[0]}
        groups[key]["total_range"] = [round(fn(r["total"] for r in rows)/1e6, 4) for fn in (min, max)]
    # Isolate the new operations as well, since the measured delta between
    # two much longer scans also includes unrelated machine variability.
    samples = []
    for trial in trials:
        u = trial["updated"]
        path = u["source_only"] + u["shared_only"] + u["queue"]
        samples.append(dict(upfront=u["context_only"], source=u["source_only"], shared=u["shared_only"],
                            queue=u["queue"], on_path=path, total=path+u["context_only"]))
    groups["added_work"] = {k: round(median(r[k] for r in samples)/1e6, 4) for k in samples[0]}
    return groups


def union(intervals):
    length, last = 0.0, 0.0
    for a,b in sorted(intervals):
        assert a < b
        length += max(0., b-max(a,last))
        last = max(last,b)
    return length





def worker(k, i=1):
    return f"attempts/{k}/{i}/worker"


def reviewer(k, i):
    return f"attempts/{k}/{i}/reviewer"


@dataclass
class Trace:
    durations: dict
    parents: dict
    wait: dict
    initial: dict
    initial_end: set
    admission: float
    close: float
    actual: dict
    opened: list


def trace(events, orders, approved, reopens):
    """Use the hashes in each merge order to distinguish first and superseding reviews."""
    events = sorted(events, key=lambda e: e["clock"])
    zero = next(e["clock"] for e in events if e["op"] == "dispatch")
    started, ended, ready, initial, opened = {}, {}, {}, {}, []
    saturated, occupancy, last = [], 0, 0.
    for e in events:
        op, k, t = e["op"], e.get("job"), e["clock"] - zero
        if op in ("dispatch", "release"):
            if occupancy == 10:
                saturated.append((last, t))
            order = e["order"]
            if op == "dispatch":
                assert order not in started
                started[order] = t
                occupancy += 1
            else:
                assert order in started and order not in ended
                ended[order] = t
                occupancy -= 1
            assert 0 <= occupancy <= 10
            last = t
        elif op == "reserve" and k not in opened:
            opened.append(k)
        elif op == "merge_prepared":
            ready[f"merge-review/{k}/{e['attempt']}"] = t
        elif op == "approved":
            initial.setdefault(k, reviewer(k, e["attempt"]))
        elif op == "validation_end":
            close = t - max(ended.values())
    assert started.keys() == ended.keys() and not occupancy and len(started) == 402
    parents, wait = {}, {}
    for order, dispatch in started.items():
        phase, k, attempt, *role = order.split("/")
        deps = []
        if phase == "attempts":
            i = int(attempt)
            if role == ["reviewer"]:
                deps = [worker(k, i)]
            elif i > 1:
                deps = [reviewer(k, i-1)]
                if k in reopens and i == approved[k]["attempt"]:
                    deps.append(reopens[k])
        elif phase == "merge-review":
            proposal = orders[order]
            for source, receipt in proposal["sources"].items():
                record = approved[source]
                deps.append(reviewer(source, record["attempt"]) if record["receipt_sha256"] == receipt
                            else initial[source])
            if int(attempt) > 1:
                deps.append(f"merge-review/{k}/{int(attempt)-1}")
        else:
            assert phase == "audits"
            deps = [initial[k]]
            if attempt.endswith("-full-routing"):
                deps.append(order.removesuffix("-full-routing"))
        if deps:
            latest = max(ended[d] for d in deps)
            # Keep measured preparation, coordination, and response to review.
            # Remove only time at capacity from an observed dispatch gap.
            available = ready.get(order, dispatch)
            assert latest <= available <= dispatch, (order, latest, available, dispatch)
            unavailable = sum(max(0., min(b, dispatch) - max(a, available if order in ready else latest))
                              for a,b in saturated)
            wait[order] = (max(available - latest if order in ready else 0., dispatch-latest-unavailable),
                           dispatch-latest)
        parents[order] = set(deps)
    durations = {k: ended[k]-started[k] for k in started}
    # The original source thread returned at the third rejection. The later
    # exceptional fourth pass had its own admission after recorded authorization.
    initial_end = set(initial.values())
    for key in initial.values():
        _, owner, attempt, _ = key.split("/")
        if int(attempt) > 3:
            initial_end.remove(key)
            initial_end.add(reviewer(owner, 3))
    returns = sorted(ended[k] for k in initial_end)
    # A robust estimate of local admission work. Avoid charging time already
    # spent at capacity while a newly opened guide waited for a free slot.
    admission = median(started[worker(k)] - t - sum(
        max(0., min(b, started[worker(k)]) - max(t, a)) for a,b in saturated)
        for t,k in zip(returns[:len(opened)-10], opened[10:], strict=True))
    assert admission >= 0.
    return Trace(durations, parents, wait, initial, initial_end, admission, close,
                 {k:(s, ended[k]) for k,s in started.items()}, opened)


def simulate(graph, order, keep_gaps):
    """No knowledge of future durations or review outcomes at selection time."""
    assert set(order) == set(graph.initial) and len(order) == 100
    assert set(order[:10]) == set(graph.opened[:10])
    children = defaultdict(list)
    pending = {k: set(deps) for k,deps in graph.parents.items()}
    for k, deps in pending.items():
        for parent in deps:
            children[parent].append(k)
    assert {k for k in pending if not pending[k]} == {worker(j) for j in order}
    # Preserve observed offsets for the unchanged first ten and the original
    # limit of ten active initial source chains. Later corrections use the same pool.
    queued = [(graph.actual[worker(k)][0],worker(k)) for k in order[:10]]
    queued.sort()
    next_source = 10
    running, spans = [], {}
    now = 0.
    while len(spans) < len(graph.durations):
        while running and running[0][0] <= now:
            t, released = heappop(running)
            if released in graph.initial_end and next_source < len(order):
                # New work enters the ready queue after a source thread returns.
                heappush(queued, (t + graph.admission, worker(order[next_source])))
                next_source += 1
            for child in children[released]:
                pending[child].remove(released)
                if not pending[child]:
                    heappush(queued, (t+graph.wait[child][int(keep_gaps)], child))
        while queued and queued[0][0] <= now and len(running) < 10:
            _, k = heappop(queued)
            assert k not in spans and all(spans[p][1] <= now for p in graph.parents[k])
            spans[k] = now, now+graph.durations[k]
            heappush(running, (spans[k][1], k))
        future = [running[0][0]] if running else []
        if queued and len(running) < 10:
            future.append(queued[0][0])
        assert future, "Dependency deadlock"
        now = min(future)
    assert spans.keys() == graph.actual.keys()
    assert all(abs(b-a-graph.durations[k]) < 1e-8 for k,(a,b) in spans.items())
    return spans


def stats(graph, spans, added=0.):
    busy = union(spans.values())
    end = max(b for a,b in spans.values()) + graph.close + added
    initial = max(spans[o][1] for o in graph.initial.values())
    active, peak = 0, 0
    for _, direction in sorted(pair for a,b in spans.values() for pair in ((a,1),(b,-1))):
        active += direction
        peak = max(active, peak)
    assert active == 0 and peak == 10
    return dict(dispatch_s=round(end,4), calls=len(spans), peak=peak,
                no_call_s=round(end-busy,4), no_call_pct=round(100*(end-busy)/end,4),
                throughput=round(6000/end,5), initial_s=round(initial,4), tail_s=round(end-initial,4),
                last_call=max(spans, key=lambda k: spans[k][1]),
                slot_seconds=round(sum(b-a for a,b in spans.values()),4))


def compare(graph, original, revised, local, metrics):
    before = [k for k,_ in original]
    after = [k for k,_ in revised]
    assert set(before[:10]) == set(graph.opened[:10]) and before[10:] == graph.opened[10:]
    observed = stats(graph, graph.actual)
    assert round(observed["dispatch_s"],3) == metrics["first_dispatch_to_validation_s"]
    assert round(observed["no_call_s"],3) == metrics["no_active_call_s"]
    extra = local["added_work"]["on_path"]/1000
    comparisons = {"live": observed, "source_admission_s": round(graph.admission, 6)}
    for mode, gaps in (("paired", False), ("full_gaps", True)):
        base = simulate(graph, before, gaps)
        updated = simulate(graph, after, gaps)
        left = stats(graph, base)
        right = stats(graph, updated, extra)
        assert left["slot_seconds"] == right["slot_seconds"] == observed["slot_seconds"]
        diff = right["dispatch_s"] - left["dispatch_s"]
        comparisons[mode] = dict(control=left, revised=right,
            control_error_s=round(left["dispatch_s"]-observed["dispatch_s"],4),
            paired_change_s=round(diff,4), percent=round(100*diff/left["dispatch_s"],3),
            preflight_change_s=round(diff+local["added_work"]["upfront"]/1000,4))
        if not gaps:
            calls = [dict(call=k, prerequisites=sorted(graph.parents[k]), seconds=round(graph.durations[k],5),
                          live_start=round(graph.actual[k][0],5), control_start=round(base[k][0],5),
                          revised_start=round(updated[k][0],5)) for k in graph.actual]
    return comparisons, calls
