"""Retain the S48 schedule and review workload. Vary only the one documented overrun."""
from collections import Counter
from pathlib import Path
from statistics import median
from time import perf_counter

from restore import load, record_hash, require
from stripe_ingest_checks import ReviewIndex

HERE = Path(__file__).resolve().parent
C = HERE.parents[2] / "stripe-campaign-48"


def benchmark(prepare, arrivals, frozen, baseline):
    versions = (record_hash(load(C / "execution-authorization.json")["rule_pins"]),
                record_hash(frozen["rules"]))

    def sample(i):
        start = perf_counter()
        _, result = prepare(arrivals, versions[i], (baseline, ReviewIndex)[i])
        seconds = perf_counter() - start
        if i == 0:
            require(not any(result.values()), "Original index drift")
        else:
            require(all(frozen[k] == v for k, v in result.items()), "Non-repeatable output")
        return seconds * 1000

    sample(0)
    sample(1)
    pairs = []
    for run in range(8):
        values = {i: sample(i) for i in ((0, 1) if run % 2 == 0 else (1, 0))}
        pairs.append([round(values[0], 4), round(values[1], 4)])
    return dict(approvals=len(arrivals), pairs_ms=pairs,
                old_ms=round(median(old for old, _ in pairs), 3),
                new_ms=round(median(new for _, new in pairs), 3),
                delta_ms=round(median(new-old for old, new in pairs), 3))


def dispatch(events, incident):
    """Check retry identity and re-run admission accounting for each start and stop."""
    audit = load(C / "scheduler-audit.json")
    active, pending, finished = {}, {}, {}
    failures = Counter()
    limit, peak, calls, reduced = 10, 0, 0, 0
    key = (incident["kind"], incident["job"])
    for e in events:
        op = e["op"]
        if op not in ("dispatch", "returned", "timeout", "call_error", "backoff"):
            continue
        k = e["kind"], e["job"]
        if op == "backoff":
            require(e["slots"] == 8 and k in pending, "Unrelated backoff")
            limit = 8
        elif op == "dispatch":
            calls += 1
            require(k not in active and len(active) < limit, "Admission above limit")
            active[k] = e
            peak = max(peak, len(active))
            reduced += int(limit == 8)
            if k in pending:
                original, stop = pending.pop(k)
                require(limit == 8 and k not in finished and e["deadline"] == 390 and
                        all(e[p] == original[p] for p in ("model", "effort", "kind", "job")) and
                        e["order"] == original["order"] + "-connection-2" and e["time"] >= stop["time"],
                        "Retry order or budget")
                finished[k] = (original, stop, e)
            else:
                require(e["deadline"] in (100, 180), "Orphaned retry")
        else:
            started = active.pop(k)
            if op != "returned":
                require(k not in pending and k not in finished, "Multiple retries")
                pending[k] = started, e
                failures[op] += 1
    require(not active and not pending and peak == audit["peak"] == 10 and
            calls == audit["total_calls"] == 458 and len(finished) == audit["transport_retries"] == 11 and
            reduced == audit["admissions_at_eight"] and failures == {"timeout": 10, "call_error": 1},
            "Incomplete dispatch history")
    start, stop, retry = finished[key]
    receipt = load(C / "attempts" / (key[1] + ".json"))["attempts"]["1"]["reviewer"]["call"]
    require(incident["start"] == start["time"] and retry["time"] == receipt["start"] and
            all(receipt[k] == incident[k] for k in ("kind", "job", "model", "effort", "prompt_sha256", "bytes")),
            "Delayed reviewer prompt or timing")
    history = dict(calls=calls, returned=calls-sum(failures.values()), stopped=failures,
                   retries=len(finished), peak=peak, admitted_under_fallback=reduced,
                   overdue_prompt_sha256=incident["prompt_sha256"], active_at_close=len(active))
    return history, start, stop, retry


def estimate(events, frozen, local):
    metrics = load(C / "metrics.json")
    incident = load(C / "overdue-review.json")["review"]
    probe = load(HERE / "timeout.json")
    history, start, stop, retry = dispatch(events, incident)
    require(probe["prompt_bytes"] == incident["bytes"] and
            probe["deadline_seconds"] == start["deadline"] == stop["deadline"] == 100 and
            100 <= probe["elapsed_seconds"] < 102 and probe["identical_retries"] == 1 and
            probe["idle_slots_restored"] == 10 and probe["admissions_above_limit"] == probe["model_calls"] == 0 and
            all(probe[k] for k in ("leader_reaped", "helper_gone", "sibling_survived",
                                    "partial_discarded", "fallback_before_release")), "Recovery evidence")
    ends = [e for e in events if e["op"] == "triage_end"]
    require(len(ends) == 100 and ends[-1]["job"] == incident["job"], "Wrong critical path")
    last, other = ends[-1]["time"], ends[-2]["time"]
    observed = stop["time"] - start["time"]
    advance = observed - probe["elapsed_seconds"]
    # Keep dispatch gaps, retry service time, final close and every other job unchanged.
    # The shifted retry fits entirely within the stalled call's original lease.
    require(start["time"] < retry["time"]-advance < last-advance < stop["time"], "No free lease")
    saving = last - max(other, last-advance)
    require(round(saving, 3) == metrics["last_two_initial_triage_completions"]["gap_seconds"],
            "Critical path changed")
    phases = metrics["phases"]
    merger = phases["combined_review"]["wall_seconds"]
    coord = metrics["coordinator_seconds"]
    elapsed = metrics["elapsed_seconds"]
    add = max(0, local["delta_ms"] / 1000)

    def clock(op):
        return [e["time"] for e in events if e["op"] == op]

    first = clock("merge_review_start")[0]
    release = clock("sources_end")[0]
    by_kind = {g["kind"]: frozen["first_seen"][g["dependency"]] for g in frozen["candidates"]}
    # At most the interval before recomposition could be moved. Keep every review and validation.
    gap = clock("composition_start")[1] - clock("merge_review_end")[0]
    bound = max(0, min(gap, release - max(by_kind.values()) - add))
    require(len(clock("merge_review_start")) == 2 and bound <= metrics["between_waves_seconds"][0],
            "Review boundary")

    def scenario(extra=0, credit=0, overlap=0):
        total = elapsed + extra - credit - overlap
        return dict(elapsed=round(total, 3), seconds_saved=round(elapsed-total, 3),
                    percent_saved=round(100*(elapsed-total)/elapsed, 3),
                    captures_per_minute=round(6000/total, 3),
                    classification=round(phases["initial_classification"]["wall_seconds"]-credit, 3),
                    drafting=round(phases["draft_and_full_review"]["wall_seconds"]+extra, 3),
                    coordinator=coord, merge=round(merger-overlap, 3),
                    coordinator_including_merge=round(coord+merger-overlap, 3))

    return dict(dispatch=history, overdue_seconds=round(observed, 6),
                measured_local_seconds=probe["elapsed_seconds"], earlier_retry_seconds=round(advance, 6),
                tail_saved_seconds=round(saving, 6), overlapped_seconds=round(advance-saving, 6),
                seconds_before_drafting_end={k: round(release-t, 3) for k, t in by_kind.items()},
                seconds_before_first_merge={k: round(first-t, 3) for k, t in by_kind.items()},
                possible_overlap_bound=round(bound, 3), actual=scenario(),
                no_recovery_credit=scenario(add), recovery_only=scenario(add, saving),
                quarter_overlap=scenario(add, saving, bound/4),
                half_overlap=scenario(add, saving, bound/2), upper_bound=scenario(add, saving, bound))
