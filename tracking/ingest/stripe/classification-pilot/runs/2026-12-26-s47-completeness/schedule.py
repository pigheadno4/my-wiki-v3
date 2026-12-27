"""Time local checks on the same inputs. Keep all recorded calls in the main projections."""
from statistics import median
from time import perf_counter, process_time

from restore import CONTROL, GEN, load
from stripe_ingest_merge import require
from stripe_ingest_coordinator import ConflictIndex, record_hash
from stripe_ingest_checks import ReviewIndex


def benchmark(screen, prepare, handoffs, initial, repairs, frozen, approved, repeats=9):
    # Include both corrected drafts and the invalidations. Do not measure file I/O as a role saving.
    all_outputs = handoffs + repairs
    orders = {j["job_id"]: j for _, j, _, _ in initial}
    arrivals = initial[:]
    for job, raw, number, _ in repairs:
        key = job["job_id"]
        attempt = load(GEN / "attempts" / (key + ".json"))["attempts"][str(number)]
        arrivals.append((attempt["reviewer"]["call"]["end"], orders[key], attempt, raw))
    arrivals.sort(key=lambda row: row[0])
    version = record_hash(frozen["rules"])
    require(len(all_outputs) == 221 and len(arrivals) == 95, "Timing sample")
    measurements = {"old": [], "new": [], "handoffs": []}
    deltas = []
    for i in range(repeats+1):
        durations = {}
        for name in (["old", "handoffs", "new"] if i % 2 else ["handoffs", "new", "old"]):
            start, cpu = perf_counter(), process_time()
            if name == "handoffs":
                result = screen(all_outputs)
            else:
                idx, result = prepare(arrivals, version, ReviewIndex if name == "new" else ConflictIndex)
            durations[name] = perf_counter()-start
            used = process_time()-cpu
            if name == "handoffs":
                require(result["findings"] == frozen["early"]["findings"], "Alert variation")
            elif name == "new":
                require(idx.candidates() == approved and result["proposals"] == frozen["S47"]["proposals"],
                        "Proposal variation")
            else:
                require(idx.candidates() == [v for v in approved if v["kind"] not in ("timing", "request field")],
                        "Prior checks changed")
            if i:
                measurements[name].append((durations[name], used))
        if i:
            deltas.append(durations["new"] + durations["handoffs"] - durations["old"])
    return dict(pairs=repeats, worker_handoffs=len(all_outputs), approved_arrivals=len(arrivals),
                added_median_ms=round(1000*median(deltas), 3),
                added_range_ms=[round(1000*f(deltas), 3) for f in (min, max)],
                passes={k: dict(median_ms=round(median(r[0] for r in rows)*1000, 3),
                                cpu_ms=round(median(r[1] for r in rows)*1000, 3))
                        for k, rows in measurements.items()})


def eligible_overlap(ready, deadline, work):
    """One coordinator, equal assumed effort, no earlier than the last required approval."""
    available = 0
    moved = 0
    for released in sorted(ready):
        begin = max(available, released)
        used = max(0, min(deadline - begin, work / len(ready)))
        available = begin + used
        moved += used
    return moved


def estimate(events, stats, frozen, local):
    def times(op):
        return [e["time"] for e in events if e["op"] == op]

    def seconds(name):
        return stats["phases"][name]["wall_seconds"]

    stage_names = ["initial_classification", "triage_audit_and_reroutes", "draft_and_full_review",
                   "independent_source_audit", "combined_review"]
    total = stats["elapsed_seconds"]
    coord = stats["coordinator_seconds"]
    merge = seconds("combined_review")
    require(abs(total-coord-sum(map(seconds, stage_names))) < .005, "Unbalanced phases")
    first, second = times("merge_review_start")
    first_end, last_end = times("merge_review_end")
    rebuild = times("composition_start")[-1]
    gap = second-first_end
    preparation = rebuild-first_end
    require(first_end < rebuild < second and abs(last_end-first-merge) < .001, "Merge boundaries")
    required = {p["dependency"] for p in frozen["S47"]["proposals"]}
    ready = {v["kind"]: v["ready_at"] for v in frozen["S47"]["candidates"] if v["dependency"] in required}
    close, = times("sources_end")
    require(len(ready) == 2 and max(ready.values()) < close < first, "Timing of proposals")
    audit, = times("source_audit_start")
    last_audit = max(times("source_audit_end"))
    fixed = load(GEN / "manifest.json")["audit_job_ids"]
    initial = [e for e in events if e.get("kind") == "source-audit" and e["op"] == "returned"][:3]
    require(set(fixed) == {e["job"] for e in initial} and
            abs(last_audit-audit-seconds("independent_source_audit")) < .001, "Audit sample or end")
    expanded = last_audit - max(e["time"] for e in initial)
    corrections = [e for e in events if audit < e["time"] < last_audit and e["op"] == "returned" and
                   e["kind"] in ("source", "source-review")]
    require(len(corrections) == 4, "Unexpected repair chain")
    # Do not treat overlapping call durations as savings. Only the separate hypothetical
    # below charges these four calls in full, in sequence, before the fixed audit.
    full_cost = sum(e["seconds"] for e in corrections)
    extra = max(0, local["added_median_ms"] / 1000)
    calls = len(times("dispatch"))
    require(calls == len(times("returned"))+len(times("timeout"))+len(times("call_error")) == 586,
            "Missing attempts")

    def scenario(fraction, conditional=False):
        overlap = eligible_overlap(ready.values(), close, fraction * preparation)
        audit_credit = expanded - full_cost if conditional else 0
        elapsed = total + extra - overlap - audit_credit
        # Handoff checks and index work take place within classification and drafting.
        return dict(eligible_fraction=fraction, moved_seconds=round(overlap, 3),
                    total_seconds=round(elapsed, 3), saving_seconds=round(total-elapsed, 3),
                    saving_percent=round(100*(total-elapsed)/total, 2),
                    captures_per_minute=round(6000/elapsed, 3),
                    factual_per_minute=round(60*len(load(GEN / "manifest.json")["jobs"])/elapsed, 3),
                    coordinator_seconds=coord, coordinator_with_merge_seconds=round(coord+merge-overlap, 3),
                    merge_seconds=round(merge-overlap, 3))

    return dict(observed=dict(total_seconds=total, coordinator_seconds=coord,
                              coordinator_with_merge_seconds=stats["coordinator_including_merge_seconds"],
                              merge_seconds=merge, attempts=calls, retries=len(times("call_error"))+len(times("timeout"))),
                seconds_left_in_drafting={k: round(close-t, 3) for k, t in ready.items()},
                seconds_before_first_merge={k: round(first-t, 3) for k, t in ready.items()},
                between_reviews=round(gap, 3), before_rebuild=round(preparation, 3),
                protected_rebuild_and_checks=round(second-rebuild, 3),
                review_waves=round(first_end-first+last_end-second, 3),
                audit_seconds=round(last_audit-audit, 3), after_fixed_sample_seconds=round(expanded, 3),
                early_repair_calls_billed_serially_seconds=round(full_cost, 3),
                same_calls=[scenario(f) for f in (0, .25, .5, 1)],
                conditional_only_if_fixed_sample_passes=scenario(0, conditional=True))
