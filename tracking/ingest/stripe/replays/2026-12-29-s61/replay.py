"""S61 offline replay. No model transport, live writes or changes to the saved controls."""
import argparse
import gzip
import json
from statistics import median
from time import perf_counter

from capture import CONTROL, HERE, ROOT, RULE, check, digest, encoded, inputs, pin, read, routing, sha
from verify import answers, decisions, passages, returns, submissions, versions
from timing import compare, split, trace
from stripe_refresh_review import Capture, Guide, prepare_source


def dependencies(manifest, frozen):
    old = gzip.decompress((HERE/"stripe-before.md.gz").read_bytes())
    new = (ROOT/RULE).read_text()
    start = new.index("### Prioritize ambiguous overviews during classification")
    end = new.index("### NetSuite conflicts and role recovery", start)
    check((new[:start] + new[end:]).encode() == old and sha(old) == manifest["rules"][RULE], "rule delta")
    for path, stamp in manifest["rules"].items():
        if path != RULE:
            check(digest(ROOT/path) == stamp, path)
    for field, name in (("selection_sha256","selection.csv"), ("authorization_sha256","authorization.json")):
        check(digest(CONTROL.parent/name) == manifest[field], name)
    check(inputs() == frozen["inputs"] and digest(HERE/"snapshot.json.gz") == frozen["snapshot"], "control drift")
    files = [ROOT/RULE, ROOT/"scripts/stripe_routing_evidence.py", ROOT/"tests/test_stripe_routing_evidence.py",
             HERE/"control.json", HERE/"snapshot.json.gz", HERE/"stripe-before.md.gz", *sorted(HERE.glob("*.py"))]
    return {str(f.relative_to(ROOT)): digest(f) for f in files}


def installed_bytes(path, data, expected):
    """A newer entry may precede S61 in the shared log. Verify every original byte."""
    if sha(data) == expected:
        return "exact"
    marker = b"\n\n## [2026-12-30] ingest | Stripe S61 documentation refresh\n"
    title = b"# Wiki Log"
    check(path == "wiki/log.md" and data.startswith(title + b"\n\n## [")
          and data.count(marker) == 1 and sha(title + data[data.index(marker):]) == expected, path)
    return "verified with newer log entries excluded"


def route(manifest, classes, base, updated):
    """Only original routes, pre-round owners, selected raws, and their factual attachments."""
    packets, raw_pins = {}, {}

    def lookup(path):
        if path.startswith("wiki/sources/"):
            return base.get(path)
        check(path.startswith("raw/stripe-") and "/" not in path[4:], path)
        text = (ROOT / path).read_text()
        raw_pins[path] = sha(text.encode())
        return text

    before = perf_counter()
    docs = {}
    for j in manifest["jobs"]:
        k, cp = j["id"], j["concept_path"]
        check(sha(base.get(cp,"").encode()) == (manifest["baselines"][cp] or sha(b"")), cp)
        raw = lookup(j["raw_path"])
        doc = Capture(j["canonical_url"], j["raw_path"], j["raw_sha256"], raw)
        docs[k] = pin(prepare_source(Guide(doc)))
    common = perf_counter()
    if updated:
        for j in manifest["jobs"]:
            k, cp = j["id"], j["concept_path"]
            args = (j, k in classes["review_first"], base.get(cp,""), manifest["baselines"][cp], lookup)
            packet = routing.prepare(*args)
            if packet:
                packets[k] = packet
    prepared = perf_counter()
    if updated:
        for j in manifest["jobs"]:
            k, cp = j["id"], j["concept_path"]
            if k in packets:
                # Both first role dispatches and acceptances, with independent reads.
                for _ in range(4):
                    check(routing.recheck(packets[k], j, k in classes["review_first"], base.get(cp,""),
                                          manifest["baselines"][cp], lookup), k)
    end = perf_counter()
    return packets, raw_pins, docs, dict(common=common-before, preparation=prepared-common,
                                        validation=end-prepared, total=end-before)


def ranking(order, classes, sample, packets):
    return routing.prioritize(order, classes["review_first"], sample + classes["ownership_audits"], packets)


def summary(samples):
    out = {name: {k: round(median(s[name][k] for s in samples), 7) for k in samples[0][name]}
           for name in ("control","updated")}
    out["paired_change_seconds"] = round(median(s["updated"]["total"]-s["control"]["total"] for s in samples),7)
    return out


def measure(manifest, classes, base, order, packets, priority, cues):
    def trial(updated):
        actual, _, rendered, times = route(manifest, classes, base, updated)
        check(rendered == cues and actual == (packets if updated else {}), "routing drift")
        begin = perf_counter()
        result = ranking(order, classes, manifest["audit_job_ids"], actual) if updated else list(order)
        times["ordering"] = perf_counter()-begin
        times["total"] += times["ordering"]
        check(result == (priority if updated else order), "order drift")
        return times
    samples = []
    for i in range(12):
        labels = ("control","updated") if i % 2 == 0 else ("updated","control")
        pair = {label: trial(label == "updated") for label in labels}
        if i:
            samples.append(pair)
    return dict(samples=samples, median=summary(samples),
                method="Seconds by perf_counter. One warm-up pair, 11 alternating pairs. Both sides check all 100 raw and topic pins and rebuild all source cues. Updated adds discovery, priority and four first-role rechecks per prepared packet. Topics and prior wiki owners from memory, captures on disk. No model calls.")


