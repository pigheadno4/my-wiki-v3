"""Tie the original S61 attempts to their exact pre-correction and approved versions."""
from collections import Counter
import difflib

from capture import CONTROL, ROOT, check, delivery, digest, encoded, pin, read, sha
from stripe_refresh_review import Capture, Guide, prepare_source
from stripe_review_flow import render_handoff, preflight
from stripe_correction_prep import fingerprint


def passages(name, numbered):
    lines = (ROOT / name).read_text().splitlines()
    check(numbered and all(1 <= int(i) <= len(lines) and lines[int(i)-1] == text
                           for i, text in numbered.items()), name)


def decisions(packets, records, ownership):
    """Score only after the advisory evidence has been frozen."""
    landing = packets["S1140"]
    r = records["S1140"]
    audit = r["coverage/1/auditor/answer.json"]
    old = r["triage/1/before-coverage.json"]
    check(old["result"] == r["triage/1/worker/answer.json"]
          and old["result"]["disposition"] == "raw_reference"
          and old["reviewer"] == pin(r["triage/1/reviewer/answer.json"])
          and audit["verdict"] == "pass" and audit["decision"] == "source_required"
          and len(audit["gaps"]) == 2 and len(audit["checks"]) == 2, "coverage reversal")
    check({p: sha(v["full"].encode()) for p, v in landing["coverage"].items()}
          == r["coverage/pins.json"] and not landing["pending"], "prior coverage owners")
    rows = landing["overview"]
    passages(landing["raw"], rows)
    check("Migrate from Managed Operations (Private preview)" in rows["20"]
          and "standard or custom cancellation reasons" in rows["29"] and "target offers" in rows["29"]
          and all(any("line " + i in gap for gap in audit["gaps"]) for i in ("20", "29")), "unlocated gaps")
    update = packets["S3795"]
    replayed = update["references"]
    original = records["S3795"]["source/comparison-refs.json"]
    passages(update["raw"], update["update"])
    check("checkout.sessions.update" in update["update"]["181"] and "line_items" in update["update"]["182"]
          and len(replayed) == len(original) == 2 and not update["pending"], "update operation")
    for row in original.values():
        ref = replayed[row["owner"]]
        check(all(row[key] == ref[key] for key in ("owner_sha", "path", "digest"))
              and row["line_evidence"].items() <= ref["lines"].items()
              and digest(ROOT / ref["path"]) == ref["digest"], row["owner"])
        passages(ref["path"], ref["lines"])
    routes = read(CONTROL / "routing-decisions.json")
    for k, route in routes.items():
        r = records[k]
        a = r["triage/approved.json"]
        prefix = f'triage/{a["attempt"]}/'
        check(route["review"] == a["reviewer"] == pin(r[prefix+"reviewer/answer.json"])
              and a["worker"] == pin(r[prefix+"worker/answer.json"]) and a["result"] == r[prefix+"worker/answer.json"]
              and r[prefix+"reviewer/answer.json"]["verdict"] == "approved" and a["result"]["route_ok"]
              and a["result"]["disposition"] == "source_required", k + " triage")
        if k in ownership:
            check(r["triage/scope-audit.json"]["verdict"] == "pass", k + " scope audit")
    return dict(classifications=len(routes), ownership=len(ownership), prior_owners=len(landing["coverage"]),
                overview_questions=sorted(rows), coverage_reversal=audit["decision"],
                earlier_references=len(replayed), matched_original_lines=sum(len(p["line_evidence"]) for p in original.values()))


