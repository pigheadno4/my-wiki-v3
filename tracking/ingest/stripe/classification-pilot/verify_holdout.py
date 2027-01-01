"""Offline checks for Stripe's second 24-page pilot. Does not invoke a model."""
from collections import Counter
import csv
from hashlib import sha256
import json
import math
from statistics import median

from raw_only import entry
from verify_results import HERE, ROOT, data, digest, require, rows


REPORT = HERE / "runs/2026-12-20-holdout"
ARMS = ("1A", "parallelB")
PIN = "49af1e9da40a9e6f0a884514d67809984afd9b773249e453b82904795d8cf7cd"
QUESTIONS = "fe5a77fbd9152906e0fd3c8bcadd45d4bd02f260ad9714a6008e7b4dad4c01de"


def captures(path):
    items = [dict(item, group=group["round"]) for group in data(path)["rounds"] for item in group["captures"]]
    require(len(items) == 24 == len({item["job_id"] for item in items}), "Capture count")
    return {c["job_id"]: c for c in items}


def question_pairs(path):
    pairs = {}
    for line in path.read_text().splitlines():
        if not line.startswith("| "):
            continue
        cells = [c.strip() for c in line.split("|")[1:-1]]
        if cells[1].endswith("?") and cells[2].endswith("?"):
            for i in ("1", "2"):
                key = (cells[0], i)
                require(key not in pairs, "Duplicate question")
                pairs[key] = cells[int(i)]
    require(len(pairs) == len(set(pairs.values())) == 48, "Incomplete question set")
    return pairs


def inputs():
    protocol = data(REPORT / "protocol.json")
    manifest = REPORT / "manifest.json"
    sheet = REPORT / "retrieval-checks.md"
    require(digest(manifest) == protocol["manifest"] == PIN, "Manifest changed")
    require(digest(sheet) == protocol["questions"] == QUESTIONS, "Question sheet changed")
    require(digest(HERE / "manifest.proposed.json") == protocol["original_sample_manifest"], "Old sample drift")
    require(digest(HERE / "retrieval-checks.md") == protocol["original_questions"], "Old questions drift")
    new = captures(manifest)
    previous = captures(HERE / "manifest.proposed.json")
    for key in ("canonical_url", "raw_sha256"):
        require(len({c[key] for c in [*new.values(), *previous.values()]}) == 48, "Repeated capture")
    questions = question_pairs(sheet)
    old = question_pairs(HERE / "retrieval-checks.md")
    require(set(questions.values()).isdisjoint(old.values()), "Repeated question")
    require(set(questions) == {(key, n) for key in new for n in ("1", "2")}, "Coverage gap")
    for group in data(manifest)["rounds"]:
        campaign = HERE.parent / ("stripe-campaign-" + group["round"][1:])
        require(digest(campaign / "wiki-before.json") == group["wiki_before_sha256"], "Context drift")
        history = {x["job_id"]: x for x in data(campaign / "reviewed-dispositions.json")}
        for item in group["captures"]:
            approved = history[item["job_id"]]
            for kind in ("receipt", "review"):
                require(digest(ROOT / approved[kind + "_path"]) == approved[kind + "_sha256"], "Review drift")
            for kind in ("raw", "prior_raw", "diff"):
                if kind + "_path" in item:
                    require(digest(ROOT / item[kind + "_path"]) == item[kind + "_sha256"], "Evidence drift")
    qp = data(REPORT / "query-protocol.json")
    for arm in ARMS:
        require(digest(REPORT / arm / "query-rule.md") == qp["rules"][arm] ==
                protocol["query_rules"][arm], "Query rules drift")
    return new, questions, protocol


def verify_section_matches(items):
    hits = data(REPORT / "section-matches.json")["matches"]
    for hit in hits:
        job = items[hit["job_id"]]
        require(job["group"] == hit["round"], "Wrong historical round")
        folder = HERE.parent / ("stripe-campaign-" + job["group"][1:])
        before = data(folder / "wiki-before.json")
        require(before[hit["covered_by"]] == hit["source_before_sha256"], "Wrong source preimage")
        raw = (ROOT / job["raw_path"]).read_bytes()
        section = raw.split(b"\n", 3)[3].strip(b"\r\n")
        bundle = (ROOT / hit["bundle"]).read_bytes()
        start = hit["first_byte"]
        end = start + len(section)
        require(len(section) == hit["section_bytes"] and sha256(section).hexdigest() == hit["section_sha256"]
                and sha256(bundle).hexdigest() == hit["bundle_sha256"], "Section hash drift")
        require(bundle[start:end] == section and (start == 0 or bundle[start-1:start] == b"\n")
                and (end == len(bundle) or bundle[end:end+1] == b"\n"), "Incomplete match")
        require(bundle.count(b"\n", 0, start) + 1 == hit["line_start"] and
                bundle.count(b"\n", 0, end) + 1 == hit["line_end"], "Section line drift")
    print("Verified", len(hits), "exact section matches across",
          len({h["job_id"] for h in hits}), "previously covered pages.")


