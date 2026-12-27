"""Read-only S46 regression at its checkpoint. No service, model or wiki writes."""

from contextlib import redirect_stdout
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
import json
from pathlib import Path
from statistics import median
import sys
from tempfile import TemporaryDirectory
from time import perf_counter, process_time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
S46 = HERE.parents[2] / "stripe-campaign-46"
GEN = S46 / "source-generation"
MERGE = GEN / "promotion"
PROGRESS = S46.parent / "remaining-ingestion/progress.json"
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_coordinator import ConflictIndex, record_hash
from stripe_ingest_merge import digest, require
from rebuild import rebuild
from timing import estimate


def load(path):
    return json.loads(path.read_bytes())


def pin(path):
    return sha256(path.read_bytes()).hexdigest()


def historical_verifier():
    """Undo the three inserted rule sections privately, verifying the original hashes."""
    spec = spec_from_file_location("s46_saved", S46 / "verify.py")
    control = module_from_spec(spec)
    spec.loader.exec_module(control)
    sections = {
        "rules/ingest.md": [
            ("### Share idle classification slots", "**Pipeline safeguards for the isolated replay.**"),
            ("### Prepare conflicting claims during drafting", "Validation is layered rather than repeated")],
        "rules/psp/stripe.md": [
            ("### Stripe overlap scheduling and conflict preparation", "## Known `url_fixups`")]}
    pins = load(S46 / "execution-authorization.json")["rule_pins"]
    with TemporaryDirectory() as folder:
        private = Path(folder)
        for name in ("raw", "wiki", "tracking", "scripts", "CLAUDE.md"):
            (private / name).symlink_to(ROOT / name)
        for name, removes in sections.items():
            text = (ROOT / name).read_text()
            for start, end in removes:
                i = text.index(start)
                text = text[:i] + text[text.index(end, i):]
            require(digest(text) == pins[name], "Historical rule mismatch " + name)
            (private / name).parent.mkdir(exist_ok=True, parents=True)
            (private / name).write_text(text)
        (private / "rules/ingest-roles.md").symlink_to(ROOT / "rules/ingest-roles.md")
        control.ROOT = private
        with redirect_stdout(StringIO()) as out:
            control.verify()
        return out.getvalue().strip()


def scan(inputs, rule_pin, incremental):
    index = ConflictIndex(rule_pin)
    ready = {}
    for released, job, attempt, raw in inputs:
        index.add(job, attempt, raw)
        if incremental:
            for c in index.candidates():
                # A later supporting guide changes the full set used for the check.
                ready.setdefault(c["dependency"], released)
    return index, index.candidates(), ready


def prepare():
    """Inputs end at the approved drafts. Never consult final pages, grading or merge decisions here."""
    rules = {s: pin(ROOT / s) for s in
             ("rules/ingest.md", "rules/psp/stripe.md", "scripts/stripe_ingest_coordinator.py")}
    jobs = load(GEN / "manifest.json")["jobs"]
    inputs, quotes = [], 0
    released = {}
    with (S46 / "events.jsonl").open() as events:
        for line in events:
            event = json.loads(line)
            if event["op"] == "sources_end":
                break
            if event["op"] == "release":
                released[event["job"]] = event["time"]
    for j in jobs:
        job = j["job_id"]
        log = load(GEN / "attempts" / (job + ".json"))
        attempt = log["attempts"][str(log["accepted"])]
        require(attempt["reviewer"]["call"]["end"] <= released[job], "Premature review " + job)
        inputs.append((released[job], j, attempt, (ROOT / j["raw_path"]).read_bytes().decode()))
        quotes += len(attempt["grounding"])
    require(len(inputs) == len(released) == 73, "Wrong source sample")
    inputs.sort(key=lambda x: x[0])
    index, found, ready = scan(inputs, record_hash(rules), True)
    # Freeze the exact side-by-side evidence before the historical answer key is loaded.
    frozen = record_hash(found)
    return rules, inputs, index, found, frozen, ready, quotes


def benchmark(inputs, rules_hash, frozen, repetitions=11):
    """Same loaded inputs, contrasting incremental with a single late pass. No network latency."""
    samples = {True: [], False: []}
    for i in range(repetitions + 1):
        for mode in ((True, False) if i % 2 else (False, True)):
            wall, cpu = perf_counter(), process_time()
            _, groups, _ = scan(inputs, rules_hash, mode)
            times = (perf_counter() - wall, process_time() - cpu)
            require(record_hash(groups) == frozen, "Inconsistent comparison")
            if i:
                samples[mode].append(times)
    return {("during_drafting" if mode else "after_drafting"):
            dict(passes=len(pairs), median_ms=round(1000*median(a for a, b in pairs), 3),
                 median_cpu_ms=round(1000*median(b for a, b in pairs), 3))
            for mode, pairs in samples.items()}