def submissions(jobs, records, plan, control):
    verified = {}
    for probe in read(CONTROL / "handoff-preflight.json"):
        check(probe["ready"] and probe["probes"] == preflight(render_handoff), "handoff preflight")
    for k, job in jobs.items():
        r = records[k]
        raw = (ROOT / job["raw_path"]).read_text()
        guide = Guide(Capture(job["canonical_url"], job["raw_path"], job["raw_sha256"], raw))
        cues = prepare_source(guide)
        check(pin(cues) == digest(CONTROL / "cues" / (k + ".json")), k + " cues")
        for n in range(1, r["source/approved.json"]["attempt"]+1):
            i, p = f"{k}/{n}", f"source/{n}/"
            body, review, rec, order, fp, info = (r[p + label + ".json"] for label in
                ("worker/answer", "reviewer/answer", "receipt", "input", "first-pass", "handoff"))
            cp = "wiki/concepts/" + order["concept"] + ".md"
            check(not r[p+"validation.json"] and order["job_id"] == k == review["job_id"]
                  and order["attempt"] == n == review["attempt"] and order["source_target"] == job["source_target"]
                  and order["source_baseline"] == sha(b"") and order["concept_baseline"] == (plan[cp]["before"] or sha(b""))
                  and review["review_scope"] == "full" and len(body["answers"]) == 2, i)
            check(info["input"] == pin(order) and info["receipt"] == fp["receipt"] == pin(rec)
                  and fp["cues"] == pin(cues) and fp["attempt"] == n and fp["job"] == k, i)
            block = render_handoff(order, guide, body, rec, cues)
            checks = dict(claim_checks=r[p+"checks.json"], standalone_checks=fp["findings"])
            check(block.endswith("\nLOCAL CHECKS\n" + encoded(checks).decode())
                  and sha(block.encode()) == info["suffix"] == control["handoffs"][i], i)
            lines = raw.splitlines()
            check(3 <= len(body["quotes"]) <= 5 and all(
                q["text"].strip() and 1 <= q["line"] <= len(lines) and q["text"] in lines[q["line"]-1]
                for q in body["quotes"]) and rec["quotes"] == [
                    dict(text=q["text"], location=f'L{q["line"]}') for q in body["quotes"]], i + " quotes")
            verified[i] = dict(receipt=pin(rec), suffix=info["suffix"], worker=pin(body), review=pin(review))
    check(len(verified) == 129, "incomplete handoffs")
    return verified


def answers(jobs, records, plan, sample):
    approvals = {v["id"]: v for v in read(CONTROL/"approvals.json")}
    provenance = read(CONTROL/"provenance.json")
    report = ["# S61 · answer and route audit", "",
              "These checks use the reviewed chapter and its dated evidence. They measure answer support and route integrity. A blind search benchmark would need a separate run.", ""]
    pairs = {}
    quotes = 0
    for k, job in jobs.items():
        r, result, pr = records[k], approvals[k], provenance[k]
        a = r["source/approved.json"]
        body, receipt, review = a["body"], a["receipt"], a["review"]
        src, cp = job["source_target"], job["concept_path"]
        p = f'source/{a["attempt"]}/'
        check(result["target"] == src and result["concept"] == cp and result["attempt"] == a["attempt"]
              and result["answers"] == "2/2" and result["review"] == pin(review) == pr["review_sha256"]
              and result["worker"] == pin(body) and review["verdict"] == "approved" and not review["required_changes"]
              and r[p+"reviewer/answer.json"] == review and r[p+"worker/answer.json"] == body
              and r[p+"receipt.json"] == receipt and r[p+"input.json"]["concept"] == job["concept"]
              and len(job["questions"]) == len(body["answers"]) == 2, k)
        chapter = receipt["source_page"].split("\n---\n", 1)[1].strip().split("\n## ", 1)[0]
        check(pin(receipt) == pr["receipt_sha256"] and sha(chapter.encode()) == pr["chapter_sha256"]
              and sha(receipt["source_page"].encode()) == pr["candidate_sha256"]
              and plan[src]["after"] == pr["installed_source"], k + " provenance")
        quotes += len(body["quotes"])
        ar = r.get("route-audit/approved.json")
        check(bool(ar) == (k in sample), k + " sample")
        if ar:
            prefix = f'route-audit/{ar["attempt"]}/'
            check(pin(a) == ar["approval"] and pin(r[prefix+"route.json"]) == ar["route"]
                  and ar["result"] == r[prefix+"auditor/answer.json"]
                  and ar["result"]["verdict"] == "pass" and len(ar["result"]["checks"]) == 2
                  and not ar["result"]["changes"], k + " audit")
        report.extend([f'## {k} · {job["title"]}', "",
                       f'Route through `wiki/index.md` → `wiki/stripe-index.md` → `{cp}` → `{src}` → `{job["raw_path"]}`.', ""])
        for i, (question, answer) in enumerate(zip(job["questions"], body["answers"]), 1):
            check(question.strip() and answer.strip(), k + " empty pair")
            grade = ("PASS · " + ar["result"]["checks"][i-1].strip() if ar
                     else "Approved in the independent source review.")
            report.extend(["**" + question + "**", "", answer.strip(), "", grade, ""])
            pairs[f"{k}/{i}"] = dict(question=sha(question.encode()), answer=sha(answer.encode()),
                                     review=pin(review), sampled=bool(ar), result="pass")
    check(len(pairs) == 200 and quotes == 499 and sum(v["sampled"] for v in pairs.values()) == 6
          and "\n".join(report).rstrip() + "\n" == (CONTROL/"answers.md").read_text(), "answer or grade drift")
    return pairs, quotes


