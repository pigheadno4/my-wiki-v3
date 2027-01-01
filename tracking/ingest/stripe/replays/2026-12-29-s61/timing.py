"""Observed dispatch and release times, then a conditional priority replay with the same work."""
from collections import Counter, defaultdict
from heapq import heappush, heappop
from statistics import median
from capture import CONTROL, check, pin, read

FIELDS = ("job", "phase", "attempt", "role", "transport")


def trace(events, records, control):
    sessions, prompts = set(), {}
    groups = defaultdict(dict)
    start = events[0]["clock"]
    calls = {}
    for event in events:
        key = tuple(event[field] for field in FIELDS)
        bucket = groups[key]
        check(event["op"] not in bucket, key)
        bucket[event["op"]] = event
    for key, bucket in groups.items():
        k, phase, n, role, tr = key
        check(list(bucket) == ["dispatch", "result", "release"] and tr == 1, key)
        prefix = f"{phase}/{n}/{role}/"
        call = records[k][prefix+"call.json"]
        event = bucket["result"]
        check(event["session"] == call["thread_sha256"] and event["session"] not in sessions
              and all(e["prompt"] == call["prompt"] for e in bucket.values())
              and pin(records[k][prefix+"answer.json"]) == event["answer"] == call["answer"]
              and all(event[field] == call[field] for field in FIELDS), key)
        sessions.add(event["session"])
        prompts[k+"/"+prefix] = pin(call)
        a, b = bucket["dispatch"]["clock"], bucket["release"]["clock"]
        check(a <= event["clock"] <= b, key)
        calls[key] = (a - start, b - start)
    check(len(calls) == 405 and prompts == control["prompts"], "call identity or coverage")
    return calls


def split(calls):
    boundary = min(a for (_, phase, *_), (a, _) in calls.items() if phase == "merge")
    chains = defaultdict(list)
    for key, (a, b) in sorted(calls.items(), key=lambda row: row[1][0]):
        if a < boundary:
            check(b < boundary, "overlapping phases")
            chains[key[0]].append(key)
    check(len(chains) == 100 and sum(map(len, chains.values())) == 323, "initial phase")
    return chains


def schedule(calls, order, amended, touched=(), extra=0, hold_coverage=False):
    """Only change which classification takes which unopened slot.

    Original opening times are lower bounds. Retain the full gaps between
    consecutive calls for each job. Include the three related route holds.
    On contention prioritize reviewers and auditors, then corrections.
    Move the entire post-source phase as a block after its original wait.
    """
    chains = split(calls)
    check(len(order) == len(chains) and set(order) == chains.keys(), "order mismatch")
    starts = {k: calls[chains[old][0]][0] for k, old in zip(order, chains)}
    barrier = {next(x for x in chains[k] if x[1:4] == (phase, n, "reviewer")) for k, phase, n in amended}
    position = {k: 0 for k in order}
    scheduled, active = {}, []
    now = 0
    while position:
        candidates = []
        for k, i in position.items():
            key = chains[k][i]
            if i:
                previous = chains[k][i-1]
                limit = [previous]
                if previous in barrier:
                    if not barrier <= scheduled.keys():
                        continue
                    limit = barrier
                ready = max(scheduled[prev][1] + (calls[key][0] - calls[prev][1]) for prev in limit)
            else:
                ready = starts[k]
            if hold_coverage and key[1] == "coverage":
                ready = max(ready, calls[key][0])
            rank = 0 if key[3] != 'worker' else (1 if key[2] > 1 else 2)
            candidates.append((rank, ready, key))
        check(candidates, "dependency cycle")
        now = max(now, min(v[1] for v in candidates))
        while active and active[0] <= now:
            heappop(active)
        if len(active) == 10:
            now = heappop(active)
        _, ready, key = min(x for x in candidates if x[1] <= now)
        k = key[0]
        end = now + (calls[key][1] - calls[key][0]) + (extra if key in touched else 0)
        check(now >= ready and end > now, "negative wait")
        scheduled[key] = (now, end)
        heappush(active, end)
        position[k] += 1
        if position[k] == len(chains[k]):
            del position[k]
    source_end = max(b for a,b in scheduled.values())
    shift = source_end - max(calls[key][1] for key in scheduled)
    for key, (a, b) in calls.items():
        if key not in scheduled:
            scheduled[key] = (a+shift, b+shift)
    check(scheduled.keys() == calls.keys() and
          all(abs((b-a) - (calls[key][1]-calls[key][0]) - (extra if key in touched else 0)) < 1e-6
              for key,(a,b) in scheduled.items()), "changed work")
    return scheduled


