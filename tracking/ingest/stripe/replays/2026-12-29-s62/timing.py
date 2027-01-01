"""Replay the original source reservations and move only independent chains into free slots."""
from collections import Counter, defaultdict
from heapq import heappush, heappop
from statistics import median
from capture import CONTROL, check, pin, read

from stripe_draft_preflight import available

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
    check(len(calls) == 400 and prompts == control["prompts"], "call identity or coverage")
    return calls


def divide(calls, jobs, records):
    # After the original source queue drained, the coordinator restarted
    # the two placement reviews together. Move the entire tail as a block.
    placement = [calls[k, "source", r["source/before-placement-approval.json"]["attempt"]+1,
                       "worker", 1][0] for k, r in records.items() if "source/before-placement-approval.json" in r]
    boundary = min(placement)
    routing, chains, tail = {}, defaultdict(list), {}
    for key, (a,b) in sorted(calls.items(), key=lambda x: x[1][0]):
        job, phase, *_ = key
        if a >= boundary:
            tail[key] = a,b
        elif phase in ("coverage", "triage") or (phase == "route-audit" and
                                                 "source/approved.json" not in records[job]):
            routing[key] = a,b
        else:
            chains[jobs[job]["source_target"]].append(key)
    check((len(routing), len(chains), len(tail)) == (180,65,39), "phase coverage")
    for owner, chain in chains.items():
        expected = [k for k,j in jobs.items() if j["source_target"] == owner and
                    "source/approved.json" in records[k]]
        check(list(dict.fromkeys(t[0] for t in chain)) == expected, "owner order " + owner)
        check(all(calls[a][1] <= calls[b][0] for a,b in zip(chain, chain[1:])), "double booking")
    return routing, chains, tail


