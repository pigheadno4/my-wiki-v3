"""Read-only comparison of C75 and C76 at the C76 review hold, from the wiki root."""
from collections import Counter
import hashlib
import json
from pathlib import Path
from statistics import median


HERE = Path(__file__).resolve().parent
C76 = HERE.parent
C75 = C76.parent / "adyen-campaign-75"
ROOT = C76.parents[3]


def digest(p):
    return hashlib.sha256((ROOT / p).read_bytes()).hexdigest()


def read(p):
    return json.loads((ROOT / p).read_text())


def require(ok, label):
    if not ok:
        raise ValueError(label)


def stats(base):
    events = []
    for line in (base / "events.jsonl").read_text().splitlines():
        ev = json.loads(line)
        if ev["op"] == "review_limit_wait":
            break
        events.append(ev)
    events.sort(key=lambda e: e["clock"])
    start = next(e["clock"] for e in events if e["op"] == "dispatch")
    original = {}
    last = {}
    accepted_topics = {}
    started_topics = {}
    drafted = {}
    active = {}
    intervals = []
    sessions = set()
    cap = 10
    peak = 0
    verdicts = Counter()
    first = Counter()
    elapsed_ms = 0.0
    jobs = read(base / "manifest.json")["jobs"]
    sizes = {j["job_id"]: j["raw_bytes"] + j["previous_bytes"] for j in jobs}
    handoffs = []
    ready = {}
    merge_wait = []
    prepare_ms = 0.0
    for ev in events:
        op = ev["op"]
        t = ev["clock"]
        job = ev.get("job")
        order = ev.get("order", "")
        if op == "dispatch":
            require(order not in active and len(active) < cap, ev)
            active[order] = t
            peak = max(peak, len(active))
            if order.startswith("merge-review/"):
                started_topics.setdefault(job, t)
                merge_wait.append((t, t - ready[(job, order.split('/')[2])]))
            if ev["phase"] == "source" and ev["kind"] == "reviewer":
                folder = order.rsplit("/", 1)[0]
                gap = t - drafted[folder]
                require(gap >= 0, order)
                handoffs.append((t, gap))
        elif op == "fallback":
            cap = 8
        elif op == "release":
            begin = active.pop(order)
            intervals.append((begin, t))
            call = read(base / order / "call.json")
            require(call["reaped"] and call["exit_code"] == 0 and call["transport"] == 1, order)
            require(call["session_sha256"] not in sessions, order)
            sessions.add(call["session_sha256"])
            answer = base / order / "answer.json"
            require(digest(answer) == call["answer_sha256"], order)
            if ev["phase"] == "source" and ev["kind"] == "worker":
                folder = order.rsplit("/", 1)[0]
                drafted[folder] = t
                elapsed_ms += read(base / folder / "precheck.json")["ms"]
            if order.endswith("/reviewer") or order.startswith("merge-review/"):
                data = read(answer)
                if order.endswith("/1/reviewer"):
                    first[data["verdict"]] += 1
                if data["verdict"] != "approved":
                    category = "source" if order.endswith("/reviewer") else "merge"
                    verdicts[category + "_reports"] += 1
                    verdicts[category + "_items"] += len(data["required_changes"])
        elif op == "approved":
            original.setdefault(job, t)
            last[job] = t
        elif op == "merge_review" and ev["verdict"] == "approved":
            accepted_topics[job] = t
        elif op == "merge_prepared":
            elapsed_ms += ev["check_ms"]
            prepare_ms += ev["prepare_ms"]
            ready[job, str(ev["attempt"])] = t
    require(not active and len(original) == 100 and sum(first.values()) == 100, base)
    boundary = max(original.values())
    last_release = max(b for a, b in intervals)

    def elapsed(until):
        cursor = start
        idle = 0
        occupied = 0
        for l, r in sorted(intervals):
            if l > until:
                break
            idle += max(0, l - cursor)
            cursor = max(cursor, min(r, until))
            occupied += min(r, until) - l
        idle += until - cursor
        waits = sorted(w for t,w in merge_wait if t <= until)
        gaps = sorted(g for t,g in handoffs if t <= until)
        return dict(source_returns=sum(e["op"]=="correction" and e["clock"]<=until for e in events),
                    merged_returns=sum(e["op"]=="merge_review" and e["verdict"]=="changes_requested" and e["clock"]<=until for e in events),
                    dispatches=sum(e["op"]=="dispatch" and e["clock"]<=until for e in events),
                    shared_wait_median_s=round(median(waits), 4),
                    shared_wait_p95_s=round(waits[(len(waits)*95-1)//100], 4),
                    handoff_p95_s=round(gaps[(len(gaps)*95-1)//100], 4),
                    seconds=round(until-start, 3), no_active_call_s=round(idle, 3),
                    mean_active=round(occupied / (until-start), 3),
                    handoff_median_s=round(median(g for t, g in handoffs if t <= until), 4),
                    started_topics=sum(t <= until for t in started_topics.values()),
                    approved_topics=sum(t <= until for t in accepted_topics.values()))

    admits = [e for e in events if e["op"] == "admit_owner"]
    promoted = [e for e in admits if e["promoted_for"]]
    return dict(through_initial_source_approval=elapsed(boundary),
                through_last_recorded_call=elapsed(last_release),
                raw_pair_bytes=sum(sizes.values()), peak=peak, fallback=cap == 8,
                calls=len(sessions), original_first_review_approvals=first["approved"],
                source_reopens=sum(e["op"] == "reopen" for e in events),
                complete_topics=len(accepted_topics), checks_ms=round(elapsed_ms, 2), shared_preparation_ms=round(prepare_ms, 2),
                scheduled_early=len(promoted),
                affected_topics=len({p for e in promoted for p in e["promoted_for"]}),
                queue_selection_ms=round(sum(e["ns"] for e in admits)/1e6, 3) if admits else None,
                **verdicts)


def verify():
    pins = read(C76.parent / "replays/2026-12-28-c75-captions/control-hashes.json")
    require(len(pins) == 3142 and all(digest(f) == d for f, d in pins.items()), "C75 control")
    fix = read(C76 / "prior-corrections/installed.json")
    correction = read(C76 / "prior-corrections/catalogs.json")
    require(digest(C76 / "prior-corrections/installed.json") == correction["repair"], "2115 correction")
    for entry in correction["files"].values():
        require(digest(entry["patch"]) == entry["diff_hash"], entry)
    require(digest(C76 / "prior-corrections/adyen-2115/candidate.md") == fix["changes"]["adyen-2115"]["after"], "2115 caption")
    record = read(HERE / "bindings.json")
    for f, d in record["receipts"].items():
        require(digest(f) == d, f)
    quotes = 0
    answers = 0
    cases = record["blocked"]
    require(set(cases) == {"adyen-2821", "adyen-2857"}, cases)
    for key, receipt in record["jobs"].items():
        folder = ROOT / receipt["receipt"]
        require(digest(folder) == receipt["receipt_sha256"], key)
        work = folder.parent
        for doc, tag in (("answers.json", "pair"), ("reviewer/answer.json", "review"),
                         ("candidate.md", "candidate")):
            require(digest(work / doc) == receipt[tag + "_sha256"], key)
        review = read(work / "reviewer/answer.json")
        require(review["verdict"] == "approved" and review["review_scope"] == "full", key)
        draft = read(work / "worker/answer.json")
        order = read(work / "input.json")
        for version in ("raw", "previous"):
            require(digest(order[version + "_path"]) == order[version + "_sha256"], key)
        require([q["question"] for q in read(work / "answers.json")] == order["questions"], key)
        require([q["answer"] for q in read(work / "answers.json")] == draft["answers"], key)
        require(len(draft["answers"]) == 2, key)
        answers += 2
        src = (ROOT / order["raw_path"]).read_text().splitlines()
        for q in draft["quotes"]:
            require(q["line"] > 0 and q["text"] in src[q["line"] - 1], key)
            quotes += 1
    require(answers == 200 and quotes == 499, (answers, quotes))
    for k, target in cases.items():
        require(record["jobs"][k]["attempt"] == 3, k)
        require(read(C76 / "merge-review" / target / "1/answer.json")["verdict"] == "changes_requested", k)
    for key, d in record["merges"].items():
        receipt = C76 / "merge-review" / key / "approved.json"
        require(digest(receipt) == d, key)
        approved = read(receipt)
        review = receipt.parent / str(approved["order"]["attempt"]) / "answer.json"
        require(digest(review) == approved["decision"] and read(review)["verdict"] == "approved", key)
        require(all(record["jobs"][k]["receipt_sha256"] == v for k, v in approved["order"]["sources"].items()), key)
    audit = read(C76 / "source-audit.json")["answers"]
    require(len(audit) == 3 and all(r["verdict"] == "pass" and digest(Path(r["path"])/"answer.json") == r["review_sha256"] for r in audit), "audits")
    require(len(record["merges"]) == 20, "topics")
    old, current = stats(C75), stats(C76)
    return dict(status="C76 held for two source corrections and full independent reviews. No C76 installation or queue change.",
                C75=old, C76=current, checked_quotes=quotes, checked_answer_pairs=answers//2,
                answers_with_open_findings=2*len(cases), audits_passed=len(audit),
                method="Matched initial approval uses the first approval for every source. Last recorded call ends at the C76 hold or C75 final call, before installation. The samples differ. Call-free time excludes overlap. Reviewed answers are not a fresh retrieval benchmark.")


if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
