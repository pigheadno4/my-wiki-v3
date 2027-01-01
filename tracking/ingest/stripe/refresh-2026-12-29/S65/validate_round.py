"""Independent read-only check of S65's evidence, retry gates and answer routing.

Run from the wiki root after the local checkpoint. With --live require the
current checkpoint, including the current queue, installed files and rules.
"""
from collections import Counter, defaultdict
from pathlib import Path
import hashlib
import json
import sys


def read(p):
    return json.loads(p.read_bytes())


def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def pin(obj):
    return hashlib.sha256((json.dumps(obj,indent=2,ensure_ascii=False)+"\n").encode()).hexdigest()


def require(ok,name):
    if not ok:
        raise ValueError(name)


def ledger(d,records):
    issued = None
    discarded=set()
    if d.name=="S65":
        from compact65 import verify as verify_pair
        recovery=read(d/"recovery.json")
        proof=read(d/"lossless.json")
        job=next(j for j in read(d/"manifest.json")["jobs"] if j["id"]=="S3301")
        saved=verify_pair(job,proof)
        issued=("S3301","source",1,"worker")
        rec=records["S3301"]
        fld="source/1/worker/"
        require(recovery==rec[fld+"replacement.json"] and recovery["proof"]==digest(d/"lossless.json")
                and recovery["original_characters"]>1048576>=recovery["corrected_characters"]
                and recovery["original_characters"]-recovery["corrected_characters"]==saved
                and recovery["dispatches"]==recovery["releases"] and recovery["limit"]==8
                and recovery["launcher"]["ready"],"replacement scope")
        for i in ("1","2"):
            old=rec[fld+"transport"+i+".json"]
            require(old["prompt"]==recovery["original"] and old["failed"] and old["exit"]==1
                    and "input_too_large" in old["error"] and not old["usage"]
                    and pin(old)==recovery["failed"][i],"pre-model failure")
        require(rec[fld+"transport3.json"]==rec[fld+"call.json"] and
                rec[fld+"call.json"]["prompt"]==recovery["corrected"],"replacement dispatch")
        for item,stamp in recovery["discarded"].items():
            name,sub=item.split("/",1)
            old=records[name][sub+"/transport1.json"]
            new=records[name][sub+"/transport2.json"]
            require(old["failed"] and old["error"]=="no response or hold" and old["exit"]==0
                    and stamp["ticket"]==pin(old) and stamp["session"]==old["thread_sha256"]
                    and stamp["prompt"]==old["prompt"]==new["prompt"] and new==records[name][sub+"/call.json"]
                    and old["thread_sha256"]!=new["thread_sha256"],"discarded output reuse "+item)
            discarded.add(stamp["session"])
        require(len(discarded)==7,"discarded count")
    calls, sessions = {},set()
    active = {}
    limit, peak = 10,0
    drain_start, drain, idle, work = None,0,0,0
    busy = Counter()
    retry = {}
    starts = {}
    events = [json.loads(line) for line in (d/"events.jsonl").read_text().splitlines()]
    first = last = events[0]["clock"]
    for e in events:
        k,phase,n,role,transport = key = tuple(e[s] for s in ("job","phase","attempt","role","transport"))
        t = e["clock"]
        require(last<=t,key)
        dt = t-last
        if not active:
            idle += dt
        if len(active)>limit:
            drain += dt
        work += dt*len(active)
        busy[len(active)] += dt
        if e["op"]=="dispatch":
            require(len(active)<limit and key not in active and key not in starts,key)
            active[key] = starts[key] = e
            peak = max(peak,len(active))
            if transport>1:
                prior=retry.pop(key[:-1])
                if transport==3:
                    require(key[:-1]==issued and prior==recovery["original"]
                            and e["prompt"]==recovery["corrected"] and t>=recovery["clock"] and limit==8,key)
                else:
                    require(transport==2 and prior==e["prompt"],key)
        elif e["op"]=="result":
            prefix = f"{phase}/{n}/{role}/"
            meta = records[k][prefix+"call.json"]
            require(meta["thread_sha256"] == e["session"] and e["session"] not in sessions and
                    active[key]["prompt"]==meta["prompt"]==e["prompt"] and
                    meta["answer"]==e["answer"]==pin(records[k][prefix+"answer.json"]),key)
            calls[key] = e
            sessions.add(e["session"])
        elif e["op"] in ("capacity_reduction","fallback"):
            if limit==10:
                drain_start = t-first
            limit = 8
            if e["op"]=="fallback":
                require((transport==1 or (transport==2 and key[:-1]==issued and e["prompt"]==recovery["original"])) and
                        active[key]["prompt"]==e["prompt"],key)
                retry[key[:-1]]=e["prompt"]
        elif e["op"]=="release":
            require(active.pop(key)["prompt"]==e["prompt"] and (key in calls or key[:-1] in retry),key)
        else:
            raise ValueError(e["op"])
        last=t
    require(not discarded.intersection(sessions) and not active and not retry and len(sessions)==sum(name.endswith("/call.json")
                for r in records.values() for name in r), "call coverage")
    total=last-first
    result=dict(calls=len(sessions),dispatches=len(starts),peak=peak,seconds=round(total,3),
                summed_call_seconds=round(work,3),no_active=round(idle,3),
                one_or_two=round(busy[1]+busy[2],3),average=round(work/total,4),
                fallback_at=round(drain_start,3) if drain_start is not None else None,
                seconds_draining_above_eight=round(drain,4),over_limit_admissions=0)
    baseline=read(d/"timing.json")["comparison"][d.name]
    for key in ("peak","seconds","summed_call_seconds","no_active"):
        require(abs(baseline[key]-result[key])<.002,(key,d))
    require(result["calls"]==baseline["completed_sessions"],d)
    return result


