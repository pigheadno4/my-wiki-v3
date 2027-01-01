"""Tie the original S64 attempts to their exact pre-correction and approved versions."""
from collections import Counter
from pathlib import Path
import difflib

from capture import CONTROL, ROOT, check, delivery, digest, encoded, pin, read, sha
from stripe_refresh_review import Capture, Guide, prepare_source
from stripe_review_flow import render_handoff, preflight
from stripe_correction_prep import fingerprint


def passages(name, numbered):
    lines = (ROOT / name).read_text().splitlines()
    check(numbered and all(1 <= int(i) <= len(lines) and lines[int(i)-1] == text
                           for i, text in numbered.items()), name)


def submissions(jobs, records, plan, control, attempts):
    verified, earlier = {}, {}
    for probe in read(CONTROL / "handoff-preflight.json"):
        check(probe["ready"] and probe["probes"] == preflight(render_handoff), "handoff preflight")
    for k, job in jobs.items():
        r = records[k]
        raw = (ROOT / job["raw_path"]).read_text()
        current = Capture(job["canonical_url"], job["raw_path"], job["raw_sha256"], raw)
        prior = job["prior_raw"]
        previous = Capture(current.url, prior, job["prior_sha256"], (ROOT/prior).read_text()) if prior else None
        guide = Guide(current, previous)
        cues = prepare_source(guide)
        check(pin(cues) == digest(CONTROL / "cues" / (k + ".json")), k + " cues")
        if "source/approved.json" not in r:
            check(not any(s.startswith("source/") for s in r), "raw-only dispatch")
            continue
        src = job["source_target"]
        for n in range(1, r["source/approved.json"]["attempt"]+1):
            i, p = f"{k}/{n}", f"source/{n}/"
            if p+"reviewer/answer.json" not in r:
                check(attempts[i]["rebuilt_for_local_check_only"], i + " missing review")
                continue
            body, review, rec, order, fp, info = (r[p + label + ".json"] for label in
                ("worker/answer", "reviewer/answer", "receipt", "input", "first-pass", "handoff"))
            cp = "wiki/concepts/" + order["concept"] + ".md"
            check(not r[p+"validation.json"] and order["job_id"] == k == review["job_id"]
                  and order["attempt"] == n == review["attempt"] and order["source_target"] == job["source_target"]
                  and order["source_baseline"] == attempts[i]["prior"] and order["concept_baseline"] == (plan[cp]["before"] or sha(b""))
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
    check(len(earlier) == 89 and all(plan[p]["after"] == stamp for p,stamp in earlier.items()), "owner chain")
    check(len(verified) == 118 and verified.keys() == control["handoffs"].keys(), "incomplete handoffs")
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
    check(visited == packets.keys() and len(visited) == 50 and len(topics) == 42 and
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
    check(len(proofs) == len(rows) + 6 == 41 and len(reopened) == 5
          and counts == dict(source=16, merge=8, triage=11) and requests["source"] == 19 and requests["merge"] == 14,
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
    book = ["# Stripe S64 answer checks", "",
            "Two questions per capture. Each answer was checked in full source review or raw coverage review. "
            "The fixed sample and any targeted repair after four attempts received an additional independent answer and navigation audit.", ""]
    pairs, coverage_repairs, facts, quotes = {}, [], 0, 0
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
        if "triage/2/before-coverage.json" in r:
            first, audit = r["triage/2/before-coverage.json"], r["coverage/2/auditor/answer.json"]
            check(k=="S4594" and not factual and first["result"] == r["triage/2/worker/answer.json"]
                  and first["result"]["disposition"]=="raw_reference" and t["attempt"]==3
                  and pin(first)==r["coverage/2/binding.json"]["classification"]
                  and audit["verdict"]=="fail" and len(audit["checks"])==2 and audit["gaps"]
                  and first["result"]["q1"] != t["result"]["q1"]
                  and "2026-12-16.preview" in t["result"]["q1"], k+" coverage repair")
            coverage_repairs.append(k)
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
    check((len(pairs), facts, len(refs), len(sample), len(coverage_repairs), quotes)==(200,97,3,3,1,492),"quality counts")
    return pairs,coverage_repairs,quotes




def affected_fields(records, reports):
    """Retrospective field targets, kept out of the forward plan. The signed
    independent reviews supply the semantic judgments."""
    fields = {
        "S3999/1":"summary details", "S4000/1":"answer1", "S4000/2":"details answer2",
        "S4010/1":"details", "S4037/1":"answer2", "S4092/1":"answer1",
        "S4093/1":"answer2", "S4099/1":"details change", "S4100/1":"answer2",
        "S4233/1":"change answer1", "S4259/2":"caption", "S4621/1":"details",
        "S4626/1":"details answer1", "S2390/1":"answer2", "S2447/1":"summary",
        "S2458/1":"details answer1",
    }
    def expand(body):
        return dict(body, answer1=body["answers"][0], answer2=body["answers"][1])
    checks = {}
    for key in reports["rows"]:
        k, phase, step = key.split("/")
        n,r = int(step),records[k]
        if phase=="source":
            targets = fields[k+"/"+step].split()
            a,b,c = [expand(v) for v in (r[f"source/{n}/worker/answer.json"],
                r[f"source/{n+1}/worker/answer.json"],r["source/approved.json"]["body"])]
            check(all(a[f]!=b[f] and a[f]!=c[f] for f in targets), key+" unchanged or reverted field")
            checks[key] = targets
        if phase=="merge":
            a,b = [r[f"merge/{i}/packet.json"]["outputs"] for i in (n,n+1)]
            c = r["merge/approved.json"]["outputs"]
            paths, last = [], []
            for change in r[f"merge/{n}/reviewer/answer.json"]["required_changes"]:
                targets = [f for f in a if f in str(change)]
                if str(change).startswith("In the same chapter,"):
                    check(not targets and len(last)==1, key+" ambiguous chapter")
                    targets = last
                check(targets and all(a[f]!=b[f] and a[f]!=c[f] for f in targets), key+" merge target")
                paths.append(targets)
                last = targets
            checks[key] = paths
    check(len(checks)==24 and all(k.split("/")[0]+"/source/"+k.split("/")[1] in checks for k in fields),
          "report scope")
    return checks


def dependencies(prepared, current, records, reports, snapshot, calls):
    """Apply coordinator-confirmed roots only after the full provisional plan is frozen."""
    from stripe_draft_preflight import fingerprint, Placement, shared_block
    from stripe_correction_order import affected
    roots = {"S3823/merge/1":["S4231"], "S4259/merge/1":["S4259"], "S4661/merge/1":["S4745"]}
    returns, reopened, links = {}, {}, {}
    for key in reports["rows"]:
        k,phase,step = key.split("/")
        if phase!="merge":
            continue
        n = int(step)
        report = records[k][f"merge/{step}/reviewer/answer.json"]
        result = affected(prepared,current,report,records[k][f"merge/{step}/attached.json"]["digest"],
                          roots.get(key,[]),topic_only=key not in roots)
        returns[key] = dict(roots=roots.get(key,[]), **result)
        expected = {j for j,v in reports["reopened"].items() if v["report"]==result["report"]}
        check(set(result["recheck"])==expected and not reopened.keys() & expected
              and result["invalidate"]==result["recheck"][::-1], key+" reopen set")
        start = calls[k,"merge",n,"reviewer",1][1]
        finish = calls[k,"merge",n+1,"reviewer",1][0]
        for s in result["recheck"]:
            r = records[s]
            old, new = (r["source/"+t+".json"] for t in ("before-merge-approval","approved"))
            a,b = old["attempt"],new["attempt"]
            first = calls[s,"source",a+1,"worker",1][0]
            end = calls[s,"source",b,"reviewer",1][1]
            check(start<=first<end<=finish and pin(old)==records[k][f"merge/{n}/packet.json"]["contributors"][s]
                  and pin(new)==records[k][f"merge/{n+1}/packet.json"]["contributors"][s]
                  and old["receipt"]["source_page"]!=new["receipt"]["source_page"],s+" reopen")
            for prior in set(prepared["data"]["prerequisites"][s]) & expected:
                prev = records[prior]["source/approved.json"]
                version = sha(prev["receipt"]["source_page"].encode())
                check(prior in reopened and reopened[prior]["end"]<=first and old["baseline"]!=new["baseline"]
                      and new["baseline"]==version and all(r[f"source/{x}/input.json"]["source_baseline"]==version
                      for x in range(a+1,b+1)),s+" stale predecessor")
            reopened[s] = dict(start=first, end=end, previous=a, approved=b)
            links[s] = [{f:v for f,v in e.items() if f!="kind"} for e in result["evidence"][s]]
    check(len(returns)==8 and reopened.keys()==reports["reopened"].keys()
          and returns["S4259/merge/1"]["recheck"]==["S4259","S4260","S4265"]
          and returns["S4259/merge/1"]["refresh"]==["S4260","S4265"], "dependency coverage")
    # Compare projected evidence with the original shared payload on every attempt.
    placements = read(CONTROL/"placement-orders.json")
    blocks = snapshot["blocks"]
    matches = {}
    for key, block in blocks.items():
        k,step = key.split("/")
        r, prefix = records[k], f"source/{step}/"
        required = links[k] if k in reopened and int(step)>reopened[k]["previous"] else []
        rebuilt = shared_block(Placement(**placements[k]),r[prefix+"input.json"],required,
                               {e["job"]:fingerprint(e) for e in required})
        check(rebuilt==block,key+" changed supporting evidence")
        paired = r[prefix+"paired.json"][-1]
        check(paired["shared"]==sha(block.encode()) and paired["worker"]==r[prefix+"worker/call.json"]["prompt"]
              and paired["companions"]==[e["job"] for e in required],key+" worker evidence")
        if prefix+"reviewer/call.json" in r:
            check(paired["reviewer"]==r[prefix+"reviewer/call.json"]["prompt"],key+" reviewer evidence")
        if required:
            matches[key] = paired["shared"]
    check(len(blocks)==120 and set(matches)=={"S4231/3","S4259/2","S4259/3","S4745/2"}
          and sum(len(v) for v in links.values())==4 and
          {s for s,v in prepared["data"]["evidence"].items() if v}=={k for k,v in links.items() if v},
          "companion set")
    return dict(returns=returns, reopened=reopened, matches=matches)
