"""Read-only S49 replay. Refuse to grade until the first pass matches the frozen detection."""
from collections import Counter
from copy import deepcopy
import json
from time import perf_counter

from detect import (CONTROL, GEN, HERE, PROMOTION, ROOT, check_claims, detect, load,
                    pin, record_hash, require, worker_result)
from history import historical_checks, reconstruct, regressions, verify_controls
from timing import benchmark, estimate


def all_attempts():
    rows, approved = {}, {}
    for order in load(CONTROL / "manifest.json")["jobs"]:
        job = order["job_id"]
        raw = (ROOT / order["raw_path"]).read_bytes().decode()
        for phase, folder in (("triage", CONTROL), ("source", GEN)):
            path = folder / "attempts" / (job + ".json")
            if phase == "source" and not path.exists():
                continue
            archive = load(path)
            approved[phase, job] = archive["accepted"]
            for n, attempt in archive["attempts"].items():
                worker, review = attempt["worker"], attempt["reviewer"]
                value = worker_result(worker)
                saved = load(CONTROL / "claim-checks" / phase / job / (n + ".json"))
                require(worker["call"]["job"] == review["call"]["job"] == job and
                        worker["call"]["end"] <= saved["at"] <= review["call"]["start"] and
                        worker["call"]["session_sha256"] != review["call"]["session_sha256"] and
                        review["result"]["review_scope"] == "full" and
                        saved["result_sha256"] == record_hash(value) and int(n) == saved["attempt"],
                        "Unbound check " + job)
                rows[phase, job, int(n)] = (order, raw, value)
    return rows, approved


def grade_webhook(rows, frozen):
    key = "webhooks"
    one = rows["triage", key, 1]
    two = rows["triage", key, 2]
    flag, = frozen["signals"][0]["findings"]
    lines = one[1].splitlines()
    require(flag["field"] == "q1" and flag["claim"] in one[2]["q1"] and
            "thin" not in flag["claim"].lower() and "thin" in flag["question"].lower() and
            flag["lines"] == [435, 462, 473, 516, 518] and
            flag["evidence"] == [lines[n-1] for n in flag["lines"]], "Scope or evidence mismatch")
    prior = load(CONTROL / "audit-expansion/original-audits.json")
    final = load(CONTROL / "coordinator-audits.json")
    record = load(CONTROL / "audit-expansion/webhooks.json")
    old, new = (load(CONTROL / "attempts/webhooks.json")["attempts"][n] for n in ("1", "2"))
    require(set(prior) == set(final) == {o["job_id"] for o in load(CONTROL / "manifest.json")["jobs"]}
            and [j for j, a in prior.items() if a["verdict"] != "pass"] == [key]
            and all(a["verdict"] == "pass" for a in final.values()), "Audit population changed")
    require(old["reviewer"]["result"]["verdict"] == new["reviewer"]["result"]["verdict"] == "approved"
            and prior[key]["verdict"] == "partial" and "Clover+ thin" in prior[key]["reason"]
            and prior[key] == record["prior"] and final[key] == record["independent_audit"]
            and record["prior_receipt"] == record_hash(old["receipt"]) == prior[key]["receipt_sha256"]
            and record["accepted"] == record_hash(new["receipt"]) == final[key]["receipt_sha256"]
            and all(prior[j] == final[j] for j in prior if j != key), "Correction chain")
    answers = load(CONTROL / "actual-query-answers.json")[key]
    corrected = two[2]["q1"]
    snapshot, thin = [s for s in corrected.split(". ") if "event.context" in s or "Stripe-Context" in s]
    require(all(answers[q] == two[2][q] for q in ("q1", "q2"))
            and all(word in snapshot for word in ("snapshot", "account-specific API key"))
            and all(word in thin for word in ("Clover+", "organization", "thin", "except", "fetchEvent()",
                                              "fetchRelatedObject()", "automatically")), "Wrong accepted answer")
    checked = load(CONTROL / "correction-checks.json")["items"][key]
    require(checked["approved_source_sha256"] == pin(ROOT / checked["target"]) and
            any(all(t in line for t in ("event.context", "account-specific API key", "Clover+", "thin",
                                        "Stripe-Context", "fetchRelatedObject", "fetchEvent"))
                for line in checked["excerpts"]), "Source lost context")
    # Check single deletions on the corrected claim while leaving the rest of the answer intact.
    mutations = {}
    for label, term in (("format", "thin"), ("version", "Clover+"), ("account", "organization"),
                        ("first_exception", ".fetchRelatedObject()"), ("second_exception", ".fetchEvent()")):
        altered = deepcopy(two[2])
        require(term in thin, "Missing test term")
        altered["q1"] = corrected.replace(thin, thin.replace(term, "", 1), 1)
        lead, = check_claims(two[0], two[1], altered)["findings"]
        require(lead["field"] == "q1" and lead["kind"] == "webhook_context", label)
        mutations[label] = lead["question"]
    return dict(original_review="approved", original_audit=prior[key]["verdict"],
                audit_reason=prior[key]["reason"], corrected_review="approved", corrected_audit="pass",
                accepted_snapshot=snapshot, accepted_thin=thin, corrected_source=checked["target"],
                unchanged_other_audits=len(final)-1, detected_mutations=mutations)