def verify(d,live):
    before=d.parent/"S64"
    manifest=read(d/"manifest.json")
    require(d.name=="S65" and manifest["round_id"]=="S65" and
            manifest["authorization_sha256"]==digest(d.parent/"authorization.json")
            and manifest["selection_sha256"]==digest(d.parent/"selection.csv"),"scope")
    approvals={entry["id"]:entry for entry in read(d/"approvals.json")}
    jobs={entry["id"]:entry for entry in manifest["jobs"]}
    records={k:read(d/"reviews"/(k+".json")) for k in jobs}
    links=read(d/"routing-decisions.json")
    proof=read(d/"provenance.json")
    installed=read(d/"close-plan.json")
    raw=read(d/"raw-references.json")
    audits=set(manifest["audit_job_ids"])
    require(len(jobs)==102 and jobs.keys()==proof.keys()==approvals.keys()==links.keys(),"manifest")
    if live:
        for name,v in manifest["rules"].items():
            require(digest(name)==v,name)
        state=read(d.parent/"status.json")
        require(state["completed"]["S65"]==list(jobs) and state["confirmed"]==1317
                and state["pending"]==len(state["queued"])==0 and not state["staging"],"status")
        prior=dict(state)
        prior["completed"]=dict(state["completed"])
        prior["queued"]=prior["completed"].pop(d.name)+state["queued"]
        prior["confirmed"]-=len(jobs)
        prior["pending"]+=len(jobs)
        require(pin(prior)==read(d/"scope.json")["queue_hash"],"prior queue or order")
        check=read(d.parent/"checklist.json")
        require(all(len(check[k])==10 and set(check[k].values())=={"verified"} for k in jobs),"checklist")
        for path,step in installed.items():
            require(digest(path)==step["after"],path)
    expanded=read(d/"expanded.json")
    require(expanded["jobs"]==list(jobs) and expanded["trigger"]["review"]==
            pin(records["S3301"]["route-audit/2/auditor/answer.json"]),"audit expansion")
    change=read(d/"topic-change.json")
    shared=read(d/"accounts-refresh/shared-changes.json")
    require(change["inputs"]==pin(shared) and change["before"]==manifest["baselines"][change["path"]] and
            change["after"]==installed[change["path"]]["before"]==digest(d/"accounts-refresh/current.md"),"Accounts concurrent delta")
    for filename,delta in shared.items():
        if filename in installed:
            require(installed[filename]["before"]==delta["after"],"concurrent input missing "+filename)
    for k in change["affected"]:
        lines=records[k]
        require(all(lines[phase+"/approved.json"]["attempt"]>lines[phase+"/before-topic-change.json"]["attempt"]
                    for phase in ("source","triage")) and lines["source/2/input.json"]["concept_baseline"]==change["after"],"Accounts reapproval "+k)
    require(records["S2509"]["merge/2/baseline-refresh.json"]["previous"]==change["prior_review"]==
            pin(records["S2509"]["merge/before-topic-change.json"]),"Accounts combined reapproval")
    pairs=0
    slots=Counter()
    returns=Counter()
    headings=Counter()
    resolved=[]
    archive=(d/"answers.md").read_text()
    grouped=defaultdict(list)
    events=[json.loads(line) for line in (d/"events.jsonl").read_text().splitlines()]
    cursor={}
    for e in events:
        if e["phase"]!="source":
            continue
        owner=jobs[e["job"]]["source_target"]
        if e["op"]=="dispatch":
            require(owner not in cursor,owner+" concurrent writes")
            cursor[owner]=e["job"]
        elif e["op"]=="release":
            require(cursor.pop(owner)==e["job"],owner+" release")
    require(not cursor,"unfinished owners")
    files={}
    for k,j in jobs.items():
        a,rv,r=approvals[k],proof[k],records[k]
        for key,stamp in [("raw_path","raw_sha256"),("prior_raw","prior_sha256"),("diff_path","diff_sha256")]:
            if j[key]:
                require(digest(j[key])==j[stamp],k)
        require(bool(j["prior_raw"])==bool(j["diff_path"]),k)
        pairs+=bool(j["prior_raw"])
        text=Path(j["raw_path"]).read_text()
        require(text.startswith("<!-- Source URL: "+j["canonical_url"]+" -->\n<!-- Fetched: 2026-12-29 -->")
                and rv["evidence_sha256"]==j["raw_sha256"] and a["review"]==rv["review_sha256"]
                and links[k]["chosen_owner"]==a["target"] and a["answers"]=="2/2",k)
        if k in raw:
            original=r["triage/approved.json"]
            body=original["result"]
            answers=[body["q1"],body["q2"]]
            final=r["coverage/approved.json"]
            audit=r[f'coverage/{final["attempt"]}/auditor/answer.json']
            require(audit["decision"]=="raw_reference" and audit["verdict"]=="pass" and
                    len(audit["checks"])==2 and not audit["gaps"] and pin(audit)==final["report"]==rv["coverage"]
                    and raw[k]["hash"]==j["raw_sha256"] and "source/approved.json" not in r,k)
            slots["direct_answers"]+=2
        else:
            final=r["source/approved.json"]
            body=final["body"]
            answers=body["answers"]
            receipt=final["receipt"]
            chapter=receipt["source_page"].split("\n---\n",1)[1].strip().split("\n## ",1)[0].strip()
            review=final["review"]
            n=final["attempt"]
            path=j["source_target"]
            route=receipt["suggestions"]["concepts"][0]
            p=f"source/{n}/"
            require(review["verdict"]=="approved" and review["review_scope"]=="full"
                    and not review["required_changes"] and a["review"]==pin(review)
                    and r[p+"reviewer/answer.json"]==review and receipt==r[p+"receipt.json"]
                    and pin(receipt)==rv["receipt_sha256"] and not r[p+"validation.json"]
                    and r[p+"worker/answer.json"]==body and rv["installed_source"]==installed[path]["after"],k)
            if live:
                page=Path(path).read_text()
                topic=Path(j["concept_path"]).read_text()
                fragment=topic.split("\n"+route["anchor"]+"\n",1)[1].split("\n## ",1)[0]
                require(page.count(chapter)==1 and page.casefold().splitlines().count(chapter.splitlines()[0].casefold())==1 and
                        fragment.splitlines().count(route["proposed_markdown"])==1 and
                        "[["+Path(path).stem+"#"+chapter.splitlines()[0][3:]+"|" in route["proposed_markdown"]
                        and "[["+j["raw_path"][:-3]+"|" in chapter,k+" route")
            order=read(d/"page-orders.json")[path]
            identity=r[p+"identity-accepted.json"]
            require(identity["approval"]==pin(final) and identity["url"]==order["url"]
                    and identity["chapter"]==j["canonical_url"] and identity["version"]==order["version"],k+" page identity")
            for check_point in ("worker","review","final"):
                item=r[p+"identity-"+check_point+".json"]
                require(item["order"]==pin(r[p+"input.json"]) and item["chapter"]==j["canonical_url"]
                        and item["url"]==order["url"] and item["prior"]==final["baseline"]
                        and item["version"]==order["version"], k+" identity check")
                if check_point!="worker":
                    require(item["candidate"]==rv["candidate_sha256"],k+" checked output")
            predecessor=files.get(path,installed[path]["before"] or hashlib.sha256(b"").hexdigest())
            require(final["baseline"]==predecessor,k+" predecessor")
            grouped[path].append(k)
            if "source/before-merge-approval.json" in r:
                old=r["source/before-merge-approval.json"]
                require(n>old["attempt"] and f'source/{old["attempt"]}/downstream.json' in r,k+" reopening")
                slots["reopened"]+=1
            pair=r[p+"paired.json"][-1]
            require(pair["when"]=="review complete" and pair["worker"]==r[p+"worker/call.json"]["prompt"]
                    and pair["reviewer"]==r[p+"reviewer/call.json"]["prompt"],k+" shared inputs")
            extras={}
            for key,z in r.items():
                if key.endswith("/downstream.json"):
                    extras.update(z.get("linked_current_evidence",{}))
            for other,info in extras.items():
                st=Path(info["path"])
                lines=st.read_text().splitlines()
                require(digest(st)==info["sha"] and jobs[other]["raw_path"]==info["path"]
                        and info["approval"]==pin(records[other]["source/approved.json"])
                        and all(lines[int(i)-1]==v for i,v in info["passages"].items()),k+" cross reference")
            if "source/support.json" in r:
                info=r["source/support.json"]
                st=Path(info["path"])
                lines=st.read_text().splitlines()
                require(digest(st)==info["sha256"] and all(lines[int(i)-1]==v for i,v in info["lines"].items())
                        and (not live or digest(info["owner"])==info["approval"]),k+" earlier document")
                extras[info["job"]]=info
            require(set(extras)==set(pair["companions"]),k+" companion parity")
            slots["verified_companions"]+=len(extras)
            files[path]=hashlib.sha256(receipt["source_page"].encode()).hexdigest()
            slots["factual_answers"]+=2
        require(pin(body)==a["worker"] and len(answers)==2 and len(set(answers))==2
                and all("**"+q+"**\n\n"+v.strip()+"\n" in archive for q,v in zip(j["questions"],answers)),k+" answers")
        rows=text.splitlines()
        require(3<=len(body["quotes"])<=5 and all(1<=q["line"]<=len(rows) and
                q["text"].strip() and q["text"] in rows[q["line"]-1] for q in body["quotes"]),k+" grounding")
        slots["quotes"]+=len(body["quotes"])
        if k in expanded["jobs"] or k in audits or final["attempt"]>4:
            require("route-audit/approved.json" in r,k+" audit required")
        if "route-audit/approved.json" in r:
            ar=r["route-audit/approved.json"]
            require(ar["approval"]==pin(final) and ar["result"]["verdict"]=="pass" and
                    len(ar["result"]["checks"])==2 and not ar["result"]["changes"],k+" audit")
            apref="route-audit/"+str(ar["attempt"])+"/"
            require(ar["result"]==r[apref+"auditor/answer.json"] and ar["route"]==pin(r[apref+"route.json"])
                    and r[apref+"route.json"]["answers"]==answers,k+" audited answer drift")
            if k not in raw and extras:
                require(r[apref+"scope.json"]["companion"]==pair["shared"],k+" audit companion")
            slots["additional_checks"]+=2
        for name,item in r.items():
            if name.endswith("reviewer/answer.json") and item["verdict"]=="changes_requested":
                phase,step=name.split("/")[:2]
                returns[phase]+=1
                require(r[phase+"/approved.json"]["attempt"]>int(step),k+name)
                if phase in ("triage","source","merge"):
                    gate=r[f"{phase}/{step}/retry-gate.json"]
                    require(gate["review"]==pin(item), k+" retry hash")
                    if phase=="merge":
                        require(gate["resolution"]["prior"]==pin(item) and gate["resolution"]["evidence"],k+" merge resolution")
                    elif gate["holds"] or gate["extra"]:
                        require(f"{phase}/{step}/decision.json" in r,k+" hold release")
                        resolved.append([k,phase,step,gate["holds"]])
            if name.endswith("/auditor/answer.json") and item["verdict"]!="pass":
                phase,step=name.split("/")[:2]
                if phase=="route-audit":
                    require(item["changes"] and int(step)<ar["attempt"] and ar["result"]["verdict"]=="pass" and
                            r[apref+"auditor/call.json"]["thread_sha256"]!=r[f"{phase}/{step}/auditor/call.json"]["thread_sha256"],k+" audit recovery")
                    if k=="S3447":
                        require(r["source/2/audit-correction.json"]["verdict"]==pin(item) and final["attempt"]>2,k+" source repair")
                    elif k=="S2504":
                        require(r["route-audit/review-topic.json"]["topic"]==installed[j["concept_path"]]["after"],k+" topic repair")
                    else:
                        require(k=="S3301" and pin(item)==expanded["trigger"]["review"],k+" unexpected failure")
                else:
                    require(phase=="coverage" and f"triage/{step}/before-coverage.json" in r and
                            final["attempt"]>int(step) and item["gaps"],k+" missing coverage correction")
                returns[phase]+=1
            if name.endswith("/chapter-preflight.json"):
                headings[k]+=1
            if name.endswith("/placeholder.json"):
                slots["validator_feedback"]+=1
        if "merge/approved.json" in r:
            combined=r["merge/approved.json"]
            require(combined["result"]["verdict"]=="approved" and all(installed[f]["after"]==v
                    for f,v in combined["outputs"].items()),k+" combined")
            slots["combined_groups"]+=1
    slots["shared_owners"]=sum(len(x)>1 for x in grouped.values())
    require(pairs==66 and all(installed[f]["after"]==v for f,v in files.items()),"history")
    require(set(headings)==set(jobs)-set(raw),"title checks")
    require(dict(returns)=={k:v for k,v in read(d/"timing.json")["preserved_nonpasses"].items() if v},
            "returns and ledger disagree")
    require(sum(headings.values())==read(d/"timing.json")["comparison"][d.name]["session_types"]["worker"],
            "attempt count")
    require(set(read(d/"chapter-check.json")["shared_owners"])=={p for p,x in grouped.items() if len(x)>1},
            "shared owner coverage")
    result=dict(S64=ledger(before,{p.stem:read(p) for p in (before/"reviews").glob("*.json")}),
                S65=ledger(d,records),participating_files=len(files),initial_titles=read(d/"chapter-check.json")["checked"],
                title_checks=sum(headings.values()),returns=dict(returns),resolved_holds=resolved,prior_pairs=pairs,**slots)
    return result


if __name__=="__main__":
    print(json.dumps(verify(Path(__file__).parent.resolve(),"--live" in sys.argv),indent=2))
