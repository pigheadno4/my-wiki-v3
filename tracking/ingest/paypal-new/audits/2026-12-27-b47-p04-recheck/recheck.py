"""Repeat the fixed audit and measure ranking. Run from the repository root.

The original audit is a read-only dependency. Model calls and validators are
external. Their saved outputs are checked here, never used to build a ranker.
"""
import argparse
import csv
import json
import statistics
import sys
import time
from pathlib import Path

OUT = Path(__file__).resolve().parent
CONTROL = OUT.with_name("2026-12-27-b47-p04")
sys.path.insert(0, str(CONTROL))
import audit as audit
from wiki_catalog_search import Catalog

audit.OUT = OUT
read, sha, text = audit.read, audit.sha, audit.text


def verify_inputs():
    for path, h in read(OUT / "control-files.json").items():
        assert sha(CONTROL / path) == h, path
    for file in ("questions.txt", "shortlist.csv"):
        assert sha(OUT / file) == sha(CONTROL / file)
    for line in (OUT / "grounding.jsonl").read_text().splitlines():
        entry = json.loads(line)
        raw = entry["raw"]
        assert sha(raw) == entry["sha256"]
        for n, q in entry["quotes"].items():
            assert q and text(raw).splitlines()[int(n) - 1] == q
    for case in csv.DictReader((OUT / "regressions.csv").open()):
        before = read(OUT / "before.json")[case["path"]]
        doc = text(case["path"])
        assert before != sha(case["path"])
        assert case["corrected"] in doc.splitlines()[int(case["line"]) - 1], case
        if case["previous_line"]:
            assert case["previous"] not in doc, case
    for provider, count in (("paypal", 413), ("braintree", 877)):
        doc = text(f"wiki/companies/{provider}.md")
        links = {s for s in audit.WIKILINK_RE.findall(doc) if s.startswith("source-")}
        assert len(links) == int(audit.fm(doc)["source_count"]) == count
    assert sha(OUT / "validator-before.txt") == sha(OUT / "validator-global.txt")
    for name in ("scoped", "legacy"):
        assert "no issues" in text(OUT / f"validator-{name}.txt")


def coverage():
    jobs, pages = audit.manifest()
    cov, info, names, catalogs = audit.inventory(jobs, pages)
    assert not info["unexpected_canonical_owners"] and not info["unexpected_catalog_paths"]
    assert not info["inbound_missing"] and not info["sources_missing_raw_files"]
    assert not any(r["issues"] for r in cov)
    assert all(v["in_root"] or v["in_provider"] for v in info["concepts"].values())
    docs = sorted(p for p in pages if p.startswith(("wiki/sources/", "wiki/concepts/", "wiki/companies/")))
    assert docs == text(CONTROL / "scope.txt").splitlines()
    legacy = sorted(p for p in read(OUT / "before.json") if p.startswith("wiki/sources/") and p not in pages)
    assert len(legacy) == 4
    (OUT / "scope.txt").write_text("".join(f"{p}\n" for p in docs + legacy))
    risk = audit.risk(jobs)
    concepts = audit.con(jobs, pages)
    audit.topics(jobs)
    assert len(risk) == 372 and len(concepts) == 43 and all(not row["absent"] for row in concepts)
    assert sha(OUT / "consistency.csv") == sha(CONTROL / "consistency.csv")
    expected = read(OUT / "before.json")
    drift = {p: sha(p) for p, h in expected.items() if sha(p) != h}
    audit.dump("changes.json", drift)
    print("Inventory", info["checks"])
    for enrich in (False, True):
        rows, stats = audit.retrieval(jobs, names, catalogs, enrich)
        assert stats["overall"]["exact"] == 377
        name = "headings" if enrich else "retrieval"
        saved = list(csv.DictReader((CONTROL / f"{name}.csv").open()))
        assert all(x["rank"] == int(y["rank"]) and x["expected"] == y["expected"]
                   for x, y in zip(rows, saved, strict=True))
    return jobs


