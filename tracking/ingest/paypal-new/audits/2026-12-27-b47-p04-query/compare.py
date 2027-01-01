"""Check the saved B47-P04 answers, replay 48 catalog searches, or both.

Run with Python 3.12 from the repository root. By default validate without
overwriting timings. --measure refreshes local ranking timings. --answers
validates the saved new submissions and rebuilds the answer comparison.
No LLM, ingestion, network or control writes.
"""
import argparse
import csv
import json
import re
import runpy
import statistics
import sys
import time
from pathlib import Path

OUT = Path(__file__).resolve().parent
FIRST = OUT.with_name("2026-12-27-b47-p04")
PRIOR = OUT.with_name("2026-12-27-b47-p04-recheck")
sys.path.insert(0, str(FIRST))
import audit
from wiki_catalog_search import Catalog, PROVIDERS

read, sha = audit.read, audit.sha
CONTROL = runpy.run_path(str(OUT / "control/wiki_catalog_search.py"))["Catalog"]
MODES = ("route", "multi")


def rows(path):
    with path.open() as stream:
        return list(csv.DictReader(stream))


def inputs():
    for p, digest in read(OUT / "run.json")["inputs"].items():
        assert sha(p) == digest, p
    pinned = read(OUT / "control-files.json")
    assert pinned and all(sha(p) == digest for p, digest in pinned.items())
    assert all(sha(p / "questions.txt") == sha(OUT / "questions.txt") for p in (FIRST, PRIOR))
    pre = read(PRIOR / "before.json") | read(PRIOR / "changes.json")
    assert sha(OUT / "control/query-and-synthesis.md.txt") == pre["rules/query-and-synthesis.md"]
    for path, digest in pre.items():
        if path != "rules/query-and-synthesis.md":
            assert sha(path) == digest, path
    for src, pinned_path in [("rules/query-and-synthesis.md", "query-at-dispatch.md.txt"),
                             ("scripts/wiki_catalog_search.py", "search-at-dispatch.py.txt")]:
        assert sha(src) == sha(OUT / "benchmark" / pinned_path), src
    # The original shortlist and campaign manifests are read only.
    audit.OUT = FIRST
    jobs, _ = audit.manifest()
    audit.OUT = OUT
    assert all(sha(j["raw_path"]) == j["raw_sha256"] for j in jobs)
    print(f"Matched {len(pinned)} audit files, {len(pre)-1} unchanged wiki/rule files and {len(jobs)} raw hashes")
    return jobs


def index_pair():
    indexes = {}
    seconds = {mode: [] for mode in MODES}
    for run in range(4):
        for mode in MODES[::1 if run % 2 else -1]:
            indexes.pop(mode, None)
            start = time.perf_counter()
            indexes[mode] = {p: CONTROL(p, root=Path.cwd()) if mode == "route" else Catalog(p, multi=True)
                             for p in PROVIDERS}
            seconds[mode].append(round(time.perf_counter() - start, 6))
    return indexes, seconds


def check_navigation(indexes):
    # Preserve the direct title lookup at every previously recorded cutoff.
    saved = {r["id"]: r for r in rows(PRIOR / "paired-titles.csv") if r["mode"] == "route"}
    title_queries = rows(PRIOR / "retrieval.csv")
    assert len(saved) == len(title_queries) == 377
    for row in title_queries:
        target = saved[row["id"]]
        ranked = indexes[row["provider"]].rank(row["title_query"])
        assert ranked[:5] == target["top5"].split("|")
        rank = 1 + ranked.index(target["expected"]) if target["expected"] in ranked else 0
        assert rank == int(target["rank"])
    for row in rows(OUT / "focused-examples.csv"):
        assert indexes[row["provider"]].rank_multi(row["phrase"])[:5] == row["top5"].split("|")


