"""Offline evidence check for the isolated S40 run. No model or wiki writes."""
from collections import Counter
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

from metrics_s40 import metrics

FOLDER = Path(__file__).resolve().parent
ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else FOLDER.parents[5]
MANIFEST = "55d25868eae706f95e739b591efe71dd3726a1e8c031eacbc2b2aa3786d6f1c7"


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def response_hash(value):
    return sha256((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()).hexdigest()


def read(path):
    return json.loads((FOLDER / path).read_bytes())


def rows(path):
    return [json.loads(line) for line in (FOLDER / path).read_bytes().splitlines()]


def inputs():
    plan = read("protocol.json")
    original = ROOT / "tracking/ingest/stripe/remaining-ingestion/manifest.proposed.json"
    require(digest(original) == MANIFEST and digest(FOLDER / "manifest.json") == plan["manifest"],
            "S40 input drift")
    trial = read("manifest.json")
    group, = trial["rounds"]
    fixed = next(s for s in read(original)["rounds"] if s["round_id"] == "S40")
    require(group["captures"] == fixed["jobs"] and not trial["live"] and not plan["live_writes"]
            and group["round"] == "S40" and group["triage_audit"] == fixed["triage_audit_ids"]
            and plan["slots"] == plan["source_slots"] == 8 and plan["pipeline"], "Wrong profile")
    require(digest(FOLDER / "snapshot.json") == plan["snapshots"]["S40"]
            and digest(FOLDER / "protocol.md") == plan["pilot_policy"], "Changed policy or snapshot")
    for k, pin in plan["method"].items():
        require(digest(FOLDER / "method" / k) == pin, "Changed method " + k)
    jobs = {x["job_id"]: x for x in fixed["jobs"]}
    require(len(jobs) == len({x["canonical_url"] for x in jobs.values()}) == 100, "Wrong sample")
    collection = ROOT / "tracking/collections/stripe/recollection-2026-11-07-en/page-results.json"
    require(read("before.json")[str(collection.relative_to(ROOT))] == digest(collection), "Collection drift")
    by_url = {x["canonical_url"]: x for x in read(collection)}
    pins = read("snapshot.json")
    for name, j in jobs.items():
        source = ROOT / j["raw_path"]
        row = by_url[j["canonical_url"]]
        require(source.resolve().parent == ROOT / "raw" and digest(source) ==
                pins[j["raw_path"]] == j["raw_sha256"] == row["raw_sha256"] and
                row["raw_path"] == j["raw_path"] and row["status"] == "new" and
                source.read_text().splitlines()[0] == "<!-- Source URL: " + j["canonical_url"] + " -->",
                "Evidence drift " + name)
    return jobs, plan


def check_calls(calls, events, jobs, plan):
    check = {p["location"]: p for p in rows("prompt-checks.jsonl")}
    require(len(calls) == len(check) == len({c["session_digest"] for c in calls}),
            "Missing call or reused model session")
    require(Counter((c["location"], c["job"], c["kind"]) for c in calls) == Counter(
        (e["order"], e["job"], e["kind"]) for e in events if e["op"] == "dispatch"),
        "Dispatch mismatch")
    require(Counter((c["job"], c["kind"], c["answer_sha256"]) for c in check.values()
                    if "answer_sha256" in c) == Counter(
        (e["job"], e["kind"], e["answer_sha256"]) for e in events if e["op"] == "returned"),
        "Response mismatch")
    for c in calls:
        p = check[c["location"]]
        review = c["kind"].endswith(("-review", "-audit")) or c["kind"] == "merge"
        effort = plan["independent_review_effort" if review else "worker_effort"]
        require(c["model"] == plan["model"] and c["effort"] == effort and
                all(c[k] == p[k] for k in ("job", "kind", "prompt_sha256")) and
                abs(c["end"] - c["start"] - c["elapsed"]) < .001, "Incorrect role or prompt")
        if "answer_sha256" in p:
            require(not c["other_items"] and c["exit"] == 0, "Invalid response")
        if c["kind"] != "merge":
            require(p["complete_raw"] == jobs[c["job"]]["raw_sha256"], "Missing full input")
    return check


def verify_approval(job, phase, attempt, records, checks, calls, raw):
    folder = f"{phase}/{attempt}/"
    prefix = f"tasks/{job}/{folder}"
    worker, reviewer = (prefix + role for role in ("worker", "reviewer"))
    for path in (worker, reviewer):
        value = records[path.split("/", 2)[-1] + "/answer.json"]
        require(response_hash(value) == checks[path]["answer_sha256"], "Changed handoff " + path)
    require(calls[worker]["end"] <= calls[reviewer]["start"] and 1 <= attempt <= 3,
            "Wrong review order " + job)
    review = records[folder + "reviewer/answer.json"]
    require(review["job_id"] == job and review["attempt"] == attempt and
            review["verdict"] == "approved" and review["review_scope"] == "full"
            and not review["required_changes"], "Unapproved contribution " + job)
    receipt = records[folder + "receipt.json"]
    anchors = records[folder + "grounding.json"] if phase == "source" else receipt["quote_lines"]
    require(3 <= len(anchors) <= 5 and len({x["text"] for x in anchors}) == len(anchors)
            and [q["text"] for q in anchors] == [q["text"] for q in receipt["quotes"]],
            "Bad quotes " + job)
    for q in anchors:
        require(q["text"].strip() and q["text"] in raw[int(q["locator"][1:]) - 1], "Quote drift " + job)
    if phase == "triage":
        require(receipt == records["triage.json"] and receipt["q1"] and receipt["q2"], "Answer drift")
    else:
        approved = records["approved.json"]
        require(receipt == approved["receipt"] and response_hash(receipt) == approved["hash"]
                and response_hash(review) == approved["review"], "Draft drift " + job)


def check_pipeline(jobs, events, records):
    selected = read("possibilities.json")
    require(set(selected) == set(jobs), "Not all destinations were bounded")
    routes, busy, released = set(), {}, set()
    audited = {"triage": False, "source": False}
    names = list(jobs)
    actual = read("reservations.json")
    reservations = set()
    for e in events:
        op, j = e["op"], e.get("job")
        if op == "triage_end":
            routes.add(j)
        elif op == "reserve":
            target = e["target"]
            k = target.casefold()
            require(target in selected[j] and target == actual[j] and k not in busy
                    and j in routes and e["provisional"] == (not audited["triage"]),
                    "Unsafe reservation " + j)
            require(records[j]["triage.json"]["needs_summary"], "Drafted navigation")
            for prior in names[:names.index(j)]:
                if k not in {p.casefold() for p in selected[prior]}:
                    continue
                require(prior in routes and (actual.get(prior, "").casefold() != k or
                                           prior in released), "Skipped a predecessor")
            busy[k] = j
            reservations.add(j)
            require(len(busy) <= 8, "Too many source jobs")
        elif op == "release":
            require(busy.pop(e["target"].casefold()) == j, "Wrong path released")
            released.add(j)
        elif op in ("triage_audit_end", "source_audit_end"):
            audited[op.split("_")[0]] = True
        elif op == "close_start":
            require(not busy and all(audited.values()), "Early close")
    require(not busy and reservations == released, "Unfinished source reviews")
    order = read("source-order.json")
    eligible = order["jobs"]
    if eligible:
        standard = read("protocol.json")["triage_audit"]["standard"]
        by_id = sorted(eligible)
        fixed = [standard if standard in eligible else eligible[0],
                 max(eligible, key=lambda j: jobs[j]["raw_bytes"]), by_id[len(eligible)//2]]
        require(order["fixed"] == list(dict.fromkeys(fixed + eligible))[:3], "Source sample drift")


def check_diagnostics(records, calls, closed):
    review = read("spot-check.json")
    focus = review["job_id"]
    mids = sorted(read("source-order.json")["jobs"])
    midpoint = len(mids) // 2
    require(mids[midpoint] in closed["unresolved"] and mids[midpoint + 1] == focus and
            response_hash(records[focus]["approved.json"]) == review["source_approval"],
            "Changed supplemental sample")
    require(digest(ROOT / review["prior_raw_path"]) == review["prior_raw_sha256"] and
            read("snapshot.json")[review["prior_source"]] == review["prior_source_sha256"],
            "Legacy sample changed")
    findings = read("findings.json")
    blocked = set(findings["conflicts"])
    require(blocked <= set(closed["unresolved"]), "Rejected route used")
    extra = [c for c in calls if c["job"] in blocked and c["kind"] in ("source", "source-review")
             and int(c["location"].split("/")[3]) > 1]
    require(len(extra) == findings["retry_calls"] and
            round(sum(c["elapsed"] for c in extra), 3) == findings["retry_call_s"],
            "Correction time mismatch")
    for name in blocked:
        rec = records[name]
        target = "wiki/concepts/" + rec["triage.json"]["concept"] + ".md"
        require("approved.json" not in rec and
                rec["source/1/reviewer/answer.json"]["verdict"] == "changes_requested" and
                all(r["suggestions"]["concepts"][0]["target_path"] == target
                    for k, r in rec.items() if k.startswith("source/") and k.endswith("/receipt.json")),
                "Different retry destination")
    with (FOLDER / "legacy-matches.csv").open() as stream:
        matches = list(csv.DictReader(stream))
    require(all(digest(ROOT / r["prior_raw"]) == r["prior_sha256"] and
                records[r["job_id"]]["triage.json"]["target"] == "new" and
                round(int(r["shared_sequences"]) / int(r["combined_sequences"]), 4) ==
                float(r["similarity"]) for r in matches), "Incorrect older source")
    require(len({r["job_id"] for r in matches}) == findings["proposed_new_matches"] and
            [r["job_id"] for r in matches if float(r["similarity"]) >= .60] ==
            findings["strongest_matches"], "Older-source screening mismatch")


def main():
    jobs, plan = inputs()
    calls, events = rows("model-calls.jsonl"), rows("events.jsonl")
    checks = check_calls(calls, events, jobs, plan)
    by_location = {c["location"]: c for c in calls}
    closed = read("closed.json")
    group = closed["rounds"]["S40"]
    records = {r["job_id"]: r["records"] for r in rows("tasks.jsonl")}
    check_pipeline(jobs, events, records)
    check_diagnostics(records, calls, closed)
    paths = {name: path for path, ids in group["targets"].items() for name in ids}
    links = {r["job_id"]: r for r in read("links.json")}
    require(set(paths) == set(jobs) - set(closed["unresolved"]) == set(links)
            and set(jobs) == set(records), "Incomplete ledger")
    require(not any(v["new"] for v in group["validation"].values()), "New validation errors")
    merged = read("merges.json")
    for path, ids in group["targets"].items():
        if len(ids) > 1:
            slug = Path(path).stem
            check = checks["merge/S40/" + slug]
            require(merged[slug]["verdict"] == "pass" and
                    response_hash(merged[slug]) == check["answer_sha256"], "Unapproved merge")
    changes = rows("changes.jsonl")
    require({r["path"]: r["after_sha256"] for r in changes} == group["hashes"], "Wrong outputs")
    source_count = group["counts"]
    before = read("snapshot.json")
    added = sum(p not in before for p in group["targets"])
    require(source_count["added"] == added and source_count["previous_files"] + added ==
            source_count["after"], "Source count mismatch")
    with (FOLDER / "pages.csv").open() as stream:
        pages = list(csv.DictReader(stream))
    require([r["job_id"] for r in pages] == list(jobs), "Wrong page order")
    for p in pages:
        j = p["job_id"]
        r, raw = records[j], (ROOT / jobs[j]["raw_path"]).read_text().splitlines()
        for stage in ("triage", "source"):
            field = stage + "_attempts"
            p[field] = int(p[field])
            require(p[field] == sum(c["kind"] == stage and c["job"] == j for c in calls),
                    "Unreported attempts")
        if "triage.json" in r and r["triage.json"]["mode"] == "full":
            verify_approval(j, "triage", r["triage.json"]["attempt"], r, checks, by_location, raw)
        if "approved.json" in r:
            verify_approval(j, "source", r["approved.json"]["receipt"]["attempt"], r, checks,
                            by_location, raw)
        if j in closed["unresolved"]:
            require(p["status"] == "open" and p["reason_open"] == closed["unresolved"][j], "Missing gap")
            continue
        link = links[j]
        factual = r["triage.json"]["needs_summary"]
        require(factual == ("approved.json" in r) and p["status"] == r["triage.json"]["disposition"]
                and p["target"] == paths[j] == link["path"] and link["sha256"] == group["hashes"][paths[j]]
                and link["raw_files_count"] == int(factual) and
                link["heading"] == ("## Raw Sources" if factual else "## Related raw API references")
                and all(0 < v["after"] <= max(1,v["before"]) for v in link["reverse"].values()),
                "Unresolved route " + j)
        require(len(r["todo.json"]) == 10 and all(x["status"] == "done" for x in r["todo.json"].values()),
                "Open validation step " + j)
    for phase in ("triage", "source"):
        audited = read("audits/" + phase + ".json")
        fixed = (list(plan["triage_audit"].values()) if phase == "triage" else read("source-order.json")["fixed"])
        eligible = {j for j,r in records.items() if ("triage.json" if phase=="triage" else "approved.json") in r}
        require((set(fixed) & eligible) <= set(audited), "Missing sample " + phase)
        if any(not a or a["verdict"] != "pass" for a in audited.values()):
            require(eligible <= set(audited), "Missing audit expansion")
        for j, verdict in audited.items():
            if verdict:
                require(any(c.get("answer_sha256") == response_hash(verdict)
                            for c in checks.values() if c["job"] == j and c["kind"] == phase+"-audit"),
                        "Audit answer drift")
    stats = metrics(list(jobs), events, calls, pages)
    require(stats == read("timing.json"), "Timing drift")
    print("Verified", len(jobs), "S40 pages,", len(calls), "calls,",
          stats["measured"]["outcome"], "with", stats["measured"]["model_peak"], "peak slots.")


if __name__ == "__main__":
    main()
