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
C77 = Path(__file__).resolve().parent
C76 = C77.parent / "adyen-campaign-76"
QUEUE = C77.parent / "refresh-2026-12-27"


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
    require(len(approvals) == len(read(base / 'manifest.json')['jobs']), base)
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
                active_count_seconds={str(k): round(t, 3) for k,t in sorted(occupancy.items())},
                summed_model_call_seconds={k:round(v, 3) for k,v in durations.items()})


def verify(live):
    old = read(C77 / "control-checks.json")
    require(digest(old["archive"]) == old["control_hash"] == "2776e2da30b67dfb7dd294d10ac3fd5fc4fc813a3dda2d0522e21fcaca1c9ecd", old)
    pins = read(old["archive"])
    require(len(pins) == 3168 and all(digest(p) == d for p,d in pins.items()), "C76 control")
    for folder in [C77, C77 / "prior-corrections"]:
        for p, d in read(folder / "evidence.json").items():
            require(digest(p) == d, p)
    fixes = read(C77 / "prior-corrections/installed.json")
    require(list(fixes["changes"]) == ["adyen-2821", "adyen-2857"] and fixes["fixed_answers"] == 2, fixes)
    require(digest(C77 / "prior-corrections/queries.csv") == fixes["queries"], "replacement answers")
    for job, change in fixes["changes"].items():
        saved = C77 / "prior-corrections" / job
        for f, k in [("before.md", "before"), ("candidate.md", "after"), ("reviewer/answer.json", "review"), ("answers.json","current_pair")]:
            require(digest(saved / f) == change[k], job)
        require(read(saved / "reviewer/answer.json")["verdict"]=="approved", job)
        if live:
            require(digest(change["target"]) == change["after"], change["target"])
    counts = read(C77 / "verification.json")["counts"]
    index = read(C77 / "promotion/installed.json")
    require(len(index["installed"]) == 118 and index["plan"] == digest(C77/"promotion/plan.json"), index)
    if live:
        for p, d in index["installed"].items():
            require(digest(p) == d, p)
        for f in ("progress.json", "remaining.csv"):
            require(digest(QUEUE / f) == digest(C77 / "queue-after" / f), f)
    jobs = read(C77 / "jobs.json")
    require(len(jobs) == 90 and len(read(C77 / "evidence.json")) == 126, "scope")
    with (C77 / "queries.csv").open(newline="") as f:
        answers = list(csv.DictReader(f))
    require(len(answers) == 180, "answer count")
    quotes = 0
    for key, outcome in jobs.items():
        folder = ROOT / Path(outcome["receipt"]).parent
        subreview = "reviewer-replacement" if key=="adyen-3071" else "reviewer"
        for filename, tag in (("candidate.md","candidate"), ("receipt.json","receipt"),
                              (subreview+"/answer.json","review"), ("answers.json","pair")):
            require(digest(folder / filename) == outcome[tag + "_sha256"], key)
        require(outcome["candidate_sha256"] == index["installed"][outcome["source_target"]], key)
        draft = read(folder / "worker/answer.json")
        doc = read(folder / "input.json")
        raw = (ROOT / doc["raw_path"]).read_text().splitlines()
        for q in draft["quotes"]:
            require(q["text"] in raw[q["line"]-1], key)
            quotes += 1
        require(read(folder/subreview/"answer.json")["verdict"] == "approved", key)
        pairs = [r for r in answers if r["job_id"] == key]
        require([r["answer"] for r in pairs] == draft["answers"], key)
        require([r["question"] for r in pairs] == doc["questions"], key)
    require(quotes == counts["quotes"] and 270 <= quotes <= 450, quotes)
    rows = read(C77/"final-routes.json")
    require(len(rows["proofs"]) == 24 and len(rows["placements"]) == 93, "placements")
    for p, d in rows["proofs"].items():
        base = C77/"merge-review"/Path(p).stem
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
    for phase, pattern, expected in (("source","attempts/*/*/reviewer*/answer.json",(counts["source_returns"],counts["source_items"])),
                                     ("merge","merge-review/*/*/answer.json",(counts.get("merge_returns",0),counts.get("merge_items",0)))):
        returns = [read(f) for f in C77.glob(pattern) if read(f)["verdict"] != "approved"]
        require((len(returns), sum(len(r["required_changes"]) for r in returns)) == expected, phase)
    audit = read(C77 / "source-audit.json")["answers"]
    require(len(audit)==3 and all(r["verdict"]=="pass" for r in audit), "audit")
    for r in audit:
        require(digest(Path(r["path"])/"answer.json")==r["review_sha256"], r["path"])
        order = read(Path(r["path"]) / "input.json")
        require(order["pins"] == jobs[r["job_id"]], r["job_id"])
        require(order["verified_links"] == read(Path(order["pins"]["receipt"]).parent/"verified-links.json"), r["job_id"])
    state = read(C77 / "queue-after/progress.json")
    require(state["closed"] == 631 and state["remaining"] == 0, state)
    require(state["remaining_sha256"] == digest(C77 / "queue-after/remaining.csv"), state)
    with (C77 / "queue-before/remaining.csv").open(newline="") as stream:
        before = list(csv.DictReader(stream))
    with (C77 / "queue-after/remaining.csv").open(newline="") as stream:
        after = list(csv.DictReader(stream))
    require(before[90:] == after and [f"adyen-{r['review_id']}" for r in before[:90]] == list(jobs), "queue")
    require(len(before)==90 and not after and state["review_separately"]==[1054,1059],"remainder")
    require(sum(r["new"] for r in rows["placements"])==54, "new placements")
    require(digest(C77 / "review-findings.json") == read(C77 / "verification.json")["findings"],"findings")
    revised = C77/"attempts/adyen-3071/4"
    proof = read(revised/"reviewer-replacement/authorization.json")
    require(digest(revised/"reviewer/answer.json")==proof["prior"] and len(proof["files"])==4,"3071 earlier verdict")
    require(all(digest(p)==d for p,d in proof["files"].items()) and all(digest(revised/p)==d for p,d in proof["unchanged"].items()),"3071 same fourth draft")
    extra = digest(C77 / "exception.json")
    for root in ("attempts", "merge-review"):
        for f in (C77 / root).glob("*/*/answer.json" if root=="merge-review" else "*/*/reviewer/answer.json"):
            attempt = f.parent if root=="merge-review" else f.parents[1]
            require(int(attempt.name) in (1,2,3,4), attempt)
            if int(attempt.name)==4:
                require(read(attempt / "authority.json")["exception"]==extra, attempt)
    for path, ids in read(C77/"destinations.json").items():
        topic = Path(path).stem
        final = read(C77/"merge-review"/topic/"approved.json")["order"]
        require(final["sources"] == {k: jobs[k]["receipt_sha256"] for k in ids}, topic)
        for k in ids:
            pin = read(C77/"prepared"/topic/(k+".json"))["pin"]
            require(pin["receipt"]==jobs[k]["receipt_sha256"], k)
    for p in (C77/"superseded").iterdir():
        old = read(p/"binding.json")
        chain = p/"another"
        effective = read(chain/"decision.json") if chain.exists() else jobs[p.name]
        require(digest(p/"decision.json")==old["decision"] and read(p/"replacement.json")["reviewed"]==effective, p)
        if chain.exists():
            extra_binding = read(chain/"binding.json")
            require(digest(chain/"decision.json")==extra_binding["decision"] and read(chain/"replacement.json")["reviewed"]==jobs[p.name], p)
            require(digest(C77/"merge-review/adyen-platform-internal-transfers/3/withdrawn-approval.json")==extra_binding["withdrawn"], p)
    require(digest(C77/"merge-review/adyen-platform-internal-transfers/2/withdrawn-approval.json")==read(C77/"supplements/transfer.json")["withdrawn"], "prior approval withdrawal")
    coverage = read(C77 / "shortlist-check.json")
    selected = set()
    owners = {}
    urls = set()
    captures = Counter()
    for manifest, checksum in coverage["manifests"].items():
        entry = C77.parent / manifest / "manifest.json"
        require(digest(entry) == checksum, entry)
        for j in read(entry)["jobs"]:
            key, target = j["job_id"], j["source_target"]
            require(key not in selected and target not in owners, key)
            require(j["canonical_url"] not in urls, target)
            urls.add(j["canonical_url"])
            selected.add(key)
            owners[target] = key
            if live:
                require(digest(target) == coverage["owner_pins"][target], target)
            for tag in ("raw", "previous"):
                p = j[tag + "_path"]
                if p:
                    require(digest(p) == j[tag + "_sha256"], p)
                    captures[tag] += 1
    require(len(selected) == len(owners) == len(urls) == 631 and captures == {"raw": 631, "previous": 577}, "shortlist")
    require(not {"adyen-1054","adyen-1059"}.intersection(selected), "separate decisions")
    if live:
        require(digest(QUEUE/"shortlist.csv")==coverage["selection"], "shortlist pin")
    require(len({(r["job_id"],r["question"]) for r in answers})==180, "source questions")
    require(len({r["answer"] for r in answers})==180 and all(r["answer"].strip() for r in answers), "answer text")
    operations = sorted(map(json.loads,(C77/"events.jsonl").read_text().splitlines()),key=lambda r:r["clock"])
    staged = {}
    invalidated = 0
    for e in operations:
        if e["op"] == "contribution_ready":
            pair = (e["target"],e["job"])
            require(pair not in staged,pair)
            staged[pair] = e["evidence"]
        if e["op"] == "invalidate":
            del staged[e["target"],e["job"]]
            invalidated += 1
    require(len(staged)==93 and invalidated==23,"prepared contributions")
    for (target, key), pin in staged.items():
        require(digest(C77/"prepared"/Path(target).stem/(key+".json"))==pin, key)
    for p in (C77/"merge-review").glob("*/*/input.json"):
        meta=read(p)
        require(digest(p.parent/"proposal.json")==meta["proposal"] and digest(p.parent/"proposed.diff")==meta["diff"], p)
    for job, outcome in jobs.items():
        require(read(C77/"decisions"/(job+".json"))==outcome, job)
        require(all(r["status"] in ("done","no substantive cross-company comparison") for r in read(C77/"tasks"/(job+".json"))), job)
    totals = {"C76":measure(C76), "C77":measure(C77)}
    require(totals==read(C77/"verified-measurements.json"), "measured windows")
    comparisons=read(C77/"comparison.json")
    for label, base in (("C76", C76),("C77", C77)):
        facts=comparisons[label]
        require(facts["metrics_hash"]==digest(base/"metrics.json"), label)
        require(facts["evidence_counts"]==read(base/"verification.json")["counts"],label)
        require(facts["dispatch_validation_s"]==totals[label]["elapsed_s"], label)
        require(facts["phases_s"]["first_all"]==totals[label]["first_approval_for_all_s"],label)
        require(facts["no_call_s"]==totals[label]["no_call_s"], label)
        require(round(facts["sources"]*60/facts["less_hold_s"],5)==facts["pages_min_less_hold"],label)
    return totals


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-only", action="store_true")
    print(json.dumps(verify(not parser.parse_args().archive_only), indent=2))