def run(refresh=False, live=False):
    frozen = read(HERE/"control.json")
    manifest = read(CONTROL/"manifest.json")
    deps = dependencies(manifest, frozen)
    snapshot = json.loads(gzip.decompress((HERE/"snapshot.json.gz").read_bytes()))
    classes = read(CONTROL/"classification-plan.json")
    initial = {j["id"]: j for j in manifest["jobs"]}
    check(len(initial) == 100 and len({j["source_target"] for j in initial.values()}) == 100
          and set(classes["direct"]).isdisjoint(classes["review_first"])
          and set(classes["direct"]+classes["review_first"]) == initial.keys(), "selection")
    packets, witnesses, cues, _ = route(manifest, classes, snapshot["base"], True)
    check({k:pin(p) for k,p in packets.items()} == frozen["routing"]
          and cues == read(CONTROL/"cue-index.json"), "routing mismatch")

    # Grade only after discovery. Never supply effective destinations or review data to route().
    plan = read(CONTROL/"close-plan.json")
    check(frozen["installed"] == {p: v["after"] for p,v in plan.items()} and len(plan) == 155, "installed hashes")
    if live:
        verified = {path: installed_bytes(path, (ROOT/path).read_bytes(), stamp)
                    for path, stamp in frozen["installed"].items()}
        print("Live files verified", len(verified), {k:v for k,v in verified.items() if v != "exact"})
    jobs = {j["id"]: j for j in read(CONTROL/"effective-order.json")["jobs"]}
    records = {k: read(CONTROL/"reviews"/(k+".json")) for k in jobs}
    changes = [read(p) for p in sorted((CONTROL/"amendments").glob("*/decision.json"))]
    check({k for k,j in initial.items() if jobs[k] != j} == {a["job"] for a in changes} and len(changes) == 3,
          "changed destinations")
    for a in changes:
        k = a["job"]
        folder = CONTROL/"amendments"/k
        check(a["original"] == initial[k] and a["concept_path"] == jobs[k]["concept_path"]
              and a["pin"] == plan[a["concept_path"]]["before"] and a["prior_check"] == digest(folder/"original-check.json")
              and a["check"] == digest(folder/"check.json")
              and a["report"] == pin(records[k][f'{a["phase"]}/{a["attempt"]}/reviewer/answer.json']), k)
        passages(jobs[k]["raw_path"], a["raw"])
    events = [json.loads(line) for line in (CONTROL/"events.jsonl").read_text().splitlines()]
    calls = trace(events, records, frozen)
    sample = manifest["audit_job_ids"]
    original = list(split(calls))
    priority = ranking(original, classes, sample, packets)
    result = compare(calls, priority, packets, changes)
    evidence = decisions(packets, records, classes["ownership_audits"])
    handoffs = submissions(jobs, records, plan, frozen)
    pairs, quotes = answers(jobs, records, plan, sample)
    topics, revisions = versions(snapshot, jobs, records, plan)
    reports = returns(records, frozen)
    checks = dict(source_approvals=len(jobs), checked_handoffs=len(handoffs), classifications=evidence,
                  amendments=[a["job"] for a in changes], final_topics=topics, versions=revisions, quotes=quotes,
                  approved_answers=len(pairs), sampled_answers=sum(v["sampled"] for v in pairs.values()),
                  returns=reports["reports"], requests=reports["requests"], reopened=len(reports["reopened"]),
                  installed_pins=len(frozen["installed"]), verified_prompts=len(calls), new_calls=0)
    sizes = {k: len(routing.payload(v).encode()) for k,v in packets.items()}
    data = (measure(manifest, classes, snapshot["base"], original, packets, priority, cues)
            if refresh else read(HERE/"measurements.json"))
    check(len(data["samples"]) == 11 and data["median"] == summary(data["samples"]), "measurements")
    outputs = {"quality.json":checks, "returns.json":reports, "answers.json":pairs,
               "handoffs.json":handoffs, "schedules.json":result, "measurements.json":data,
               "evidence.json":dict(packets=packets, raw_pins=witnesses, first_bytes_each=sizes)}
    outputs["pins.json"] = dict(inputs=deps, outputs={name:pin(v) for name,v in outputs.items()})
    check(deps == dependencies(manifest,frozen), "inputs changed during replay")
    for f, data in outputs.items():
        if refresh:
            (HERE/f).write_bytes(encoded(data)+b"\n")
        else:
            check(digest(HERE/f) == pin(data), "reproduction drift " + f)
    print(checks)
    print("Median seconds", outputs["measurements.json"]["median"])
    print("First bytes per role", sizes)
    for name, row in (("recorded", result["recorded"]), ("held", result["original_coverage_floor"]),
                      *result["extra_seconds_per_first_call"].items()):
        print(name, row["seconds"], row["pages_per_hour"], row["no_active"], row["handoff_median"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="replace replay outputs and local timing samples")
    parser.add_argument("--check-live", action="store_true", help="verify S61 installation, allowing newer log entries")
    args = parser.parse_args()
    run(args.measure, args.check_live)