def schedule(calls, jobs, records, windows, *, early_limit=10, delay=0, penalties=None):
    """Reserve whole source paths, including their internal waits.

    Protect one slot per unfinished classification chain, including any
    coverage recheck and the fixed raw audit. Only release capacity on its
    verified end event. No expected duration is used to choose the next job.
    """
    routing, chains, tail = divide(calls, jobs, records)
    penalties = penalties or {}
    eligible = [p for p,c in chains.items() if all(
        k[0] in windows and not windows[k[0]].reasons for k in c)]
    ready = {}
    for key,(a,b) in routing.items():
        ready[key[0]] = max(ready.get(key[0], 0), b)
    check(len(ready) == 68, "routing coverage")
    # Slot releases conservatively protect the two pending factual audits.
    slots = sorted(ready.values())[-10:]
    check(max(a for a,_ in routing.values()) <= slots[-1], "open routing")
    gate = min(calls[c[0]][0] for c in chains.values())
    check(gate > max(slots), "source gate")
    # Recover only the measured coordinator latency of each opening.
    control, offsets = [gate]*10, []
    for c in chains.values():
        lag = calls[c[0]][0] - heappop(control)
        check(lag >= 0, "negative opening delay")
        offsets.append(lag)
        heappush(control, calls[c[-1]][1])
    scheduled, starts = dict(routing), {}
    pending = list(chains)
    free = sorted(t+delay for t in slots[:min(early_limit, 8)])
    free += [gate]*(10-len(free))
    free.sort()
    for i,wait in enumerate(offsets):
        slot = heappop(free)
        candidate = next((p for p in pending if p in eligible), None)
        if slot + wait < gate and candidate is not None:
            p = candidate
        else:
            p = pending[0]
            slot = max(gate, slot)
        pending.remove(p)
        c = chains[p]
        start = slot+wait
        starts[p] = start
        diff = start-calls[c[0]][0]
        for key in c:
            a,b = calls[key]
            check(key not in scheduled, "duplicate")
            scheduled[key] = a+diff, b+diff+penalties.get(key,0)
            diff += penalties.get(key,0)
        heappush(free, scheduled[c[-1]][1])
    # Preserve all late corrections, checks, idle gaps and merge dependencies.
    shift = max(free)-max(control)
    for key,(a,b) in tail.items():
        scheduled[key] = a+shift,b+shift
    check(scheduled.keys()==calls.keys() and all(
        abs(b-a-(calls[key][1]-calls[key][0])-penalties.get(key,0))<1e-6
        for key,(a,b) in scheduled.items()), "work changed")
    openings = {chains[p][0][0]:round(t,5) for p,t in starts.items() if t < gate}
    check(all(p in eligible or t >= gate for p,t in starts.items()), "unverified early work")
    # Verify every early worker against the same live preconditions. Count
    # the calls active at its start, not only early drafts. A later job on
    # the same path needs the approved previous source version.
    for key, (a, b) in scheduled.items():
        k, phase, attempt, role, _ = key
        if a >= gate or (phase,attempt,role)!=("source",1,"worker"):
            continue
        window = windows[k]
        active = {j for j,(u,v) in scheduled.items() if u <= a < v and j != key}
        approved = {j for j in window.previous if scheduled[
            j,"source",records[j]["source/approved.json"]["attempt"],"reviewer",1][1] <= a}
        reserved = {jobs[t[0]]["source_target"] for t in active if t[1]=="source"}
        check(available(window, windows[k], approved=approved, reserved=reserved, hold=False,
                        expansion=False, urgent=False, active=len(active), limit=10), k+" early eligibility")
    return scheduled, openings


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
    handoff = [a - calls[k,"source",n,"worker",1][1]
               for (k,phase,n,role,_),(a,b) in calls.items() if phase == "source" and role == "reviewer"]
    check(len(handoff)==95 and min(handoff)>=0, "review predecessor")
    merge = min(a for k,(a,b) in calls.items() if k[1]=="merge")
    initial = max(b for a,b in calls.values() if b < merge)
    route = max(b for k,(a,b) in calls.items() if k[1] in ("triage","coverage"))
    first = min(a for k,(a,b) in calls.items() if k[1]=="source")
    summed = sum(b-a for a,b in calls.values())
    source_starts = {k:a for (k,group,n,role,_),(a,b) in calls.items()
                     if (group,n,role)==("source",1,"worker")}
    concurrent = 0
    previous = 0
    counts = Counter()
    for t,step,label in sorted((t,step,"source" if key[1]=="source" else "classification")
                               for key,(a,b) in calls.items() if key[1] in ("source","triage","coverage")
                               for t,step in [(a,1),(b,-1)]):
        if counts["source"] and counts["classification"]:
            concurrent += t-previous
        counts[label] += step
        previous = t
    return dict(seconds=round(last,3), pages_per_hour=round(360000/last,2), peak=peak, calls=len(calls),
                call_seconds=round(summed,3), mean_active=round(summed/last,4), no_active=round(times[0],4),
                one_or_two=round(times[1]+times[2],4), handoff_median=round(median(handoff),4),
                handoff_p90=round(sorted(handoff)[85],4), initial_phase=round(initial,4),
                first_source=round(first,4), last_classification=round(route,4),
                simultaneous_source_and_classification=round(concurrent,4),
                drafts_before_last_classification=[k for k,a in sorted(source_starts.items(),key=lambda row:row[1]) if a<route],
                overlap_window=round(max(0,route-first),4), merge_phase=round(last-merge,4),
                seconds_by_active_count={str(n):round(times[n],4) for n in range(11)})


def compare(calls,jobs,records,windows):
    args = calls,jobs,records,windows
    baseline,_ = schedule(*args,early_limit=0)
    check(all(abs(a-b)<1e-6 for key in calls for a,b in zip(calls[key],baseline[key])), "control mismatch")
    live = read(CONTROL/"timing.json")["comparison"]["S62"]
    original = metrics(calls)
    check(original["seconds"]==live["seconds"] and original["call_seconds"]==live["summed_call_seconds"]
          and original["no_active"] == read(CONTROL/"timing.json")["occupancy"]["S62"]["seconds_by_simultaneous_calls"]["0"]
          and abs(original["no_active"]-live["no_active"]) < 0.001 and original["peak"]==10, "live timing")
    results, calendar = {}, {}
    for label, params in (("spare",{}),("two",dict(early_limit=2)),("four",dict(early_limit=4)),
                          ("late",dict(delay=10)),("extra_checks",dict(penalties={
                              t:1 for t in calls if t[1]=="source" and t[2]==1 and t[0] in windows
                              and not windows[t[0]].reasons}))):
        s,opens=schedule(*args,**params)
        results[label]=dict(metrics(s),early=opens)
        if label=="spare":
            calendar={"/".join(map(str,t)):[*calls[t],*s[t]] for t in calls}
    return dict(recorded=original, estimates=results,
                calendar_fields=["actual start","actual end","projected start","projected end"],
                calendar=calendar, later_gates=read(CONTROL/"coordination.json")["seconds"])
