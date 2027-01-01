"""Recompute live timing and check campaign evidence from this local archive.

Run from the wiki root. After later wiki changes use --archive-only to skip
current wiki files and the rolling queue. This script never writes anything.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[4]
C76 = Path(__file__).resolve().parent
C75 = C76.parent / "adyen-campaign-75"
QUEUE = C76.parent / "refresh-2026-12-27"


def read(path):
    return json.loads((ROOT / path).read_bytes())


def digest(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def require(test, context):
    if not test:
        raise ValueError(context)


def measure(base):
    raw = (base / "events.jsonl").read_text().splitlines()
    events = sorted(map(json.loads, raw), key=lambda e: e["clock"])
    start = next(e["clock"] for e in events if e["op"] == "dispatch")
    end = next(e["clock"] for e in events if e["op"] == "validation_end")
    approvals = {}
    for e in events:
        if e["op"] == "approved":
            approvals.setdefault(e["job"], e["clock"])
    require(len(approvals) == 100, base)
    boundary = max(approvals.values())
    previous = start
    occupancy, tail = Counter(), Counter()
    sessions, active = set(), set()
    durations = Counter()
    limit = 10
    failures = 0
    for e in events:
        op = e["op"]
        if op == "fallback":
            limit = 8
        if op not in {"dispatch", "release", "validation_end"}:
            continue
        now = e["clock"]
        occupancy[len(active)] += now - previous
        tail[len(active)] += max(0, now - max(boundary, previous))
        previous = now
        if op == "dispatch":
            key = e["order"]
            require(key not in active and len(active) < limit, e)
            active.add(key)
            call = read(base / key / ("transport-" + str(e["transport"]) + ".json"))
            if call.get("failed"):
                require(call["prompt_sha256"] == e["prompt_sha256"], key)
                failures += 1
                continue
            require(call == read(base / key / "call.json"), key)
            require(call["reaped"] and call["prompt_sha256"] == e["prompt_sha256"], key)
            require(call["answer_sha256"] == digest(base / key / "answer.json"), key)
            require(call["session_sha256"] not in sessions, key)
            sessions.add(call["session_sha256"])
            phase = e["phase"]
            if phase == "source":
                phase = "first_pair" if key.split("/")[2] == "1" else "repeat_pair"
            durations[phase] += call["end"] - call["start"]
        elif op == "release":
            active.remove(e["order"])
    require(not active, base)
    metric = read(base / "metrics.json")
    require(len(sessions) + failures == metric["total_dispatches"], base)
    require(abs(metric["first_dispatch_to_validation_s"] - (end - start)) < .001, base)
    require(abs(metric["no_active_call_s"] - occupancy[0]) < .001, base)
    total = sum(k * t for k, t in occupancy.items())
    late = sum(k * t for k, t in tail.items())
    require(abs(total - metric["slot_seconds"]) < .001, base)
    return dict(elapsed_s=round(end-start, 3), dispatches=len(sessions)+failures,
                no_call_s=round(occupancy[0], 3), peak=max(occupancy),
                first_approval_for_all_s=round(boundary-start, 3),
                remaining_s=round(end-boundary, 3),
                mean_active_before=round((total-late)/(boundary-start), 3),
                mean_active_after=round(late/(end-boundary), 3),
                active_count_seconds={k: round(t, 3) for k,t in sorted(occupancy.items())},
                summed_model_call_seconds={k:round(v, 3) for k,v in durations.items()})


def verify(live):
    old = read(C76 / "control-checks.json")
    require(digest(old["archive"]) == old["control_hash"], old)
    pins = read(old["archive"])
    require(len(pins) == 3142 and all(digest(p) == d for p,d in pins.items()), "C75 control")
    for folder in [C76, C76 / "prior-corrections"]:
        for p, d in read(folder / "evidence.json").items():
            require(digest(p) == d, p)
    fixes = read(C76 / "prior-corrections/installed.json")
    require(list(fixes["changes"]) == ["adyen-2115"] and fixes["fixed_answers"] == 0, fixes)
    change = fixes["changes"]["adyen-2115"]
    saved = C76 / "prior-corrections/adyen-2115"
    require(digest(saved / "candidate.md") == change["after"], change)
    require(digest(saved / "before.md") == change["before"], change)
    require(digest(saved / "reviewer/answer.json") == change["review"], change)
    if live:
        require(digest(change["target"]) == change["after"], change["target"])
        require(digest(fixes["row"]["source_target"]) == fixes["source_unchanged"], "2115")
        for p in (change["target"], "wiki/companies/adyen.md", "wiki/adyen-index.md"):
            require((ROOT / p).read_text().splitlines().count(fixes["row"]["row"]) == 1, p)
    counts = read(C76 / "verification.json")["counts"]
    index = read(C76 / "promotion/installed.json")
    require(len(index["installed"]) == 126 and index["plan"] == digest(C76/"promotion/plan.json"), index)
    if live:
        for p, d in index["installed"].items():
            require(digest(p) == d, p)
        for f in ("progress.json", "remaining.csv"):
            require(digest(QUEUE / f) == digest(C76 / "queue-after" / f), f)
    jobs = read(C76 / "jobs.json")
    require(len(jobs) == 100 and len(read(C76 / "evidence.json")) == 200, "scope")
    with (C76 / "queries.csv").open(newline="") as f:
        answers = list(csv.DictReader(f))
    require(len(answers) == 200, "answer count")
    quotes = 0
    for key, outcome in jobs.items():
        folder = ROOT / Path(outcome["receipt"]).parent
        for filename, tag in (("candidate.md","candidate"), ("receipt.json","receipt"),
                              ("reviewer/answer.json","review"), ("answers.json","pair")):
            require(digest(folder / filename) == outcome[tag + "_sha256"], key)
        require(outcome["candidate_sha256"] == index["installed"][outcome["source_target"]], key)
        draft = read(folder / "worker/answer.json")
        doc = read(folder / "input.json")
        raw = (ROOT / doc["raw_path"]).read_text().splitlines()
        for q in draft["quotes"]:
            require(q["text"] in raw[q["line"]-1], key)
            quotes += 1
        require(read(folder/"reviewer/answer.json")["verdict"] == "approved", key)
        pairs = [r for r in answers if r["job_id"] == key]
        require([r["answer"] for r in pairs] == draft["answers"], key)
        require([r["question"] for r in pairs] == doc["questions"], key)
    require(quotes == counts["quotes"] and 300 <= quotes <= 500, quotes)
    rows = read(C76/"final-routes.json")
    require(len(rows["proofs"]) == 22 and len(rows["placements"]) == 104, "placements")
    for p, d in rows["proofs"].items():
        base = C76/"merge-review"/Path(p).stem
        require(digest(base/"approved.json") == d, p)
        order = read(base/"approved.json")["order"]
        require(order["output"] == index["installed"][p], p)
        require(read(base/str(order["attempt"])/"answer.json")["verdict"] == "approved", p)
    for r in rows["placements"]:
        receipt = read(jobs[r["job"]]["receipt"])
        require(r["row"] == receipt["suggestions"]["concepts"][0]["proposed_markdown"], r)
        if live:
            page = (ROOT / r["target_path"]).read_text().splitlines()
            require(page[r["row_line"]-1] == r["row"] and page.count(r["row"]) == 1, r)
            require(page[r["heading_line"]-1] == r["heading"], r)
    for phase, pattern, expected in (("source","attempts/*/*/reviewer/answer.json",(counts["source_returns"],counts["source_items"])),
                                     ("merge","merge-review/*/*/answer.json",(counts.get("merge_returns",0),counts.get("merge_items",0)))):
        returns = [read(f) for f in C76.glob(pattern) if read(f)["verdict"] != "approved"]
        require((len(returns), sum(len(r["required_changes"]) for r in returns)) == expected, phase)
    audit = read(C76 / "source-audit.json")["answers"]
    require(len(audit)==3 and all(r["verdict"]=="pass" for r in audit), "audit")
    for r in audit:
        require(digest(Path(r["path"])/"answer.json")==r["review_sha256"], r["path"])
        order = read(Path(r["path"]) / "input.json")
        require(order["pins"] == jobs[r["job_id"]], r["job_id"])
        require(order["verified_links"] == read(Path(order["pins"]["receipt"]).parent/"verified-links.json"), r["job_id"])
    state = read(C76 / "queue-after/progress.json")
    require(state["closed"] == 541 and state["remaining"] == 90, state)
    require(state["remaining_sha256"] == digest(C76 / "queue-after/remaining.csv"), state)
    with (C76 / "queue-before/remaining.csv").open(newline="") as stream:
        before = list(csv.DictReader(stream))
    with (C76 / "queue-after/remaining.csv").open(newline="") as stream:
        after = list(csv.DictReader(stream))
    require(before[100:] == after and [f"adyen-{r['review_id']}" for r in before[:100]] == list(jobs), "queue")
    exception = read(C76 / "exception.json")
    require(digest(C76 / "authorization.json") == exception["authorization"], "exception scope")
    require(digest(C76 / "review-hold.json") == exception["hold"], "hold")
    require(set(k for k,r in jobs.items() if r["attempt"] == 4) == set(exception["pending"]) == {"adyen-2821","adyen-2857"}, "fourth reviews")
    for k,d in exception["pending"].items():
        require(digest(C76 / "review-limits" / (k + ".json")) == d, k)
        outcome = jobs[k]
        folder = ROOT / Path(outcome["receipt"]).parent
        authority = read(folder / "authority.json")
        earlier = read(C76 / "superseded" / k / "binding.json")
        require(authority["exception"] == digest(C76 / "exception.json"), k)
        require(digest(Path(earlier["merge"]) / "answer.json") == earlier["review"] == authority["returned_by"], k)
        require(digest(folder.parent / "3/feedback.txt") == authority["third_return"], k)
        require(read(folder / "reviewer/answer.json")["review_scope"] == "full", k)
        require(read(C76 / "superseded" / k / "replacement.json")["reviewed"] == outcome, k)
        require(earlier["original"]["attempt"] == 3 and earlier["verdict"]["verdict"] == "changes_requested", k)
        before = read(folder.parent / "3/answers.json")
        require(all(x["answer"] != y["answer"] and x["question"] == y["question"]
                    for x,y in zip(before,read(folder / "answers.json"),strict=True)), k)
    for item in ("terminal-evidence.json", "webhook-evidence.json"):
        for path,v in read(C76 / item).items():
            require(digest(path) == v["sha256"], path)
    old_t, new_t = measure(C75), measure(C76)
    lines = (C76 / "events.jsonl").read_bytes().splitlines(keepends=True)
    saved = read(C76 / "review-hold.json")
    require(hashlib.sha256(b"".join(lines[:saved["event_rows"]])).hexdigest() == saved["events_prefix_sha256"], "hold boundary")
    ev = [json.loads(s) for s in lines]
    held, = [e["clock"] for e in ev if e["op"]=="review_limit_wait"]
    resumed, = [e["clock"] for e in ev if e["op"]=="authority_extended"]
    require(resumed>held and not any(e["op"] in {"dispatch","release"} and held<=e["clock"]<=resumed for e in ev), "pause")
    pause = resumed-held
    last_call = max(e["clock"] for e in ev if e["op"]=="release" and e["clock"] < held)
    next_call = min(e["clock"] for e in ev if e["op"]=="dispatch" and e["clock"] > resumed)
    new_t.update(recorded_hold_s=round(pause,3), between_calls_at_hold_s=round(next_call-last_call,3),
                 elapsed_less_hold_s=round(new_t["elapsed_s"]-pause,3),
                 no_call_less_hold_s=round(new_t["no_call_s"]-pause,3))
    return {"C75":old_t, "C76":new_t}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-only", action="store_true")
    print(json.dumps(verify(not parser.parse_args().archive_only), indent=2))
