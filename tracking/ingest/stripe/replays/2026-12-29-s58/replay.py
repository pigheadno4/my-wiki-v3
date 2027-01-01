"""Offline S58 replay. Run without flags to verify. --measure writes local results here only."""
import argparse
from statistics import median
from time import perf_counter

from evidence import CONTROL, HERE, ROOT, Corpus, archived_files, check, digest, encoded, read, sha
from stripe_decision_review import related_statements
from timing import replay_tickets, schedule


def save(name, value):
    (HERE / name).write_bytes(encoded(value) + b"\n")


def test_inputs(c):
    # Verify original pins without substituting a live topic or a later rule.
    rule = "rules/psp/stripe.md"
    for path, old in c.manifest["rules"].items():
        if path == rule:
            text = (ROOT / rule).read_text()
            start = text.index("### Check the same decision across the whole topic")
            end = text.index("### NetSuite conflicts and role recovery")
            check(sha((text[:start] + text[end:]).encode()) == old, "unexpected change to S58 rule")
        else:
            check(digest(ROOT / path) == old, path)
    check(read(CONTROL / "launcher.json")["ready"] and read(CONTROL / "stage-check.json")["ready"],
          "archived preflight")
    for j, stamp in read(CONTROL / "concept-index.json").items():
        check(digest(CONTROL / "concept-checks" / (j + ".json")) == stamp, "comparison " + j)
    for e in read(CONTROL / "timing.json")["timeout_recovery"]:
        prefix = f'{e["phase"]}/{e["attempt"]}/{e["role"]}/'
        record = c.archive[e["job"]]
        a, b = [record[prefix + f"transport{x}.json"] for x in (1, 2)]
        check(a["prompt"] == b["prompt"] == e["exact_prompt"] and a["recovery"]["reaped"]
              and a["recovery"]["group_gone"] and b["exit"] == 0, "transport drift")
        if e["reconciled_warning"]:
            note = record[prefix + "recovery.json"]
            check(note["action_items"] == 0 and note["full_final_answer"] and note["completed"], "warning")


def related(c, versions):
    aliases = {k: read(CONTROL / "concept-checks" / (k + ".json"))["aliases"] for k in c.jobs}
    index = {}
    for key, pages in versions.items():
        names = [[term] for j in c.packets[key]["contributors"] for term in aliases[j] if term]
        index[key] = {path: related_statements(c.base[path], topic, aliases=names)
                      for path, topic in pages.items()}
    return index


def run_trial(improved):
    """Common verification, with or without the additional scan and scheduling work."""
    start = perf_counter()
    corpus = Corpus()
    corpus.sources()
    versions = dict(corpus.versions())
    staged = perf_counter()
    if improved:
        related(corpus, versions)
        alerts = corpus.scan(versions)
        scanned = perf_counter()
        schedule(corpus, replay_tickets(corpus, versions, alerts), "individual")
    else:
        scanned = staged
    queued = perf_counter()
    corpus.finish(versions)
    end = perf_counter()
    return dict(common=staged-start, scan=scanned-staged, queue=queued-scanned, final=end-queued,
                extra=queued-staged, total=end-start)


def measure():
    """Alternate order and charge the full measured added work serially."""
    trials = []
    for i in range(11):
        row = {}
        for improved in ((False, True) if i % 2 == 0 else (True, False)):
            row["replay" if improved else "control"] = run_trial(improved)
        trials.append(row)
    return dict(trials=trials, medians={mode: {key: median(row[mode][key] for row in trials)
                                              for key in trials[0][mode]} for mode in ("control", "replay")})


def main(measure_local):
    c = Corpus()
    test_inputs(c)
    c.sources()
    versions = dict(c.versions())
    index = related(c, versions)
    # Compute on ALL versions without giving reviewer grades, edits, or follow-up
    # patches as inputs to the detector. Compare to the frozen scan before scoring.
    findings = c.scan(versions)
    check(findings == read(HERE / "findings.json"), "detector drift")
    from score import evaluate
    scores = evaluate(c, versions, findings)
    first = evaluate(c, versions, read(HERE / "initial-scan.json"))
    check(scores["complete_returns"] == 9 and scores["change_requests"] == 18
          and scores["locations_matched"] == 30 and not scores["alerts_on_approved_versions"]
          and all(scores["later_findings_visible_in_first_version"].values()), "regression")
    final = c.finish(versions)
    check(final["approved_answer_pairs"] == 200 and final["audited_answers"] == 14 and final["quotes"] == 306,
          "answer coverage")
    tickets = replay_tickets(c, versions, findings)
    if measure_local:
        measured = measure()
    else:
        measured = read(HERE / "measurements.json")
    charge = median(t["replay"]["extra"] for t in measured["trials"])
    check(len(measured["trials"]) == 11 and 0 < charge == measured["medians"]["replay"]["extra"], "timings")
    results = {mode: schedule(c, tickets, mode, charge if mode != "recorded" else 0)
               for mode in ("recorded", "verified_batch", "individual")}
    check(len({r["job_seconds"] for r in results.values()}) == 1, "work was dropped")
    files = ["rules/psp/stripe.md", "scripts/stripe_decision_review.py", "scripts/stripe_merge_queue.py",
             "tests/test_stripe_topic_revision.py"]
    pins = {name: digest(ROOT / name) for name in files}
    for path in sorted(HERE.iterdir()):
        if path.suffix == ".py" or path.name in {"control.json", "validation-times.json", "initial-scan.json",
                                                 "findings.json", "snapshot.json.gz"}:
            pins[str(path.relative_to(ROOT))] = digest(path)
    quality = dict(verified=final, scan=scores, initial={k: v for k, v in first.items() if k != "reports"},
                   related=sha(encoded(index)), related_sets=sum(len(m) for pages in index.values()
                                                               for m in pages.values()),
                   question_results=sha(encoded(c.answers)), corrected_inputs={k: sha(encoded(v))
                                                                               for k, v in tickets.items()})
    outputs = {"quality.json": quality, "answers.json": c.answers, "schedules.json": results, "pins.json": pins}
    if measure_local:
        save("measurements.json", measured)
        for filename, result in outputs.items():
            save(filename, result)
    else:
        for filename, result in outputs.items():
            check(result == read(HERE / filename), "output drift " + filename)
    archived_files()
    print("Verified 234 frozen files,", final)
    print("Returns 9/9, requests 18/18, locations 30/30. No alerts on approved versions.")
    print("Median incremental local seconds", round(charge, 4))
    for mode, row in results.items():
        print(mode, {k: v for k, v in row.items() if k != "corrected_reviews"})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure", action="store_true", help="repeat paired local trials and save measurements")
    main(parser.parse_args().measure)
