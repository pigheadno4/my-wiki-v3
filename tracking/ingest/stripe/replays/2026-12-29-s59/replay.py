"""Offline S59 regression. No live wiki, model, scheduling or network operations."""
import argparse
import gzip

from evidence import ROOT, HERE, CONTROL, check, read, encoded, digest, pin, archived_files
from stripe_refresh_review import prepare_source
from scan import guides, source_scan, topic_scan, compact
from score import score
from timing import common, measure, summarize, schedule

RULE = "rules/psp/stripe.md"
HELPERS = ("scripts/stripe_refresh_review.py", "scripts/stripe_correction_prep.py")
SAVED = ("control.json", "snapshot.json.gz", "stripe-before.md.gz",
         "first-source-scan.json", "first-topic-scan.json")


def pins(c):
    for name, original in c.manifest["rules"].items():
        if name == RULE:
            rules = (ROOT / name).read_text()
            start = rules.index("### Check each answer before first submission")
            end = rules.index("### NetSuite conflicts and role recovery", start)
            check((rules[:start]+rules[end:]).encode() == gzip.decompress((HERE / SAVED[2]).read_bytes()),
                  "unrelated changes to the provider rules")
        else:
            check(digest(ROOT / name) == original, name)
    check(read(CONTROL/"launcher.json")["ready"] and read(CONTROL/"stage-check.json")["ready"], "preflight")
    index = read(CONTROL/"concept-index.json")
    check(index.keys() == c.jobs.keys() and all(
        digest(CONTROL / "concept-checks" / (k+".json")) == stamp for k, stamp in index.items()), "topic index")
    files = [ROOT / name for name in (*HELPERS, RULE, "tests/test_stripe_refresh_review.py")]
    files.extend(HERE / name for name in SAVED)
    files.extend(sorted(HERE.glob("*.py")))
    return {str(f.relative_to(ROOT)): digest(f) for f in files}


def run(refresh=False):
    c, versions, base, control, _ = common()
    dependencies = pins(c)
    docs = guides(c)
    sources = source_scan(c, docs)
    topics = topic_scan(c, docs, versions)
    counts, report = score(c, docs, versions, sources, topics)
    measures = measure() if refresh else read(HERE/"measurements.json")
    check(measures["median"] == summarize(measures["seconds"]), "invalid measurements")
    times = schedule(c, measures["median"]["expanded"]["additional"])
    quality = dict(reused=base, control=control, checks=counts, new_calls=0,
                   cue_routes=sum(bool(prepare_source(doc)["cues"]) for doc in docs.values()),
                   raw_answer_file=digest(CONTROL/"answers.md"))
    check(base == dict(source_pairs=100, approved_answer_pairs=200, audited_answers=6,
                       quotes=309, groups=32, revisions=37, installed_hashes=137), "unexpected scope")
    check(pins(c) == dependencies and archived_files() == c.pins, "evidence changed")
    results = {"quality.json": quality, "findings.json": report, "answers.json": c.answers,
               "measurements.json": measures, "schedules.json": times}
    # Original, unscored alerts live in first-*-scan.json. The only change
    # since that scan was to source cue metadata, which is recorded here.
    results["pins.json"] = dict(inputs=dependencies, source_scan=pin(sources), topic_scan=pin(compact(topics)),
                                outputs={k:pin(v) for k,v in results.items()})
    for name, value in results.items():
        data = encoded(value) + b"\n"
        if refresh:
            (HERE/name).write_bytes(data)
        else:
            check((HERE/name).read_bytes() == data, name + " changed")
    print("Verified 29 source returns (39 requests), 5 merge returns (16 requests), 200 approved answers.")
    print("Reused 303 calls, 6 answer audits, 137 historical output hashes. No live changes.")
    print("Local medians in seconds", measures["median"])
    print("Recorded", times["control"])
    print("Sensitivity only", times["sensitivity_only"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="regenerate only local replay results")
    run(parser.parse_args().measure)