def peak(calls):
    edges = [(x[k], delta) for x in calls for k, delta in (("start", 1), ("end", -1))]
    current = highest = 0
    for _, delta in sorted(edges):
        current += delta
        highest = max(highest, current)
    require(current == 0, "Open model calls")
    return highest


def validate_calls(calls, settings):
    require(len({x["session_digest"] for x in calls}) == len(calls), "Session reused")
    for call in calls:
        review = call["kind"].endswith(("-review", "-audit")) or call["kind"] in ("scoring", "merge")
        effort = settings["independent_review_effort" if review else "worker_effort"]
        require(call["exit"] == 0 and not call["other_items"], "Model call error or tool use")
        require(call["effort"] == effort and call["model"] == settings["model"], "Model drift")
    require(peak(calls) <= settings["slots"] == 8, "Exceeded model budget")


def verify_ingest(arm, items, stats, config):
    root = REPORT / arm
    calls = rows(root / "model-calls.jsonl")
    events = rows(root / "events.jsonl")
    closed = data(root / "closed.json")
    decisions = data(root / "triage_done.json")
    jobs = data(root / "source-order.json")
    tasks = {r["job_id"]: r["records"] for r in rows(root / "handoffs.jsonl")}
    settled = {r["job_id"] for r in data(root / "links.json")}
    require(set(tasks) == set(decisions) == set(items), "Missing capture")
    require(len(calls) == stats["model_calls"] and peak(calls) == stats["peak_calls"], "Wrong call counts")
    require(round(closed["end"] - closed["start"], 3) == stats["seconds"], "Ingestion timing")
    def stamp(operation):
        return next(e["time"] for e in events if e["op"] == operation)

    require(stamp("verification_start") == closed["start"] and
            round(stamp("source_order") - closed["start"], 3) == stats["triage_and_verification_s"] and
            round(stamp("source_audit_start") - stamp("source_order"), 3) == stats["draft_review_window_s"] and
            round(closed["end"] - stamp("source_audit_start"), 3) == stats["close_and_source_audit_s"],
            "Phase time drift")
    require(closed["unresolved"] == stats["open"] and stats["settled"] == 24 - len(stats["open"]), "Open count")
    require(len(jobs["jobs"]) == stats["draft_jobs"], "Wrong source queue")
    require(not any(v["new"] for g in closed["rounds"].values() for v in g["validation"].values()),
            "Navigation or source validation error")
    for stage in ("triage", "source"):
        audited = data(root / "audits" / (stage + ".json"))
        for k, item in audited.items():
            if not item or item["verdict"] != "pass":
                require(k in stats["open"], "Failed audit promoted")
    for job, t in tasks.items():
        decision = decisions[job]
        if not decision:
            require(job in stats["open"], "Missing review")
            continue
        if decision["mode"] == "full":
            at = str(decision["attempt"])
            require(t[f"triage/{at}/reviewer/answer.json"]["verdict"] == "approved", "Triage approval")
        if "approved.json" in t:
            accepted = t["approved.json"]
            at = str(accepted["receipt"]["attempt"])
            require(accepted["receipt"] == t[f"source/{at}/receipt.json"], "Draft drift")
            review = t[f"source/{at}/reviewer/answer.json"]
            require(review["verdict"] == "approved" and review["review_scope"] == "full", "Draft approval")
            if job in settled:
                target = accepted["ordered_target"]
                require(job in closed["rounds"][items[job]["group"]]["targets"][target], "Wrong source")
        for name, obj in t.items():
            if name.endswith("/reviewer/answer.json"):
                require(obj["review_scope"] == "full", "Partial initial review")
    refs = {j: x for j, x in items.items() if x["canonical_url"].startswith("https://docs.stripe.com/api/")}
    require(len(refs) == 10, "REST coverage")
    if arm == "parallelB":
        index = data(root / "api-index.json")
        require(index == {k: entry(ROOT, item) for k, item in refs.items()}, "Raw-only index drift")
        require(not any(c["job"] in refs for c in calls), "Raw-only dispatch")
        require(not set(refs).intersection(jobs["jobs"]), "REST draft")
        require(not set(closed["rounds"]).intersection({"S10", "S12"}), "REST wiki edit")
        require(all(decisions[k] == index[k] and "approved.json" not in tasks[k] for k in refs), "REST summary")
        settled.update(refs)
        active = {}
        highest = 0
        reservations = data(root / "reservations.json")
        for e in events:
            job = e.get("job")
            if e["op"] == "reserve":
                target = e["target"].casefold()
                require(job not in active and target not in active.values(), "Conflicting job")
                require(target == reservations[job].casefold(), "Unreserved target")
                active[job] = target
                highest = max(highest, len(active))
            if e["op"] == "release":
                require(active.pop(job) == e["target"].casefold(), "Reservation drift")
            if e["op"] == "dispatch" and e["kind"] in ("source", "source-review"):
                require(job in active, "Unreserved dispatch")
            if e["op"] in ("source_audit_start", "close_start"):
                require(not active, "Incomplete review barrier")
        require(not active and highest == stats["peak_active_jobs"] <= config["source_slots"] == 4,
                "Source slot count")
    else:
        serial = [c for c in calls if c["kind"] in ("source", "source-review")]
        require(peak(serial) == config["source_slots"] == 1, "Control source concurrency")
        require(all(any(c["job"] == j and c["kind"] == "triage" for c in calls) for j in items),
                "Missed original triage")
    require(settled.isdisjoint(stats["open"]) and settled.union(stats["open"]) == set(items), "Lost capture")
    return calls


