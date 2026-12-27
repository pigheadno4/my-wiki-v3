"""Read-only verification and timing for the 49-page S44 selector pilot."""
from collections import Counter
from copy import deepcopy
import heapq
import json
import math
from pathlib import Path
import statistics

from selector_orders import compact, prompt
from selector_replay import (CONTROL, ROOT, RUN, assemble, caption, digest, load, orders,
                             pin, quotes, require, valid_parent)


def check_answer(o, r):
    k = o["job_id"]
    require(all(o[field] == r[field] for field in ("job_id", "canonical_url", "raw_path",
                                                     "raw_sha256", "variants")), k + " evidence")
    require(valid_parent(o, r["target"]) and r["disposition"] == "raw_reference" and
            r["needs_summary"] is False and r["concept"] == o["parents"][r["target"]]["topic"],
            k + " route")
    require(r["complete_lines"] == [1, o["raw_lines"]] and
            r["quotes"] == quotes(o["raw"], [q["location"] for q in r["quotes"]]), k + " quotes")
    require(r["navigation_caption"] == caption(o) and o["raw"].splitlines()[6].rstrip(".")
            in r["navigation_caption"], k + " caption")
    require("L5–7" in r["q1"] and "L9–11" in r["q1"] and "unverified" in r["q1"]
            and r["target"] in r["q2"] and "navigation only" in r["q2"]
            and "no implementation change or removal" in r["q2"], k + " qualifications")
    for v in o["variants"]:
        q = v["url"].split("?")[1]
        require(f"{v['label']} (?{q}, {v['inventory']}, L{v['line']})" in r["q1"]
                and f"- [{v['label']}]({v['fetch_url']})" == o["raw"].splitlines()[v["line"]-1]
                and v["inventory"] == "collection gap", k + " variant")


def duration_summary(spans):
    active = peak = 0
    busy = 0.
    points = sorted([(a, 1) for a, _ in spans] + [(b, -1) for _, b in spans])
    last = points[0][0]
    for t, change in points:
        if active:
            busy += t - last
        last = t
        active += change
        peak = max(peak, active)
        require(0 <= active <= 10, "Concurrency or duration")
    total = sum(b - a for a, b in spans)
    wall = points[-1][0] - points[0][0]
    return dict(call_seconds=round(total, 3), span_seconds=round(wall, 3),
                busy_seconds=round(busy, 3), peak=peak, mean_slots=round(total / wall, 3))


def scheduled(order, times):
    slots = [0.] * 10
    for k in order:
        heapq.heapreplace(slots, slots[0] + times[k])
    return round(max(slots), 3)


def timeline(folder, cohort):
    log = [json.loads(s) for s in (folder / "events.jsonl").read_text().splitlines()]
    spans, active = [], {}
    for e in log:
        k = e.get("job")
        if k not in cohort or e.get("kind") not in ("triage", "triage-review"):
            continue
        if e["op"] == "dispatch":
            require(k not in active, "Overlapping calls on " + k)
            active[k] = e
        if e["op"] in ("returned", "timeout", "call_error"):
            start = active.pop(k)
            require(start["kind"] == e["kind"] and start["time"] <= e["time"], k)
            spans.append((start, e))
    require(not active, "Unclosed role")
    return spans


def recorded_hash(obj):
    return digest((json.dumps(obj, indent=2, ensure_ascii=False) + "\n").encode())


def check_call(item, sessions, job, role, m, text=None):
    c = item["call"]
    require(c["session_sha256"] not in sessions and c["job"] == job and c["kind"] == role
            and c["model"] == m["config"]["model"] and c["effort"] == m["config"][
                "worker_effort" if role == "triage" else "independent_review_effort"]
            and c["answer_sha256"] == recorded_hash(item["result"]), job + " call")
    if text is not None:
        require(c["prompt_sha256"] == digest(text.encode()) and
                c["bytes"] == len(text.encode()), job + " order")
    sessions.add(c["session_sha256"])


