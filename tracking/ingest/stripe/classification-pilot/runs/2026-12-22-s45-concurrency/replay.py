"""Offline S45 preflight, paired schedule estimates and concurrent evidence checks.

Run at the S45 checkpoint with Python 3.10+. Writes only to temporary directories.
"""

from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from contextlib import redirect_stdout
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
import json
from pathlib import Path
import statistics
import sys
from tempfile import TemporaryDirectory
import threading
import time

from timing import estimate, require, trace

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
S45 = HERE.parents[2] / "stripe-campaign-45"
GEN = S45 / "source-generation"
MERGE = GEN / "promotion"
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_preflight import conflicts, launch_failure, scan_index
from stripe_ingest_scheduler import CallPool, Destinations


def load(path):
    return json.loads(path.read_bytes())


def digest(data):
    return sha256(data).hexdigest()


def pin(path):
    return digest(path.read_bytes())


def frozen_control():
    """Use the original verifier with its exact historical rule bytes in a private root."""
    for name, expected in load(HERE / "manifest.json")["control_sha256"].items():
        require(pin(ROOT / name) == expected, "Control changed " + name)
    spec = spec_from_file_location("s45_control", S45 / "verify.py")
    control = module_from_spec(spec)
    spec.loader.exec_module(control)
    stripe = "rules/psp/stripe.md"
    body = (ROOT / stripe).read_text()
    start = body.index("### Stripe round preflight\n")
    stop = body.index("### Stripe coordinator and merge checks\n", start)
    prior = (body[:start] + body[stop:]).encode()
    require(digest(prior) == load(S45 / "execution-authorization.json")["rule_pins"][stripe],
            "Cannot reconstruct original provider rules")
    with TemporaryDirectory() as folder:
        snapshot = Path(folder)
        for name in ("raw", "wiki", "tracking", "scripts", "CLAUDE.md"):
            (snapshot / name).symlink_to(ROOT / name)
        (snapshot / stripe).parent.mkdir(parents=True)
        (snapshot / stripe).write_bytes(prior)
        for name in ("rules/ingest.md", "rules/ingest-roles.md"):
            (snapshot / name).symlink_to(ROOT / name)
        control.ROOT = snapshot
        with redirect_stdout(StringIO()) as log:
            control.verify()
        control.ROOT = ROOT
    return control, log.getvalue().strip()


def preflight(routes, events):
    archived = load(S45 / "launcher-errors.json")["events"]
    errors = [x for x in archived if x["op"] == "call_error"]
    require(len(errors) == 18 and all(launch_failure(x["error"]) == "local_permissions"
                                       for x in errors), "Missing launcher signal")
    probes = load(HERE / "launcher.json")
    require(not probes["blocked_session"]["ready"] and probes["recovered_session"]["ready"]
            and probes["model_requests"] == 0, "Unexpected handshake")
    anchor = load(MERGE / "index-anchor.json")
    current = (ROOT / anchor["path"]).read_text()
    # Remove only the S45 catalogue additions and reverse the single approved anchor edit.
    stripped = current[:current.index("### Stripe documentation S45\n")] + current[current.index("## Concepts\n"):]
    fixed = stripped[:stripped.index("- [[stripe-fee-credits]]")] + stripped[stripped.index("- [[stripe-security]]"):]
    before = fixed.replace(anchor["new"], anchor["old"], 1).encode()
    require(digest(before) == anchor["prior"], "Baseline index mismatch")
    samples = []
    for _ in range(21):
        start = time.perf_counter()
        scan = scan_index(before)
        affected = conflicts(scan, routes, before)
        samples.append((time.perf_counter() - start) * 1000)
    require(list(affected) == [Path(anchor["target"]).stem], "Missed or extra conflict")
    factual = {"entries": [r for r in routes["entries"] if r["approved_disposition"] == "source_required"]}
    require(not conflicts(scan, factual, before), "Unexpected factual target collision")
    heading = anchor["new"].split("#", 1)[1].split("]]", 1)[0]
    require((ROOT / anchor["target"]).read_text().count("## " + heading + "\n") == 1,
            "Unverified section destination")
    for data in (fixed.encode(), current.encode()):
        clean = scan_index(data)
        require(not conflicts(clean, routes, data), "Unresolved destination")
    starts = [x["time"] for x in events if x["op"] == "composition_start"]
    return dict(archived_permission_errors=len(errors), launcher=probes, affected=affected,
                historical_launcher_burst_s=round(archived[-1]["time"] - archived[0]["time"], 3),
                historical_gap_between_first_two_composition_starts_s=round(starts[1] - starts[0], 3),
                prior_index_sha256=scan["index_sha256"], prior_duplicate_slugs=len(scan["duplicates"]),
                final_duplicate_slugs=len(clean["duplicates"]), final_affected=0,
                scan_and_route_median_ms=round(statistics.median(samples), 3), samples=len(samples))


def check_source(control, entry, calls):
    job = entry["job_id"]
    raw = (ROOT / entry["raw_path"]).read_bytes()
    require(digest(raw) == entry["raw_sha256"], "Evidence drift " + job)
    control.receipt(entry, raw.decode(), set())
    record = load(ROOT / entry["reviewed_order"])
    attempts = record["attempts"]
    expected = [(step[role]["call"]["start"], step[role]["call"]["answer_sha256"])
                for step in attempts.values() for role in ("worker", "reviewer") if role in step]
    require([(c["start"], c["answer"]) for c in calls if c["status"] == "returned"] == expected,
            "Timing and saved answers disagree " + job)
    final = attempts[str(record["accepted"])]
    receipt = final["receipt"]
    suggestion, = receipt["suggestions"]["concepts"]
    require(suggestion["update_id"] == job and suggestion["target_path"] == entry["concept"],
            "Unapproved update " + job)
    return receipt["source_page"], len(final["grounding"]), control.record_sha(suggestion)