def versions(snapshot, jobs, records, plan):
    topics = read(CONTROL / "topic-reviews.json")
    packets = snapshot["packets"]
    visited, installed = set(), {}
    for k, topic in topics.items():
        group = topic["group"]
        check(group == [s for s,j in jobs.items() if j["concept_path"] == topic["primary"]], k + " contributor order")
        r = records[k]
        approval = r["merge/approved.json"]
        for n, step in enumerate(topic["review"], 1):
            key, loc = f"{k}/{n}", f"merge/{n}/"
            packet = packets[key]
            visited.add(key)
            meta, prep, review = (r[loc+x+".json"] for x in ("packet", "prepared", "reviewer/answer"))
            check(step["attempt"] == n and pin(packet) == meta["packet_sha256"] == step["packet"] == prep["packet"]
                  and pin(review) == step["report"] and step["verdict"] == review["verdict"]
                  and prep["owners"] == list(packet["contributors"]) == group and prep["start"] <= prep["ready"]
                  and all(meta[v] == packet[v] for v in ("contributors", "decision_checks", "outputs"))
                  and {s: sha(encoded(v)) for s,v in packet["proof"].items()} == meta["evidence"], key)
            tested = {}
            for j, stamp in packet["contributors"].items():
                prior = [records[j][v] for v in ("source/approved.json","source/before-merge-approval.json")
                         if v in records[j] and pin(records[j][v]) == stamp]
                check(len(prior) == 1, key + " contributor")
                a, proof = prior[0], packet["proof"][j]
                page = a["receipt"]["source_page"]
                prefix = f'source/{a["attempt"]}/'
                check(records[j][prefix+"reviewer/answer.json"] == a["review"] and a["review"]["verdict"] == "approved"
                      and a["receipt"] == records[j][prefix+"receipt.json"] and proof["raw"] == jobs[j]["raw_path"]
                      and proof["sha"] == jobs[j]["raw_sha256"] and proof["quotes"] == a["receipt"]["quotes"], j)
                if "timing_comparison" in proof:
                    warning = proof["timing_comparison"]
                    check(warning["new_source"].replace(warning["notice"] + "\n\n", "", 1) == page, "navigation only")
                    page = warning["new_source"]
                tested[jobs[j]["source_target"]] = sha(page.encode())
            for path, change in packet["changes"].items():
                before = snapshot["base"].get(path, "")
                text = change["context"]
                patch = "\n".join(difflib.unified_diff(before.splitlines(), text.splitlines(), lineterm="", n=5))
                check(change["before"] == sha(before.encode()) == (plan[path]["before"] or sha(b""))
                      and patch == change["patch"] and sha(text.encode()) == change["after"]
                      and all(change[f] == v for f,v in meta["changes"][path].items()), path)
                tested[path] = sha(text.encode())
            check(tested == packet["outputs"], key + " outputs")
        check(approval["attempt"] == n and approval["packet"] == pin(packet) and approval["outputs"] == tested
              and approval["result"] == review and review["verdict"] == "approved" and not review["required_changes"]
              and not installed.keys() & tested.keys(), k + " final combined")
        installed.update(tested)
    check(visited == packets.keys() and len(visited) == 68 and len(topics) == 49 and
          installed == {p: v["after"] for p,v in plan.items() if p.startswith(("wiki/concepts/","wiki/sources/"))},
          "version coverage")
    return len(topics), len(visited)


