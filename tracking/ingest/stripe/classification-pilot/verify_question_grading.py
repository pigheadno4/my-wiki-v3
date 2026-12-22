"""Verify four sets of grades, query receipts and omission probes offline."""
from collections import Counter
from hashlib import sha256
import json
from math import ceil
from statistics import median

import verify_first_read as prior
from question_grading import check_for, load_checks, passed
from verify_concurrency import table, verify_calls, verify_evidence
from verify_results import HERE, ROOT, data, digest, require, rows


REPORT = HERE / "runs/2026-12-20-question-grading"
FOLDER = REPORT / "retrieval"
FRESH = "scopeB"
BASES = {"eightB": prior.prior.PRIOR, "overviewB": prior.prior.REPORT, "firstB": prior.REPORT}


def json_digest(obj):
    payload = json.dumps(obj, ensure_ascii=False, indent=2) + "\n"
    return sha256(payload.encode()).hexdigest()


def inputs():
    items, questions, control = prior.inputs()
    cfg = data(REPORT / "protocol.json")
    old = data(prior.REPORT / "protocol.json")
    require(all(cfg[k] == old[k] for k in ("ingestion", "settings", "manifest", "questions")),
            "Changes to the corpus, questions or model")
    plan = cfg["query"]
    require(plan["rules"] == {FRESH: old["query"]["rules"]["firstB"]} and
            all(plan[k] == old["query"][k] for k in
                ("seed", "key_questions", "slots", "per_arm", "manifest", "questions", "direct")),
            "Reader inputs changed")
    saved = {}
    for name, root in BASES.items():
        pin = REPORT / "pins" / (name + ".json")
        require(digest(pin) == cfg["pins"][pin.name] and data(pin) == {
            str(p.relative_to(root)): digest(p) for p in root.rglob("*") if p.is_file()
        }, "Saved control drift " + name)
        saved[name] = {r["lookup"]["query"]: {k: r["lookup"][k] for k in ("question", "final")}
                       for r in rows(root / "retrieval/answers.jsonl") if r["run"] == name}
    method = REPORT / "method"
    grading = cfg["grading"]
    require(json_digest(saved) == grading["frozen-candidates.json"], "Different control answers")
    for name in ("scope_grade.py", "question_grading.py", "question-grading.md"):
        require(digest(method / (name + ".txt")) == grading[name], "Grading method drift")
    require(digest(HERE / "question_grading.py") == grading["question_grading.py"] and
            digest(HERE / "question-grading.md") == grading["question-grading.md"] == plan["criteria"]
            and digest(method / "calibration.json") == grading["calibration.json"], "Rubric drift")
    for name, value in plan["files"].items():
        expected = (digest(method / (name + ".txt")) if name in ("runtime.py", "replay.py")
                    else old["query"]["files"][name])
        require(value == expected, "Reader component drift " + name)
    _, checks = load_checks(HERE / "runs/2026-12-20-holdout/retrieval-checks.md",
                            HERE / "question-grading.md")
    return items, questions, control, checks, saved


