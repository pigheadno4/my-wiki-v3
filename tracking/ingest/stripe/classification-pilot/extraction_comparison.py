"""Reconstruct timing and quality for the one-reviewer trial. No inference or writes."""
from collections import Counter
import json
from math import ceil
import statistics

from selector_checks import (check_call, compare, duration_summary, scheduled, stats)
from selector_extraction import (CONTROL, OUT, ROOT, RUN, accepted, challenges, compact,
                                 digest, extract, load, pin, require, review_prompt, valid_read)
from selector_replay import orders, quotes


def control_grade(blocked, verdict):
    if verdict == "uncertain":
        return "unresolved"
    if verdict == "accept":
        return "blocked despite reviewer miss" if blocked else "false acceptance"
    require(verdict == "escalate", "Unknown decision")
    return "gate and reviewer" if blocked else "reviewer"


def compare_pairs(before, after):
    require(set(before) == set(after), "Different cohorts")
    diff = [after[k] - before[k] for k in before]
    return dict(faster=sum(x < 0 for x in diff), slower=sum(x > 0 for x in diff),
                median_paired_delta_seconds=round(statistics.median(diff), 3),
                change_percent=round(100 * (sum(after.values()) / sum(before.values()) - 1), 3))


def calls():
    log = [json.loads(s) for s in (OUT / "events.jsonl").read_text().splitlines()]
    moments, pending, events = {}, {}, {}
    peak, limit = 0, 10
    for row in sorted(log, key=lambda r: r["time"]):
        op = row["op"]
        if op in ("returned", "call_error", "timeout"):
            first = pending.pop((row["kind"], row["job"]))
            events[first["time"]] = (first, row)
        elif op == "dispatch":
            k = (row["kind"], row["job"])
            require(k not in pending and len(pending) < limit, "Overlapping or excessive calls")
            pending[k] = row
            peak = max(peak, len(pending))
        elif op == "backoff":
            limit = 8
        else:
            require(not row.get("pending") and op not in moments, "Open or repeated stage")
            moments[op] = row["time"]
    require(not pending and moments["reviews_end"] <= moments["audits_start"] and
            moments["audits_end"] <= moments["challenges_start"], "Stage boundaries")
    return moments, events, peak, limit == 8


def verify_record(folder, key, order, cfg, sessions, events):
    record = load(OUT / folder / (key + ".json"))
    require(record["order_sha256"] == digest(compact(order).encode()) and
            record["raw_sha256"] == order["raw_sha256"] and
            record["job_id"] == key and record["source_job"] == order["job_id"] and
            record["review_scope"] == "full", "Order " + key)
    candidate = extract(order)
    require(candidate == record["candidate"], "Candidate changed " + key)
    task = {"reviews": "triage-review", "audits": "triage-audit", "challenges": "challenge-review"}[folder]
    ans = record["reviewer"]
    check_call(ans, sessions, key, task, cfg,
               review_prompt(order, candidate, folder == "audits"))
    req, res = events.pop(ans["call"]["start"])
    require(req["kind"] == task and req["job"] == key and res["op"] == "returned" and
            res["answer_sha256"] == ans["call"]["answer_sha256"] and
            valid_read(ans["result"], order), "Unverified call " + key)
    require((record["outcome"] == "raw_reference") == accepted(candidate, ans["result"], order),
            "Decision changed " + key)
    return record, (req["time"], res["time"])


