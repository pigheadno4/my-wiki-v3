"""Paired in-memory costs. Model dispatch using observed dependencies and delays."""
from collections import Counter
from statistics import median
from math import ceil


def benchmark(scan, data, packets, expected, packets_expected):
    trials = []
    for n in range(11):
        row = {}
        for new in ((True,False) if n % 2 else (False,True)):
            result, checks = scan(data, new)
            assert result == expected[new]
            output, counts, local = packets.run(new, verify=False)
            assert (output, counts) == packets_expected[new]
            row["updated" if new else "original"] = dict(checks=checks, packets=local)
        trials.append(row)
    return trials


def parts(t):
    checks, prep = t["checks"], t["packets"]
    assert checks["total"] == sum(checks[k] for k in ("routes", "evidence", "queue", "sources", "merges"))
    actor = checks.get("active", {})
    joins = [v for k,v in prep.items() if k.startswith("join/")]
    assert len(joins) == 37
    return dict(scan=checks["total"], dispatch_scan=checks["queue"]+checks["sources"]+checks["merges"],
                early=sum(prep.values())-sum(joins), join=sum(joins), prep=sum(prep.values()),
                median_join=median(joins), p95_join=sorted(joins)[ceil(.95 * len(joins))-1],
                actor_context=checks.get("context_only",0), actor_running=sum(actor.values()),
                actor_all=checks.get("context_only",0)+sum(actor.values()),
                total=checks["total"]+sum(prep.values()),
                isolated=sum(prep.values())+sum(actor.values())+checks.get("context_only",0))


def costs(trials):
    assert len(trials) == 11
    summary, times = {}, {}
    for name in ("original","updated","paired_delta"):
        rows = []
        for trial in trials:
            if name == "paired_delta":
                a, b = map(parts, (trial["original"], trial["updated"]))
                row = {k:b[k]-a[k] for k in a}
            else:
                row = parts(trial[name])
            rows.append(row)
        summary[name] = {k:round(median(r[k] for r in rows)/1e6, 5) for k in rows[0]}
        for k in ("total","join","prep","isolated"):
            summary[name][k+"_range"] = [round(fn(r[k] for r in rows)/1e6,5) for fn in (min,max)]
    for which in ("original","updated"):
        for k in trials[0][which]["packets"]:
            times[which+"/"+k] = median(t[which]["packets"][k] for t in trials)/1e9
    for k in trials[0]["updated"]["checks"]["active"]:
        times[k] = median(t["updated"]["checks"]["active"][k] for t in trials)/1e9
    return summary, times


def union(periods):
    last, total = 0, 0
    for a,b in sorted(periods):
        assert 0 <= a < b
        total += max(0, b-max(last,a))
        last = max(b,last)
    return total


