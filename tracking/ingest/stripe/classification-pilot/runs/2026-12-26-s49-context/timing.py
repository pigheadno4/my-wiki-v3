"""Estimate only the S49 interval affected by an early, independently confirmed repair."""
from statistics import median
from time import perf_counter

from detect import CONTROL, load, require, check_claims


def benchmark(rows, original, repeats=15):
    """Paired checks on identical in-memory submissions. No role calls, I/O or history loading."""
    runs = {"prior": [], "updated": []}
    engines = {"prior": original, "updated": check_claims}
    for i in range(repeats+1):
        for name in (list(engines) if i % 2 else reversed(engines)):
            check = engines[name]
            begin = perf_counter()
            checked = [check(*args) for args in rows]
            ms = 1000*(perf_counter() - begin)
            hits = [r["job"] for r in checked if r["findings"]]
            require(hits == (["webhooks"] if name == "updated" else []), "Inconsistent check")
            if i:
                runs[name].append(ms)
    deltas = [b-a for a, b in zip(runs["prior"], runs["updated"])]
    return dict(attempts=len(rows), pairs=repeats, prior_ms=round(median(runs["prior"]), 3),
                updated_ms=round(median(runs["updated"]), 3), paired_delta_ms=round(median(deltas), 3),
                delta_range_ms=[round(min(deltas), 3), round(max(deltas), 3)])


def estimate(events, local):
    stats = load(CONTROL / "metrics.json")
    start = load(CONTROL / "activation-validation.json")["start"]
    phases = stats["phases"]
    total = stats["elapsed_seconds"]
    coord = stats["coordinator_seconds"]
    merged = stats["coordinator_including_merge_seconds"]
    phase_keys = ("initial_classification", "triage_audit_and_reroutes", "draft_and_full_review",
                  "independent_source_audit", "combined_review")
    require(abs(total - coord - sum(phases[k]["wall_seconds"] for k in phase_keys)) < .005 and
            abs(merged - coord - phases["combined_review"]["wall_seconds"]) < .002, "Phase accounting")
    audit = phases["triage_audit_and_reroutes"]["wall_seconds"]
    initial = phases["initial_classification"]["wall_seconds"]
    events = sorted(events, key=lambda e: e["time"])

    def select(op, **filters):
        return [e for e in events if e["op"] == op and all(e.get(k) == v for k, v in filters.items())]

    def first(op, **filters):
        return select(op, **filters)[0]["time"]

    closed = first("triage_initial_closed")
    begin = first("triage_audit_start")
    end = select("triage_audit_end")[-1]["time"]
    screening = first("claim_check", kind="triage", job="webhooks", attempt=1)
    reviewer_start = first("dispatch", kind="triage-review", job="webhooks")
    ready = first("triage_end", job="webhooks")
    require(first("returned", kind="triage", job="webhooks") <= screening <= reviewer_start
            < ready < closed < begin < end, "Check placement")
    fixed = set(load(CONTROL / "manifest.json")["triage_audit_ids"].values())
    audits = select("lease_release", kind="triage-audit")
    require(len(fixed) == 3 and len(audits) == 66 and {a["job"] for a in audits[:3]} == fixed and
            len({a["job"] for a in audits[:-1]}) == 65 and audits[-1]["job"] == "webhooks", "Audit scope")
    sample_end = audits[2]["time"]
    expansion_start = select("dispatch", kind="triage-audit")[3]["time"]
    # Reuse the successful re-audit as the third verdict, reserving at least the entire
    # original fixed window. A faster corrected verdict earns no extra saving.
    corrected_audit = select("dispatch", kind="triage-audit", job="webhooks")[-1]["time"]
    require(sample_end <= expansion_start and audits[-1]["time"] - corrected_audit <= sample_end - begin
            and abs(end - begin - audit) < .001, "Audit bounds")
    repair_start = select("dispatch", job="webhooks", kind="triage")[1]["time"]
    repaired = first("triage_repair_reviewed", job="webhooks")
    require(expansion_start < repair_start < audits[-2]["time"] < repaired < corrected_audit
            and select("lease_release", kind="triage-review", job="webhooks")[1]["time"] <= repaired,
            "Correction chronology")
    repair = repaired - repair_start
    # Preserve the audit close bookkeeping. The original repair overlapped expansion.
    # Remove the elapsed post-sample window only once. Never sum concurrent calls.
    close_cost = end - first("triage_reaudit_passed", job="webhooks")
    removable = end - sample_end - close_cost
    active = set()
    vacancies = closed
    peak = 0
    for e in events:
        if e["time"] >= closed:
            break
        if e["op"] == "dispatch":
            active.add(e["order"])
        elif e["op"] == "lease_release":
            if len(active) == 10:
                vacancies = e["time"]
            active.remove(e["order"])
        peak = max(peak, len(active))
    require(not active and peak == 10 and ready < vacancies < closed and
            first("backoff") > end, "No verified uninterrupted spare slot")
    # Reserve one slot continuously for the correction pair. Move no other pre-audit call.
    tail = closed - vacancies
    attempts = len(select("dispatch"))
    require(attempts == len(select("lease_release")) == 362 and len(select("call_error")) == 1 and
            not select("timeout"), "Attempt history")
    extra = max(0., local["paired_delta_ms"] / 1000)

    def row(applied, overlap, check_cost):
        added = repair-overlap if applied else 0
        credit = removable if applied else 0
        elapsed = total + check_cost + added - credit
        # Keep classification attempts, source processing and every other check.
        remaining_audits = 3 if applied else len(audits)
        return dict(seconds=round(elapsed, 3), saved_seconds=round(total-elapsed, 3),
                    saved_percent=round(100*(total-elapsed)/total, 2),
                    captures_per_minute=round(65*60/elapsed, 4), factual_per_minute=round(61*60/elapsed, 4),
                    initial_classification_seconds=round(initial+check_cost+added, 3),
                    classification_audit_seconds=round(audit-credit, 3),
                    classification_with_audit_seconds=round(initial+check_cost+added+audit-credit, 3),
                    repair_overlap_seconds=round(overlap, 3), coordinator_seconds=coord,
                    including_merge_seconds=merged, triage_audit_calls=remaining_audits,
                    attempts=attempts-len(audits)+remaining_audits)

    offsets = dict(handoff=screening, initial_review=reviewer_start, fixed_audit=begin,
                   full_expansion=expansion_start, original_repair=repair_start,
                   slot_available=vacancies, initial_close=closed)
    return dict(seconds_from_activation={k: round(t-start, 4) for k, t in offsets.items()},
                lead_before_fixed_seconds=round(begin-screening, 3),
                lead_before_expansion_seconds=round(expansion_start-screening, 3),
                fixed_sample_seconds=round(sample_end-begin, 3),
                after_sample_seconds=round(end-sample_end, 3), close_cost_seconds=round(close_cost, 3),
                correction_and_review_seconds=round(repair, 3), free_tail_seconds=round(tail, 3),
                measured_live=row(False, 0, 0), unchanged_schedule=row(False, 0, extra),
                conditional_serial=row(True, 0, extra),
                conditional_spare_slot=row(True, min(tail, repair), extra))
