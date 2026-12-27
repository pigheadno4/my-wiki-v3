"""Score the frozen signal set against original decisions, then check the accepted versions."""
from restore import CONTROL, GEN, HERE, OLD, PREVIOUS, PROMOTION, ROOT, load, pin, rejections
from stripe_ingest_coordinator import record_hash
from stripe_ingest_checks import ReviewIndex, check_claims
from stripe_ingest_merge import digest, require


def accepted_inputs(folder):
    accepted = {}
    for job in load(folder / "manifest.json")["jobs"]:
        key = job["job_id"]
        log = load(folder / "attempts" / (key + ".json"))
        accepted[key] = log["attempts"][str(log["accepted"])]
    return accepted


def check_merges(index, candidates, cases, path):
    prior = rejections(load(path / "independent-merge-audit.json"))
    scope = {(group, n) for group, review in prior.items() for n in range(len(review["required_changes"]))}
    require(scope == {(c["group"], c["issue"]) for c in cases}, "Unscored historical issue")
    by_key = {(g["kind"], g["subject"]): g for g in candidates}
    results, negatives = [], 0
    for case in cases:
        key = case["kind"], case["subject"]
        g = by_key.pop(key)
        finding = prior[case["group"]]["required_changes"][case["issue"]]
        require(digest(finding) == case["finding_sha256"], "Historical issue changed")
        sides = {(e["job"], e["side"]): e for e in g["evidence"]}
        require(set(sides) == {(e["job"], e["side"]) for e in case["expected"]}, "Wrong sources or claims")
        for item in case["expected"]:
            row = sides[item["job"], item["side"]]
            lines = (ROOT / row["raw_path"]).read_text().splitlines()
            require(all(any(a <= n <= b <= len(lines) for a, b in row["lines"])
                        for n in item["locations"]), "Missing location")
            require(all(e["text"] == lines[e["line"]-1] for e in row["excerpts"]), "Excerpt changed")
            if g["kind"] == "timing":
                expected = "within an hour" if item["side"] == "1 business day" else "within 30 minutes"
                require(row["attributes"]["instant"] == [expected], "Missing instant estimate")
            if g["kind"] == "request field":
                attrs = row["attributes"]
                if item["side"] == "purpose":
                    require(attrs == dict(path="purpose", payout_intent=["transaction_purpose"]),
                            "PayoutIntent and OutboundPayment conflated")
                else:
                    require(attrs["path"] == "to.payout_method_options.bank_account."
                            "preferred_network_options.ach.transaction_purpose", "Truncated ACH field path")
        for side in {s for _, s in sides}:
            test = ReviewIndex(index.rules_hash)
            test.sources = index.sources.copy()
            for job, value in sides:
                if value == side:
                    test.invalidate(job)
            require(key not in {(v["kind"], v["subject"]) for v in test.candidates()}
                    and all(v["subject"] != key[1] for v in test.proposals()), "Stale alert or proposal")
            negatives += 1
        results.append(dict(subject=key[1], kind=key[0], matched=True, issue=case["issue"],
                            target=case["group"], sources=len(sides), dependency=g["dependency"]))
    require(not by_key, "Additional comparisons need disposition")
    return dict(matched=results, withdrawal_tests=negatives)