def measure(jobs, write):
    questions = dict(line.split(" ", 1) for line in (OUT / "questions.txt").read_text().splitlines())
    queries = {(key, p): question for key, question in questions.items() for p in PROVIDERS}
    assert len(queries) == 96
    indexes, seconds = index_pair()
    seen = {}
    samples = {(mode, key): [] for mode in MODES for key in queries}
    for run in range(13):
        for n, (key, question) in enumerate(queries.items()):
            for mode in MODES[::1 if (run + n) % 2 else -1]:
                index = indexes[mode][key[1]]
                search = index.rank if mode == "route" else index.rank_multi
                start = time.perf_counter_ns()
                result = search(question)
                us = (time.perf_counter_ns() - start) / 1000
                if run:
                    assert result == seen[mode, key]
                    samples[mode, key].append(us)
                else:
                    seen[mode, key] = result
                    if mode == "route":
                        assert result == indexes["multi"][key[1]].rank(question)
    # Score after retrieval, using the same citation proxy as the last audit.
    expected = {r["id"]: r for r in rows(PRIOR / "paired-questions.csv") if r["mode"] == "route"}
    gold = {r["id"]: r for r in rows(FIRST / "answers.csv")}
    assert questions.keys() == gold.keys() == expected.keys()
    targets = {j["id"]: (j["provider"], audit.link_for(j)) for j in jobs}
    summary = {"index_seconds": seconds, "warmups": 1, "repeats": 12}
    results = []
    for mode in MODES:
        for qid, question in questions.items():
            assert gold[qid]["question"] == question
            ranks = {}
            for ref in sorted(set(gold[qid]["primary"].split("|"))):
                provider, slug = targets[ref]
                ranked = seen[mode, (qid, provider)]
                ranks[ref] = 1 + ranked.index(slug) if slug in ranked else 0
            if mode == "route":
                assert ranks == json.loads(expected[qid]["ranks"]), qid
            top = {k for k, v in ranks.items() if 0 < v <= 5}
            old = {k for k, v in json.loads(expected[qid]["ranks"]).items() if 0 < v <= 5}
            speed = sum(statistics.median(samples[mode, (qid, p)]) for p in PROVIDERS)
            results.append(dict(mode=mode, id=qid, reference_count=len(ranks), hits=len(top),
                                any_hit=int(bool(top)), all_hit=int(len(top) == len(ranks)),
                                both_providers_us=round(speed, 3), ranks=json.dumps(ranks),
                                gained="|".join(sorted(top-old)), lost="|".join(sorted(old-top)),
                                **{p: "|".join(seen[mode, (qid, p)][:5]) for p in PROVIDERS}))
        group = [r for r in results if r["mode"] == mode]
        multi = [r for r in group if r["reference_count"] > 1]

        def score(subset):
            totals = {k: sum(r[k] for r in subset) for k in ("any_hit", "all_hit", "hits", "reference_count")}
            return dict(questions=len(subset), **totals)

        summary[mode] = dict(build_median_s=statistics.median(seconds[mode]),
                             questions_us=audit.summary([r["both_providers_us"] for r in group]),
                             top5=score(group), multi_source_top5=score(multi))
        print(mode, summary[mode])
    check_navigation(indexes["multi"])
    if write:
        audit.table("paired-questions.csv", results)
        audit.dump("paired-metrics.json", summary)
    else:
        for old, new in zip(rows(OUT / "paired-questions.csv"), results, strict=True):
            assert all(old[k] == str(v) for k, v in new.items() if k != "both_providers_us")


def validate_submissions():
    for letter in "ABCDEFGH":
        answers = read(OUT / "benchmark" / f"{letter}.json")
        reviews = read(OUT / "benchmark" / f"grade-{letter}.json")
        for entry, review in zip(answers["answers"], reviews, strict=True):
            assert entry["answer"].strip() and review["reason"].strip() and review["criteria"].strip()
            assert entry["sources"] and review["id"] == entry["id"]
            for path in entry["sources"]:
                assert Path(path).resolve().is_relative_to(Path("wiki").resolve())
            for item in (entry, review):
                paths = [ev["path"] for ev in item["evidence"]]
                assert len(paths) == len(set(paths)), item["id"]
                for p in paths:
                    assert Path(p).resolve().is_relative_to(Path("raw").resolve())
                    assert not any(date > "2026-12-26" for date in re.findall(r"20\d\d-\d\d-\d\d", p)), p


