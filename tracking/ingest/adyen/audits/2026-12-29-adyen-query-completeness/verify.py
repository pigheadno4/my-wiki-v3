"""Verify the paired Adyen benchmark from the wiki root without calling readers."""
import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CONTROL = HERE.with_name("2026-12-29-adyen-query-balance")
RECHECK = HERE.with_name("2026-12-29-c71-c77-recheck")
RULE = Path("rules/query-and-synthesis.md")
FOCUS = ("D6", "F4", "G2")
AXES = ("accurate", "complete", "grounded")


def read(p):
    return json.loads(Path(p).read_bytes())


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify_ledgers(live=False):
    for ledger in [HERE/"frozen.json", HERE/"control.json", CONTROL/"control.json",
                   CONTROL/"inputs.json", CONTROL/"frozen.json"]:
        for p, digest in read(ledger).items():
            # The previous run pinned the then-live rule. Compare its exact saved bytes.
            src = HERE/"control-rule.md" if ledger == CONTROL/"frozen.json" and p == str(RULE) else Path(p)
            require(sha(src) == digest, ("input drift", p))
    if live:
        require(sha(RULE) == sha(HERE/"tested-rule.md"), "tested rule differs from live rule")
    for f in ["schedule.json", "questions.json", "extra-questions.json"]:
        require(sha(HERE/f) == sha(CONTROL/f), ("changed benchmark", f))


def checks():
    # Reuse the pinned validator, including its audit-specific identity and date checks.
    spec = importlib.util.spec_from_file_location("balance_checks", CONTROL/"verify.py")
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(CONTROL))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    with TemporaryDirectory() as scratch:
        tmp = Path(scratch)
        plan = mod.prepare(tmp)
        require(sha(tmp/"schedule.json") == sha(HERE/"schedule.json"), "schedule drift")
        for group in plan["groups"]:
            f = Path("packets")/f"set-{group}.json"
            require(sha(tmp/f) == sha(CONTROL/f), f)
    coverage = mod.csv_rows(RECHECK/"coverage.csv")
    require(len(coverage) == len({r["id"] for r in coverage}) == 631, "selection")
    files = set()
    for row in coverage:
        for key, pin in (("source","sha256"), ("raw","current_sha256"), ("prior","prior_sha256")):
            if row[key]:
                require(sha(row[key]) == row[pin], row[key])
                if key != "source":
                    files.add(row[key])
    require(len(files) == 1208, "raw coverage")
    mod.BASE = HERE
    return mod


def score(row):
    return int(all(int(row[a]) for a in AXES))


def volume(folder, group):
    answers = read(folder/"answers"/f"answers-{group}.json")["answers"]
    files = {Path(item["path"]) for a in answers for item in a["evidence"]}
    return dict(words=sum(len(a["answer"].split()) for a in answers),
                references=sum(len(a["evidence"]) for a in answers),
                unique_bytes=sum(p.stat().st_size for p in files))


def total(mod, main, extra):
    result = mod.interval(main, extra)
    require(result["peak_readers"] <= 8, "shared reader limit")
    freed = min(mod.stamp(b["ended"]) for b in main["batches"])
    next_start = mod.stamp(extra["batches"][0]["started"])
    result["extra_start_after_free_slot_s"] = (next_start - freed).total_seconds()
    require(next_start >= freed, "regression group started before first release")
    result["extra_tail_s"] = result["elapsed_s"] - main["wall_seconds"]
    result["last_main_reader"] = max(main["batches"], key=lambda b: mod.stamp(b["ended"]))["batch"]
    result["strict"] = main["strict"] + extra["strict"]
    result["passes"] = {a: main["passes"][a] + extra["passes"][a] for a in AXES}
    result["strict_failures"] = main["strict_failures"] + extra["strict_failures"]
    return result


def compare(out, live=False):
    verify_ledgers(live)
    mod = checks()
    groups = read(HERE/"schedule.json")["groups"]
    owner = {k: g for g, ids in groups.items() for k in ids}
    require(len(owner) == 54 and len(groups) == 9, "assignments")
    require(set(read(HERE/"first-responses.json")) ==
            {f"answers-{g}.json" for g in groups}, "first responses")
    out.mkdir(parents=True, exist_ok=True)
    pairs, times = [], []
    reports = {"control": [], "current": []}
    result = {"control": CONTROL.name}
    for label, prefix in (("main", ""), ("extras", "extra-")):
        old = read(CONTROL/(prefix+"benchmark.json"))
        new = mod.verify(out, prefix)
        for side, benchmark in (("control", old), ("current", new)):
            reports[side].append(benchmark)
            benchmark["slowest_batch_s"] = max(b["seconds"] for b in benchmark["batches"])
        result[label] = {k: [old[k], new[k]] for k in (
            "strict", "passes", "strict_failures", "wall_seconds", "start_spread_s",
            "median_batch_s", "slowest_batch_s", "total_reader_s", "citations",
            "cited_in_answer", "unique_files", "expected_matched", "expected_documents")}
        old_by_group = {b["batch"]: b["seconds"] for b in old["batches"]}
        for b in new["batches"]:
            g = b["batch"]
            previous = old_by_group[g]
            times.append(dict(reader=g, ids=" ".join(groups[g]), previous_s=previous,
                              current_s=b["seconds"], difference_s=b["seconds"]-previous,
                              **{"previous_"+k: v for k, v in volume(CONTROL,g).items()},
                              **{"current_"+k: v for k, v in volume(HERE,g).items()}))
        name = prefix+"grades.csv"
        prior = {r["id"]: r for r in mod.csv_rows(CONTROL/name)}
        for r in mod.csv_rows(HERE/name):
            q = r["id"]
            before, after = score(prior[q]), score(r)
            pairs.append(dict(id=q, reader=owner[q], previous=before, current=after,
                              difference=after-before, reason=r["reason"]))
    require(len(pairs) == 54 and {p["id"] for p in pairs} == set(owner), "incomplete pairs")
    result["combined"] = {side: total(mod, *data) for side, data in reports.items()}
    for label, selected in [("main", times[:-1]), ("extras", times[-1:])]:
        result[label]["answer_words"] = [sum(r[key] for r in selected)
                                         for key in ("previous_words", "current_words")]
    result["focus"] = {p["id"]: p for p in pairs if p["id"] in FOCUS}
    result["improvements"] = [p["id"] for p in pairs if p["difference"] == 1]
    result["regressions"] = [p["id"] for p in pairs if p["difference"] == -1]
    mod.table(out/"paired.csv", pairs)
    mod.table(out/"group-times.csv", times)
    mod.dump(out/"comparison.json", result)
    return result


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    cli.add_argument("--live", action="store_true", help="also require the tested rule to be installed")
    args = cli.parse_args()
    print(json.dumps(compare(args.output, args.live), indent=2))
