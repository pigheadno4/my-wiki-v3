"""Tie the original S63 attempts to their exact pre-correction and approved versions."""
from collections import Counter
from pathlib import Path
import difflib

from capture import CONTROL, ROOT, check, delivery, digest, encoded, pin, read, sha
from types import SimpleNamespace
from stripe_refresh_review import Capture, Guide, normalize, prepare_source
from stripe_section_review import placeholder_hits
from stripe_review_flow import render_handoff, preflight
from stripe_correction_prep import fingerprint


def passages(name, numbered):
    lines = (ROOT / name).read_text().splitlines()
    check(numbered and all(1 <= int(i) <= len(lines) and lines[int(i)-1] == text
                           for i, text in numbered.items()), name)


def submissions(jobs, records, plan, control):
    verified, earlier = {}, {}
    for probe in read(CONTROL / "handoff-preflight.json"):
        check(probe["ready"] and probe["probes"] == preflight(render_handoff), "handoff preflight")
    for k, job in jobs.items():
        r = records[k]
        raw = (ROOT / job["raw_path"]).read_text()
        current = Capture(job["canonical_url"], job["raw_path"], job["raw_sha256"], raw)
        prior = job["prior_raw"]
        if k == "S2980":
            # This May capture predates the daily filename convention.
            text = (ROOT/prior).read_text()
            check(current.url == "https://docs.stripe.com/disputes/prevention"
                  and prior == "raw/stripe-disputes-prevention-overview-2026.md"
                  and text.startswith(f"<!-- Source URL: {current.url} -->\n<!-- Fetched: 2026-05-10 -->\n")
                  and sha(text.encode()) == job["prior_sha256"]
                  and digest(ROOT/job["parallel_prior"]) == job["parallel_sha256"], k)
            guide = Guide(current)
            guide.docs["previous"] = SimpleNamespace(url=current.url, path=prior, sha=job["prior_sha256"], text=text)
            guide.rows["previous"] = [normalize(s) for s in text.splitlines()]
            guide.pins["previous"] = [current.url, prior, job["prior_sha256"]]
        else:
            previous = Capture(current.url, prior, job["prior_sha256"], (ROOT/prior).read_text()) if prior else None
            guide = Guide(current, previous)
        cues = prepare_source(guide)
        check(pin(cues) == digest(CONTROL / "cues" / (k + ".json")), k + " cues")
        if "source/approved.json" not in r:
            check(not any(s.startswith("source/") for s in r), "raw-only dispatch")
            continue
        src = job["source_target"]
        baseline = earlier.get(src, plan[src]["before"] or sha(b""))
        for n in range(1, r["source/approved.json"]["attempt"]+1):
            i, p = f"{k}/{n}", f"source/{n}/"
            if p+"reviewer/answer.json" not in r:
                order = r[p+"input.json"]
                check(k == order["job_id"] == "S2730" and order["attempt"] == n <= 4
                      and order["source_baseline"] == baseline and order["source_target"] == src
                      and r[p+"validation.json"] == [src+":18: leftover placeholder text"]
                      and placeholder_hits(r[p+"worker/answer.json"]["details"]), i+" local return")
                continue
            body, review, rec, order, fp, info = (r[p + label + ".json"] for label in
                ("worker/answer", "reviewer/answer", "receipt", "input", "first-pass", "handoff"))
            cp = "wiki/concepts/" + order["concept"] + ".md"
            check(not r[p+"validation.json"] and order["job_id"] == k == review["job_id"]
                  and order["attempt"] == n == review["attempt"] and order["source_target"] == job["source_target"]
                  and order["source_baseline"] == baseline and order["concept_baseline"] == (plan[cp]["before"] or sha(b""))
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
        earlier[src] = sha(r["source/approved.json"]["receipt"]["source_page"].encode())
    check(len(earlier) == 75 and all(plan[p]["after"] == stamp for p,stamp in earlier.items()), "owner chain")
    check(len(verified) == 128, "incomplete handoffs")
    return verified


def versions(snapshot, jobs, records, plan):
    topics = read(CONTROL / "topic-reviews.json")
    packets = snapshot["packets"]
    visited, installed = set(), {}
    for k, topic in topics.items():
        group = topic["group"]
        check(group == [s for s,j in jobs.items() if j["concept_path"] in packets[k+"/1"]["changes"] and "source/approved.json" in records[s]], k + " contributor order")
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
                check(proof["chapter"] == page.split("\n---\n",1)[1].strip().split("\n## ",1)[0]
                      and proof["updates"] == a["receipt"]["suggestions"]["concepts"]
                      and proof["prior"] == jobs[j]["prior_raw"] and proof["previous_sha"] == jobs[j]["prior_sha256"]
                      and proof["diff_sha"] == jobs[j]["diff_sha256"], j+" proof")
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
    check(visited == packets.keys() and len(visited) == 40 and len(topics) == 32 and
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
            rv, = [x for name,x in records[leader].items() if name.startswith("merge/") and
                   name.endswith("/reviewer/answer.json") and pin(x) == d["review_sha"]]
            check(d["review_sha"] == pin(rv) and all(d[f] == v for f,v in rv.items())
                  and old["review"]["verdict"] == "approved" and r["source/approved.json"]["attempt"] > m, k)
            for side in d["linked_current_evidence"].values():
                check(side["sha"] == digest(ROOT / side["path"]), k)
                passages(side["path"], side["passages"])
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
            check(old != new or (r[nxt+"reviewer/answer.json"]["verdict"]=="changes_requested"
                  and n+1 < final["attempt"]), key + " unchanged resubmission accepted")
            check(old != pin(r[f'{phase}/{final["attempt"]}/worker/answer.json']), key+" unchanged final")
        counts[phase] += 1
        requests[phase] += len(item["changes"])
        rows[key] = dict(report=pin(rv), requests=[pin(x) for x in item["changes"]], before=old, next=new,
                         repeated=old==new, final_attempt=final["attempt"],
                         next_prompt=proofs[k+"/"+item["record"]]["prompt"],
                         recheck=pin(r[nxt+"reviewer/answer.json"]), approval=pin(final))
    observed = {k + "/" + name.removesuffix("/reviewer/answer.json") for k,r in records.items()
                for name,v in r.items() if name.endswith("/reviewer/answer.json") and v["verdict"]=="changes_requested"}
    check(observed == rows.keys(), "unmatched report")
    check(len(proofs) == len(rows) + 3 == 46 and len(reopened) == 3
          and counts == dict(source=26, merge=8, triage=9) and requests["source"] == 34 and requests["merge"] == 13,
          "missing corrections")
    return dict(rows=rows, reopened=reopened, reports=dict(counts), requests=dict(requests))


def answers(jobs, records, snapshot, sample):
    """Reconstruct all 200 answers and verify both question and answer against the signed-off records."""
    approvals = {v["id"]: v for v in read(CONTROL/"approvals.json")}
    provenance = read(CONTROL/"provenance.json")
    routes = read(CONTROL/"routing-decisions.json")
    plan = read(CONTROL/"close-plan.json")
    refs = read(CONTROL/"raw-references.json")
    latest = {f:change["context"] for k,r in records.items() if "merge/approved.json" in r
              for f,change in snapshot["packets"][k+"/"+str(r["merge/approved.json"]["attempt"])]["changes"].items()}
    book = ["# Stripe S63 answer checks", "",
            "Two questions per capture. Each answer was checked in full source review or raw coverage review. "
            "The fixed sample and any targeted repair after four attempts received an additional independent answer and navigation audit.", ""]
    pairs, reversals, facts, quotes = {}, [], 0, 0
    for k,j in jobs.items():
        r, ap, pr, route = records[k], approvals[k], provenance[k], routes[k]
        raw, src, topic = j["raw_path"], j["source_target"], j["concept_path"]
        text = (ROOT/raw).read_text()
        factual = k not in refs
        check(route["disposition"] == ap["route"] == ("source_required" if factual else "raw_reference")
              and route["chosen_owner"] == ap["target"] == (src if factual else raw)
              and ap["concept"] == topic and pr["evidence"] == raw
              and pr["evidence_sha256"] == j["raw_sha256"] == sha(text.encode())
              and ap["answers"] == "2/2" and pr["answer_count"] == 2, k)
        if "triage/approved.json" in r:
            t = r["triage/approved.json"]
            p = f'triage/{t["attempt"]}/'
            check(t["result"] == r[p+"worker/answer.json"] and t["result"]["route_ok"]
                  and t["result"]["disposition"] == route["disposition"] and t["result"]["reason"] == route["reason"]
                  and pin(t["result"]) == t["worker"] and route["review"] == t["reviewer"] == pin(r[p+"reviewer/answer.json"])
                  and r[p+"reviewer/answer.json"]["verdict"]=="approved"
                  and not r[p+"reviewer/answer.json"]["required_changes"], k+" triage")
        if "triage/1/before-coverage.json" in r:
            first, audit = r["triage/1/before-coverage.json"], r["coverage/1/auditor/answer.json"]
            check(factual and first["result"] == r["triage/1/worker/answer.json"]
                  and first["result"]["disposition"]=="raw_reference" and t["attempt"]>1
                  and pin(first)==r["coverage/1/binding.json"]["classification"]
                  and audit["verdict"]=="pass" and len(audit["checks"])==2
                  and audit["decision"]=="source_required" and audit["gaps"], k+" reversal")
            reversals.append(k)
        if factual:
            facts += 1
            a = r["source/approved.json"]
            body, receipt, review = a["body"], a["receipt"], a["review"]
            p = f'source/{a["attempt"]}/'
            check(ap["review"]==a["review_sha256"]==pin(review) and a["worker_sha256"]==pin(body)
                  and r[p+"worker/answer.json"]==body and r[p+"reviewer/answer.json"]==review
                  and review["verdict"]=="approved" and not review["required_changes"]
                  and r[p+"receipt.json"]==receipt and receipt["raw_sha256"]==j["raw_sha256"]
                  and receipt["raw_path"]==raw, k+" factual review")
            chapter = receipt["source_page"].split("\n---\n",1)[1].strip().split("\n## ",1)[0]
            row = receipt["suggestions"]["concepts"][0]
            check(pin(receipt)==pr["receipt_sha256"] and sha(chapter.encode())==pr["chapter_sha256"]
                  and sha(receipt["source_page"].encode())==pr["candidate_sha256"]
                  and plan[src]["after"]==pr["installed_source"]
                  and row["target_path"]==topic and latest[topic].count(row["proposed_markdown"])==1
                  and "[["+Path(src).stem+"#"+chapter.splitlines()[0][3:]+"|" in row["proposed_markdown"]
                  and "[["+raw[:-3]+"|" in chapter, k+" installed route")
            answers = body["answers"]
            via = ["wiki/stripe-index.md",topic,src,raw]
            verdict = "Approved in the independent source review."
        else:
            a = r["coverage/approved.json"]
            loc = f'coverage/{a["attempt"]}/'
            audit, binding = r[loc+"auditor/answer.json"], r[loc+"binding.json"]
            body = t["result"]
            check(a["binding"]==pin(binding) and binding["classification"]==pin(t)
                  and binding["raw"]==j["raw_sha256"] and binding["decision"]==t["reviewer"]
                  and a["report"]==route["coverage"]==pr["coverage"]==pin(audit)
                  and ap["review"]==t["reviewer"] and audit["decision"]=="raw_reference"
                  and audit["verdict"]=="pass" and len(audit["checks"])==2 and not audit["gaps"]
                  and refs[k]["needs_summary"] is False and refs[k]["hash"]==j["raw_sha256"]
                  and refs[k]["path"]==raw and refs[k]["canonical_url"]==j["canonical_url"], k+" direct lookup")
            answers = [body["q1"],body["q2"]]
            via = ["wiki/stripe-index.md",raw]
            verdict = "Approved in the independent raw coverage review."
        check(len(j["questions"])==len(answers)==2 and all(s.strip() for s in answers)
              and pr["review_sha256"]==ap["review"] and ap["worker"]==pin(body)
              and ap["attempt"]==pr["approved_attempt"]==a["attempt"], k+" answers")
        lines = text.splitlines()
        check(3 <= len(body["quotes"]) <= 5 and all(q["text"].strip() and 1<=q["line"]<=len(lines)
              and q["text"] in lines[q["line"]-1] for q in body["quotes"]), k+" quotes")
        quotes += len(body["quotes"])
        ar = r.get("route-audit/approved.json")
        check(bool(ar) == (k in sample), k+" sample")
        if ar:
            prefix = f'route-audit/{ar["attempt"]}/'
            packet = r[prefix+"route.json"]
            check(pin(a)==ar["approval"] and pin(packet)==ar["route"]
                  and packet["answers"]==answers and packet["questions"]==j["questions"]
                  and ar["result"]==r[prefix+"auditor/answer.json"]
                  and ar["result"]["verdict"]=="pass" and len(ar["result"]["checks"])==2
                  and not ar["result"]["changes"], k+" sample")
        title = read(CONTROL/"amended-headings.json").get(k,j)["title"]
        book.extend([f'## {k} · {title}', "", " → ".join("`"+x+"`" for x in via), ""])
        for i,(q,s) in enumerate(zip(j["questions"],answers)):
            book.extend(["**"+q+"**","",s.strip(),"","PASS · "+ar["result"]["checks"][i].strip() if ar else verdict,""])
            pairs[f"{k}/{i+1}"] = dict(question=sha(q.encode()), answer=sha(s.encode()),
                                       review=ap["review"], coverage=pr.get("coverage"),
                                       audit=ar["route"] if ar else None)
    check(("\n".join(book).rstrip()+"\n").encode()==(CONTROL/"answers.md").read_bytes(), "answer book")
    check((len(pairs), facts, len(refs), len(sample), len(reversals), quotes)==(200,98,2,4,0,495),"quality counts")
    return pairs,reversals,quotes


def affected_fields(records, returns):
    """Retrospective regression checks on the target of each known report.

    Check the actual affected fields and requested files, beyond the version
    hash. A changed field is not independent semantic grading.
    """
    chapters = {"S2661","S2743","S2781","S2806","S2831","S2859","S2864","S2929",
                "S2980","S3047","S3149","S3645"}
    answer1 = {"S2641","S2661","S2743","S2776","S2779","S2781","S2795","S2800",
               "S2806","S2831","S2859","S2864","S2892","S2929","S2935","S2980",
               "S3105","S3688","S3772"}
    answer2 = {"S2661","S2779","S2781","S2803","S2804","S3772"}
    checks = {}
    for key in returns["rows"]:
        k,ph,step = key.split("/")
        n,r = int(step),records[k]
        if ph == "triage":
            continue
        if ph == "merge":
            before, after = [r[f"merge/{i}/packet.json"]["outputs"] for i in (n,n+1)]
            paths = []
            for change in r[f"merge/{n}/reviewer/answer.json"]["required_changes"]:
                if isinstance(change,str):
                    path = change.split()[1]
                else:
                    path = change.get("page") or change["location"].split(",")[0]
                check(before[path] != after[path] and after[path] == r["merge/approved.json"]["outputs"][path],
                      key+" unchanged or reverted file")
                paths.append(path)
            checks[key] = paths
            continue
        old, new = r[f"source/{step}/worker/answer.json"], r["source/approved.json"]["body"]
        fields = []
        for i,items in enumerate((answer1,answer2)):
            if k in items:
                check(old["answers"][i]!=new["answers"][i], key+" unchanged answer")
                fields.append("answer "+str(i+1))
        if k in chapters:
            check(old["details"]!=new["details"] or old["summary"]!=new["summary"],key+" unchanged chapter")
            fields.append("chapter")
        if k in ("S2804","S3009"):
            check(old["caption"]!=new["caption"],key+" unchanged route")
            fields.append("caption")
        check(fields,key+" untested report")
        checks[key] = fields
    check(len(checks)==34, "report scope")
    return checks
