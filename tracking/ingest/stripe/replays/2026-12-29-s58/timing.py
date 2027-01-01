"""Use all S58 service intervals. Move only the nine corrected reviews."""
from collections import Counter
from datetime import datetime

from evidence import CONTROL, HERE, ROOT, check, digest, pin, read, sha
from stripe_merge_queue import ReadyReviews, fingerprint, revision


def replay_tickets(c, versions, findings):
    """Rebind returned versions, approved contributors, evidence and corrections."""
    extra = read(CONTROL.parent / "extra-review.json")
    check(extra["selection"] == c.manifest["selection_sha256"], "attempt scope")
    prior = CONTROL.parent / "S55"
    check(digest(prior / "manifest.json") == read(CONTROL / "scope.json")["source_manifests"]["S55"], "history")
    scope = {k: v["route-audit/approved.json"] for k, v in c.archive.items() if "route-audit/approved.json" in v}
    check(len(scope) == 7 and all(v["result"]["verdict"] == "pass" for v in scope.values()), "audit")
    rules = fingerprint(dict(control=c.manifest["rules"], updated={name: digest(ROOT / name) for name in
                        ("rules/psp/stripe.md", "scripts/stripe_decision_review.py", "scripts/stripe_merge_queue.py")}))
    routes = fingerprint([read(CONTROL / "routes.json"), read(CONTROL / "stage-check.json")])
    tickets = {}
    for prior_key, times in c.pins["prepared"].items():
        k, n = prior_key.split("/")
        prev, cur = c.packets[prior_key], c.packets[f"{k}/{int(n)+1}"]
        prefix = f"merge/{n}/"
        reason = c.archive[k][prefix + "reviewer/answer.json"]
        changes = c.archive[k][prefix + "follow-up.json"]
        check(reason["verdict"] == "changes_requested" and changes["earlier_review"] == pin(reason)
              and changes["updated"] == list(times) and prev["contributors"] == cur["contributors"]
              and prev["outputs"] != cur["outputs"], prior_key)
        old = prior / "reviews" / (k + ".json")
        spent = sum(s.startswith("merge/") and s.endswith("/reviewer/answer.json")
                    for s in read(old)) if old.is_file() else 0
        docs = {j: c.docs[j].raw_sha256 for j in cur["contributors"]}
        for path, ref in changes["evidence"].items():
            check(digest(ROOT / path) == ref["sha256"], path)
            lines = (ROOT / path).read_text().splitlines()
            check(all(1 <= i <= len(lines) for i in ref["positions"]), path + " lines")
            if "excerpt" in ref:
                check([lines[i-1] for i in ref["positions"]] == ref["excerpt"], path + " excerpt")
            docs[path] = ref["sha256"]
        next_key = f"{k}/{int(n)+1}"
        check(all(sha(v.encode()) == cur["outputs"][f] for f, v in versions[next_key].items()), k)
        check(all(pin(c.archive[j]["source/approved.json"]) == v for j, v in cur["contributors"].items()), k)
        params = dict(group=k, attempt=spent+int(n)+1, limit=4, expected=list(prev["contributors"]),
                      approved=cur["contributors"], outputs=cur["outputs"], previous=pin(reason),
                      baselines={f: c.plan[f]["before"] for f in cur["outputs"]},
                      evidence=docs, audits=fingerprint(scope), routes=routes, rules=rules, verified=True,
                      dispositions=fingerprint([prev["packet_sha256"], changes, cur["packet_sha256"],
                                                findings[prior_key], findings[next_key]]))
        tickets[prior_key] = params
    return tickets


def intervals(events):
    start, seen, calls, attempts = {}, set(), [], Counter()
    cap, peak, after, failures = 10, 0, 0, []
    for ev in events:
        key = tuple(ev[x] for x in ("job", "phase", "role", "attempt", "transport"))
        if ev["op"] == "dispatch":
            check(key not in start and len(start) < cap, key)
            start[key] = ev
            peak = max(peak, len(start))
            if cap == 8:
                after = max(after, len(start))
            attempts[ev["phase"]] += 1
        elif ev["op"] == "release":
            d = start.pop(key)
            check(ev["prompt"] == d["prompt"] and ev["clock"] > d["clock"], key)
            calls.append((d, ev["clock"]))
        elif ev["op"] in ("fallback", "capacity_reduction"):
            cap = 8
            failures.append(ev)
        elif ev["op"] == "result":
            check(ev["session"] not in seen and (key in start or ev.get("reconciled")), key)
            seen.add(ev["session"])
    check(not start and len(calls) == 234 and len(seen) == 230 and peak == 10 and after == 8, "calls")
    check(sum(e.get("reconciled", False) for e in events) == 2 and len(failures) == 6, "recovery")
    for e in failures:
        if e["reason"] == "deadline":
            repeat = [d for d, _ in calls if d["transport"] == 2 and d["prompt"] == e["prompt"]]
            check(len(repeat) == 1 and repeat[0]["clock"] >= e["clock"], "unpaired timeout")
    return calls


