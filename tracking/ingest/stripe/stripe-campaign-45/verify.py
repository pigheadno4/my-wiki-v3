"""Read-only checks for Stripe S45. Run on the local S45 checkpoint before advancing."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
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
    direct = accepted.get("mode") == "deterministic"
    if direct:
        require(number == 1 and "worker" not in attempt and "source_page" not in accepted
                and accepted["disposition"] == "raw_reference"
                and attempt["coordinator"]["extraction"] == digest(ROOT / "scripts/stripe_ingest_selectors.py"),
                "Invalid selector exception " + job)
    for role in (("reviewer",) if direct else ("worker", "reviewer")):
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


def verify(overlay=None):
    def page(name):
        if overlay and (overlay / name).is_file():
            return (overlay / name).read_text()
        return (ROOT / name).read_text()

    frozen = load(STANDING / "manifest.proposed.json")["rounds"][35]
    route = load(CAMPAIGN / "routing.approved.json")
    generation = load(GENERATION / "manifest.json")
    proposal = load(GENERATION / "promotion.proposed.json")
    plan = load(PROMOTION / "plan.json")
    require(frozen["round_id"] == "S45" and frozen["jobs"] == load(CAMPAIGN / "manifest.json")["jobs"],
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
    inventory = {item["canonical_url"] for item in load(ROOT / gaps["evidence"])}
    missing, visited = set(), 0
    factual = {e["job_id"]: e for e in proposal["entries"]}
    expected, owners = {}, defaultdict(list)
    sessions, urls, refs = set(), set(), set()
    require(len(factual) == len(proposal["entries"]) == route["counts"]["source_required"] and len(route["entries"]) == 100 and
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
    require(digest(ROOT / approval["replay"]) == approval["replay_sha256"], "Replay changed")
    require(all(digest(ROOT / k) == v for k, v in approval["rule_pins"].items()), "Rule drift")
    require(generation["shared_child_slots"] == generation["max_active_sources"] == 10
            and approval["fallback"] == 8 and not approval["publication_authorized"], "Scope")
    from stripe_ingest_selectors import extract
    baselines = load(CAMPAIGN / "selector-parents.json")
    deterministic = set()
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
        if approved.get("mode") == "deterministic":
            parents = {s: (pin, baselines[s].encode()) for s, pin in early["parents"].items()}
            candidate = extract(job, raw, inventory, parents)
            require(candidate and row["selector"] and key not in factual
                    and all(approved[k] == v for k, v in candidate.items())
                    and Path(row["target"]).stem == candidate["target"]
                    and Path(row["concept"]).stem == candidate["concept"]
                    and data["attempts"]["1"]["coordinator"]["parents"] == early["parents"],
                    "Changed extraction or parent " + key)
            deterministic.add(key)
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
        if row["selector"]:
            require("unverified" in section, "Selector qualification " + key)
            caption = section.split(link)[1].split("\n- [[", 1)[0]
            variants = gaps["variants"][key]
            require(variants == data["order"]["variants"] and
                    list(variants) == [v["url"] for v in row["variant_labels"]], "Ordered variants " + key)
            require(set(row["variant_gaps"]) == set(variants) - inventory, "Incorrect gaps " + key)
            for destination, state in variants.items():
                visited += 1
                captured = destination in inventory
                if not captured:
                    missing.add(destination)
                label = re.findall(r"\[([^\[\]\n]+)\]\(" +
                                   re.escape(destination.replace("?", ".md?")) + r"\)", raw)
                suffix = "`?" + destination.split("?", 1)[1] + "`"
                status = "collected separately" if captured else "uncollected"
                require(len(label) == 1 and (label[0] + " " + suffix + " (" + status + ")") in caption
                        and state == ("captured" if captured else "collection gap"),
                        "Variant metadata " + destination)
        for earlier in job["current_source_navigation_links"]:
            require(name[:-3] in page(earlier), "Historical link lost " + key)

    require(len(gaps["variants"]) == 3 and visited == 8 and len(missing) == gaps["distinct_missing"] == 8,
            "Selector totals")
    require(deterministic <= {"stripe-apps-front-end-app-example", "stripe-apps-full-stack-app-example"},
            "Unapproved selector")
    deprecated = "stripe-js-elements-payment-request-button"
    require(deprecated in gaps["variants"] and deprecated not in deterministic
            and "deprecat" in page(entries[deprecated]["target"]).lower(), "Missing deprecation")
    for path, key in plan["reciprocal_warnings"].items():
        item = required[path]
        text = page(path)
        block = item["warning"]
        prior = text.replace(block + "\n\n", "", 1)
        entry = factual[key]
        work = load(ROOT / entry["reviewed_order"])
        accepted = work["attempts"][str(work["accepted"])]
        wording = accepted["worker"]["result"]["concept_warning"]
        correction = load(PROMOTION / "reconciled/stripe-apps.json")
        require(key == correction["job_id"] == "stripe-apps-store-secrets"
                and correction["receipt_sha256"] == entry["receipt_sha256"]
                and correction["old"] == "Secret Store object reference’s statement"
                and correction["new"] == "Secret Store family reference’s statement"
                and digest(ROOT / correction["prior_guide"]["raw"]) == correction["prior_guide"]["sha256"]
                and wording.count(correction["old"]) == 1, "Unverified citation correction")
        wording = wording.replace(correction["old"], correction["new"], 1)
        require(item["contributors"] == [key] and item["review"] == "independent" and
                path in plan["semantic_groups"] and item["shared_only"] and
                text.count(block) == 1 and block.startswith("> [!warning] Contradiction\n> ") and
                wording and wording in block and wording in page(entry["concept"]) and
                ("[[" + Path(entry["target"]).stem + "]]") in block and
                "[!warning] Contradiction" in page(entry["target"]) and
                sha256(prior.encode()).hexdigest() == item["original_sha256"] ==
                plan["changes"][path]["before_sha256"], "Reciprocal warning " + path)
    for sample, directory, entries in [(frozen["triage_audit_ids"].values(), CAMPAIGN, route["entries"]),
                                       (generation["audit_job_ids"], GENERATION, proposal["entries"])]:
        data = load(directory / "coordinator-audits.json")
        hashes = {row["job_id"]: row["receipt_sha256"] for row in entries}
        require(len(sample) == 3 and set(data) in (set(sample), set(hashes)), "Audit coverage")
        for key, audit in data.items():
            session = audit["call"]["session_sha256"]
            require(audit["verdict"] == "pass" and audit["receipt_sha256"] == hashes[key] and
                    session not in sessions, "Independent audit " + key)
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
    require(count == 1927 + sum(r["action"] == "create" for r in factual.values()) and f"source_count: {count}\n" in co, "Stripe source count")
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
        for path, expected_hash in result["early_check_pins"].items():
            require(digest(ROOT / path) == expected_hash, "Early check drift " + path)
        require(result["status"] == "PASS" and not result["new_global_findings"] and
                not result["commit_push_authorized"] and audit["verdict"] == "approved" and
                not audit["required_changes"] and digest(PROMOTION / "plan.json") == audit["plan_sha256"] and
                result["merge_audit_sha256"] == digest(PROMOTION / "independent-merge-audit.json") and
                result["paths"] == plan["changes"], "Promotion gates")
        require(progress["rounds"][36]["state"] == "queued" and progress["state"] == "paused",
                "Campaign must pause before S46")
        require(progress["rounds"][35]["promotion_results_sha256"] == digest(PROMOTION / "results.json")
                and progress["rounds"][35]["state"] == "round_closed" and
                progress["unsettled_after_s09"] == 365 and progress["pause_checkpoint"]["next_round"] == "S46",
                "Progress pins")
    print(f"S45 OK. {len(urls)} identities, {len(factual)} factual, {len(refs)} navigation, "
          f"{len(owners)} factual targets, {count} Stripe sources.")


if __name__ == "__main__":
    verify()
