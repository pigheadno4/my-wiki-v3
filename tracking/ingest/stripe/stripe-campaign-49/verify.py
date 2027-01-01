"""Read-only checks for Stripe S49. Run on the closed local S49 checkpoint."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys

CAMPAIGN = Path(__file__).resolve().parent
ROOT = CAMPAIGN.parents[3]
GENERATION = CAMPAIGN / "source-generation"
PROMOTION = GENERATION / "promotion"
STANDING = CAMPAIGN.parent / "remaining-ingestion"
sys.path.insert(0, str(ROOT / "scripts"))
from validate_wiki import parse_frontmatter, split_frontmatter


def load(path):
    return json.loads(path.read_bytes())


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def record_sha(value):
    data = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    return sha256(data.encode()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def receipt(entry, raw, sessions):
    job = entry["job_id"]
    path = ROOT / entry["reviewed_order"]
    require(digest(path) == entry["reviewed_order_sha256"], "Record drift " + job)
    record = load(path)
    number = record["accepted"]
    require(1 <= number <= 3, job)
    attempt = record["attempts"][str(number)]
    accepted = attempt["receipt"]
    review = attempt["reviewer"]["result"]
    for role in ("worker", "reviewer"):
        call = attempt[role]["call"]
        session = call["session_sha256"]
        require(session and session not in sessions and call["job"] == job and
                record_sha(attempt[role]["result"]) == call["answer_sha256"], "Role separation " + job)
        sessions.add(session)
    require(record_sha(accepted) == entry["receipt_sha256"] and
            record_sha(review) == entry["review_sha256"], "Receipt changed " + job)
    require(review["job_id"] == job == accepted["job_id"] and
            review["attempt"] == number == accepted["attempt"] and review["verdict"] == "approved" and
            review["review_scope"] == "full" and not review["required_changes"] and
            accepted["raw_sha256"] == entry["raw_sha256"] and
            accepted["raw_path"] == entry["raw_path"], "Review mismatch " + job)
    quotes = [q["text"] for q in accepted["quotes"]]
    lines = raw.splitlines()
    require(3 <= len(set(quotes)) == len(quotes) <= 5 and
            set(quotes) == {q["text"] for q in attempt["grounding"]} and
            all(0 < q["line"] <= len(lines) and q["text"] in lines[q["line"] - 1]
                for q in attempt["grounding"]), "Quote mismatch " + job)
    if "source_page" in accepted:
        require(job in review["shared_update_decisions"] and
                sha256(accepted["source_page"].encode()).hexdigest() == entry["candidate_sha256"],
                "Source review mismatch " + job)
    else:
        require(accepted["q1"] and accepted["q2"] and accepted["complete_lines"] == [1, len(lines)] and
                accepted["disposition"] == entry["approved_disposition"], "Triage mismatch " + job)


def verify_repairs(plan, audit):
    """Recover the first plan from the final pages using only the reviewed warning insertions."""
    if not (PROMOTION / "first-plan.json").exists():
        require(not any(p["prior_reviews"] for p in audit["groups"]) and
                not list((PROMOTION / "reconciled").glob("*.json")), "Missing first decisions")
        return
    initial = load(PROMOTION / "first-plan.json")["changes"]
    prior = load(PROMOTION / "first-decisions.json")
    changed = {p for p, item in plan["changes"].items() if initial[p] != item}
    edits = {load(p)["target"] for p in (PROMOTION / "reconciled").glob("*.json")}
    require(set(initial) == set(plan["changes"]) and changed == edits, "Unexplained repair")
    require(any(x["required_changes"] for x in prior.values()), "Missing review findings")
    reviewed = set()
    reused = 0
    for decision in audit["groups"]:
        old = prior.get(Path(decision["target"]).stem)
        if old and decision["call"] == old["call"]:
            require(old["verdict"] == "approved" and old["paths"] == decision["paths"]
                    and changed.isdisjoint(old["paths"]), "Outdated decision")
            reused += 1
        else:
            if old:
                require(old in decision["prior_reviews"], "Missing first review")
            reviewed.update(decision["paths"])
    require(changed <= reviewed, "Recheck coverage")
    for path in changed:
        note = load(PROMOTION / "reconciled" / (Path(path).stem + ".json"))
        require(note["target"] == path and note["before_correction"] == initial[path]["after_sha256"],
                "Changed baseline " + path)
        text = (ROOT / path).read_text()
        if "warning" in note:
            old, new = "", note["warning"] + "\n\n"
        else:
            (old, new), = note["replacements"]
        require(new.startswith(old) and "> [!warning] Contradiction" in new[len(old):]
                and text.count(new) == 1 and sha256(text.replace(new, old, 1).encode()).hexdigest()
                == note["before_correction"], "Unexpected change " + path)
        for item in note["contributors"]:
            work = load(GENERATION / "attempts" / (item["job_id"] + ".json"))
            row = work["attempts"][str(work["accepted"])]["receipt"]
            require(item["receipt_sha256"] == record_sha(row) and item["raw_sha256"] == row["raw_sha256"],
                    "Unverified warning contributor")


def verify(overlay=None):
    def page(name):
        if overlay and (overlay / name).is_file():
            return (overlay / name).read_text()
        return (ROOT / name).read_text()

    frozen = load(STANDING / "manifest.proposed.json")["rounds"][39]
    route = load(CAMPAIGN / "routing.approved.json")
    generation = load(GENERATION / "manifest.json")
    proposal = load(GENERATION / "promotion.proposed.json")
    plan = load(PROMOTION / "plan.json")
    sys.path.insert(0, str(CAMPAIGN))
    from coordination import verify_inputs, check_dispatch
    require(plan["conflict_preparation_sha256"] == digest(GENERATION / "conflict-preparation.json") and
            plan["coordinator_verifier_sha256"] == digest(CAMPAIGN / "coordination.py"), "Comparison inputs")
    groups = verify_inputs()
    require(plan["supplementary_comparisons_sha256"] == digest(GENERATION / "supplementary-comparisons.json"),
            "Supplement replaced")
    require(frozen["round_id"] == "S49" and frozen["jobs"] == load(CAMPAIGN / "manifest.json")["jobs"],
            "Scope mismatch")
    require(route["standing_authorization_sha256"] == digest(STANDING / "authorization.json") and
            route["execution_authorization_sha256"] == digest(CAMPAIGN / "execution-authorization.json") and
            route["screen_sha256"] == digest(CAMPAIGN / "matches.json") and
            route["manifest_sha256"] == digest(CAMPAIGN / "manifest.json") and
            route["proposal_sha256"] == digest(CAMPAIGN / "routing.proposed.json"), "Routing pins")
    require(generation["routing_approval_sha256"] == digest(CAMPAIGN / "routing.approved.json") and
            proposal["generation_manifest_sha256"] == digest(GENERATION / "manifest.json") and
            plan["proposal_sha256"] == digest(GENERATION / "promotion.proposed.json") and
            plan["variant_gaps_sha256"] == digest(CAMPAIGN / "variant-gaps.json"), "Generation pins")
    require(all(sha256(page(p).encode()).hexdigest() == value["after_sha256"]
                for p, value in plan["changes"].items()), "Page drift")
    idx, co = page("wiki/stripe-index.md"), page("wiki/companies/stripe.md")
    gaps = load(CAMPAIGN / "variant-gaps.json")
    require(digest(ROOT / gaps["evidence"]) == gaps["evidence_sha256"], "Collection drift")
    factual = {e["job_id"]: e for e in proposal["entries"]}
    expected, owners = {}, defaultdict(list)
    sessions, urls, refs = set(), set(), set()
    require(len(factual) == len(proposal["entries"]) == route["counts"]["source_required"] and len(route["entries"]) == 65 and
            list(factual) == generation["job_ids"] == route["job_ids_by_disposition"]["source_required"], "Totals")
    checks = load(CAMPAIGN / "overlap-decisions.json")
    screen = load(CAMPAIGN / "preflight-screen.json")
    entries = {e["job_id"]: e for e in route["entries"]}
    require(set(checks) == set(screen) and len(checks) == 2, "Overlap coverage")
    for k, check in checks.items():
        ticket = check["call"]["session_sha256"]
        require(check["verdict"] == "approved" and not check["required_changes"]
                and check["approved_target"] == entries[k]["target"]
                and check["triage_sha256"] == entries[k]["receipt_sha256"]
                and check["prior_matches"] == screen[k] and ticket not in sessions
                and all(digest(ROOT / m["prior_raw"]) == m["prior_sha256"] for m in screen[k]),
                "Unresolved match " + k)
        sessions.add(ticket)
    required = load(PROMOTION / "dependencies.json")
    require(plan["dependencies_sha256"] == digest(PROMOTION / "dependencies.json"), "Dependency pins")
    require(all(value["output_sha256"] == plan["changes"][name]["after_sha256"]
                for name, value in required.items()), "Staged destination drift")
    require(load(CAMPAIGN / "destinations.json")["manifest_sha256"] ==
            digest(GENERATION / "manifest.json"), "Ordered contributors")
    peer_hashes = {"source-stripe-" + v["job_id"].removeprefix("stripe-"): v["raw_sha256"]
                   for v in frozen["jobs"]}
    approval = load(CAMPAIGN / "execution-authorization.json")
    prior = CAMPAIGN.parent / "stripe-campaign-48"
    require({str(p.relative_to(prior)): digest(p) for p in prior.rglob("*") if p.is_file()} ==
            approval["control_files_sha256"], "S48 control drift")
    replay = CAMPAIGN.parent / "classification-pilot/runs/2026-12-26-s48-recovery"
    require(digest(replay / "detection.json") == approval["s48_regression"], "S48 replay drift")
    require(digest(ROOT / approval["verified_s48_replay"]) == approval["verified_s48_replay_sha256"],
            "S48 recovery evidence changed")
    require(digest(ROOT / approval["replay"]) == approval["replay_sha256"], "Replay changed")
    require(all(digest(ROOT / k) == v for k, v in approval["rule_pins"].items()), "Rule drift")
    require(generation["shared_child_slots"] == generation["max_active_sources"] == 10
            and approval["fallback"] == 8 and not approval["publication_authorized"], "Scope")
    from stripe_ingest_preflight import conflicts, scan_index
    startup = CAMPAIGN / "preflight"
    require(all(digest(startup / f) == d for f, d in approval["startup_sha256"].items()), "Startup drift")
    require(load(startup / "launcher.json")["ready"] and
            load(startup / "started.json")["start"] == load(CAMPAIGN / "activation-validation.json")["start"],
            "Startup missing")
    initial_index = load(startup / "index-scan.json")
    require(initial_index["index_sha256"] == plan["changes"]["wiki/stripe-index.md"]["before_sha256"],
            "Index changed before routing")
    for phase in ("proposed", "approved"):
        screen_result = load(startup / (phase + ".json"))
        checked = CAMPAIGN / ("routing." + phase + ".json")
        require(screen_result["sha256"] == digest(checked) and
                screen_result["index_sha256"] == initial_index["index_sha256"] and
                screen_result["scoped_routes"] == len(load(checked)["entries"]) == 65 and
                not screen_result["affected_duplicates"], "Index conflict at " + phase)
    final_index = scan_index(idx.encode())
    staged = load(startup / "staged.json")
    require(staged["index_sha256"] == final_index["index_sha256"] and
            staged["routing_sha256"] == digest(CAMPAIGN / "routing.approved.json") and
            not conflicts(final_index, route, idx.encode()) and not staged["affected_duplicates"] and
            all(k in initial_index["duplicates"] and len(v) <= len(initial_index["duplicates"][k])
                for k, v in final_index["duplicates"].items()), "Index conflict after merge")
    for job, row in zip(frozen["jobs"], route["entries"], strict=True):
        key, url, name = job["job_id"], job["canonical_url"], job["raw_path"]
        raw = (ROOT / name).read_text()
        require(all(row[k] == job[k] for k in ("job_id", "canonical_url", "raw_path", "raw_sha256")) and
                raw.splitlines()[0] == "<!-- Source URL: " + url + " -->" and
                digest(ROOT / name) == job["raw_sha256"] and url not in urls, key)
        urls.add(url)
        receipt(row, raw, sessions)
        data = load(ROOT / row["reviewed_order"])
        approved = data["attempts"][str(data["accepted"])]["receipt"]
        require(all(approved[k] == row[k] for k in ("navigation_caption", "scope_terms", "variant_labels")),
                "Reviewed navigation drift " + key)
        require(key in required[row["target"]]["contributors"], "Missing contribution " + key)
        early = load(CAMPAIGN / "early-routing" / (key + ".json"))
        require(early["job_id"] == key and early["raw_sha256"] == row["raw_sha256"]
                and set(early["parents"]).issubset(data["order"]["sources"]), "Early candidates " + key)
        for parent, pin in early["parents"].items():
            if parent in peer_hashes:
                require(pin == peer_hashes[parent], "Conditional source changed " + parent)
            else:
                owner = "wiki/sources/" + parent + ".md"
                prior = plan["changes"][owner]["before_sha256"] if owner in plan["changes"] else digest(ROOT / owner)
                require(prior == pin, "Earlier candidate drift " + parent)
        require(approved["mode"] == "full" and not url.startswith("https://docs.stripe.com/stripe-apps/"),
                "Full semantic review required " + key)
        require(("This article has multiple variants." in raw) == row["selector"], "Missing selector " + key)
        if key not in factual and Path(row["target"]).stem in peer_hashes:
            require(Path(row["target"]).stem in early["parents"] and
                    any(x["target"] == row["target"] for x in factual.values()), "Missing parent " + key)
        target = row["target"]
        text, slug = page(target), Path(target).stem
        for catalog in (() if target == "wiki/stripe-index.md" else (co, idx)):
            require(catalog.count("- [[" + slug + "]]") == 1, "Missing or duplicate route " + slug)
        header = parse_frontmatter(split_frontmatter(text)[0] or "")
        link = "[[" + name[:-3] + "|"
        if row["approved_disposition"] == "source_required":
            entry = factual[key]
            require(entry["target"] == target and entry["raw_sha256"] == row["raw_sha256"], key)
            receipt(entry, raw, sessions)
            work = load(ROOT / entry["reviewed_order"])
            pre = load(GENERATION / "format-checks" / key / (str(work["accepted"]) + ".json"))
            approved_attempt = work["attempts"][str(work["accepted"])]
            require(not pre["errors"] and pre["target"] == target and pre["job_id"] == key
                    and pre["concept"] == entry["concept"] and pre["raw_sha256"] == row["raw_sha256"]
                    and pre["source_sha256"] == entry["candidate_sha256"]
                    and pre["receipt_sha256"] == entry["receipt_sha256"]
                    and pre["concept_before_sha256"] == approved_attempt["input"]["concept_sha256"]
                    and pre["checked_at"] <= approved_attempt["reviewer"]["call"]["start"],
                    "Draft validation missing or late " + key)
            expected[name[4:]] = {target}
            owners[target].insert(0, name[4:])
            topic = row["concept"]
            anchor = "November 2026 · " + url.split(".com/", 1)[1]
            if entry["action"] == "create":
                require(header["canonical_url"] == url, "New identity " + key)
                anchor = ""
            else:
                require(text.count("\n## " + anchor + "\n") == 1, "Missing dated section " + key)
            back = "[[" + slug + ("#" + anchor if anchor else "") + "]]"
            require("[[" + Path(topic).stem + "]]" in text and back in page(topic), "Reciprocity " + key)
            heading = "Raw Sources"
        else:
            require(key not in factual and row["approved_disposition"] == "raw_reference", key)
            refs.add(name[4:])
            heading = "Related raw API references"
        section = text.split("\n## " + heading + "\n", 1)[-1].split("\n## ", 1)[0]
        require(text.count("\n## " + heading + "\n") == 1 and section.count(link) == 1, "Raw link " + key)
        if key not in factual:
            caption = section.split(link)[1].split("\n- [[", 1)[0]
            require(row["navigation_caption"] and row["navigation_caption"] in caption and
                    all(s in caption for s in row["scope_terms"]), "Lost navigation scope " + key)
        require(not row["selector"] and not row["variant_labels"] and not row["variant_gaps"]
                and not data["order"]["variants"], "Variant scope " + key)
    require(len(gaps["variants"]) == gaps["selector_pages"] == gaps["links"] == 0 and
            gaps["missing_links"] == gaps["distinct_missing"] == 0 and
            sum(len(x["variant_labels"]) for x in route["entries"]) == gaps["link_occurrences"] == 0,
            "Unexpected selector")
    require(not plan["reciprocal_warnings"], "Check earlier evidence")
    for file in sorted((CAMPAIGN / "coverage").glob("*.json")):
        check = load(file)
        key = file.stem
        row = entries[key]
        ticket = check["call"]["session_sha256"]
        require(ticket not in sessions and check["verdict"] == "approved" and
                not check["required_changes"] and check["owner"] == row["target"] and
                check["raw_sha256"] == row["raw_sha256"] and check["triage_sha256"] == row["receipt_sha256"]
                and check["prior_sha256"] == row["baseline_sha256"], "Coverage issue " + key)
        sessions.add(ticket)
    for sample, directory, audit_entries in [(frozen["triage_audit_ids"].values(), CAMPAIGN, route["entries"]),
                                       (generation["audit_job_ids"], GENERATION, proposal["entries"])]:
        data = load(directory / "coordinator-audits.json")
        hashes = {row["job_id"]: row["receipt_sha256"] for row in audit_entries}
        require(len(sample) == 3 and set(data) in (set(sample), set(hashes)), "Audit coverage")
        for key, audit in data.items():
            session = audit["call"]["session_sha256"]
            require(audit["verdict"] == "pass" and audit["receipt_sha256"] == hashes[key] and
                    session not in sessions, "Independent audit " + key)
            sessions.add(session)

    for stage, pin in ((CAMPAIGN, "triage_expansion_sha256"), (GENERATION, "audit_expansion_sha256")):
        if pin in plan:
            require(digest(stage / "audit-expansion/results.json") == plan[pin], "Audit correction drift")
            expansion = stage / "audit-expansion"
            results = load(expansion / "results.json")
            old = load(expansion / "original-audits.json")
            final = load(stage / "coordinator-audits.json")
            require(set(old) == set(final) and results["original_audits_sha256"] ==
                    digest(expansion / "original-audits.json") and results["accepted_audits_sha256"] ==
                    digest(stage / "coordinator-audits.json"), "Expansion history")
            failed = {k for k, r in old.items() if r["verdict"] != "pass"}
            require(failed == set(results["corrected"]) and failed and
                    all(old[k] == final[k] for k in set(old)-failed), "Audit corrections")
            for key in failed:
                correction = expansion / (key + ".json")
                decision = load(correction)
                earlier = old[key]
                history = load(stage / "attempts" / (key + ".json"))
                prior = history["attempts"][str(history["accepted"]-1)]
                require(digest(correction) == results["corrected"][key] and earlier == decision["prior"]
                        and decision["accepted"] == final[key]["receipt_sha256"]
                        and final[key] == decision["independent_audit"]
                        and earlier["receipt_sha256"] == record_sha(prior["receipt"]) and
                        prior["reviewer"]["result"]["verdict"] == "approved", "Replacement evidence")
                for mark in (earlier, prior["worker"], prior["reviewer"]):
                    session = mark["call"]["session_sha256"]
                    require(session and session not in sessions, "Repeated audit role")
                    sessions.add(session)
    paths = {str(p.relative_to(ROOT)) for p in (ROOT / "wiki/sources").rglob("*.md")}
    paths.update(p for p in plan["changes"] if p.startswith("wiki/sources/"))
    seen, count = defaultdict(set), 0
    for name in paths:
        front, _ = split_frontmatter(page(name))
        fields = parse_frontmatter(front or "")
        if fields.get("type") != "source":
            continue
        if (name.startswith(("wiki/sources/source-stripe-", "wiki/sources/stripe/")) or
                name == "wiki/sources/source-github-stripe-postman.md"):
            count += 1
        files = fields.get("raw_files", [])
        if name in owners:
            require(files[:len(owners[name])] == owners[name], "Attachment order " + name)
        for f in files:
            if f in expected or f in refs:
                require(name not in seen[f], "Duplicate raw " + f)
                seen[f].add(name)
    require(expected == seen and len(refs) == route["counts"]["raw_reference"] and len(owners) == len(proposal["draft_target_groups"]), "Evidence ownership")
    require(count == 2251 + sum(r["action"] == "create" for r in factual.values()) and f"source_count: {count}\n" in co, "Stripe source count")
    if not overlay:
        scheduler = load(CAMPAIGN / "scheduler-audit.json")
        require(scheduler["approved"] and scheduler["calls_in_flight"] == 0 and
                scheduler["peak"] <= 10 and scheduler["admissions_above_active_limit"] == 0 and
                scheduler["reservations"] == len(factual) and
                scheduler["distinct_destinations"] == len(owners), "Scheduling gates")
        result = load(PROMOTION / "results.json")
        progress = load(STANDING / "progress.json")
        audit = load(PROMOTION / "independent-merge-audit.json")
        require(audit["catalog_verification_sha256"] == digest(PROMOTION / "catalog-verification.json")
                and result["scheduler_audit_sha256"] == digest(CAMPAIGN / "scheduler-audit.json")
                and result["overlap_checks_sha256"] == digest(CAMPAIGN / "overlap-decisions.json"), "Review pins")
        require(audit["reviewed_paths"] == {p: v["after_sha256"] for p, v in plan["changes"].items()}
                and audit["checked_navigation_routes"] == plan["navigation_routes"], "Plan coverage")
        require([g["target"] for g in audit["groups"]] == plan["semantic_groups"], "Review groups")
        for decision in audit["groups"]:
            ticket = decision["call"]["session_sha256"]
            require(ticket not in sessions and decision["verdict"] == "approved"
                    and not decision["required_changes"] and all(
                        audit["reviewed_paths"][p] == value for p, value in decision["paths"].items()),
                    "Independent merge review " + decision["target"])
            sessions.add(ticket)
        events = [json.loads(line) for line in (CAMPAIGN / "events.jsonl").read_bytes().splitlines()]
        require(result["events_sha256"] == digest(CAMPAIGN / "events.jsonl"), "Event history drift")
        from coordination import verify_transport
        require(verify_transport(events) == scheduler["transport"], "Lease or recovery drift")
        check_dispatch(events)
        verify_repairs(plan, audit)
        repeated = {j for j, e in entries.items() if load(ROOT / e["reviewed_order"])["accepted"] > 1}
        file = CAMPAIGN / "correction-checks.json"
        require(result["correction_checks_sha256"] == digest(file), "Correction checks drift")
        retained = load(file)["items"]
        require(set(retained) == repeated, "Unverified classification correction")
        for job, sample in retained.items():
            if job not in factual:
                route_entry = entries[job]
                require(sample["receipt_sha256"] == route_entry["receipt_sha256"] and
                        sample["approved_source_sha256"] == digest(ROOT / route_entry["target"]) and
                        sample["excerpts"] == [route_entry["navigation_caption"]] and
                        route_entry["navigation_caption"] in page(route_entry["target"]), "Reference correction")
                continue
            f = factual[job]
            require(sample["source_raw_sha256"] == f["raw_sha256"] and
                    sample["receipt_sha256"] == f["receipt_sha256"] and sample["target"] == f["target"]
                    and sample["approved_source_sha256"] == digest(ROOT / f["target"])
                    and sample["excerpts"] and all(s in page(f["target"]) for s in sample["excerpts"]),
                    "Correction passage changed " + job)
        from coordination import verify_handoffs
        require(verify_handoffs(events) == plan["completeness"], "Handoff coverage")
        from stripe_ingest_coordinator import record_hash
        base = CAMPAIGN / "claim-checks"
        require(record_hash({str(f.relative_to(base)): digest(f) for f in sorted(base.rglob("*.json"))})
                == plan["claim_checks_sha256"], "Handoff changes")
        questions = {key[:12]: group for key, group in groups.items()}
        covered = set()
        for decision in audit["groups"]:
            for key, disposition in decision.get("dispositions", {}).items():
                require(key in questions and key not in covered and isinstance(disposition, str)
                        and disposition.strip() and all(factual[k]["target"] in decision["paths"]
                        for k in questions[key]["jobs"]), "Unchecked comparison " + key)
                covered.add(key)
        require(covered == set(questions), "Unresolved comparisons")
        for path, expected_hash in result["early_check_pins"].items():
            require(digest(ROOT / path) == expected_hash, "Early check drift " + path)
        require(result["status"] == "PASS" and not result["new_global_findings"] and
                not result["commit_push_authorized"] and audit["verdict"] == "approved" and
                not audit["required_changes"] and digest(PROMOTION / "plan.json") == audit["plan_sha256"] and
                result["merge_audit_sha256"] == digest(PROMOTION / "independent-merge-audit.json") and
                result["paths"] == plan["changes"], "Promotion gates")
        require(progress["state"] == "completed" and progress["active_round"] is None and
                progress["pause_checkpoint"]["next_round"] is None and
                progress["unsettled_after_s09"] == 0 and
                progress["ingested_after_s09"] + progress["raw_references_after_s09"] ==
                progress["remaining_queue"] == 3965 and len(progress["rounds"]) == 40,
                "Unsettled campaign")
        require(all(r["open"] == 0 and r["state"] == "round_closed"
                    and r["count"] == r["ingested"] + r["raw_references"] for r in progress["rounds"])
                and progress["rounds"][39]["promotion_results_sha256"] == digest(PROMOTION / "results.json"),
                "Round ledger drift")
    print(f"S49 OK. {len(urls)} identities, {len(factual)} factual, {len(refs)} navigation, "
          f"{len(owners)} factual targets, {count} Stripe sources.")


if __name__ == "__main__":
    verify()