def returns(records, control):
    proofs = delivery(records)
    check(proofs == control["delivery"], "request delivery")
    rows, reopened = {}, {}
    counts, requests = Counter(), Counter()
    for k, r in records.items():
        old = r.get("source/before-merge-approval.json")
        if old:
            m = old["attempt"]
            d = r[f"source/{m}/downstream.json"]
            leader = next(j for j, t in read(CONTROL/"topic-reviews.json").items() if k in t["group"])
            rv = records[leader]["merge/1/reviewer/answer.json"]
            check(d["review_sha"] == pin(rv) and all(d[f] == v for f,v in rv.items())
                  and old["review"]["verdict"] == "approved" and r["source/approved.json"]["attempt"] > m, k)
            for side in d["linked_current_evidence"].values():
                check(side["sha"] == digest(ROOT / side["path"]), k)
                passages(side["path"], side["lines"])
            reopened[k] = dict(leader=leader, original=pin(old), report=pin(rv), final=pin(r["source/approved.json"]))
    for item in read(CONTROL/"returns.json"):
        k, phase, n = item["owner"], item["phase"], item["attempt"]
        r = records[k]
        key = f"{k}/{phase}/{n}"
        p, nxt = f"{phase}/{n}/", f"{phase}/{n+1}/"
        rv = r[p+"reviewer/answer.json"]
        check(item["record"] == p+"reviewer/answer.json" and rv["verdict"] == "changes_requested"
              and rv["required_changes"] and rv["required_changes"] == item["changes"] and key not in rows, key)
        final = r[phase+"/approved.json"]
        check(final["attempt"] > n and r[nxt+"reviewer/answer.json"], key + " recheck")
        if phase == "merge":
            attached = r[p+"attached.json"]
            correction = r[nxt+"correction.json"]
            before, after = r[p+"packet.json"], r[nxt+"packet.json"]
            check(correction["report"] == attached["digest"] == r[p+"dependencies.json"]["report"] == pin(rv)
                  and attached["binding"] == r[p+"prepared.json"]["key"] and attached["report"] == fingerprint(rv)
                  and [t["request"] for t in attached["tasks"]] == rv["required_changes"]
                  and all(t["needs_review"] for t in attached["tasks"]) and correction["review_disposition"].strip()
                  and correction["previous"] == before["packet_sha256"] and before["outputs"] != after["outputs"], key)
            for path, witness in correction["evidence"].items():
                check(digest(ROOT / path) == witness["sha256"], path)
                passages(path, witness["excerpts"])
            old, new = before["packet_sha256"], after["packet_sha256"]
        else:
            old, new = (pin(r[loc+"worker/answer.json"]) for loc in (p, nxt))
            check(old != new, key + " unchanged")
        counts[phase] += 1
        requests[phase] += len(item["changes"])
        rows[key] = dict(report=pin(rv), requests=[pin(x) for x in item["changes"]], before=old, next=new,
                         next_prompt=proofs[k+"/"+item["record"]]["prompt"],
                         recheck=pin(r[nxt+"reviewer/answer.json"]), approval=pin(final))
    check(len(proofs) == len(rows) + len(reopened) == 51 and len(reopened) == 7
          and counts == dict(source=22, merge=19, triage=3) and requests["source"] == 31 and requests["merge"] == 24,
          "missing corrections")
    return dict(rows=rows, reopened=reopened, reports=dict(counts), requests=dict(requests))