def compare(jobs, write):
    validate_submissions()
    if write:
        audit.benchmark(jobs)
    for path, digest in read(OUT / "benchmark-hashes.json").items():
        assert sha(path) == digest, path
    timing = {}
    cases = {}
    workload = []
    for name, folder in (("original", FIRST), ("previous", PRIOR), ("current", OUT)):
        groups = rows(folder / "batches.csv")
        answers = rows(folder / "answers.csv")
        assert len(groups) == 8 and len(answers) == 48
        cases[name] = {r["id"]: r for r in answers}
        for row in groups:
            letter = row["batch"]
            batch = folder / "benchmark" / f"{letter}.json"
            assert row["answers_sha256"] == sha(batch)
            assert row["grades_sha256"] == sha(folder / "benchmark" / f"grade-{letter}.json")
            items = read(batch)["answers"]
            cited = {ev["path"] for ans in items for ev in ans["evidence"]}
            workload.append(dict(run=name, batch=letter, seconds=row["seconds"],
                                 distinct_raw=len(cited), raw_bytes=sum(Path(p).stat().st_size for p in cited),
                                 raw_references=sum(len(a["evidence"]) for a in items),
                                 answer_words=sum(len(a["answer"].split()) for a in items)))
        start = min(float(r["started"]) for r in groups)
        finish = max(float(r["finished"]) for r in groups)
        lengths = {r["batch"]: float(r["seconds"]) for r in groups}
        metrics = read(folder / "benchmark.json")
        assert round(finish - start, 3) == metrics["answer_window_s"]
        timing[name] = dict(
            durations_s=lengths,
            offsets_s={r["batch"]: round(float(r["started"]) - start, 3) for r in groups},
            start_spread_s=round(max(float(r["started"]) for r in groups) - start, 3),
            last_submission=max(groups, key=lambda r: float(r["finished"]))["batch"],
            slowest_s=max(lengths.values()), second_slowest_s=sorted(lengths.values())[-2],
            **metrics)
    # Scheduling sensitivity only. Neither hypothetical window is a measured speedup.
    timing["fixed_duration_replay_s"] = {
        f"{dur}_durations_{start}_starts": max(
            timing[dur]["durations_s"][g] + timing[start]["offsets_s"][g] for g in "ABCDEFGH")
        for dur, start in (("previous", "current"), ("current", "previous"))
    }
    detail = []
    for qid, current in cases["current"].items():
        assert len({group[qid]["question"] for group in cases.values()}) == 1
        item = dict(id=qid, **{key: val[qid]["grade"] for key, val in cases.items()})
        for name, group in cases.items():
            item[name + "_raw"] = group[qid]["raw_files"]
            item[name + "_primary"] = group[qid]["primary"]
        detail.append(item)
    if write:
        audit.dump("timing-comparison.json", timing)
        audit.table("quality-comparison.csv", detail)
        audit.table("batch-workload.csv", workload)
    else:
        assert timing == read(OUT / "timing-comparison.json")
        assert detail == rows(OUT / "quality-comparison.csv")
        assert [{k: str(v) for k, v in r.items()} for r in workload] == rows(OUT / "batch-workload.csv")
    print("Current", timing["current"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--answers", action="store_true")
    parser.add_argument("--measure", action="store_true")
    args = parser.parse_args()
    corpus = inputs()
    if args.measure or not args.answers:
        measure(corpus, args.measure)
    if args.answers or not args.measure:
        compare(corpus, args.answers)