def summarize(ranges, cost=0):
    check(len(ranges) == 234, "dropped transport")
    times = sorted([(left, 1) for left, _ in ranges] + [(right, -1) for _, right in ranges])
    active = peak = 0
    total = 0
    previous = times[0][0]
    for clock, change in times:
        if active:
            total += clock - previous
        previous = clock
        active += change
        peak = max(peak, active)
    wall = round(previous - times[0][0], 3) + cost
    total = round(total, 3)
    check(not active and peak <= 10, "pool")
    return dict(seconds=round(wall, 3), pages_per_hour=round(360000 / wall, 2),
                any_call=round(total, 3), no_call=round(wall-total, 3),
                job_seconds=round(sum(r-l for l, r in ranges), 3), peak=peak,
                transports=len(ranges), incremental_local_charge=round(cost, 6))


class ReplayPool:
    """No local process or model. Simulate only the already reduced epoch."""
    def __init__(self):
        self.active = 0

    def try_acquire(self):
        if self.active >= 8:
            return None
        self.active += 1
        return self

    def close(self):
        self.active -= 1


def schedule(c, tickets, mode, extra_seconds=0):
    calls = intervals(c.events)
    # Activation of either optimization leaves the first 225 dispatches unchanged.
    fixed, originals = [], {}
    for d, release in calls:
        if d["phase"] == "merge" and d["attempt"] > 1:
            key = f'{d["job"]}/{d["attempt"]-1}'
            check(key not in originals, "unexpected corrected transport")
            originals[key] = (d, release)
        else:
            fixed.append((d["clock"], release))
    check(set(originals) == set(tickets) and len(fixed) == 225, "wrong scheduling scope")
    end_fixed = max(b for a, b in fixed)
    if mode == "recorded":
        metrics = summarize(fixed + [(d["clock"], end) for d, end in originals.values()])
        historical = read(CONTROL / "timing.json")
        for field, saved in (("seconds", "role_window_seconds"), ("no_call", "no_active_role_seconds"),
                             ("any_call", "any_role_active_seconds")):
            check(abs(metrics[field] - historical[saved]) < .002, "control timing " + field)
        return metrics
    check(mode in ("verified_batch", "individual"), mode)
    stamps = read(HERE / "validation-times.json")
    def last_edit(values):
        # Saved edits have whole-second precision. Use the end of that second.
        return max(datetime.fromisoformat(v).timestamp() for v in values.values()) + 1
    edited = {k: last_edit(values) for k, values in c.pins["prepared"].items()}
    due, elapsed = {}, {}
    for key, (d, release) in originals.items():
        wave = key.split("/")[1]
        last = max(t for k, t in edited.items() if k.endswith("/" + wave))
        verified = stamps[wave]["mtime"]
        check(last <= verified <= d["time"], key + " untrusted timestamps")
        # Convert the file timestamps with the offset of this same nearby dispatch.
        epoch = d["time"] - d["clock"]
        # Full observed final-edit to validation tail charged to each group.
        target = verified if mode == "verified_batch" else edited[key] + (verified - last)
        due[key] = target - epoch
        elapsed[key] = release - d["clock"]
        check(due[key] >= end_fixed, key + " overlaps fixed phase")
    for key in tickets:
        k, n = key.split("/")
        initial = [end for d, end in calls if d["job"] == k and d["phase"] == "merge" and d["attempt"] == int(n)]
        check(initial and max(initial) < due[key], "eligibility " + key)
    queue = ReadyReviews()
    pool = ReplayPool()
    slots = {}
    issued = {}
    done = {}
    trace = {}
    future = set(tickets)
    def current(group):
        return revision(**tickets[issued[group]])
    now = end_fixed
    while future or slots or queue.pending:
        available = {k for k in future if k.endswith("/1") or k.split("/")[0] + "/1" in done}
        now = max(now, min([due[k] for k in available] + [entry[0] for entry in slots.values()]))
        for key, (end, item, lease) in list(slots.items()):
            if end <= now:
                lease.close()
                check(queue.finish(item, current), "dependency drift")
                done[key] = end
                del slots[key]
        for key in sorted(available, key=lambda k: (due[k], k)):
            if due[key] <= now:
                item = revision(**tickets[key])
                future.remove(key)
                issued[item.group] = key
                queue.submit(item)
        while ticket := queue.take(pool, current):
            item, lease = ticket
            key = issued[item.group]
            start = max(now, due[key])
            if key.endswith("/2"):
                check(done[item.group + "/1"] <= start, "out of order")
            end = start + elapsed[key]
            slots[key] = (end, item, lease)
            historical = originals[key][0]["clock"]
            trace[key] = dict(revision=item.key, cumulative_attempt=item.attempt,
                              start_seconds=round(start-c.events[0]["clock"], 3),
                              earlier_seconds=round(historical-start, 3), duration=round(elapsed[key], 3))
            fixed.append((start, end))
    check(len(done) == 9 and pool.active == 0, "incomplete dispatch")
    return dict(**summarize(fixed, extra_seconds), corrected_reviews=trace)