def metrics(calls):
    timeline = sorted((t, step) for a,b in calls.values() for t,step in [(a,1),(b,-1)])
    busy, last, peak = 0, 0, 0
    times = Counter()
    for t, step in timeline:
        times[busy] += t-last
        busy += step
        peak = max(peak, busy)
        check(0 <= busy <= 10, "lease count")
        last = t
    check(busy == 0, "outstanding lease")
    chains = split(calls)
    ends = {k: calls[seq[-1]][1] for k,seq in chains.items()}
    first = {k: calls[seq[0]][0] for k,seq in chains.items()}
    triage = [k for k,seq in chains.items() if seq[0][1] == "triage"]
    handoff = [a - calls[k,"source",n,"worker",1][1]
               for (k,phase,n,role,_),(a,b) in calls.items() if phase == "source" and role == "reviewer"]
    check(len(handoff) == 129 and min(handoff) >= 0, "source review predecessor")
    return dict(seconds=round(last,3), pages_per_hour=round(360000/last,2), peak=peak, calls=len(calls),
                call_seconds=round(sum(b-a for a,b in calls.values()),3), first_phase=round(max(ends.values()),3),
                last_source=max(ends, key=ends.get), no_active=round(times[0],4),
                one_or_two=round(times[1]+times[2],4), handoff_median=round(median(handoff),4),
                handoff_p90=round(sorted(handoff)[116],4),
                overview=dict(rank=list(first).index("S1140")+1, classification_rank=triage.index("S1140")+1,
                              first=round(first["S1140"],3), approved=round(ends["S1140"],3),
                              coverage=round(calls["S1140","coverage",1,"auditor",1][0],3),
                              classified=round(calls["S1140","triage",2,"reviewer",1][1],3)),
                source_releases={k: round(v,4) for k,v in sorted(ends.items())})


def compare(calls, priority, packets, changes):
    amendments = [(a["job"], a["phase"], a["attempt"]) for a in changes]
    original = list(split(calls))
    baseline = schedule(calls, original, amendments)
    check(all(abs(x-y) < 1e-6 for key in calls for x,y in zip(baseline[key], calls[key])), "control mismatch")
    actual = metrics(calls)
    live = read(CONTROL/"timing.json")["comparison"]["S61"]
    check(actual["seconds"] == live["seconds"] and actual["call_seconds"] == live["summed_call_seconds"]
          and round(actual["no_active"],3) == live["no_active"] and actual["peak"] == 10, "live timing")
    touched = {(k, "triage" if p["overview"] else "source", 1, role, 1)
               for k,p in packets.items() for role in ("worker","reviewer")}
    check(touched <= calls.keys(), "missing first use")
    scenarios = {str(sec): metrics(schedule(calls, priority, amendments, touched, sec)) for sec in (0, 2, 5, 10)}
    held = metrics(schedule(calls, priority, amendments, hold_coverage=True))
    return dict(recorded=actual, extra_seconds_per_first_call=scenarios, original_coverage_floor=held,
                first_calls=sorted(touched), original_order=original, priority_order=priority,
                unchanged_merge_gates=read(CONTROL/"coordination.json")["seconds"],
                method="Keep the 323 initial calls with all same-job delays, amendment holds and original opening times. Change only the initial classification priority. All 82 subsequent calls, transition and restart move together. No savings credited to changed evidence. Additional time per affected first role is a sensitivity test.")