def measure(jobs):
    # Run the same ranker in three modes. Interleave mode order on each pass.
    modes = ("catalog", "heading", "route")
    indexes = {}
    times = {}
    for enabled in (False, True):
        t = time.perf_counter()
        indexes[enabled] = {p: Catalog(p, headings=enabled) for p in ("braintree", "paypal")}
        times["heading" if enabled else "catalog"] = round(time.perf_counter() - t, 4)
    queries = {row["id"]: (row["provider"], row["title_query"]) for row in
               csv.DictReader((OUT / "retrieval.csv").open())}
    natural = dict(line.split(" ", 1) for line in text(OUT / "questions.txt").splitlines())
    # Both providers for every natural question. Score later, without routing by answer.
    queries.update({f"{key}-{p}": (p, q) for key, q in natural.items() for p in indexes[True]})
    assert len(queries) == 377 + 96
    seen = {}
    samples = {(mode, key): [] for mode in modes for key in queries}
    for pass_no in range(13):
        for i, (key, (provider, query)) in enumerate(queries.items()):
            offset = (pass_no + i) % 3
            for mode in modes[offset:] + modes[:offset]:
                catalog = indexes[mode != "catalog"][provider]
                before = time.perf_counter_ns()
                ranked = catalog.rank(query, prefer_route=mode == "route")
                elapsed = (time.perf_counter_ns() - before) / 1000
                if pass_no == 0:
                    seen[mode, key] = ranked
                else:
                    assert ranked == seen[mode, key]
                    samples[mode, key].append(elapsed)
    title_rows = []
    question_rows = []
    metrics = {"index_seconds": times, "warmups": 1, "repeats": 12}
    targets = {j["id"]: audit.link_for(j) for j in jobs}
    # Baseline citations are a relevance proxy for the additional discovery
    # diagnostic only. The answer graders can credit different valid evidence.
    prior = list(csv.DictReader((CONTROL / "answers.csv").open()))
    for mode in modes:
        def speed(qid):
            return statistics.median(samples[mode, qid])
        ranks = {}
        for item in jobs:
            i = item["id"]
            expected = targets[i]
            result = seen[mode, i]
            rank = 1 + result.index(expected) if expected in result else 0
            ranks[i] = rank
            title_rows.append(dict(mode=mode, id=i, expected=expected, rank=rank,
                                   median_us=round(speed(i), 3), top5="|".join(result[:5])))
        if mode != "route":
            filename = "retrieval" if mode == "catalog" else "headings"
            assert ranks == {r["id"]: int(r["rank"]) for r in csv.DictReader((OUT / f"{filename}.csv").open())}
        for row in prior:
            key = row["id"]
            assert row["question"] == natural[key]
            expected = set(row["primary"].split("|"))
            assert expected and expected <= targets.keys()
            rank = {}
            for i in sorted(expected):
                results = seen[mode, f"{key}-{queries[i][0]}"]
                rank[i] = results.index(targets[i]) + 1 if targets[i] in results else 0
            top = [i for i, k in rank.items() if 0 < k <= 5]
            question_rows.append(dict(mode=mode, id=key, reference_count=len(rank), hits=len(top),
                                      any_hit=int(bool(top)), all_hit=int(len(top) == len(rank)),
                                      both_providers_us=round(sum(speed(f"{key}-{p}") for p in indexes[True]), 3),
                                      ranks=json.dumps(rank)))
        group = [x for x in question_rows if x["mode"] == mode]
        metrics[mode] = dict(
            titles={f"top{k}": sum(0 < r <= k for r in ranks.values()) for k in (1, 3, 5)},
            title_us=audit.summary([speed(i) for i in ranks]),
            questions_us=audit.summary([x["both_providers_us"] for x in group]),
            questions_top5={field: sum(x[field] for x in group) for field in ("any_hit", "all_hit", "hits", "reference_count")},
            missing_top5=[i for i, r in ranks.items() if not 0 < r <= 5])
    audit.table("paired-titles.csv", title_rows)
    audit.table("paired-questions.csv", question_rows)
    audit.dump("paired-metrics.json", metrics)
    print("Paired metrics", metrics["route"])


def followup():
    wanted = dict(line.split(" ", 1) for line in text(OUT / "questions.txt").splitlines())
    extra = OUT / "followup"
    results = []
    for batch, ids in (("K", ["A3"]), ("L", ["C3", "D5", "H2"])):
        prompt = dict(line.split(" ", 1) for line in text(extra / f"{batch}.txt").splitlines())
        assert prompt == {i: wanted[i] for i in ids}
        answers = read(extra / f"{batch}.json")["answers"]
        grades = read(extra / f"grade-{batch}.json")
        for key, answer, grade in zip(ids, answers, grades, strict=True):
            assert key == answer["id"] == grade["id"]
            assert grade["grade"] in {"PASS", "PARTIAL", "FAIL"}
            assert all(p.startswith("wiki/") and Path(p).is_file() for p in answer["sources"])
            for item in (answer, grade):
                assert item["evidence"]
                for ref in item["evidence"]:
                    path = ref["path"]
                    assert path.startswith("raw/") and ref["lines"]
                    assert all(0 < lo <= hi <= len(text(path).splitlines()) for lo, hi in ref["lines"])
            results.append(dict(id=key, question=prompt[key], answer=answer["answer"],
                                grade=grade["grade"], reason=grade["reason"]))
    audit.table("followup/summary.csv", results)
    print("Separate follow-ups", {r["id"]: r["grade"] for r in results})


def benchmark(jobs):
    current = audit.benchmark(jobs)
    previous = read(CONTROL / "benchmark.json")
    def compare(key):
        return dict(before=previous[key], after=current[key],
                    percent_change=round(100 * (current[key] / previous[key] - 1), 2))
    result = {k: compare(k) for k in ("answer_window_s", "batch_seconds_median", "batch_seconds_sum")}
    assert current["direct"] == previous["direct"] and not current["no_primary"]
    assert len(current["hits_by_round"]) == 6
    for letter in "ABCDEFGH":
        for prefix in ("", "grade-"):
            file = f"benchmark/{prefix}{letter}.json"
            assert sha(OUT / file) != sha(CONTROL / file)
    audit.dump("timing-comparison.json", result)
    print("New grades", current["submitted_grades"], result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--structural", action="store_true", help="Skip saved model-answer validation")
    args = parser.parse_args()
    verify_inputs()
    items = coverage()
    measure(items)
    if not args.structural:
        benchmark(items)
        followup()