def reconcile(entries, checked, plan):
    """Replay the approved changes in manifest order after all contributors finish."""
    outputs = {}
    amendments = 0
    for key, entry in entries.items():
        target = entry["target"]
        text, _, _ = checked[key]
        patch = MERGE / "reconciled" / (Path(target).stem + ".json")
        if patch.is_file():
            change = load(patch)
            require(change["target"] == target and change["before_correction"] == digest(text.encode()),
                    "Correction base " + key)
            for other in change["contributors"]:
                require(other["job_id"] in checked and all(
                    other[k] == entries[other["job_id"]][k] for k in ("receipt_sha256", "raw_sha256")),
                    "Changed dependency " + key)
            changes = change.get("replacements", [])
            if "warning" in change:
                changes = [("\n## Related\n", "\n" + change["warning"] + "\n\n## Related\n")]
            for old, new in changes:
                require(text.count(old) == 1, "Ambiguous correction " + key)
                text = text.replace(old, new, 1)
            amendments += 1
        outputs[target] = digest(text.encode())
        require(outputs[target] == plan["changes"][target]["after_sha256"], "Page drift " + key)
    require(len(outputs) == 93 and amendments == 5, "Source reconciliation")
    return dict(pages=len(outputs), reconciled=amendments, quotes=sum(r[1] for r in checked.values()),
                sources_sha256=digest(json.dumps(outputs, sort_keys=True).encode()),
                suggestions_sha256=digest(json.dumps([checked[k][2] for k in entries]).encode()))


def local_run(slots, entries, chains, plan, control):
    """Time real concurrent receipt checks separately from the estimated service times."""
    ready = Destinations((k, e["target"]) for k, e in entries.items())
    busy, checked = {}, {}
    with TemporaryDirectory() as folder:
        pool = CallPool(Path(folder), slots, slots)
        first_wave = threading.Barrier(slots, timeout=10)

        def worker(job, first):
            lease = pool.try_acquire()
            require(lease is not None, "Admission overflow")
            with lease:
                if first:
                    first_wave.wait()
                return check_source(control, entries[job], chains[job])

        start = time.perf_counter()
        cpu = time.thread_time()
        with ThreadPoolExecutor(max_workers=slots) as threads:
            while ready.ready or busy:
                while ready.ready and len(busy) < slots:
                    job = ready.take()
                    busy[threads.submit(worker, job, not checked)] = job
                done, _ = wait(busy, return_when=FIRST_COMPLETED)
                for task in done:
                    job = busy.pop(task)
                    checked[job] = task.result()
                    ready.finish(job, approved=True)
        result = reconcile(entries, checked, plan)
        cpu_ms = (time.thread_time() - cpu) * 1000
        return result, dict(wall_ms=round((time.perf_counter() - start) * 1000, 3),
                            coordinator_thread_cpu_ms=round(cpu_ms, 3))


def benchmark(entries, chains, plan, control):
    samples = {8: [], 10: []}
    baseline = None
    for pair in range(13):
        for slots in ((8, 10) if pair % 2 == 0 else (10, 8)):
            result, measured = local_run(slots, entries, chains, plan, control)
            if baseline is None:
                baseline = result
            require(result == baseline, "Order-dependent output")
            if pair:
                samples[slots].append(measured)
    return {str(n): {"peak_leases": n, "samples": rows, "verified": baseline,
                     "median": {k: round(statistics.median(x[k] for x in rows), 3) for k in rows[0]}}
            for n, rows in samples.items()}


def run():
    control, verified = frozen_control()
    routes = load(S45 / "routing.approved.json")
    manifest = load(GEN / "manifest.json")
    entries = {e["job_id"]: e for e in load(GEN / "promotion.proposed.json")["entries"]}
    require(list(entries) == manifest["job_ids"] == routes["job_ids_by_disposition"]["source_required"],
            "Different cohort")
    events = [json.loads(s) for s in (S45 / "events.jsonl").read_text().splitlines()]
    chains = trace(events, manifest)
    estimates, schedules = estimate(chains, load(S45 / "metrics.json"))
    plan = load(MERGE / "plan.json")
    audit = load(MERGE / "independent-merge-audit.json")
    prior = [v for group in audit["groups"] for v in group["prior_reviews"]]
    findings = [v["target"] for v in prior if v["verdict"] == "changes_requested"]
    require(len(prior) == 4 and len(findings) == 2 and len(audit["groups"]) == 14, "Merge review chain")
    return dict(mode="offline", model_requests=0, historical_verification=verified,
                preflight=preflight(routes, events), source_timing=estimates,
                schedule_fingerprints={k: digest(json.dumps(v).encode()) for k, v in schedules.items()},
                saved_quality=dict(first_pass=sum(e["attempt"] == 1 for e in entries.values()),
                                   fixed_source_audits=manifest["audit_job_ids"],
                                   prior_findings=findings, rechecks=len(prior),
                                   final_merge_approvals=len(audit["groups"]), paths=len(plan["changes"])),
                local_measurements=benchmark(entries, chains, plan, control))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