def stats(folder, items, m, sessions):
    original = folder == CONTROL
    spans = timeline(folder, items)
    events = {d["time"]: (d, e) for d, e in spans if e["op"] == "returned"}
    by_job = Counter()
    by_role = Counter()
    for d, e in spans:
        by_job[d["job"]] += e["time"] - d["time"]
        by_role[d["kind"]] += e["time"] - d["time"]
    usage, inputs = Counter(), 0
    first = located = reviews = 0
    accepted = {}
    for k, o in items.items():
        record = load(folder / "attempts" / (k + ".json"))
        require(record["job_id"] == k if not original else record["order"]["job_id"] == k, k)
        n = record["accepted"]
        require(1 <= n <= 3, "Attempt budget")
        first += n == 1
        issues = None
        for a in range(1, n+1):
            x = record["attempts"][str(a)]
            for role in ["worker", "reviewer"]:
                if role not in x:
                    require(a < n and role == "reviewer" and x["failure"], "Missing review")
                    issues = [x["failure"]]
                    continue
                text = None if original else prompt(o, a, role, x.get("receipt"), issues)
                kind = "triage" if role == "worker" else "triage-review"
                check_call(x[role], sessions, k, kind, m, text)
                c = x[role]["call"]
                d, e = events.pop(c["start"])
                require(d["job"] == k and d["kind"] == kind and
                        e["answer_sha256"] == c["answer_sha256"], k + " event")
                inputs += c["bytes"]
                usage.update(c["usage"])
            if "reviewer" in x:
                v = x["reviewer"]["result"]
                issues = v["required_changes"]
                require(v["job_id"] == k and v["attempt"] == a and v["review_scope"] == "full"
                        and x["reviewer"]["call"]["start"] >= x["worker"]["call"]["end"], k)
                reviews += 1
                if a == n:
                    require(v["verdict"] == "approved" and not issues, k + " unapproved")
        r = x["receipt"]
        if not original:
            require(r == assemble(o, x["worker"]["result"], n), k + " modified answer")
            check_answer(o, r)
        else:
            require(r["raw_sha256"] == o["raw_sha256"] and r["canonical_url"] == o["canonical_url"]
                    and all(q["text"] in o["raw"].splitlines()[q["line"]-1] for q in x["grounding"]),
                    "Historical evidence " + k)
        located += len(r["quotes"])
        accepted[k] = r
    require(not events, "Unaccounted model calls")
    times = sorted(by_job.values())
    data = duration_summary([(d["time"], e["time"]) for d, e in spans])
    data.update(calls=len(spans), retries=len(spans)-2*len(items),
                worker_seconds=round(by_role["triage"], 3),
                reviewer_seconds=round(by_role["triage-review"], 3),
                mean_seconds=round(statistics.mean(times), 3),
                median_seconds=round(statistics.median(times), 3),
                p90_seconds=round(times[math.ceil(.9 * len(times))-1], 3),
                serial_work_ten_slot_estimate=scheduled(m["order"], by_job),
                full_reviews=reviews, approved_first_pass=first, located_quotes=located,
                prompt_bytes=inputs, usage=dict(usage))
    return data, accepted, by_job


def mutations(o, r):
    """Apply one fault at a time without changing any file or consulting a final page hash."""
    detected = Counter()

    def probe(name, candidate):
        try:
            check_answer(o, candidate)
        except ValueError:
            detected[name] += 1
        else:
            raise AssertionError("Missed " + name + " in " + o["job_id"])

    for name, value in (("target", "source-stripe-apps"), ("concept", "stripe"),
                        ("navigation_caption", "see details"), ("needs_summary", True),
                        ("variants", r["variants"][::-1]), ("q1", ""), ("q2", "")):
        probe(name, dict(r, **{name: value}))
    for i, v in enumerate(r["variants"]):
        for name, bad in (("label", "unknown"), ("url", v["url"] + "&changed=yes"),
                          ("inventory", "captured"), ("fetch_url", v["url"]), ("line", 1)):
            changed = deepcopy(r)
            changed["variants"][i][name] = bad
            probe("variant_" + name, changed)
    return detected