def verify_answers(items, questions, stats, config):
    folder = REPORT / "retrieval"
    key = data(folder / "key.json")
    require(set(key["aliases"].values()) == set(ARMS) and len(key["aliases"]) == 2,
            "Run aliases")
    sources = {r["sha256"]: r["content"] for r in rows(folder / "cited-summaries.jsonl")}
    with (REPORT / "paired.csv").open(newline="") as f:
        paired = list(csv.DictReader(f))
    pairs = {(r["job_id"], r["question_id"]): r for r in paired}
    require(len(paired) == 48 and set(pairs) == set(questions), "Wrong question pairs")
    answers = rows(folder / "answers.jsonl")
    calls = rows(folder / "model-calls.jsonl")
    validate_calls(calls, config)
    require(len(answers) == 96, "Incomplete answer set")
    grades = Counter(c["job"] for c in calls if c["kind"] == "scoring")
    require(len(grades) == 48 and set(grades) == {r["lookup"]["query"] for r in answers}, "Missing score")
    events = rows(folder / "events.jsonl")
    rebuilt = rows(folder / "prompt-checks.jsonl")
    require(len(rebuilt) == len(calls) and
            {r["location"]: r["prompt_sha256"] for r in rebuilt} ==
            {r["location"]: r["prompt_sha256"] for r in calls}, "Prompt checks")
    returned = Counter((e["kind"], e["job"], e["answer_sha256"]) for e in events if e["op"] == "returned")
    require(returned == Counter((c["kind"], c["job"], c["answer_sha256"])
                                for c in rebuilt if "answer_sha256" in c), "Response digests")
    count = 0
    ordering = [e["arm"] for e in events if e["op"] == "start_lookups"]
    require(ordering == data(REPORT / "query-protocol.json")["order"] and
            [e["op"] for e in events if e["op"] in ("start_lookups", "end_lookups", "start_grading", "end_grading")]
            == ["start_lookups", "end_lookups"] * 2 + ["start_grading", "end_grading"], "Benchmark order")
    for arm, role in zip(ARMS, ("control", "optimized")):
        results = [r for r in answers if r["run"] == arm]
        require(len(results) == 48 and {(r["job_id"], r["question_id"]) for r in results} == set(pairs),
                "Missing query")
        cited = 0
        for r in results:
            q = r["lookup"]
            qkey = (r["job_id"], r["question_id"])
            require(key["aliases"][q["alias"]] == arm and key["questions"][q["query"]] == "_".join(qkey),
                    "Question aliases")
            pair = pairs[qkey]
            require(pair["question"] == questions[qkey] == q["question"] and pair["topic"] == q["topic"],
                    "Prompt drift")
            direct = arm == "parallelB" and qkey[0].startswith("api-")
            require(q["index_hit"] == direct and (q["summary"] is None) == direct, "Retrieval drift")
            if q["used_raw"]:
                require(items[qkey[0]]["raw_path"] in q["raw_candidates"], "Incorrect raw")
            if direct:
                require(not q["source_hits"] and q["raw_candidates"] == [items[qkey[0]]["raw_path"]],
                        "Direct lookup did extra work")
            a = q["final"]
            for ref in a["located"]:
                path = ref["path"]
                require(path in (q["raw_candidates"] if q["used_raw"] else q["source_hits"]),
                        "Citation outside supplied evidence")
                if path.startswith("wiki/sources/"):
                    text = sources[ref["digest"]]
                else:
                    raw = (ROOT / path).resolve()
                    require(raw.parent == ROOT / "raw", "Unexpected citation")
                    text = raw.read_bytes().decode()
                require(sha256(text.encode()).hexdigest() == ref["digest"] and ref["quote"].strip()
                        and text[:text.index(ref["quote"])].count("\n") + 1 == ref["line"], "Citation drift")
                cited += 1
            g = r["grades"]["final"]
            passed = bool(a["located"] and len(a["located"]) == len(a["citations"]) and
                          all(g[k] for k in ("correct", "qualified", "supported")) and g["issue"] == "none")
            require(g["pass"] == passed and str(passed) == pair[role + "_pass"], "Wrong grade")
            require(float(pair[role + "_s"]) == round(q["elapsed"], 3)
                    and a["answer"] == pair[role + "_answer"] and g["reason"] == pair[role + "_judgment"],
                    "Wrong answer record")
        timing = stats[arm]
        times = sorted(r["lookup"]["elapsed"] for r in results)
        stamps = {e["op"]: e["time"] for e in events if e.get("arm") == arm}
        alias = next(a for a, name in key["aliases"].items() if name == arm)
        lookups = [c for c in calls if c["location"].startswith("results/" + alias + "/")]
        require(len(lookups) == timing["lookup_calls"] and
                all(stamps["start_lookups"] <= c["start"] <= c["end"] <= stamps["end_lookups"] for c in lookups),
                "Reader call times")
        require(timing["direct"] == sum(r["lookup"]["index_hit"] for r in results) and
                timing["raw"] == sum(r["lookup"]["used_raw"] for r in results), "Lookup totals")
        for category, scores in timing["by_group"].items():
            subset = [r for r in results if r["category"] == category or
                      (category == "Non-API" and r["category"] != "REST")]
            require(len(subset) == scores["questions"] and
                    sum(r["grades"]["final"]["pass"] for r in subset) == scores["passed"] and
                    round(median(r["lookup"]["elapsed"] for r in subset), 3) == scores["median_s"],
                    "Topic scores")
        require(round(stamps["end_lookups"] - stamps["start_lookups"], 3) == timing["wall_s"]
                and round(sum(times), 3) == timing["sum_s"] and round(median(times), 3) == timing["median_s"]
                and round(times[math.ceil(.95 * len(times)) - 1], 3) == timing["p95_s"], "Latency mismatch")
        require(timing["passed"] == sum(x["grades"]["final"]["pass"] for x in results)
                and timing["citations"] == cited, "Quality totals")
        count += cited
        print(arm, timing["passed"], "of 48 passed,", timing["median_s"], "seconds median")
    print("Verified 48 pairs and", count, "exact final citation locations using recorded grades.")


def main():
    items, questions, protocol = inputs()
    verify_section_matches(items)
    ingestion = data(REPORT / "ingestion.json")
    calls = []
    for arm in ARMS:
        settings = protocol["settings"][arm]
        stats = ingestion[arm]
        calls.extend(verify_ingest(arm, items, stats, settings))
        print(arm, stats["settled"], "of 24 settled in", stats["seconds"], "seconds")
    validate_calls(calls, protocol["settings"]["1A"])
    require(peak(calls) == ingestion["combined_peak_calls"], "Incorrect peak")
    verify_answers(items, questions, data(REPORT / "query.json"), protocol["settings"]["1A"])


if __name__ == "__main__":
    main()