def grade(frozen, initial, current, previous):
    manifest = load(HERE / "manifest.json")
    require(pin(HERE / "grading.json") == manifest["grading_sha256"], "Scoring fixture changed")
    cases = load(HERE / "grading.json")
    fixed = load(GEN / "manifest.json")["audit_job_ids"]
    expansion = GEN / "audit-expansion"
    original = load(expansion / "original-audits.json")
    expected = {v["job"] for v in cases["audits"]}
    require(expected == {k for k, v in original.items() if v["verdict"] == "partial"} and
            len(expected) == 2 and len(expected.intersection(fixed)) == 1, "Wrong audit cases")
    alerts = frozen["early"]["findings"]
    first = {job["job_id"]: (job, attempt, raw) for _, job, attempt, raw in initial}
    initial_flags = {(v["job"], f["kind"]): (v, f) for v in alerts if v["stage"] == "source"
                     and v["attempt"] == first[v["job"]][1]["receipt"]["attempt"] for f in v["findings"]}
    matched = []
    for case in cases["audits"]:
        key = case["job"]
        order, attempt, raw = first[key]
        item, finding = initial_flags.pop((key, case["kind"]))
        require(item["result_sha256"] == record_hash(attempt["worker"]["result"]) and
                original[key]["receipt_sha256"] == record_hash(attempt["receipt"]) and
                case["original_audit_sha256"] == record_hash(original[key]) and
                item["worker_end"] <= attempt["reviewer"]["call"]["start"] and
                finding["lines"] == case["locations"] and
                finding["evidence"] == [raw.splitlines()[n-1] for n in case["locations"]] and
                original[key]["evidence"] in "\n".join(finding["evidence"]) and
                finding["claim"] in attempt["receipt"]["source_page"], "Unsubstantiated alert " + key)
        matched.append(dict(job=key, kind=case["kind"], before_audit_attempt=item["attempt"],
                            available_before_review=True, fixed_sample=key in fixed,
                            audit_lead_seconds=round(original[key]["call"]["start"]-item["worker_end"], 3)))
    require(not initial_flags, "Unclassified source flags")
    saved = load(expansion / "original-preparation.json")["snapshot"]["candidates"]
    existing = {(g["kind"], g["subject"]): record_hash(g["evidence"]) for g in saved}
    new = []
    for group in frozen["S47"]["candidates"]:
        key = group["kind"], group["subject"]
        if key in existing:
            require(record_hash(group["evidence"]) == existing.pop(key), "Changed earlier comparison")
        else:
            new.append(group)
    require(not existing and len(new) == 2 and len(saved) == 1, "Unexpected new comparisons")
    merges = check_merges(current, new, cases["merges"], PROMOTION)
    regression = check_merges(previous, frozen["S46"]["candidates"], load(PREVIOUS / "grading.json"),
                              OLD / "source-generation/promotion")
    require(len(regression["matched"]) == 6, "S46 incomplete")

    drafts = frozen["S47"]["proposals"]
    require({p["dependency"] for p in drafts} == {g["dependency"] for g in new}, "Missing proposal")
    for g in new:
        proposal, = [p for p in drafts if p["dependency"] == g["dependency"]]
        require(proposal["review_required"] and
                set(proposal["targets"]) == {e[k] for e in g["evidence"] for k in ("target", "concept")},
                "Missing dependency")
    targets = {name for p in drafts for name in p["targets"]}
    final = accepted_inputs(GEN)
    repairs = []
    for key, (order, attempt, raw) in first.items():
        if record_hash(attempt["receipt"]) != record_hash(final[key]["receipt"]):
            repairs.append((order, raw, final[key]["receipt"]["attempt"], final[key]["worker"]))
            current.add(order, final[key], raw)
    require({r[0]["job_id"] for r in repairs} == expected and current.proposals() == drafts,
            "Unrelated proposals must survive a correction")
    # Rebuild the final index independently, detecting stale provisional entries.
    rebuilt = ReviewIndex(current.rules_hash)
    checked = {}
    for folder in (CONTROL, GEN):
        accepted = accepted_inputs(folder)
        for job in load(folder / "manifest.json")["jobs"]:
            key = job["job_id"]
            raw = (ROOT / job["raw_path"]).read_text()
            result = check_claims(job, raw, accepted[key]["worker"]["result"])
            require(not result["findings"], "Review accepted alert " + key)
            if folder == GEN:
                rebuilt.add(job, accepted[key], raw)
        checked["classification" if folder == CONTROL else "source"] = len(accepted)
    require(current.candidates() == rebuilt.candidates(), "Stale comparisons")
    nav = {row["job_id"] for row in load(CONTROL / "routing.approved.json")["entries"]
           if row["approved_disposition"] == "raw_reference"}
    require(len(nav) == 7 and nav.isdisjoint(first) and len(first) == 93, "Navigation in factual index")
    breadth = {}
    for folder, stage in [(CONTROL, "classification"), (GEN, "source")]:
        flagged = {v["job"] for v in alerts if v["stage"] == stage and v["attempt"] == 1}
        rejected, missing = set(), 0
        for path in (folder / "attempts").glob("*.json"):
            first_attempt = load(path)["attempts"]["1"]
            if "reviewer" not in first_attempt:
                missing += 1
            elif first_attempt["reviewer"]["result"]["verdict"] != "approved":
                rejected.add(path.stem)
        breadth[stage] = dict(requested_changes=len(rejected), unreviewed=missing,
                              rejected_with_any_flag=len(rejected & flagged), flagged=len(flagged))
    checks = dict(audit_cases=matched, merges=merges, regression=regression, final_clear=checked,
                  first_attempts=breadth,
                  extra_source_flags_on_initial_approvals=0, retained_comparisons=len(saved),
                  warning_paths=len(targets), flagged_attempts=len(alerts), navigation=len(nav),
                  selector_gaps=load(CONTROL / "variant-gaps.json")["distinct_missing"])
    return checks, rebuilt.candidates(), targets, repairs
