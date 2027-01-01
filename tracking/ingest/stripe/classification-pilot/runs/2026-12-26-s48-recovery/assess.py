"""Grade only after detection has been frozen. Never feed the answers into the index."""
from copy import deepcopy
from pathlib import Path

from restore import ROOT, load, require, record_hash

C = Path(__file__).resolve().parents[3] / "stripe-campaign-48"
H = C / "source-generation"
M = H / "promotion"


def historical(previous):
    from grading import grade
    frozen, _, initial, _, current, earlier = previous["detect"]()
    checked = grade(frozen, initial, current, earlier)[0]
    counts = [len(checked["audit_cases"]), len(checked["merges"]["matched"]),
              len(checked["regression"]["matched"])]
    require(counts == [2, 2, 6], "Prior case missed")
    return dict(s47_audit=counts[0], s47_merge=counts[1], s46_merge=counts[2])


def retirement(index, group, approved):
    """Dropping a whole side retires the issue. Changing a baseline retires its version."""
    rows = group["evidence"]
    sides = {r["side"] for r in rows}
    original = index.proposals()
    for side in sides:
        test = deepcopy(index)
        for r in rows:
            if r["side"] == side:
                test.invalidate(r["job"])
        require(all(p["subject"] != group["subject"] for p in test.candidates() + test.proposals()),
                "Surviving one-sided warning")
    for row in rows:
        order, attempt, raw = approved[row["job"]]
        alternate, copy = deepcopy((order, attempt))
        alternate["target_sha256"] = copy["input"]["baseline_sha256"] = "a" * 64
        test = deepcopy(index)
        test.add(alternate, copy, raw)
        require(group["dependency"] not in {d["dependency"] for d in test.proposals()},
                "Baseline change failed to retire warning")
        test.add(order, attempt, raw)
        require(test.proposals() == original, "Replacement drift")
    return len(sides), len(rows)


def grade(frozen, index, arrivals, rows):
    for (phase, job, n), row in rows.items():
        saved = load(C / "claim-checks" / phase / job / (n + ".json"))
        require(all(saved[k] == v for k, v in row.items()) and saved["attempt"] == int(n),
                "Changed handoff " + job)
    require(not frozen["findings"] and frozen["handoffs"] == {"triage": 113, "source": 97}, "Handoffs")
    approved = {o["job_id"]: (o, a, raw) for _, o, a, raw in arrivals}
    nav = {e["job_id"] for e in load(C / "routing.approved.json")["entries"]
           if e["approved_disposition"] == "raw_reference"}
    require(len(nav) == 8 and nav.isdisjoint(approved) and set(index.sources) == set(approved), "Navigation")
    keys = [j["job_id"] for j in load(C / "manifest.json")["jobs"]]
    # Independent labels from the two rejected merge reviews and the coordinator's third price guide.
    expected = {
        "configuration precedence": ("stripe-netsuite-payments",
             {50: ("price matching", {77}), 78: ("metadata", {180, 184}), 88: ("price matching", {48, 54})}),
        "deposit classification": ("stripe-netsuite-reconciliation",
             {85: ("Other Deposit", {30}), 87: ("Cash Back", {19})}),
    }
    first = load(M / "first-decisions.json")
    failed = {k for k, v in first.items() if v["verdict"] == "changes_requested"}
    require(failed == {v[0] for v in expected.values()} and
            all(len(first[k]["required_changes"]) == 1 for k in failed), "Historical issue set")
    changes = [load(p) for p in sorted((M / "reconciled").glob("*.json"))]
    drafts = {d["dependency"]: d for d in frozen["proposals"]}
    require(len(frozen["candidates"]) == len(drafts) == 2 and len(changes) == 8, "Unexpected alert scope")
    matched, targets = [], set()
    for group in frozen["candidates"]:
        decision, labels = expected.pop(group["kind"])
        evidence = {e["job"]: e for e in group["evidence"]}
        require(set(evidence) == {keys[i] for i in labels}, "Contributor set")
        for i, (side, locations) in labels.items():
            row = evidence[keys[i]]
            lines = (ROOT / row["raw_path"]).read_text().splitlines()
            require(row["side"] == side and locations <= {e["line"] for e in row["excerpts"]} and
                    all(e["text"] == lines[e["line"]-1] for e in row["excerpts"]), "Missing evidence")
        draft = drafts[group["dependency"]]
        require(draft["review_required"] and "unresolved" in draft["draft"], "Unreviewed assertion")
        if 78 in labels:
            require(set(evidence[keys[78]]["attributes"]["scopes"]) == {"recurring", "one-time"} and
                    evidence[keys[88]]["attributes"]["denies_one_time"] and
                    "rules out one-time" in draft["draft"] and "netsuite_service_sale_item_id" in draft["draft"],
                    "One-time exception missing")
        else:
            require(all(s in draft["draft"] for s in ("Cash Back", "Other Deposit")) and
                    "fee refunds" in draft["question"], "Fee versus reversal")
        edits = [e for e in changes if {c["job_id"] for c in e["contributors"]} == set(evidence)]
        paths = {e["target"] for e in edits}
        require(paths == set(draft["targets"]) and f"wiki/concepts/{decision}.md" in paths and
                not targets.intersection(paths), "Correction scope")
        targets.update(paths)
        for edit in edits:
            for c in edit["contributors"]:
                row = evidence[c["job_id"]]
                require(all(row[k] == c[k] for k in ("raw_sha256", "receipt_sha256")) and
                        {e["line"] for e in row["excerpts"]} <= set(c["lines"]), "Correction references")
        withdrawals, revisions = retirement(index, group, approved)
        matched.append(dict(kind=group["kind"], historical_target=decision, sources=len(evidence),
                            warning_paths=len(paths), withdrawals=withdrawals, changed_baselines=revisions,
                            original_finding_sha256=record_hash(first[decision]["required_changes"])))
    require(not expected and len(changes) == len(targets) == 8, "Incomplete findings")
    saved = load(H / "conflict-preparation.json")["snapshot"]
    extra = load(H / "supplementary-comparisons.json")
    require(not saved["candidates"] and not saved["proposals"] and
            len(saved["scope_checks"]) == 12 and len(extra) == 2, "Original review scope")
    metrics = load(C / "metrics.json")
    first_pass = {}
    for stage, path in (("triage", C), ("source", H)):
        count = sum(load(p)["accepted"] == 1 for p in (path / "attempts").glob("*.json"))
        require(count == metrics[stage + "_first_pass"], "First-pass count")
        first_pass[stage] = count
    return dict(matched=matched, additional_candidates=0, handoffs_unchanged=len(rows),
                first_pass=first_pass, navigation_excluded=len(nav), other_comparisons=len(extra)+len(saved["scope_checks"]),
                earlier_proposals_retired=len(frozen["retired"]), original_review=metrics["quality"]), targets