def calls(control, stats, uids, probes):
    receipts = rows(FOLDER / "model-calls.jsonl")
    verify_calls(FOLDER, receipts, control)
    prompts = rows(FOLDER / "prompt-checks.jsonl")
    events = rows(FOLDER / "events.jsonl")
    identity = lambda r: (r["job"], r["kind"], r["location"], r["prompt_sha256"])
    require(Counter(map(identity, receipts)) == Counter(map(identity, prompts)),
            "Prompt reconstruction mismatch")
    hashes = {(p["location"].split("/")[0], p["job"], p["kind"]): p["answer_sha256"]
              for p in prompts}
    require(len(hashes) == len(prompts) and Counter(
        (p["job"], p["kind"], p["answer_sha256"]) for p in prompts) == Counter(
        (e["job"], e["kind"], e["answer_sha256"]) for e in events if e["op"] == "returned"),
        "Response receipts changed")
    def reader_prompts(records):
        return Counter((r["job"], r["kind"], r["prompt_sha256"]) for r in records
                       if r["kind"].startswith("lookup-"))
    old = rows(prior.REPORT / "retrieval/model-calls.jsonl")
    require(reader_prompts(receipts) == reader_prompts(old), "Changed reader prompt or route")
    times = {e["op"]: e["time"] for e in events}
    last = 0
    for op, folder, target, ids in [("lookups", "results", FRESH, uids),
                                    ("grading", "grading", "independent_grading", uids),
                                    ("calibration", "calibration", "calibration", probes)]:
        start, end = times["start_" + op], times["end_" + op]
        group = [r for r in receipts if r["location"].startswith(folder + "/")]
        require(last <= start < end and all(start <= r["start"] < r["end"] <= end for r in group)
                and {r["job"] for r in group} == ids, "Wrong calls in " + op)
        timing = stats[target]
        require(round(end - start, 3) == timing.get("wall_s", timing.get("seconds")) and
                len(group) == timing.get("lookup_calls", timing.get("calls")), "Timing drift " + op)
        last = end
    return hashes, times


def check_grades(judgment, answers, checks, hashes, phase):
    uid, code, question = (judgment[k] for k in ("uid", "code", "question"))
    require(judgment["check"] == check_for(checks, code, question) and
            set(judgment["results"]) == set(answers), "Wrong check or candidate pool")
    ratings = {}
    for name, stages in judgment["results"].items():
        rec = answers[name]
        require(question == rec["question"] and set(stages) ==
                ({"summary", "final"} if rec.get("summary") else {"final"}), "Missing stage")
        for step, grade in stages.items():
            answer = rec[step]
            n = len(answer["located"])
            require(passed(grade, n, len(answer["citations"]) - n) == grade["pass"], "Evidence gate")
            raw = {k: v for k, v in grade.items() if k != "pass"}
            require(ratings.setdefault(grade["id"], raw) == raw, "Inconsistent duplicate")
    payload = {"anchor": judgment["anchor"], "scores": list(ratings.values())}
    require(json_digest(payload) == hashes[phase, uid, "scoring"], "Grade receipt changed")


