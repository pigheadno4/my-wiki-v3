"""Replay the original source reservations and move only independent chains into free slots."""
from collections import Counter, defaultdict
from capture import CONTROL, check, pin, read

from stripe_section_review import ready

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
    check(len(calls) == 398 and prompts == control["prompts"], "call identity or coverage")
    return calls


def read_clock(offset,calls):
    import json
    starts, ends = {}, {}
    for line in (CONTROL/"draft-clock.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row["action"].endswith("-admission"):
            check(row["job"] not in starts, "duplicate admission")
            starts[row["job"]] = row["clock"] - offset
        elif row["action"] == "path-release":
            check(row["job"] not in ends and row["approved"] == (row["job"] not in {"S3009","S2730"}),
                  "unexpected path release")
            ends[row["job"]] = row["clock"] - offset
    check(starts.keys() == ends.keys() and len(starts) == 98, "reservation coverage")
    # These two original reservations closed on hold. Keep their later
    # recovered attempts and targeted audit in the fixed prefix.
    boundary = min(a for (_,p,*_), (a,b) in calls.items() if p == "merge")
    for k in ("S3009","S2730"):
        release = max(b for (job,p,*_), (a,b) in calls.items() if job==k and a < boundary)
        check(release > ends[k], k+" missing recovery")
        ends[k] = release
    return starts, ends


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


def project(calls, starts, ends, plan, width, limit=10):
    """Only move unstarted chapters after every other destination has been admitted.

    Keep actual durations and coordinator gaps within each reservation, including
    the lag between the preceding release and the next admission. Keep the full
    wait before combined review, and shift every later call by one common offset.
    """
    starts, ends = starts.copy(), ends.copy()
    boundary = min(a for (_,phase,*_), (a,b) in calls.items() if phase == "merge")
    split = max(a for k,a in starts.items() if k not in plan.order)
    before = {key:(a,b) for key,(a,b) in calls.items() if a < boundary}
    first_end = max(b for a,b in before.values())
    check(split > max(b for (_,p,*_),(_,b) in before.items() if p in {"coverage","triage"})
          and split < first_end < boundary, "phase boundary")
    fixed = {k for k in starts if starts[k] <= split}
    pending = [k for k in plan.order if k not in fixed]
    check(pending == ["S2811","S2818","S2819","S2824","S2825"], "tail")
    check(all(ends[k] <= starts[j] for k,j in zip(plan.order,plan.order[1:])), "serial control")
    lag = {k: starts[k]-ends[plan.order[plan.order.index(k)-1]] for k in pending}
    scheduled = {}
    now = split
    while pending:
        completed = {k for k in fixed if ends[k] <= now}
        active = fixed - completed
        count = len(active & set(plan.order))
        eligible = [k for k in pending if count < width and
                    ready(plan,plan,k,completed=completed,reserved=active,hold=False,
                          expanded=False,urgent=False,active=len(active),limit=limit)]
        if not eligible:
            check(active, "unsatisfied or circular dependency")
            now = min(ends[k] for k in active)
            continue
        k = eligible[0]
        a = now + lag[k]
        delta = a - starts[k]
        scheduled[k] = dict(original=round(starts[k],6), proposed=round(a,6),
                            slot=len(active)+1, owner_slot=count+1,
                            prerequisites={p:round(ends[p],6) for p in plan.requires(k)},
                            offset=delta)
        starts[k] = a
        ends[k] += delta
        fixed.add(k)
        pending.remove(k)
        now = a
    moved = {}
    for key,(a,b) in before.items():
        k = key[0]
        d = scheduled.get(k,{}).get("offset",0)
        moved[key] = (a+d,b+d)
        if k in scheduled:
            check(starts[k] <= a+d < b+d <= ends[k], "reservation overrun")
    saved = first_end - max(b for a,b in moved.values())
    other_end = max(b for key,(a,b) in before.items() if key[0] not in plan.order)
    exclusive = first_end-saved-other_end
    check(exclusive >= 0,"exclusive tail")
    for key,(a,b) in calls.items():
        if key not in before:
            moved[key] = (a-saved,b-saved)
    check(calls.keys() == moved.keys() and all(abs((b-a)-(moved[key][1]-moved[key][0])) < 1e-6
          for key,(a,b) in calls.items()), "call identity and duration")
    if width == 1 and limit == 10:
        check(all(abs(a-moved[key][0]) < 1e-6 for key,(a,b) in calls.items()), "serial reconstruction")
    for step in scheduled.values():
        step["offset"] = round(step["offset"],6)
    return dict(exclusive=round(exclusive,6), owner_cap=width, shared_limit_after_split=limit, after=round(split,6),
                scheduled=scheduled, saved=round(saved,6), source_end=round(first_end-saved,6),
                transition=round(boundary-first_end,6), combined=round(max(b for a,b in calls.values())-boundary,6),
                **metrics(moved))


def compare(events,records,control,plan):
    calls = trace(events, records, control)
    baseline = metrics(calls)
    live = read(CONTROL/"timing.json")
    check(round(baseline["seconds"],3)==live["role_window_seconds"]
          and abs(baseline["idle"]-live["no_active_role_seconds"]) < .001
          and baseline["peak"] == 10 and not live["timeout_recovery"]
          and live["occupancy"]["S63"]["fallback_at"] is None, "observed run")
    starts,ends = read_clock(events[0]["clock"],calls)
    results = {str(n):project(calls,starts,ends,plan,n) for n in range(1,6)}
    check(all(results["1"][k]==v for k,v in baseline.items()), "control match")
    chosen = min(results,key=lambda i: (results[i]["seconds"],int(i)))
    check(all(r["calls"] == 398 and r["work_seconds"] == baseline["work_seconds"]
              for r in results.values()),"work conservation")
    return dict(control=baseline, variants=results, fastest_smallest=chosen,
                drain_to_eight_at_split=project(calls,starts,ends,plan,int(chosen),8))