def compare(rows, approved, original, frozen):
    changes = []
    for (phase, job, n), args in rows.items():
        prior = original(*args)
        saved = load(CONTROL / "claim-checks" / phase / job / f"{n}.json")
        require(all(saved[k] == v for k, v in prior.items()) and not prior["findings"], "Old result " + job)
        fresh = check_claims(*args)
        if fresh != prior:
            changes.append((phase, job, n))
            require([fresh] == frozen["signals"] and approved[phase, job] != n, "Changed accepted result")
    require(changes == [("triage", "webhooks", 1)], "Unexpected changes")
    quality = load(CONTROL / "metrics.json")["quality"]
    routes = load(CONTROL / "routing.approved.json")["entries"]
    refs = {r["job_id"] for r in routes if r["approved_disposition"] == "raw_reference"}
    source = {j for phase, j in approved if phase == "source"}
    merge = load(PROMOTION / "independent-merge-audit.json")
    require(len(rows) == 138 and len(approved) == 126 and len(refs) == 4 and len(source) == 61
            and source == {r["job_id"] for r in routes} - refs
            and len(merge["groups"]) == 14 and all(g["verdict"] == "approved" for g in merge["groups"])
            and len(load(GEN / "coordinator-audits.json")) == 3, "Lost coverage")
    return dict(classification=grade_webhook(rows, frozen), attempts=dict(Counter(k[0] for k in rows)),
                prior_findings=0, updated_findings=1, other_changed_checks=0,
                accepted_handoffs_unchanged=len(approved), raw_references=len(refs), sources=len(source),
                retained_first_attempts=dict(Counter(k[0] for k, n in approved.items() if n == 1)),
                reviewed_merge_groups=len(merge["groups"]), historical=quality)


def replay():
    started = perf_counter()
    frozen = detect()
    spec = load(HERE / "manifest.json")
    require(frozen == load(HERE / "detection.json") and record_hash(frozen) == spec["detection_sha256"]
            and frozen["counts"] == {"webhook_context": 1}, "Unfrozen first pass")
    verify_controls(spec)
    verification, original = historical_checks(spec)
    rows, approved = all_attempts()
    quality = compare(rows, approved, original, frozen)
    pages = reconstruct(spec)
    previous = regressions()
    events = [json.loads(line) for line in (CONTROL / "events.jsonl").read_bytes().splitlines()]
    local = benchmark([args for k, args in rows.items() if k[0] == "triage"], original)
    timeline = estimate(events, local)
    verify_controls(spec)
    return dict(model_calls=0, wiki_writes=0, verified_controls=True, original_verification=verification,
                detection_sha256=record_hash(frozen), manifest_sha256=pin(HERE / "manifest.json"),
                replay_code={p.name: pin(p) for p in sorted(HERE.glob("*.py"))},
                quality=quality, reconstructed=pages, prior_regressions=previous, local=local,
                timeline=timeline, offline_elapsed_seconds=round(perf_counter()-started, 3))


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, indent=2))
