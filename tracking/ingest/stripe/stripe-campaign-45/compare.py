"""Report observed S44/S45 work by route. Reads saved events only."""
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
CONTROL = HERE.parent / "stripe-campaign-44"
PHASES = ("initial_classification", "triage_audit_and_reroutes", "draft_and_full_review",
          "independent_source_audit", "combined_review")


def load(path):
    return json.loads(path.read_bytes())


def check(condition, label):
    if not condition:
        raise ValueError(label)


def summarize(folder):
    events = [json.loads(line) for line in (folder / "events.jsonl").read_text().splitlines()]
    stats = load(folder / "metrics.json")
    routes = load(folder / "routing.approved.json")["entries"]
    stop = load(folder / "source-generation/promotion/results.json")
    start = load(folder / "activation-validation.json")["start"]
    seconds = datetime.fromisoformat(stop["completed_at"]).timestamp() - start
    check(round(seconds, 3) == stats["elapsed_seconds"], "Elapsed time")
    overhead = seconds - sum(stats["phases"][k]["wall_seconds"] for k in PHASES)
    check(abs(overhead - stats["coordinator_seconds"]) < .004, "Phase accounting")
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
                after_startup_seconds=round(stats["coordinator_seconds"] -
                                            stats["coordinator_intervals"]["activation_to_classification"], 3),
                draft_approvals_per_minute=stats["draft_approvals_per_minute"],
                classification_by_route=work, selectors=selectors)


def compare():
    prior, live = summarize(CONTROL), summarize(HERE)
    changes = {key: round(100 * (live[key] / prior[key] - 1), 2) for key in prior
               if isinstance(prior[key], (float, int)) and prior[key]}
    return {"S44": prior, "S45": live, "change_percent": changes}


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2))
