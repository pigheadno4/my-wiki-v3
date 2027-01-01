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
C75 = Path(__file__).resolve().parent
C74 = C75.parent / "adyen-campaign-74"
QUEUE = C75.parent / "refresh-2026-12-27"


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
    for e in events:
        op = e["op"]
        if op not in {"dispatch", "release", "validation_end"}:
            continue
        now = e["clock"]
        occupancy[len(active)] += now - previous
        tail[len(active)] += max(0, now - max(boundary, previous))
        previous = now
        if op == "dispatch":
            key = e["order"]
            require(key not in active and len(active) < 10, e)
            active.add(key)
            call = read(base / key / "call.json")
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
    require(not active and not any(e["op"] == "fallback" for e in events), base)
    metric = read(base / "metrics.json")
    require(len(sessions) == metric["total_dispatches"], base)
    require(abs(metric["first_dispatch_to_validation_s"] - (end - start)) < .001, base)
    require(abs(metric["no_active_call_s"] - occupancy[0]) < .001, base)
    total = sum(k * t for k, t in occupancy.items())
    late = sum(k * t for k, t in tail.items())
    require(abs(total - metric["slot_seconds"]) < .001, base)
    return dict(elapsed_s=round(end-start, 3), dispatches=len(sessions),
                no_call_s=round(occupancy[0], 3), peak=max(occupancy),
                first_approval_for_all_s=round(boundary-start, 3),
                remaining_s=round(end-boundary, 3),
                mean_active_before=round((total-late)/(boundary-start), 3),
                mean_active_after=round(late/(end-boundary), 3),
                active_count_seconds={k: round(t, 3) for k,t in sorted(occupancy.items())},
                summed_model_call_seconds={k:round(v, 3) for k,v in durations.items()})


def verify(live):
    old = read(C75 / "control-checks.json")
    require(digest(old["archive"]) == old["control_hash"], old)
    pins = read(old["archive"])
    require(len(pins) == 2747 and all(digest(p) == d for p,d in pins.items()), "C74 control")
    for folder in [C75, C75 / "prior-corrections"]:
        for p, d in read(folder / "evidence.json").items():
            require(digest(p) == d, p)
    fixes = read(C75 / "prior-corrections/installed.json")
    require(len(fixes["changes"]) == 6 and fixes["fixed_answers"] == 8, fixes)
    for change in fixes["changes"].values():
        require(digest(change["candidate"]) == change["after"], change)
        require(digest(change["answer_pair"]) == change["answer_hash"], change)
        require(digest(Path(change["candidate"]).parent / "reviewer/answer.json") == change["review"], change)
        if live:
            require(digest(change["target"]) == change["after"], change["target"])
    index = read(C75 / "promotion/installed.json")
    require(len(index["installed"]) == 128 and index["plan"] == digest(C75/"promotion/plan.json"), index)
    if live:
        for p, d in index["installed"].items():
            require(digest(p) == d, p)
        for f in ("progress.json", "remaining.csv"):
            require(digest(QUEUE / f) == digest(C75 / "queue-after" / f), f)
    jobs = read(C75 / "jobs.json")
    require(len(jobs) == 100 and len(read(C75 / "evidence.json")) == 200, "scope")
    with (C75 / "queries.csv").open(newline="") as f:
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
    require(quotes == 500, quotes)
    rows = read(C75/"final-routes.json")
    require(len(rows["proofs"]) == 24 and len(rows["placements"]) == 113, "placements")
    for p, d in rows["proofs"].items():
        base = C75/"merge-review"/Path(p).stem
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
    for phase, pattern, expected in (("source","attempts/*/*/reviewer/answer.json",(75,175)),
                                     ("merge","merge-review/*/*/answer.json",(16,47))):
        returns = [read(f) for f in C75.glob(pattern) if read(f)["verdict"] != "approved"]
        require((len(returns), sum(len(r["required_changes"]) for r in returns)) == expected, phase)
    audit = read(C75 / "source-audit.json")["answers"]
    require(len(audit)==3 and all(r["verdict"]=="pass" for r in audit), "audit")
    for r in audit:
        require(digest(Path(r["path"])/"answer.json")==r["review_sha256"], r["path"])
    require(len(read(C75 / "audit-verification.json")["approved_placements"]) == 2, "firmware")
    return {"C74":measure(C74), "C75":measure(C75)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-only", action="store_true")
    print(json.dumps(verify(not parser.parse_args().archive_only), indent=2))
