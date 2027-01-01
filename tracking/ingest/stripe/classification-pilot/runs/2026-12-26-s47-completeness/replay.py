"""Offline S47 replay. Detection sees only worker output and pre-audit source approvals."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from time import perf_counter

from restore import (CONTROL, OLD, GEN, HERE, ROOT, historical_verifier, load, pin,
                     rebuild, verify_pins)
from stripe_ingest_merge import require
from stripe_ingest_coordinator import record_hash
from stripe_ingest_checks import check_claims, ReviewIndex

RULES = ["rules/ingest.md", "rules/ingest-roles.md", "rules/psp/stripe.md",
         "scripts/stripe_ingest_checks.py", "scripts/stripe_ingest_coordinator.py",
         "scripts/stripe_ingest_merge.py"]


def events(folder):
    return [json.loads(line) for line in (folder / "events.jsonl").read_bytes().splitlines()]


def inputs(folder):
    """Stop at the first release per job. No audit, chosen final attempt, or merge data."""
    factual = folder / "source-generation"
    released = {}
    for event in events(folder):
        if event["op"] == "sources_end":
            break
        if event["op"] == "release":
            require(event["job"] not in released, "Ambiguous initial approval")
            released[event["job"]] = event["time"]
    jobs = {j["job_id"]: j for j in load(factual / "manifest.json")["jobs"]}
    require(set(released) == set(jobs), "Factual scope")
    handoffs, initial = [], []
    for job in load(folder / "manifest.json")["jobs"]:
        key = job["job_id"]
        raw = (ROOT / job["raw_path"]).read_bytes().decode()
        require(sha256(raw.encode()).hexdigest() == job["raw_sha256"], "Raw changed " + key)
        for area in (folder, factual):
            if area == factual and key not in jobs:
                continue
            attempts = load(area / "attempts" / (key + ".json"))["attempts"]
            for n, attempt in attempts.items():
                worker = attempt["worker"]
                if area == factual and worker["call"]["end"] > released[key]:
                    continue
                require(worker["call"]["job"] == key and
                        worker["call"]["answer_sha256"] == record_hash(worker["result"]),
                        "Worker output changed " + key)
                if folder == CONTROL:
                    handoffs.append((job, raw, int(n), worker))
                if area == factual and "reviewer" in attempt:
                    review = attempt["reviewer"]
                    if review["result"]["verdict"] == "approved" and review["call"]["end"] <= released[key]:
                        initial.append((released[key], jobs[key], attempt, raw))
    require(Counter(a[1]["job_id"] for a in initial) == Counter(jobs.keys()), "Missing initial drafts")
    return handoffs, sorted(initial, key=lambda row: row[0])


def screen(handoffs):
    flags, receipts = [], {}
    for order, raw, n, worker in handoffs:
        row = check_claims(order, raw, worker["result"])
        key = (row["stage"], row["job"], n)
        require(key not in receipts, "Duplicate handoff")
        receipts[key] = row["result_sha256"]
        if row["findings"]:
            flags.append(dict(**row, attempt=n, worker_end=worker["call"]["end"]))
    return dict(findings=flags, checked=dict(Counter(k[0] for k in receipts)),
                inputs_sha256=record_hash(sorted(receipts.items())))


def prepare(approved, version, engine=ReviewIndex):
    """Use the actual order of releases, allowing later contributors to supersede a proposal."""
    index = engine(version)
    ready, versions = {}, {}
    for when, job, attempt, raw in approved:
        index.add(job, attempt, raw)
        for question in index.candidates():
            ready.setdefault(question["dependency"], when)
        if isinstance(index, ReviewIndex):
            for draft in index.proposals():
                versions.setdefault(draft["dependency"], when)
    questions = index.candidates()
    active = [dict(**group, ready_at=ready[group["dependency"]]) for group in questions]
    drafts = index.proposals() if isinstance(index, ReviewIndex) else []
    return index, dict(candidates=active, proposals=drafts, proposal_versions=len(versions),
                       retired_versions=len(versions)-len(drafts))


def detect():
    rules = {file: pin(ROOT / file) for file in RULES}
    version = record_hash(rules)
    handoffs, initial = inputs(CONTROL)
    _, earlier = inputs(OLD)
    require(len(initial) == 93 and len(earlier) == 73, "Wrong cohort")
    screened = screen(handoffs)
    current, found = prepare(initial, version)
    old, previous = prepare(earlier, version)
    frozen = dict(rules=rules, early=screened, S47=found, S46=previous)
    return frozen, handoffs, initial, earlier, current, old


def replay(scan_only=False):
    start = perf_counter()
    frozen, handoffs, initial, earlier, current, old = detect()
    fingerprint = record_hash(frozen)
    if scan_only:
        return frozen
    # Grading and historical edits are available only after fixing the above results.
    spec = verify_pins()
    require(fingerprint == spec["detection_sha256"] == pin(HERE / "detection.json"), "Detection drift")
    from grading import grade, accepted_inputs
    from schedule import benchmark, estimate
    quality, approved, targets, repairs = grade(frozen, initial, current, old)
    final = accepted_inputs(GEN)
    outputs = rebuild(spec, final, {j["job_id"]: a for _, j, a, _ in earlier}, targets)
    validation = historical_verifier()
    require(record_hash(frozen) == fingerprint, "Modified during grading")
    checked = perf_counter() - start
    local = benchmark(screen, prepare, handoffs, initial, repairs, frozen, approved)
    timeline = estimate(events(CONTROL), load(CONTROL / "metrics.json"), frozen, local)
    require(verify_pins() == spec, "Control changed during replay")
    return dict(requests=0, wiki_writes=0, detection_sha256=fingerprint,
                replay_code={p.name: pin(p) for p in sorted(HERE.glob("*.py"))},
                quality=quality, outputs=outputs, verification=validation,
                seconds_before_benchmark=round(checked, 4), local=local, timeline=timeline)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--detect", action="store_true", help="Stop before historical grading")
    print(json.dumps(replay(parser.parse_args().detect), indent=2, ensure_ascii=False))