def grade(index, groups, cases, rejected):
    """Require the actual subjects, sides, sources, and line locations, not just six flags."""
    expected = {(g, i) for g, r in rejected.items() for i in range(len(r["required_changes"]))}
    require(len(cases) == len(expected) == 6 and expected == {(c["group"], c["issue"]) for c in cases},
            "Incomplete issue set")
    results, negatives = [], 0
    by_id = {(c["kind"], c["subject"]): c for c in groups}
    for case in cases:
        key = case["kind"], case["subject"]
        question = rejected[case["group"]]["required_changes"][case["issue"]]
        require(digest(question) == case["finding_sha256"], "Finding changed")
        group = by_id.pop(key)
        evidence = {(e["job"], e["side"]): e["lines"] for e in group["evidence"]}
        require(set(evidence) == {(e["job"], e["side"]) for e in case["expected"]}, "Wrong pair " + str(key))
        for e in case["expected"]:
            spans = evidence[e["job"], e["side"]]
            require(all(any(a <= n <= b for a, b in spans) for n in e["locations"]), "Missing raw locator")
        # Withhold all jobs on one side at a time and leave unrelated jobs in place.
        for side in {item["side"] for item in group["evidence"]}:
            test = ConflictIndex(index.rules_hash)
            test.sources = index.sources.copy()
            for item in group["evidence"]:
                if item["side"] == side:
                    test.invalidate(item["job"])
            require(not any((v["kind"], v["subject"]) == key for v in test.candidates()), "Stale alert")
            negatives += 1
        results.append(dict(kind=key[0], subject=key[1], group=case["group"], issue=case["issue"],
                            dependency=group["dependency"], matched=True))
    require(not by_id and len(groups) == len(cases), "Inspect additional alerts")
    return results, negatives


def replay():
    start = perf_counter()
    rules, inputs, index, groups, frozen, ready, quotes = prepare()
    manifest = load(HERE / "manifest.json")
    tree = dict(sorted((p.relative_to(ROOT).as_posix(), pin(p)) for p in S46.rglob("*") if p.is_file()))
    require(len(tree) == manifest["input_count"] and record_hash(tree) == manifest["campaign_tree_sha256"]
            and pin(PROGRESS) == manifest["progress_sha256"], "S46 control changed")
    for filename, field in (("before-edits.json", "prior_edits_sha256"), ("grading.json", "grading_sha256")):
        require(pin(HERE / filename) == manifest[field], "Fixture drift " + filename)
    audit = load(MERGE / "independent-merge-audit.json")
    rejected = {g["target"]: r for g in audit["groups"] for r in g["prior_reviews"]
                if r["verdict"] == "changes_requested"}
    results, negatives = grade(index, groups, load(HERE / "grading.json"), rejected)
    require(record_hash(groups) == frozen, "Changed after grading")
    release = {g["kind"]: ready[g["dependency"]] for g in groups}
    attempts = {j["job_id"]: data for _, j, data, _ in inputs}
    entries = load(GEN / "promotion.proposed.json")["entries"]
    require(all(v["receipt_sha256"] == record_hash(attempts[v["job_id"]]["receipt"]) for v in entries),
            "Reused source differs")
    changes = [load(f) for f in sorted((MERGE / "reconciled").glob("*.json"))]
    for edit in changes:
        require(any(edit["finding_sha256"] == record_hash(r) and
                    edit["changes_requested"] == r["required_changes"] for r in rejected.values()),
                "Detached correction")
        for e in edit["contributors"]:
            receipt = attempts[e["job_id"]]["receipt"]
            require(e["receipt_sha256"] == record_hash(receipt) and e["raw_sha256"] == receipt["raw_sha256"],
                    "Correction dependency")
    require(len(changes) == 14, "Missing correction")
    t = perf_counter()
    rebuilt = rebuild(ROOT, load(MERGE / "plan.json"), load(MERGE / "dependencies.json"),
                      load(HERE / "before-edits.json"), manifest["control_headings"], entries, attempts,
                      changes, rejected)
    rebuild_ms = (perf_counter() - t) * 1000
    validation = historical_verifier()
    events = [json.loads(s) for s in (S46 / "events.jsonl").read_bytes().splitlines()]
    timeline = estimate(events, load(S46 / "metrics.json"), audit, release,
                        load(S46 / "activation-validation.json")["start"])
    audits = [load(folder / "coordinator-audits.json") for folder in (S46, GEN)]
    require(all(len(items) == 3 and all(d["verdict"] == "pass" for d in items.values()) for items in audits),
            "Fixed review failure")
    routes = load(S46 / "routing.approved.json")["entries"]
    navigation = {r["job_id"] for r in routes if r["approved_disposition"] == "raw_reference"}
    gaps = load(S46 / "variant-gaps.json")
    require(navigation.isdisjoint(attempts) and len(routes) == len(navigation) + len(attempts)
            and not load(S46 / "status.json")["open"], "Navigation or open work")
    quality = dict(issues=results, negative_checks=negatives, extra_candidates=0,
                   classifications=len(routes), navigation_only=len(navigation), open_jobs=0,
                   missing_variants=gaps["distinct_missing"], selector_count=gaps["selector_pages"],
                   draft_quotes=quotes, first_pass=sum(a["receipt"]["attempt"] == 1 for a in attempts.values()),
                   saved_audits=sum(map(len, audits)), final_review_groups=len(audit["groups"]),
                   unchanged_control_files=len(tree), validation=validation, reproduced=rebuilt)
    elapsed = perf_counter() - start
    timings = benchmark(inputs, record_hash(rules), frozen)
    return dict(model_requests=0, rules=rules, candidate_sha256=frozen, quality=quality,
                local=dict(replay_seconds_excluding_benchmark=round(elapsed, 4),
                           rebuild_ms=round(rebuild_ms, 3), comparison=timings),
                projections=timeline, candidates=groups)


if __name__ == "__main__":
    print(json.dumps(replay(), ensure_ascii=False, indent=2))