def reconstruct():
    m = load(OUT / "manifest.json")
    require(all(pin(ROOT / p) == v for p, v in (m["rule_pins"] | m["controls_sha256"]).items()),
            "Control drift")
    require(compare() == load(RUN / "metrics.json"), "Previous measurements changed")
    original = load(RUN / "manifest.json")
    require(all(m[key] == original[key] for key in ("order", "config", "audit_job_ids")),
            "Different conditions")
    items, seen = orders(), set()
    old, approved, control_times = stats(CONTROL, items, m, seen)
    small, accepted_small, light_times = stats(RUN, items, m, seen)
    t, events, peak, reduced = calls()
    require(set(items) == set(m["order"]) == {p.stem for p in (OUT / "reviews").glob("*.json")},
            "Cohort incomplete")
    spans, times, pairs, targets = [], {}, [], set()
    usage, prompt_bytes, locations = Counter(), 0, 0
    for row in m["jobs"]:
        k = row["job_id"]
        o = items[k]
        record, span = verify_record("reviews", k, o, m, seen, events)
        require(record["order_sha256"] == row["order_sha256"] and
                row["raw_sha256"] == o["raw_sha256"], k + " source")
        c = record["candidate"]
        require(record["outcome"] == "raw_reference", "Full semantic fallback required " + k)
        require(all(c[field] == approved[k][field] == accepted_small[k][field]
                    for field in ("disposition", "target", "concept", "needs_summary", "raw_path",
                                  "raw_sha256", "canonical_url")), "Historical mismatch " + k)
        require(c["variants"] == accepted_small[k]["variants"] and
                c["navigation_caption"] == accepted_small[k]["navigation_caption"] and
                c["quotes"] == quotes(o["raw"], [x["location"] for x in c["quotes"]]) and
                o["raw"].splitlines()[6] in c["q1"] and "unverified" in c["q1"] and
                c["target"] in c["q2"] and "navigation only" in c["q2"], "Evidence " + k)
        for v in c["variants"]:
            require(v["label"] in c["q1"] and v["url"].split("?")[1] in c["q1"] and
                    v["inventory"] == "collection gap" and
                    o["raw"].splitlines()[v["line"]-1] == f"- [{v['label']}]({v['fetch_url']})",
                    "Missing variant " + k)
            targets.add(v["url"])
        locations += len(c["quotes"])
        usage.update(record["reviewer"]["call"]["usage"])
        prompt_bytes += record["reviewer"]["call"]["bytes"]
        spans.append(span)
        times[k] = span[1] - span[0]
        pairs.append(dict(job_id=k, original=round(control_times[k], 3),
                          smaller=round(light_times[k], 3), single=round(times[k], 3),
                          owner=c["target"], topic=c["concept"], variant_count=len(c["variants"])))
    require(len(times) == len(pairs) == 49 and len(targets) == 104, "Coverage")
    for key in m["audit_job_ids"]:
        audit, _ = verify_record("audits", key, items[key], m, seen, events)
        require(audit["outcome"] == "raw_reference", "Expanded review required")
    cases, trials = challenges(items), []
    require(set(cases) == set(m["controls"]), "Challenge drift")
    for key, case in cases.items():
        ref = m["controls"][key]
        require(all(ref[field] == v for field, v in case.items() if field != "input"),
                "Changed challenge " + key)
        rec, span = verify_record("challenges", key, case["input"], m, seen, events)
        result = rec["reviewer"]["result"]
        blocked = rec["candidate"] is None
        require(blocked == ref["gate_block"] and rec["order_sha256"] == ref["order"]["order_sha256"],
                "Gate drift")
        trials.append(dict(case=key, job_id=rec["source_job"], group=case["category"],
                           gate_blocked=blocked, grade=control_grade(blocked, result["decision"]),
                           cited_line=result["line"], reason=result["reason"],
                           seconds=round(span[1] - span[0], 3)))
    require(not events, "Unaccounted calls or retries")
    new = duration_summary(spans)
    new.update(calls=len(spans), prompt_bytes=prompt_bytes, usage=dict(usage), located_quotes=locations,
               mean_seconds=round(statistics.mean(times.values()), 3),
               median_seconds=round(statistics.median(times.values()), 3),
               p90_seconds=round(sorted(times.values())[ceil(.9 * len(times))-1], 3),
               serial_work_ten_slot_estimate=scheduled(m["order"], times))
    stages = {s: round(t[s + "_end"] - t[s + "_start"], 6)
              for s in ("extraction", "reviews", "audits", "challenges")}
    stages["input_checks"] = round(t["extraction_start"] - t["preparation_start"], 6)
    return dict(original=old, smaller=small, deterministic=new, timing=stages,
                vs_original=compare_pairs(control_times, times), vs_smaller=compare_pairs(light_times, times),
                peak=peak, fallback=reduced, variants=len(targets), pairs=pairs, challenges=trials)
