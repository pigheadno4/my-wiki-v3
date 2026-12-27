"""Offline S48. Use --detect to freeze findings without loading the merge decisions."""
import argparse
from collections import Counter
import json
from pathlib import Path
import runpy
import sys
from time import perf_counter

HERE = Path(__file__).resolve().parent
OLD = HERE.with_name("2026-12-26-s47-completeness")
sys.path.insert(0, str(OLD))
from restore import ROOT, load, pin, require, record_hash
from stripe_ingest_checks import check_claims, ReviewIndex

C = HERE.parents[2] / "stripe-campaign-48"
H = C / "source-generation"
M = H / "promotion"
previous = runpy.run_path(str(OLD / "replay.py"))
sys.path.insert(0, str(HERE))


def snapshot(folder):
    files = {str(p.relative_to(folder)): pin(p) for p in sorted(folder.rglob("*")) if p.is_file()}
    return dict(files=len(files), sha256=record_hash(files))


def verify_pins(spec):
    for path in (C, C.with_name("stripe-campaign-47"), C.with_name("stripe-campaign-46"),
                 OLD, C.parent / "remaining-ingestion"):
        require(snapshot(path) == spec[path.name], "Control drift " + path.name)
    require(pin(C.parent / "remaining-ingestion/progress.json") == spec["progress_sha256"], "Progress")
    for item, key in (("before-edits", "edits"), ("timeout", "timeout"), ("detection", "detection")):
        require(pin(HERE / (item + ".json")) == spec[key + "_sha256"], "Changed " + item)
    require(all(pin(ROOT / k) == v for k, v in spec["updated_rules"].items()), "Rule drift")
    require(pin(HERE / "replay.py") == spec["detector_sha256"], "Detector changed")
    require(pin(HERE / "validation.json") == spec["validation_sha256"], "Validation drift")
    tests = load(HERE / "validation.json")
    require(tests["registry_failures"] == load(M / "results.json")["tests"]["unchanged_registry_failures"]
            and all(pin(ROOT / k) == v for k, v in tests["test_files"].items()), "Test baseline drift")
    progress = load(C.parent / "remaining-ingestion/progress.json")
    require(progress["state"] == "paused" and progress["pause_checkpoint"]["next_round"] == "S49",
            "Unexpected campaign state")


def scan_handoffs():
    rows = {}
    for order in load(C / "manifest.json")["jobs"]:
        job = order["job_id"]
        raw = (ROOT / order["raw_path"]).read_bytes().decode()
        for phase, folder in [("triage", C), ("source", H)]:
            path = folder / "attempts" / (job + ".json")
            if not path.is_file():
                continue
            for n, attempt in load(path)["attempts"].items():
                worker = attempt["worker"]
                require(worker["call"]["answer_sha256"] == record_hash(worker["result"]), "Worker")
                rows[phase, job, n] = check_claims(order, raw, worker["result"])
    return rows


def prepare(arrivals, version, engine=ReviewIndex):
    """Capture the first time each exact version is available, even when later superseded."""
    index = engine(version)
    ready = {}
    for when, order, attempt, raw in arrivals:
        index.add(order, attempt, raw)
        live = {g["dependency"] for g in index.candidates()}
        for draft in index.proposals():
            require(draft["dependency"] in live, "Stale proposal")
            ready.setdefault(draft["dependency"], when)
    groups, drafts = index.candidates(), index.proposals()
    active = {d["dependency"] for d in drafts}
    return index, dict(candidates=groups, proposals=drafts, first_seen=ready,
                       retired=sorted(ready.keys() - active))


def detect():
    rules = {k: pin(ROOT / k) for k in load(C / "execution-authorization.json")["rule_pins"]}
    _, arrivals = previous["inputs"](C)
    rows = scan_handoffs()
    require(len(arrivals) == 92 and len(rows) == 210, "Incomplete batch")
    index, found = prepare(arrivals, record_hash(rules))
    frozen = dict(rules=rules, handoffs=dict(Counter(k[0] for k in rows)),
                  checks_sha256=record_hash(sorted(rows.items())),
                  findings=[v for v in rows.values() if v["findings"]], **found)
    return frozen, index, arrivals, rows


def replay(detect_only):
    started = perf_counter()
    frozen, index, arrivals, rows = detect()
    if detect_only:
        return frozen
    spec = load(HERE / "manifest.json")
    fingerprint = record_hash(frozen)
    require(fingerprint == spec["detection_sha256"], "Detection drift")
    verify_pins(spec)
    from assess import grade, historical
    from reconstruct import rebuild, historical_verifier
    from timing import benchmark, estimate
    quality, targets = grade(frozen, index, arrivals, rows)
    regression = historical(previous)
    outputs = rebuild(spec, {o["job_id"]: a for _, o, a, _ in arrivals}, targets)
    validation, baseline = historical_verifier(spec)
    setup_time = perf_counter() - started
    local = benchmark(prepare, arrivals, frozen, baseline)
    timeline = estimate(previous["events"](C), frozen, local)
    require(record_hash(frozen) == fingerprint, "Changed findings")
    verify_pins(spec)
    return dict(model_calls=0, wiki_writes=0, detection_sha256=fingerprint,
                replay_code={p.name: pin(p) for p in sorted(HERE.glob("*.py"))},
                quality=quality, regression=regression, outputs=outputs, verification=validation,
                verified_controls=True, seconds_before_benchmark=round(setup_time, 4),
                local=local, timeline=timeline, replay_seconds=round(perf_counter()-started, 4))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--detect", action="store_true")
    print(json.dumps(replay(parser.parse_args().detect), indent=2, ensure_ascii=False))
