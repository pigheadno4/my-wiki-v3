"""Isolated Adyen C77 replay. Decisions are reconstructed ONLY under TemporaryDirectory."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import asdict
import json
from pathlib import Path
from statistics import median
import sys
from tempfile import TemporaryDirectory
from time import perf_counter_ns as clock

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
PILOT = HERE.parent / "2026-12-29-c77-evidence"
sys.path[:0] = [str(PILOT), str(ROOT / "scripts")]
from evidence import BASE as C, check, digest, dump, frozen, read, sha
from replay import Batch
from score import grade, lead_time, reports
from timing import union
from verify import verify as verify_pilot
from adyen_evidence import Dispatch, EvidenceIndex
from adyen_preparation import encode, matched_lines, numbered
from adyen_crosscheck import CrossChecks
from adyen_approval import Review, record

REPLACEMENT = "attempts/adyen-3071/4/reviewer-replacement"
FAILED = REPLACEMENT.removesuffix("-replacement")
LAST = "merge-review/adyen-platforms/2"
PINS = ["rules/ingest.md", "rules/ingest-roles.md", "rules/psp/adyen-ingest.md",
        "scripts/adyen_approval.py", "scripts/adyen_evidence.py", "scripts/adyen_crosscheck.py",
        "scripts/adyen_preparation.py", "tests/test_adyen_handoff.py"]


def freeze():
    check(digest(PILOT / "checksums.json") == "50fa3fc80417865df34dd2c6e37e407bcab3e95258fe73014d36ca5313106545",
          "pilot inventory")
    for name, token in read(PILOT / "checksums.json").items():
        check(digest(PILOT / name) == token, name)
    return dict(files=frozen(), earlier_controls=digest(C / "authorization.json"),
                pilot=digest(PILOT / "checksums.json"), live={p: digest(ROOT / p) for p in PINS})


def requests(b):
    """Reconstruct expected sections from the frozen pre-dispatch inputs, outside timed checks."""
    out = {}
    c = b.c
    by_receipt = {v: k for k, v in b.receipts.items()}
    for path, e in c.dispatch.items():
        owners = list(dict.fromkeys(cap.owner for cap in c.expected[path]))
        required = []
        if e["phase"] != "merge":
            check(owners[0] == e["job"], path)
            if e["kind"].startswith("reviewer"):
                for name in ["review-input.json", "receipt.json", "answers.json"]:
                    required.append((name, (C / path).parent.joinpath(name).read_text().strip()))
            out[path] = dict(owner=e["job"], related=owners[1:], required=required)
            continue
        order, context = c.orders[path], c.contexts[path]
        pieces, evidence = [], []
        for k in order["jobs"]:
            j = c.jobs[k]
            docs = [(j[tag + "_path"], c.raw[k][tag].splitlines())
                    for tag in ("previous", "raw") if tag in c.raw[k]]
            where = C / by_receipt[order["sources"][k]]
            rec = read(where / "receipt.json")
            edit, = [x for x in read(where / "verified-links.json") if x["target_path"] == order["target"]]
            # Hash the contributor's version only. Do not consult its verdict or a later approval.
            role = "reviewer-replacement" if (where / "reviewer-replacement").is_dir() else "reviewer"
            evidence.append(dict(id=k, path=j["source_target"], current=[j["raw_path"], j["raw_sha256"]],
                                 previous=[j["previous_path"], j["previous_sha256"]] if j["previous_path"] else [],
                                 chapter=rec["source_page"].split("## Historical snapshot")[0],
                                 row=edit["proposed_markdown"], quotes=rec["quotes"],
                                 answers=b.drafts[by_receipt[order["sources"][k]]]["answers"],
                                 approval=digest(where / role / "answer.json")))
            pieces.append(numbered(docs) if k in owners else matched_lines(k, docs, rec["quotes"]))
        supplement = "\n".join(pieces)
        check(sha(encode(evidence)) == order["evidence"] and
              sha(supplement) == context["related"]["supplement_sha256"], path)
        required.extend([("order", encode(order)), ("contributions", encode(evidence)),
                         ("diff", b.diff[path]), ("dependencies", encode(context["related"]))])
        if context["prior"]:
            required.append(("prior topic", context["prior"]))
        out[path] = dict(owners=order["jobs"], complete=owners, supplement=supplement, required=required)
    return out


def packet_scan(b, index, specs, scope, retained=None):
    packets, errors, ledger = {}, {}, {}
    for path, e in b.c.dispatch.items():
        bind = index.combined if e["phase"] == "merge" else index.source
        contract = bind(path, scope=scope, **specs[path])
        row = dict(contract=contract.fingerprint(), prompt=e["prompt_sha256"])
        if b.prompts is not None:
            try:
                packet = contract.verify(b.prompts[path])
            except ValueError as problem:
                errors[path] = str(problem)
            else:
                check(packet.prompt_sha256 == row["prompt"], path)
                packets[path] = packet
        else:
            # Archived digest comparison only. Never use this branch for live handoff.
            expected = [cap.token() for cap in contract.captures]
            if b.rows[path]["captures"] != expected:
                check(retained[path]["problem"], path)
                errors[path] = retained[path]["problem"]
            else:
                packets[path] = Dispatch(path, row["prompt"], row["contract"],
                                         tuple((cap.path, cap.raw_sha) for cap in contract.captures))
        row["problem"] = errors.get(path)
        ledger[path] = row
    check(set(errors) == {FAILED, FAILED.removesuffix("reviewer") + "worker"} and REPLACEMENT in packets,
          "unexpected packet outcomes")
    return packets, ledger


def claims(b, index):
    """Scan without the review labels. A withdrawn receipt leaves every affected topic."""
    c = b.c
    checker = CrossChecks(index)
    prompts, active, locals_, scans, revoked, placements, reopened, peer = [], {}, {}, {}, set(), {}, [], []

    def attach(where, items):
        for hint in items:
            ident = f"P{len(prompts)+1:03}"
            prompts.append(dict(id=ident, at=where, **hint))
            scans[where]["prompts"].append(ident)

    for e in c.events:
        k, op = e.get("job"), e["op"]
        if op == "result" and e["kind"] == "worker":
            where = e["order"].rsplit("/", 1)[0]
            scans[where] = dict(receipt=b.receipts[where], prompts=[])
            proof = b.rows[where + "/reviewer"]["caption_proof"]
            locals_[where] = checker.review(k, b.drafts[where], caption_proof=proof)
            attach(where, locals_[where])
        elif op == "approved":
            where = f"attempts/{k}/{e['attempt']}"
            check(k not in active and b.receipts[where] not in revoked and where in scans, where)
            for other, sibling in active.items():
                for a, d, source, related in ((k, other, where, sibling), (other, k, sibling, where)):
                    if not locals_[source]:
                        continue
                    for hint in checker.peer_checks(a, d, locals_[source], b.drafts[related]):
                        peer.append(dict(at=e["clock"], source=source, related=related, rule=hint["rule"],
                                         field=hint["field"], bindings=[b.receipts[source], b.receipts[related]]))
            active[k] = where
        elif op == "reopen":
            where = active.pop(k)
            revoked.add(b.receipts[where])
            reopened.append(dict(source=where, clock=e["clock"], receipt=b.receipts[where],
                                 prompts=scans[where]["prompts"]))
        elif op == "merge_ready":
            where = f"merge-review/{k}/{e['attempt']}"
            order = c.orders[where]
            bound = {owner: active[owner] for owner in order["jobs"]}
            check(order["sources"] == {owner: b.receipts[v] for owner, v in bound.items()} and
                  not revoked.intersection(order["sources"].values()), where)
            scans[where] = dict(diff=order["diff"], sources=bound, prompts=[])
            additions = "\n".join(s[1:] for s in b.diff[where].splitlines()
                                  if s.startswith("+") and not s.startswith("+++"))
            for owner, path in bound.items():
                check(b.drafts[path]["caption"] in additions, path)
                attach(where, checker.combined(owner, b.drafts[path], additions, order, c.contexts[where]["prior"],
                                               chapter_supplied=owner in b.rows[where]["history"],
                                               caption_proof=b.rows[where]["caption_proof"]))
            placements[k] = where
    check(set(scans) == set(b.drafts) | set(b.proposals) and len(active) == 90 and len(placements) == 24,
          "attempt coverage")
    return dict(scans=scans, prompts=prompts, reopens=reopened, comparisons=peer,
                final_sources=active, final_topics=placements)

def bindings(b, packets):
    """Only a prior authority event can enable the extra attempt or replacement."""
    extra, replacement, tickets = {}, {}, {}
    for e in b.c.events:
        op, k = e["op"], e.get("job")
        if op == "extra_correction":
            check(e["auth"] == digest(C / "exception.json"), k)
            extra[k] = e["auth"]
        if op == "replacement_review":
            replacement[k] = e["authority"]
        if op == "dispatch" and e["phase"] == "source" and e["kind"].startswith("reviewer"):
            order = e["order"]
            if order in packets:
                tickets[order] = Review.bind((C / order).parent, packets[order], extension=extra.get(k),
                                             replacement=replacement.get(k))
    check(len(tickets) == 144, "unexpected valid review count")
    return tickets


def recording(b, tickets, *, exercise_duplicates=False):
    """Deliver each valid source result at its recorded release. No decisions enter the wiki."""
    active, written, times, withdrawn, approvals = {}, {}, {}, {}, []
    with TemporaryDirectory(prefix="c77-approval-") as folder:
        dest = Path(folder) / "decisions"
        for e in b.c.events:
            k, op, path = e.get("job"), e["op"], e.get("order")
            if op == "dispatch" and path in tickets:
                check(k not in active and k not in written, path)
                active[k] = tickets[path]
            if op == "release" and path in tickets:
                start = clock()
                decision, created = record(C.relative_to(ROOT), b.c.jobs[k], tickets[path], active=active.get(k), destination=dest)
                times[path] = clock() - start
                if created:
                    if exercise_duplicates:
                        repeat = record(C.relative_to(ROOT), b.c.jobs[k], tickets[path], active=active[k], destination=dest)
                        check(repeat == (decision, False), path)
                    written[k] = (path, decision, e["clock"])
                else:
                    check(decision is None and not (dest / (k + ".json")).exists(), "spurious approval")
                active.pop(k)
            if op == "approved":
                who, decision, release = written[k]
                check(decision["attempt"] == e["attempt"], who)
                approvals.append(dict(order=who, lag_s=e["clock"]-release,
                                      release=release, approved=e["clock"]))
            if op == "reopen":
                who, decision, _ = written.pop(k)
                withdrawn[who] = (decision, e["decision"])
                (dest / (k + ".json")).rename(Path(folder) / (k + "-" + str(decision["attempt"]) + ".json"))
        check(not active and len(written) == 90 and len(withdrawn) == 18 and len(approvals) == 108,
              "decision state")
        check(all(read(dest / (k + ".json")) == row for k, (_, row, _) in written.items()), "write integrity")
    return times, written, withdrawn, approvals


def verify_decisions(written, withdrawn):
    old = {digest(f): f for f in (C / "superseded").rglob("decision.json")}
    compared = {}
    for key, (path, result, _) in written.items():
        compared[path] = (result, C / "decisions" / (key + ".json"))
    for path, (result, fingerprint) in withdrawn.items():
        compared[path] = (result, old.pop(fingerprint))
    check(not old and len(compared) == 108, "missing superseded decisions")
    for order, (result, ref) in compared.items():
        recorded = read(ref)
        check(dict(result, approved_at=recorded["approved_at"]) == recorded, order)
    return {k: digest(f) for k, (_, f) in sorted(compared.items())}


def trial(b, specs, scope, with_checks):
    begin = clock()
    b.control()
    for where, message in b.prompts.items():
        check(sha(message) == b.c.dispatch[where]["prompt_sha256"], where)
    for k, docs in b.c.raw.items():
        for version, raw in docs.items():
            check(sha(raw) == b.c.jobs[k][version + "_sha256"], k)
    common = clock()
    if not with_checks:
        return dict(total=common-begin)
    index = EvidenceIndex(b.c.jobs, b.c.raw, b.c.history)
    packets, _ = packet_scan(b, index, specs, scope)
    tickets = bindings(b, packets)
    attached = clock()
    claims(b, index)
    scanned = clock()
    times, _, _, _ = recording(b, tickets)
    return dict(total=scanned-begin+sum(times.values()), packets_and_bindings=attached-common,
                comparisons=scanned-attached, record=sum(times.values()), replacement=times[REPLACEMENT],
                individual=times)


def benchmark(b, specs, scope):
    trial(b, specs, scope, False)
    trial(b, specs, scope, True)
    rows = []
    for n in range(11):
        row = {}
        for mode in (["control", "live"] if n % 2 == 0 else ["live", "control"]):
            row[mode] = trial(b, specs, scope, mode == "live")
        row["paired"] = row["live"]["total"] - row["control"]["total"]
        rows.append(row)
    return rows

def measure(events, decisions, trials):
    """Same events, slots and durations. Vary only the delivery of the approved replacement."""
    starts = {e["order"]: e["clock"] for e in events if e["op"] == "dispatch"}
    ends = {e["order"]: e["clock"] for e in events if e["op"] == "release"}
    intervals = {name: (start, ends[name]) for name, start in starts.items()}
    check(len(intervals) == 337 and not any(e["op"] == "fallback" for e in events), "dispatch controls")
    begin = min(starts.values())
    end, = [e["clock"] for e in events if e["op"] == "validation_end"]
    last, = [d for d in decisions if d["order"] == REPLACEMENT]
    normal = [d["lag_s"] for d in decisions if d["order"] != REPLACEMENT]
    # Keep both outstanding related topic decisions as a guard for the final combined change.
    target = LAST.split("/")[1]
    guards = [e for e in events if e["op"] == "merge_review" and e["job"] != target]
    guard = max(e["clock"] for e in guards)
    last_ready, = [e["clock"] for e in events if e["op"] == "merge_ready" and
                   e["job"] == target and e["attempt"] == int(LAST.split("/")[-1])]
    check(ends[REPLACEMENT] < guard < last["approved"] < last_ready < starts[LAST], "terminal order")
    check({e["job"] for e in guards if e["clock"] > ends[REPLACEMENT]} ==
          {"adyen-webhooks", "adyen-platform-internal-transfers"}, "late joins")
    baseline = read(C / "metrics.json")
    actual = union(intervals, begin, end)

    def simulate(decision_delay, other_checks):
        # Keep original preparation, dispatch wait, model duration, installation and validation.
        unlock = max(guard, ends[REPLACEMENT] + decision_delay)
        move = last["approved"] - unlock
        # Charge the other checks serially. Do not count the replacement recorder twice.
        shift = move - other_checks
        projected = dict(intervals)
        projected[LAST] = (starts[LAST] - shift, ends[LAST] - shift)
        check(all(b <= projected[LAST][0] for k, (_, b) in projected.items() if k != LAST), "overlap")
        stats = union(projected, begin, end-shift)
        check(stats["calls"] == actual["calls"] and stats["peak"] == actual["peak"] == 10 and
              abs(stats["slots"]-actual["slots"]) < 1e-6 and abs(stats["active"]-actual["active"]) < 1e-6,
              "changed worker load")
        return dict(stats, approval_s=decision_delay, gross_shift_s=move, net_shift_s=shift,
                    sources_per_minute=5400/stats["seconds"], post_review_s=end-shift-ends[REPLACEMENT],
                    final_ready_s=last_ready-begin-shift, final_dispatch_s=projected[LAST][0]-begin)

    original = simulate(last["lag_s"], 0)
    error = original["seconds"] - baseline["first_dispatch_to_validation_s"]
    check(abs(error) < .001 and abs(original["idle"]-baseline["no_active_call_s"]) < .001, "baseline error")
    paired = [v["paired"] for v in trials]
    observed = [v["live"]["replacement"] for v in trials]
    local = {k + "_ms": median(v["live"][k] for v in trials) / 1e6 for k in trials[0]["live"]
             if k != "individual"}
    local.update(control_ms=median(v["control"]["total"] for v in trials)/1e6,
                 incremental_ms=median(paired)/1e6, min_ms=min(paired)/1e6, max_ms=max(paired)/1e6,
                 replacement_min_ms=min(observed)/1e6, replacement_max_ms=max(observed)/1e6)
    for trial in trials:
        live = trial["live"]
        check(live["record"] == sum(live["individual"].values()) and len(live["individual"]) == 144 and
              live["replacement"] == live["individual"][REPLACEMENT] and
              trial["paired"] == live["total"] - trial["control"]["total"], "trial accounting")
    updated = simulate(median(observed)/1e9, (median(paired)-median(observed))/1e9)
    return dict(original=original, updated=updated, paired_trials=len(trials), local=local,
                normal_reviews=len(normal), normal_median_ms=median(normal)*1000,
                normal_max_ms=max(normal)*1000, baseline_error_s=error,
                other_topics_s=guard-ends[REPLACEMENT], final_join_to_dispatch_s=starts[LAST]-last["approved"],
                approval_to_proposal_s=last_ready-last["approved"], idle_after_last_release_s=last["approved"]-max(
                    finish for k, finish in ends.items() if k != LAST),
                elapsed_reduction_pct=100*updated["net_shift_s"]/actual["seconds"],
                idle_reduction_pct=100*(1-updated["idle"]/original["idle"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--calls", type=Path, help="Original local role prompt directory")
    parser.add_argument("--measure", action="store_true", help="Refresh this replay's results and local trials")
    parser.add_argument("--archive-only", action="store_true", help="Skip live queue and installed-file check")
    args = parser.parse_args()
    check(Path.cwd() == ROOT, "Run from the wiki root")
    if args.measure:
        check(args.calls and not args.archive_only, "Use the original messages for new measurements")
    else:
        for path, token in read(HERE / "checksums.json").items():
            check(digest(HERE / path) == token, path)
    pins = freeze()
    scope = sha(encode(pins["live"]))
    b = Batch(args.calls)
    specs = requests(b)
    packets, contracts = packet_scan(b, EvidenceIndex(b.c.jobs, b.c.raw, b.c.history), specs, scope,
                                     None if args.calls else read(HERE / "contracts.json"))
    scan = claims(b, EvidenceIndex(b.c.jobs, b.c.raw, b.c.history))
    tickets = bindings(b, packets)
    # Only score and consult actual review results after both scans have finished.
    _, written, withdrawn, events = recording(b, tickets, exercise_duplicates=True)
    reviewed = verify_decisions(written, withdrawn)
    pilot_scan = read(PILOT / "scan.json")
    check(all(value == pilot_scan[k] for k, value in scan.items()), "new scan differs from frozen pilot")
    scan.update(control=b.control(), evidence=b.evidence())
    records = list(reports(b, scan))
    coverage, rows, reopens, prompts = grade(scan, records)
    coverage["draft_to_affected_proposal"] = lead_time(b.c.events, reopens, prompts)
    prior = read(PILOT / "quality.json")
    check(coverage == prior["exploratory"] and scan == pilot_scan and len(rows) == 102, "grading drift")
    verification = verify_pilot(args.calls, live=not args.archive_only)
    if args.measure:
        dump(HERE / "trials-ns.json", benchmark(b, specs, scope))
    trials = read(HERE / "trials-ns.json")
    timing = measure(b.c.events, events, trials)
    results = dict(pins=pins, retained=prior["retained"], early=coverage, packets=len(contracts),
                   blocked=[p for p, v in contracts.items() if v["problem"]],
                   reconstructed=len(reviewed), duplicate_callbacks=len(reviewed),
                   ordinary_returns=len(tickets) - len(reviewed), original_requests=len(rows),
                   approval_events=events, timing=timing)
    check(pins == freeze(), "inputs changed")
    for name, value in (("contracts", contracts), ("decision-hashes", reviewed), ("results", results)):
        filename = HERE / (name + ".json")
        if args.measure:
            dump(filename, value)
        else:
            check(read(filename) == value, name + " drift")
    print(json.dumps(dict(verification=verification, timing=timing), indent=2))


if __name__ == "__main__":
    main()
