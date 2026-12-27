"""Report observed S47/S48 work by route. Reads saved events only."""
from collections import defaultdict
from statistics import mean, median
from datetime import datetime
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CONTROL = HERE.parent / "stripe-campaign-47"
PHASES = ("initial_classification", "triage_audit_and_reroutes", "draft_and_full_review",
          "independent_source_audit", "combined_review")


def load(path):
    return json.loads(path.read_bytes())


def check(condition, label):
    if not condition:
        raise ValueError(label)


def routing_review(events):
    """Isolate routing checks that extend beyond the fixed classification audits."""
    start = max(e["time"] for e in events if e["op"] == "triage_audit_end")
    stop = min(e["time"] for e in events if e["op"] == "sources_begin")
    calls, spans = {}, []
    for e in sorted(events, key=lambda e: e["time"]):
        if e.get("kind") not in ("overlap-review", "coverage-review"):
            continue
        key = e["kind"], e["job"]
        if e["op"] == "dispatch":
            check(key not in calls, "Overlapping reviews on one order")
            calls[key] = e["time"]
        elif e["op"] in ("returned", "timeout", "call_error"):
            spans.append((calls.pop(key), e["time"], e["kind"]))
    check(not calls and start <= stop, "Incomplete routing checks")
    end, busy = start, 0
    for a, b, kind in sorted(spans):
        busy += max(0, min(stop, b) - max(end, a))
        end = max(end, b)
    return dict(overlap_calls=sum(kind == "overlap-review" for _, _, kind in spans),
                coverage_calls=sum(kind == "coverage-review" for _, _, kind in spans),
                review_seconds_inside_audit_to_drafting=round(busy, 3),
                remaining_seconds_inside_audit_to_drafting=round(stop - start - busy, 3))


def job_cost(events):
    durations = defaultdict(list)
    for e in events:
        if e["op"] == "returned":
            durations[e["kind"]].append(e["seconds"])
    return {k: dict(completed=len(v), mean_seconds=round(mean(v), 3),
                    median_seconds=round(median(v), 3), cumulative_seconds=round(sum(v), 3))
            for k, v in sorted(durations.items())}


def changes_in_coordination():
    from coordination import check_dispatch, verify_inputs, verify_handoffs
    events = [json.loads(line) for line in (HERE / "events.jsonl").read_text().splitlines()]
    count = check_dispatch(events)
    admissions = [e for e in events if e["op"] == "comparison_admit"]
    peak = live = 0
    for event in sorted(events, key=lambda row: row["time"]):
        if event.get("kind") in ("overlap-review", "coverage-review"):
            live += int(event["op"] == "dispatch") - int(event["op"] in ("returned", "call_error", "timeout"))
            peak = max(peak, live)
    check(live == 0, "Checks still in progress")
    prep = load(HERE / "source-generation/conflict-preparation.json")
    questions = verify_inputs()
    index = [e for e in events if e["op"] == "conflict_prepared"]
    close = max(e["time"] for e in events if e["op"] == "sources_end")
    audit = min(e["time"] for e in events if e["op"] == "source_audit_start")
    merge = min(e["time"] for e in events if e["op"] == "merge_review_start")
    check(max(e["time"] for e in events if e["op"] == "source_audit_end") <= merge,
          "Premature combined review")
    check(set(prep["timing"]) == {e["job"] for e in index}, "Prepared jobs")
    prompts = verify_handoffs(events)
    return dict(handoffs=prompts,
                check_seconds=round(sum(e["seconds"] for e in events if e["op"] == "claim_check"), 4),
                provisional_warnings=len(prep["snapshot"]["proposals"]),
                comparison_orders=count, peak_simultaneous_comparisons=peak,
                orders_using_loaned_slots=sum(e["lent"] for e in admissions),
                admissions_after_primary_queue_drained=sum(not e["queued"] for e in admissions),
                indexed=len(prep["timing"]), indexed_before_drafting_closed=sum(
                    v["at"] < close for v in prep["timing"].values()),
                indexed_before_source_audit=sum(v["at"] < audit for v in prep["timing"].values()),
                index_work_seconds=round(sum(e["seconds"] for e in index), 4),
                comparison_lead_seconds=round(merge - min(e["time"] for e in index), 3),
                pattern_groups=len(prep["snapshot"]["candidates"]),
                supplemental_checks=len(prep["snapshot"]["scope_checks"]) + len(load(HERE / "source-generation/supplementary-comparisons.json")),
                questions_for_independent_review=len(questions))