def simulate(events, packets, times=None, fraction=0):
    """Replay the same admissions and 10-slot limit. Only change measured local steps.

    The optional, explicitly hypothetical fraction affects first multi-owner proposals
    only. It cannot remove an observed approval, return, hold or call.
    """
    ev = sorted(events, key=lambda e:e["clock"])
    start = next(e["clock"] for e in ev if e["op"]=="dispatch")
    observed = {e["order"]:e["clock"]-start for e in ev if e["op"]=="release"}
    def rt(e):
        return e["clock"]-start
    original = {e["order"]:rt(e) for e in ev if e["op"]=="dispatch"}
    assert len(original) == len(observed) == 392
    moved, ends, active, approved, initial = {}, {}, [], {}, {}
    reservations, proposals, prep, merge_end, rows = {}, {}, {}, {}, {}
    holds, gates, waits = {}, [], []
    budget, peak, last_admission = 10, 0, 0
    first_count, first_window, duties = 0, [], Counter()

    def local(key):
        return times[key] if times is not None else 0.

    def shift(order):
        return ends[order] - observed[order]

    for e in ev:
        op, k, t = e["op"], e.get("job"), rt(e)
        n = e.get("attempt")
        key = f"{k}/{n}"
        if op == "approved":
            order = "attempts/" + key + "/reviewer"
            when = t + shift(order) + local("updated/approval/"+key)
            approved[k] = (t, when, n)
            initial.setdefault(k,when)
        elif op == "merge_review":
            merge_end[k] = (t,t+shift("merge-review/"+key))
        elif op == "review_limit_wait":
            assert max(observed[a] for a in ends) <= t
            holds["start"] = (t, t + max(ends.values()) - max(observed[a] for a in ends))
        elif op == "authority_extended":
            before, projected = holds["start"]
            holds["end"] = (t,projected+(t-before))
        elif op == "reopen":
            orig = approved.pop(k)
            dependencies = [merge_end[packets.triggers[k]]]
            if orig[2] == 3:
                dependencies.append(holds["end"])
            prior, after = [max(z[i] for z in dependencies) for i in (0,1)]
            assert prior <= t
            reservations[k,orig[2]+1] = after-prior + local("updated/discard/"+k)
        elif op == "merge_ready":
            conf = packets.orders[key][0]
            owners = packets.scopes[conf["target"]].owners
            contributors = [approved[x] for x in owners]
            dependencies = contributors + ([merge_end[k]] if n>1 else [])
            gate, projected = [max(x[i] for x in dependencies) for i in (0,1)]
            gap = t-gate
            assert gap >= 0
            window = gate - min(a[0] for a in contributors)
            overlap = 0
            if n == 1:
                first_count += 1
                if len(owners)>1:
                    overlap = min(window, gap*fraction)
                    first_window.append(gap-overlap)
                gates.append(gap-overlap)
            proposals[key] = (t, projected+gap-overlap)
            rows[key] = dict(owners=len(owners),gate_s=gate,proposal_s=t,delay_s=gap,
                             shifted_s=overlap,projected_proposal_s=proposals[key][1])
        elif op == "merge_prepared":
            when, proposed = proposals[key]
            adjust = local("updated/join/"+key)-local("original/join/"+key)
            # Never shave more than the measured preparation phase of this one packet.
            delta = max(adjust, -e["prepare_ms"]/1000, when-t)
            projected = proposed + (t-when) + delta + local("merge/"+key)
            prep[key] = (t, projected)
            rows[key].update(prepare_ms=e["prepare_ms"],join_delta_ms=delta*1000)
        elif op == "dispatch":
            order = e["order"]
            kind, job, attempt, *role = order.split("/")
            assert job == k
            if kind == "attempts":
                num = int(attempt)
                if role == ["reviewer"]:
                    ready = t+shift(order.removesuffix("reviewer")+"worker")+local(f"review/{k}/{num}")
                elif num > 1:
                    pause = reservations.get((k,num),shift(f"attempts/{k}/{num-1}/reviewer"))
                    ready = t + pause
                else:
                    ready = t  # hold unopened owner admissions at their recorded times
            elif kind == "merge-review":
                key = k+"/"+attempt
                before, after = prep[key]
                assert before <= t
                ready = after + (t-before)
            else:
                assert kind=="audits"
                before, after,_ = approved[k]
                ready = t+(after-before)
            # Preserve order and complete every recorded wait. Requeue if a moved call fills the last slot.
            when = max(ready,last_admission)
            active = [until for until in active if until>when]
            if len(active) >= budget:
                when = min(active)
                active = [until for until in active if until>when]
            assert len(active)<budget
            if "end" in holds:
                assert when >= holds["end"][1]
            moved[order] = last_admission = when
            ends[order] = when+(observed[order]-t)
            active.append(ends[order])
            peak = max(peak,len(active))
            duties[kind if not role else role[0]] += 1
            if kind == "merge-review":
                waits.append(when-prep[key][1])
                rows[key].update(original_dispatch_s=t,projected_dispatch_s=when,wait_s=waits[-1])
        elif op == "fallback":
            raise AssertionError("Unexpected fallback in C76")
        elif op == "validation_end":
            finish = max(ends.values())+(t-max(observed.values()))
    pause = holds["end"][1]-holds["start"][1]
    for a,b in zip(moved.values(),ends.values(),strict=True):
        assert b <= holds["start"][1]+1e-7 or a >= holds["end"][1]-1e-7
    assert len(rows)==37 and first_count==22 and len(initial)==100 and len(reservations)==6
    assert duties == dict(worker=176,reviewer=176,audits=3,**{"merge-review":37})
    assert peak==10 and len(approved)==100 and len(moved)==392
    if not times:
        assert all(abs(moved[k]-original[k])<1e-7 for k in original)
    busy = union(zip(moved.values(),ends.values(),strict=True))
    result = dict(elapsed=finish, hold=pause, adjusted=finish-pause, active=busy, idle=finish-busy,
                  adjusted_idle=finish-busy-pause, adjusted_per_min=6000/(finish-pause),
                  first_approved=max(initial.values()), median_first_proposal=median(gates),
                  multi_median_delay=median(first_window), median_prepared_wait=median(waits),
                  last_release=max(ends.values()), peak=peak, calls=len(moved))
    return {k:round(v,6) for k,v in result.items()}, rows, moved, ends