def compare():
    m = load(RUN / "manifest.json")
    items = orders()
    require(all(pin(ROOT / f) == h for key in ("rule_pins", "control_inputs")
                for f, h in m[key].items()), "Policy or evidence changed")
    require(pin(CONTROL / "manifest.json") == m["original_sha256"], "Cohort changed")
    require(len(m["order"]) == 49 and set(m["order"]) == set(items) and
            [x["job_id"] for x in m["jobs"]] == list(items), "Missing job")
    for row in m["jobs"]:
        require(digest(compact(items[row["job_id"]]).encode()) == row["order_sha256"],
                row["job_id"])
    sessions = set()
    old, control, baseline = stats(CONTROL, items, m, sessions)
    new, accepted, replay = stats(RUN, items, m, sessions)
    require(old["call_seconds"] == load(CONTROL / "preflight-results.json")[
        "time_by_group"]["selectors"]["total_call_seconds"], "Control timing drift")
    routes = {e["job_id"]: e for e in load(CONTROL / "routing.approved.json")["entries"]}
    pairs, variants, tests = [], set(), Counter()
    for k, o in items.items():
        c, r = control[k], accepted[k]
        require(all(c[field] == r[field] for field in ("target", "concept", "needs_summary",
                "disposition", "canonical_url", "raw_path", "raw_sha256")), k + " control mismatch")
        row = routes[k]
        require(row["selector"] and row["target"] == "wiki/sources/" + r["target"] + ".md" and
                row["concept"] == "wiki/concepts/" + r["concept"] + ".md" and
                row["approved_disposition"] == r["disposition"] and
                row["reviewed_order_sha256"] == pin(CONTROL / "attempts" / (k + ".json")),
                k + " approved routing")
        parent = routes[r["target"].removeprefix("source-")]
        require(parent["target"] == row["target"] and parent["approved_disposition"] == "source_required"
                and parent["raw_sha256"] == o["parents"][r["target"]]["raw_sha256"], k + " parent")
        require(row["variant_labels"] == c["variant_labels"] == [
            {field: v[field] for field in ("label", "url", "inventory")} for v in r["variants"]],
                k + " variant order")
        require(row["variant_gaps"] == [v["url"] for v in r["variants"]], k + " capture status")
        variants.update(row["variant_gaps"])
        tests.update(mutations(o, r))
        pairs.append(dict(job_id=k, canonical_url=o["canonical_url"], raw_sha256=o["raw_sha256"],
                          control_seconds=round(baseline[k], 3), replay_seconds=round(replay[k], 3),
                          delta_seconds=round(replay[k] - baseline[k], 3), owner=r["target"],
                          decision=r["disposition"], concept=r["concept"], scope_flags=o["scope_flags"],
                          variant_count=len(r["variants"]), accepted_attempt=r["attempt"],
                          worker_review_sha256=pin(RUN / "attempts" / (k + ".json"))))
    require(len(variants) == 104, "Variant coverage")
    audit_ids = {p.stem for p in (RUN / "audits").glob("*.json")}
    require(audit_ids == set(m["audit_job_ids"]) or audit_ids == set(items), "Audit sample")
    for k in sorted(audit_ids):
        r = accepted[k]
        x = load(RUN / "audits" / (k + ".json"))
        check_call(x, sessions, k, "triage-audit", m, prompt(items[k], r["attempt"], "auditor", r))
        require(x["result"]["verdict"] == "pass" and
                1 <= x["result"]["line"] <= items[k]["raw_lines"], "Audit " + k)
    log = [json.loads(s) for s in (RUN / "events.jsonl").read_text().splitlines()]
    stages = {x["op"]: x["time"] for x in log}
    require(stages["classification_end"] <= stages["audit_start"], "Audit order")
    limit, active, peak = 10, 0, 0
    for x in sorted(log, key=lambda e: e["time"]):
        if x["op"] == "dispatch":
            active += 1
            peak = max(active, peak)
            require(active <= limit, "Active cap")
        elif x["op"] in ("timeout", "returned", "call_error"):
            active -= 1
        elif x["op"] == "backoff":
            limit = 8
    require(active == 0 and len([e for e in log if e["op"] == "dispatch"]) ==
            new["calls"] + len(audit_ids), "Incomplete timing coverage")
    deltas = [replay[k] - baseline[k] for k in items]
    return dict(control=old, lighter=new, comparison=dict(approved=len(items), decisions_equal=len(items),
        owners_equal=len(items), topics_equal=len(items), ordered_missing_variants=len(variants),
        first_pass_differences=sum(accepted[k]["attempt"] != control[k]["attempt"] for k in items),
        faster=sum(t < 0 for t in deltas), slower=sum(t > 0 for t in deltas),
        median_delta_seconds=round(statistics.median(deltas), 3), detected=dict(tests),
        audit_count=len(audit_ids), peak=peak, fallback=limit == 8,
        observed_classification_seconds=round(stages["classification_end"]-stages["classification_start"], 3),
        observed_audit_seconds=round(stages["audit_end"]-stages["audit_start"], 3)),
        pairs=pairs)

