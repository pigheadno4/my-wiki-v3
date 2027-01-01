"""Retain all S64 calls and model only bounded pre-review overlap."""
from collections import Counter, defaultdict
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
    check(len(calls) == 475 and prompts == control["prompts"], "call identity or coverage")
    return calls


def metrics(calls):
    marks = Counter()
    for a,b in calls.values():
        check(b > a >= 0, "call duration")
        marks[a] += 1
        marks[b] -= 1
    counts = Counter()
    previous, busy = 0, 0
    for when, delta in sorted(marks.items()):
        counts[busy] += when - previous
        busy += delta
        previous = when
    work = sum(b-a for a,b in calls.values())
    check(min(marks) == busy == 0 and min(counts) >= 0 and max(counts) <= 10
          and abs(sum(k*v for k,v in counts.items())-work) < 1e-6, "pool capacity")
    return dict(seconds=round(previous,6), pages_hour=round(360000/previous,4),
                work_seconds=round(work,6), calls=len(calls), average=round(work/previous,5),
                peak=max(counts), idle=round(counts[0],6), idle_pct=round(counts[0]*100/previous,4),
                one_or_two=round(counts[1]+counts[2],6),
                by_concurrency={str(k):round(v,6) for k,v in sorted(counts.items())})



def compare(events, calls, dependencies):
    """Translate the unchanged tail as a unit. No repricing, reordering or omitted calls."""
    t0 = events[0]["clock"]
    q = read(CONTROL/"coordination.json")["queue"]
    measured = read(CONTROL/"quality.json")["S64"]
    clock, roots = {}, []
    for row in q:
        k,n = row["group"],row["attempt"]
        key = f"{k}/merge/{n-1}"
        c = {field:stamp-t0 for field,stamp in row["clock"].items()}
        check(c["returned"]>=calls[k,"merge",n-1,"reviewer",1][1]
              and all(c[a]<=c[b] for a,b in zip(c,list(c)[1:]))
              and (c["dispatched"],c["released"])==calls[k,"merge",n,"reviewer",1], key)
        clock[key] = c
        if dependencies["returns"][key]["roots"]:
            roots.append(c["returned"])
    check(len(roots)==3 and len(q)==8 and clock.keys()==dependencies["returns"].keys(), "queue")
    first_wave = {key:v for key,v in calls.items() if key[1:3]==("merge",1)}
    cutoff = max(b for a,b in first_wave.values())
    tail = {key for key,(a,b) in calls.items() if a>=cutoff}
    frontier = min(calls[key][0] for key in tail)
    gap = frontier-cutoff
    check(len(first_wave)==42 and calls["S4259","source",2,"worker",1][0]==frontier
          and all(a>=frontier or b<=cutoff for a,b in calls.values())
          and round(gap,6)==max(g["seconds"] for g in read(CONTROL/"coordination.json")["gaps"]),
          "combined boundary")
    # Require all three reports before counting any overlap, even when some inputs
    # were already prepared. Leave non-overlappable waits in the measured trace.
    available = cutoff-max(roots)
    check(0<available<gap and not any(cutoff<t<frontier for c in clock.values() for t in c.values()),
          "unmodeled event in gap")
    radar = {("S4259","source"),("S4260","source"),("S4265","source")}
    def schedule(delta):
        check(0<=delta<=available,"overlap exceeds window")
        def move(t):
            return t-delta if t>=frontier else t
        translated = {key:(move(a),move(b)) for key,(a,b) in calls.items()}
        check(all(abs((b-a)-(translated[k][1]-translated[k][0]))<1e-8 for k,(a,b) in calls.items())
              and sorted(calls,key=calls.get)==sorted(translated,key=translated.get), "retained leases")
        m = metrics(translated)
        stamps = sorted(set(t for pair in translated.values() for t in pair if t>=cutoff))
        alone = 0
        for a,b in zip(stamps,stamps[1:]):
            live = [k for k,(x,y) in translated.items() if x<=a<y]
            if len(live)==1 and live[0][:2] in radar:
                alone += b-a
        verified = {k:round(move(c["verified"])-move(c["returned"]),6) for k,c in clock.items()}
        dispatch = [move(c["dispatched"])-move(c["verified"]) for c in clock.values()]
        return dict(**m, shifted_seconds=round(delta,6),remaining_gap=round(gap-delta,6),
                    combined_seconds=round(m["seconds"]-min(a for a,b in first_wave.values()),6),
                    radar_only=round(alone,6),to_verified=verified,
                    median_to_verified=round(median(verified.values()),6),
                    median_to_dispatch=round(median(dispatch),6))
    baseline = schedule(0)
    for key,field in [("seconds","seconds"),("idle","no_active"),("one_or_two","one_or_two"),
                      ("work_seconds","summed_call_seconds"),("peak","peak"),("calls","calls")]:
        check(abs(baseline[key]-measured[field])<.00051,key)
    check(measured["fallback_at"] is None and not measured["over_limit_admissions"],"pool")
    conditional = {name:schedule(available*f) for name,f in [("half_window",.5),("full_window",1)]}
    for m in conditional.values():
        check(all(m[field]==baseline[field] for field in ("work_seconds","peak","calls","radar_only",
                  "one_or_two","median_to_dispatch")) and
              abs(baseline["idle"]-m["idle"]-m["shifted_seconds"])<2e-6, "routing or work changed")
    workers = {}
    for n in (1,2):
        work = [calls[k,"source",n,"worker",1] for k in ("S4231","S4260")]
        workers[str(n)] = round(sum(b-a for a,b in work),6)
    return dict(observed=baseline, zero_credit_replay=schedule(0), scenarios=conditional,
                boundary=dict(last_source_report=max(roots), initial_merge_end=cutoff, next_dispatch=frontier,
                              available=available, tail_calls=len(tail)),
                legacy_worker_seconds=workers, model_calls_omitted=0, live_measurement=False)