def main():
    items, questions, control, checks, saved = inputs()
    key = data(FOLDER / "key.json")
    alias, = key["aliases"]
    codes = key["questions"]
    require(key["aliases"][alias] == FRESH and codes == data(prior.REPORT / "retrieval/key.json")[
        "questions"] and set(codes.values()) == set(checks), "Question set drift")
    stats = data(REPORT / "query.json")
    comparison = data(REPORT / "comparison.json")
    negatives = data(REPORT / "method/calibration.json")
    probes = rows(FOLDER / "calibration.jsonl")
    probe_ids = {uid for uid, code in codes.items() if code in negatives}
    hashes, times = calls(control, stats, set(codes), probe_ids)
    require(len(probes) == len(probe_ids) == 4 and {p["uid"] for p in probes} == probe_ids,
            "Incomplete calibration")
    for probe in probes:
        code = codes[probe["uid"]]
        negative = negatives[code]
        check_grades(probe, {"probe": negative}, checks, hashes, "calibration")
        grade = probe["results"]["probe"]["final"]
        require(code == probe["code"] and not grade["pass"] and
                grade["issue"] == comparison["probes"][code] == "missing", "Missed omission")
        for ref in negative["final"]["located"]:
            require(ref["path"] == items[code[:-2]]["raw_path"] and
                    (ROOT / ref["path"]).read_text().splitlines()[ref["line"]-1] == ref["quote"],
                    "Unlocated calibration citation")
    pairs = table(REPORT / "paired.csv")
    old_pairs = table(prior.REPORT / "paired.csv")
    require(len(pairs) == len(old_pairs) == 48 and all(
        all(p[k] == v for k, v in old.items()) for p, old in zip(pairs, old_pairs)),
        "Historical answers, times or grades changed")
    paired = {r["job_id"] + "_" + r["question_id"]: r for r in pairs}
    texts = {r["sha256"]: r["content"] for r in rows(FOLDER / "cited-summaries.jsonl")}
    judgments = {r["uid"]: r for r in rows(FOLDER / "judgments.jsonl")}
    records = rows(FOLDER / "answers.jsonl")
    require(set(judgments) == {r["lookup"]["query"] for r in records} == set(codes)
            and len(records) == 48, "Missing judgments or answers")
    elapsed, cited = [], 0
    for rec in records:
        q = rec["lookup"]
        uid, job = q["query"], rec["job_id"]
        code, j = codes[uid], judgments[uid]
        pair = paired[code]
        require(code == j["code"] == job + "_" + rec["question_id"] and
                questions[job, rec["question_id"]] == q["question"] == pair["question"] and
                j["check"] == pair["question_check"] and j["results"][alias] == rec["grades"],
                "Wrong answer binding")
        check_grades(j, {**{k: v[uid] for k, v in saved.items()}, alias: q}, checks, hashes, "grading")
        for name in [*saved, FRESH]:
            grade = j["results"][alias if name == FRESH else name]["final"]
            prefix = name + ("_" if name == FRESH else "_rescored_")
            require(pair[prefix+"pass"] == str(grade["pass"]) and
                    pair[prefix+"issue"] == grade["issue"] and
                    pair[prefix+("judgment" if name == FRESH else "reason")] == grade["reason"],
                    "Paired score drift")
        require(q["index_hit"] == job.startswith("api-") and
                (not q["used_raw"] or items[job]["raw_path"] in q["raw_candidates"]),
                "Wrong evidence route")
        for kind in ("summary", "direct", "combined", "raw"):
            tag = "results", uid, "lookup-" + kind
            if tag not in hashes:
                continue
            step = q["summary" if kind == "summary" else "final"]
            payload = {k: step[k] for k in ("answer", "citations", "need_raw")}
            require(json_digest(payload) == hashes[tag], "Changed answer or citations")
            allowed = (q["source_hits"] if kind == "summary" else
                       q["source_hits"] + q["raw_candidates"] if kind == "combined"
                       else q["raw_candidates"])
            n = verify_evidence({"allowed": allowed}, step, texts, "allowed")
            if kind != "summary" or not q["used_raw"]:
                cited += n
                require(step == q["final"] and len(step["citations"]) == n, "Unmatched citation")
        require(times["start_lookups"] <= q["start"] and
                q["start"] + q["elapsed"] <= times["end_lookups"] + .001 and
                float(pair[FRESH+"_s"]) == round(q["elapsed"], 3) and
                pair[FRESH+"_answer"] == q["final"]["answer"] and
                pair[FRESH+"_route"] == pair["firstB_route"], "Timing or route drift")
        elapsed.append(q["elapsed"])
    s = stats[FRESH]
    require(round(median(elapsed), 3) == s["median_s"] and
            round(sorted(elapsed)[ceil(.95*len(elapsed))-1], 3) == s["p95_s"] and
            round(sum(elapsed), 3) == s["sum_s"] and cited == s["citations"], "Lookup totals")
    for name, root in {**BASES, FRESH: REPORT}.items():
        run = comparison["runs"][name]
        metrics = data(root / "query.json")[name]
        label = alias if name == FRESH else name
        failures = {j["code"]: j["results"][label]["final"]["issue"] for j in judgments.values()
                    if not j["results"][label]["final"]["pass"]}
        require(run["failures"] == failures and run["passed"] == 48 - len(failures)
                and all(metrics[k] == v for k, v in run["timing"].items())
                and metrics["passed"] == run["passed" if name == FRESH else "original_passed"],
                "Comparison drift " + name)
    print("Verified 48 fresh queries and 144 saved answers,", s["passed"], "fresh passes,",
          cited, "located citations and 4 rejected omissions.")


if __name__ == "__main__":
    main()