def summarize(folder):
    events = [json.loads(line) for line in (folder / "events.jsonl").read_text().splitlines()]
    stats = load(folder / "metrics.json")
    routes = load(folder / "routing.approved.json")["entries"]
    drafts = load(folder / "source-generation/manifest.json")["jobs"]
    stop = load(folder / "source-generation/promotion/results.json")
    start = load(folder / "activation-validation.json")["start"]
    seconds = datetime.fromisoformat(stop["completed_at"]).timestamp() - start
    check(round(seconds, 3) == stats["elapsed_seconds"], "Elapsed time")
    overhead = seconds - sum(stats["phases"][k]["wall_seconds"] for k in PHASES)
    check(abs(overhead - stats["coordinator_seconds"]) < .004, "Phase accounting")
    draft_seconds = stats["phases"]["draft_and_full_review"]["wall_seconds"]
    factual_bytes = sum(job["raw_bytes"] for job in drafts)
    check([job["job_id"] for job in drafts] ==
          [r["job_id"] for r in routes if r["approved_disposition"] == "source_required"],
          "Factual workload")
    check(stats["source_approved"] == len(drafts) == stop["promoted_drafts"], "Factual count")
    active, timings = {}, defaultdict(list)
    for event in sorted(events, key=lambda e: e["time"]):
        kind = event.get("kind")
        if kind not in ("triage", "triage-review"):
            continue
        key = event["job"]
        if event["op"] == "dispatch":
            check(key not in active, "Duplicate call " + key)
            active[key] = event["time"]
        if event["op"] in ("returned", "timeout", "call_error"):
            timings[key].append(event["time"] - active.pop(key))
    check(not active and set(timings) == {r["job_id"] for r in routes}, "Missing classification")
    groups, selectors = defaultdict(list), {}
    for r in routes:
        key = r["job_id"]
        group = ("factual" if r["approved_disposition"] == "source_required"
                 else "navigation_selectors" if r["selector"] else "other_navigation")
        groups[group].append(key)
        if r["selector"]:
            attempt = load(folder / "attempts" / (key + ".json"))
            accepted = attempt["attempts"][str(attempt["accepted"])]
            selectors[key] = dict(mode=accepted["receipt"]["mode"], group=group,
                                  calls=len(timings[key]), seconds=round(sum(timings[key]), 3),
                                  variants=len(r["variant_labels"]))
    work = {}
    for group, keys in groups.items():
        elapsed = sum(sum(timings[k]) for k in keys)
        work[group] = dict(pages=len(keys), calls=sum(len(timings[k]) for k in keys),
                           summed_call_seconds=round(elapsed, 3), mean_seconds=round(elapsed/len(keys), 3))
    return dict(elapsed_seconds=round(seconds, 3), coordinator_seconds=stats["coordinator_seconds"],
                coordinator_including_merge_seconds=stats["coordinator_including_merge_seconds"],
                intake_bytes=stats["bytes"], intake_bytes_per_second=stats["bytes_per_second"],
                captures_per_minute=stats["captures_per_minute"],
                factual_pages=len(drafts), factual_bytes=factual_bytes,
                factual_per_minute=round(len(drafts) * 60 / seconds, 3),
                factual_bytes_per_draft_second=round(factual_bytes / draft_seconds, 3),
                classification_first_pass_pct=round(100 * stats["triage_first_pass"] / len(routes), 2),
                draft_first_pass_pct=round(100 * stats["source_first_pass"] / len(drafts), 2),
                after_startup_seconds=round(stats["coordinator_seconds"] -
                                            stats["coordinator_intervals"]["activation_to_classification"], 3),
                draft_approvals_per_minute=stats["draft_approvals_per_minute"],
                routing_review=routing_review(events), role_durations=job_cost(events),
                classification_by_route=work, selectors=selectors)


def compare():
    prior, live = summarize(CONTROL), summarize(HERE)
    changes = {key: round(100 * (live[key] / prior[key] - 1), 2) for key in prior
               if isinstance(prior[key], (float, int)) and prior[key]}
    return {"S47": prior, "S48": live, "change_percent": changes,
            "S48_coordination": changes_in_coordination()}


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2))
