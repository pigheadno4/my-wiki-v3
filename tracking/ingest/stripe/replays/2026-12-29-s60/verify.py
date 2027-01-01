"""S60 control integrity and version-specific return checks. No active wiki access."""
from collections import Counter
from pathlib import Path

from evidence import Corpus, CONTROL, ROOT, HERE, check, pin, encoded, sha, read, digest
from delivery import delivery
from stripe_refresh_review import Capture, Guide, prepare_source
from stripe_review_flow import render_handoff, preflight
from stripe_correction_prep import prepare, attach
from stripe_merge_queue import revision, fingerprint


def guides(c):
    return {k: Guide(*(Capture(j["canonical_url"], j[rel], j[stamp], (ROOT/j[rel]).read_text())
                        for rel,stamp in (("raw_path","raw_sha256"),("prior_raw","prior_sha256"))))
            for k,j in c.jobs.items()}


def handoffs(c, docs):
    results = {}
    cues = read(CONTROL/"cue-index.json")
    for k, r in c.archive.items():
        doc = docs[k]
        cue = prepare_source(doc)
        check(pin(cue) == cues[k] == digest(CONTROL/"cues"/(k+".json")), k)
        j = c.jobs[k]
        for n in range(1, r["source/approved.json"]["attempt"]+1):
            p = f"source/{n}/"
            key = f"{k}/{n}"
            w, rec, order = (r[p+s] for s in ("worker/answer.json","receipt.json","input.json"))
            check(not r[p+"validation.json"] and order["attempt"]==n and order["job_id"]==k
                  and order["source_baseline"]==j["source_sha256"]
                  and order["source_target"]==j["source_target"]
                  and order["concept_baseline"]==(c.plan[j["concept_path"]]["before"] or sha(b"")),key)
            raw = doc.docs["current"].text.splitlines()
            check(3<=len(w["quotes"])<=5 and all(q["text"].strip() and 1<=q["line"]<=len(raw)
                  and q["text"] in raw[q["line"]-1] for q in w["quotes"])
                  and rec["quotes"]==[dict(text=q["text"],location=f'L{q["line"]}') for q in w["quotes"]],key)
            fp = r[p+"first-pass.json"]
            check(fp["receipt"]==pin(rec) and fp["cues"]==pin(cue) and fp["attempt"]==n and fp["job"]==k,key)
            block = render_handoff(order,doc,w,rec,cue)
            proof = c.pins["handoffs"][key]
            checks = dict(claim_checks=r[p+"checks.json"],standalone_checks=fp["findings"])
            check(block.endswith("\nLOCAL CHECKS\n"+encoded(checks).decode())
                  and sha(block.encode())==proof["suffix"] and proof["prompt"]==r[p+"reviewer/call.json"]["prompt"],key)
            if n == 1:
                restart=r[p+"handoff-resume.json"]
                check(restart["initial"]["receipt"]==pin(rec) and restart["worker"]==pin(w),key)
            check(r[p+"reviewer/answer.json"]["review_scope"]=="full" and
                  r[p+"reviewer/answer.json"]["attempt"]==n and r[p+"reviewer/answer.json"]["job_id"]==k,key)
            results[key]=dict(suffix=proof["suffix"],receipt=pin(rec),worker=pin(w),prompt=proof["prompt"],
                              resumed=n==1,claim_findings=len(checks["claim_checks"]["findings"]),
                              standalone_findings=len(fp["findings"]))
    check(results.keys()==c.pins["handoffs"].keys() and len(results)==139,"all submissions")
    return results


def source_returns(c):
    rows, reopen = {}, {}
    for k,r in c.archive.items():
        final=r["source/approved.json"]
        old=r.get("source/before-merge-approval.json")
        if old:
            n=old["attempt"]
            prior=r[f"source/{n}/downstream.json"]
            leader=c.groups[c.jobs[k]["concept_path"]][0]
            report=c.archive[leader]["merge/1/reviewer/answer.json"]
            check(c.contribution(k,pin(old))==old and prior["review_sha"]==pin(report)
                  and all(prior[field]==value for field,value in report.items()),k+" downstream")
            for linked,side in prior["linked_current_evidence"].items():
                j=c.jobs[linked]
                check(j["raw_path"]==side["path"] and j["raw_sha256"]==side["sha"]
                      and j["canonical_url"]==side["url"], linked)
                verify_lines(side["path"],side["lines"])
            reopen[k]=dict(group=leader,previous=n,final=final["attempt"],report=pin(report),
                           linked=list(prior["linked_current_evidence"]))
        for n in range(1,final["attempt"]+1):
            prefix=f"source/{n}/"
            review=r[prefix+"reviewer/answer.json"]
            if n==final["attempt"] or old and n==old["attempt"]:
                check(review["verdict"]=="approved" and not review["required_changes"],k)
                continue
            check(review["verdict"]=="changes_requested" and review["required_changes"],k)
            sent=r[prefix+"worker/answer.json"]
            nxt=r[f"source/{n+1}/worker/answer.json"]
            fields=[field for field in sent if sent[field]!=nxt[field]]
            check(fields and n<4 and r[f"source/{n+1}/reviewer/answer.json"]["review_scope"]=="full",k)
            rows[f"{k}/source/{n}"]=dict(report=pin(review),requests=[pin(q) for q in review["required_changes"]],
                before=pin(sent),next=pin(nxt),fields=fields,approved_attempt=final["attempt"],
                approved_review=pin(final["review"]))
    check(len(reopen)==6 and len(rows)==33 and sum(len(x["requests"]) for x in rows.values())==55,
          "source return coverage")
    return rows,reopen


def verify_lines(name,locators):
    lines=(ROOT/name).read_text().splitlines()
    check(locators and all(1<=int(n)<=len(lines) and lines[int(n)-1]==line
                          for n,line in locators.items()),name+" passage")


def proof(c, k, a, packet):
    """Reproduce the original approved chapter and exact raw context of this version."""
    j=c.jobs[k]
    r=c.archive[k]
    page=a["receipt"]["source_page"]
    chapter=page.split("\n---\n",1)[1].strip().split("\n## ",1)[0]
    out=dict(source=j["source_target"],chapter=chapter,updates=a["receipt"]["suggestions"]["concepts"],
             quotes=a["receipt"]["quotes"],classification=j["reason"],raw=j["raw_path"],sha=j["raw_sha256"])
    group=packet["contributors"]
    full=sum((ROOT/c.jobs[s]["raw_path"]).stat().st_size for s in group)<=91000
    around=0 if len(group)>19 else 2
    locations={i for q in a["body"]["quotes"] for i in range(q["line"]-around,q["line"]+around+1)}
    lines=(ROOT/j["raw_path"]).read_text().splitlines()
    out["current" if full else "located_context"]="\n".join(
        f"{i} {line}" for i,line in enumerate(lines,1) if full or i in locations)
    for n in range(1,a["attempt"]+1):
        reason=r[f"source/{n}/topic-review.json"]["reason"]
        if not reason.lower().startswith("topic clear"):
            out.setdefault("early_checks",[]).append(reason[:650])
    for edit in packet["decision_checks"]["repairs"]:
        if k in edit["evidence"]:
            verify_lines(j["raw_path"],edit["evidence"][k])
            out.setdefault("numbered_topic_evidence",{}).update(edit["evidence"][k])
    if "source/support.json" in r:
        out["supplement"]=r["source/support.json"]
        for linked,s in out["supplement"].items():
            check(c.jobs[linked]["raw_path"]==s["path"] and s["sha256"]==c.jobs[linked]["raw_sha256"]
                  and c.contribution(linked,s["approval"]),linked)
            verify_lines(s["path"],s["witnesses"])
    check(sha(encoded(out))==packet["evidence"][k],(k,"evidence drift"))
    return out


def inputs(c, docs, key, pages):
    leader,attempt=key.split("/")
    pkt=c.packets[key]
    r=c.archive[leader]
    a={k:c.contribution(k,h) for k,h in pkt["contributors"].items()}
    material={k:proof(c,k,approval,pkt) for k,approval in a.items()}
    reconstructed=dict(decision_checks=pkt["decision_checks"],contributors=pkt["contributors"],
                       changes={f:dict(entry,context=pages[f]) for f,entry in pkt["changes"].items()},
                       proof=material,outputs=pkt["outputs"])
    check(pin(reconstructed)==pkt["packet_sha256"],"packet "+key)
    checks=pkt["decision_checks"]
    for k,v in checks["source_decisions"].items():
        check(a[k]["body"]["answers"]==[v["actor_conditions_exceptions_outcome"],v["dated_comparison"]]
              and a[k]["review"]["reason"]==v["review"],key)
    audits={k:pin(c.archive[k]["route-audit/approved.json"]) if k in c.manifest["audit_job_ids"] else None
            for k in a}
    hashes=c.pins["inputs"]
    routes=[hashes[n] for n in ("routes.json","matches.json","index-repairs.json","concept-index.json")]
    pins=dict(packet=pkt["packet_sha256"],contributors=pkt["contributors"],rules=fingerprint(c.manifest["rules"]),
              audits=fingerprint([c.manifest["audit_job_ids"],{k:v for k,v in audits.items() if v}]),
              baselines={f:entry["before"] for f,entry in pkt["changes"].items()})
    # The catalogs changed once, after six sources were reopened. Check both
    # generations against the recorded binding instead of assuming the final one.
    versions=[c.pins["initial_scan"],read(CONTROL/"stage-scan.json")]
    args=({k:docs[k] for k in a},pages,{v["source"]:v["chapter"] for v in material.values()})
    saved=r[f"merge/{attempt}/prepared.json"]
    for scan in versions:
        pins["routes"]=fingerprint(routes+[pin(scan),hashes["stage-check.json"],scan["index_sha256"]])
        prepared=prepare(*args,pins)
        if prepared["data"]["binding"]==saved["key"]:
            break
    check(prepared["checksum"]==saved["checksum"] and prepared["data"]["binding"]==saved["key"]
          and saved["packet"]==pkt["packet_sha256"] and saved["owners"]==list(a),key+" preparation")
    return prepared,material,audits



def ticket(c, key, material, audits, corrections, products):
    leader,number=key.split("/")
    n=int(number)
    r=c.archive[leader]
    packet=c.packets[key]
    prefix=f"merge/{n}/"
    prev=f"merge/{n-1}/"
    report=r[prev+"reviewer/answer.json"]
    ext=r[prefix+"correction.json"]
    ids=list(packet["contributors"])
    check(report["verdict"]=="changes_requested" and ext["job"]==leader and ext["attempt"]==n
          and ext["report"]==pin(report) and ext["previous"]==r[prev+"packet.json"]["packet_sha256"]
          and ext["review_disposition"].strip() and ext["evidence"],key)
    check(packet["decision_checks"]["dispositions"]==[r[f"merge/{i}/correction.json"] for i in range(2,n+1)],
          key+" disposition chain")
    for name,witness in ext["evidence"].items():
        k=witness["job"]
        check(k in ids and c.jobs[k]["raw_path"]==name and c.jobs[k]["raw_sha256"]==witness["sha256"],key)
        verify_lines(name,witness["excerpts"])
    heads={k:material[k]["updates"] for k in ids}
    comp={k:products[k] for k in ids}
    evidence={}
    for k in ids:
        j=c.jobs[k]
        a=c.contribution(k,packet["contributors"][k])
        check(comp[k]["worker"]==a["worker_sha256"] and comp[k]["review"]==a["review_sha256"]
              and comp[k]["raw"]==j["raw_sha256"] and comp[k]["baseline"]==a["baseline"],k)
        evidence[k]=fingerprint([j["raw_sha256"],j["prior_sha256"],j["diff_sha256"],corrections[k],material[k]])
    base={p:c.plan[p]["before"] or sha(b"") for p in packet["outputs"]}
    hashes=c.pins["inputs"]
    target=revision(leader,n,expected=ids,approved=packet["contributors"],outputs=packet["outputs"],
                    previous=pin(report),rules=fingerprint(c.manifest["rules"]),baselines=base,
                    evidence=evidence,audits=fingerprint([c.manifest["audit_job_ids"],audits]),
                    routes=fingerprint([heads,hashes["routes.json"],hashes["matches.json"],
                                        hashes["stage-check.json"],comp]),
                    dispositions=fingerprint([ext,packet["decision_checks"]]),verified=True,limit=4)
    check(r[prefix+"pinned.json"]==dict(key=target.key,group=leader,attempt=n,
                                        destinations=sorted(target.destinations)),key+" revision key")
    return target


def merge_returns(c, docs, pages):
    corrections=read(CONTROL/"concept-index.json")
    products=read(CONTROL/"comparison.json")["inputs"]
    check(all(v==digest(CONTROL/"concept-checks"/(k+".json")) for k,v in corrections.items()),"index")
    rows={}; tickets={}; dependencies={}; counts=Counter()
    for key,pkt in c.packets.items():
        k,num=key.split("/")
        n=int(num)
        r=c.archive[k]
        prefix=f"merge/{n}/"
        prepared,material,audits=inputs(c,docs,key,pages[key])
        counts["topic_preparation_findings"]+=len(prepared["data"]["findings"])
        counts["prepared_versions"]+=1
        if n>1:
            item=ticket(c,key,material,audits,corrections,products)
            tickets[k,n]=item
            deps=set(item.destinations)
            for owner, value in material.items():
                deps.add("catalog/"+owner)
                for side in value.get("supplement",{}):
                    deps.update([c.jobs[side]["source_target"],"catalog/"+side])
            dependencies[k,n]=deps
        verdict=r[prefix+"reviewer/answer.json"]
        if n==r["merge/approved.json"]["attempt"]:
            check(verdict["verdict"]=="approved" and not verdict["required_changes"],key)
            continue
        saved=r[prefix+"attached.json"]
        check(saved["digest"]==pin(verdict) and saved["report"]==fingerprint(verdict),key)
        calc=attach(prepared,prepared["data"]["binding"],verdict,saved["report"])
        check(not saved["verified"] and saved["binding"]==calc["binding"] and
              len(saved["tasks"])==len(calc["tasks"])==len(verdict["required_changes"]),key)
        for original, regenerated in zip(saved["tasks"],calc["tasks"]):
            check(all(original[name]==v for name,v in regenerated.items()) and original["needs_review"],key)
            # Candidates are navigational. Never grade a request from a keyword overlap.
            for ref in original["topic_and_source_candidates"]:
                check(str(ref["line"]) in prepared["data"]["locations"][ref["path"]],key)
            for ref in original["passage_candidates"]:
                owner,side=ref["path"].split("/")
                check(owner in material and 1<=ref["line"]<=len(docs[owner].rows[side]),key)
        successor=r[f"merge/{n+1}/packet.json"]
        changed=[p for p,v in pkt["outputs"].items() if v!=successor["outputs"][p]]
        check(changed,key+" empty correction")
        rows[f"{k}/merge/{n}"]=dict(report=pin(verdict),requests=[pin(q) for q in verdict["required_changes"]],
            before=pkt["packet_sha256"],next=successor["packet_sha256"],changed=changed,
            correction=pin(r[f"merge/{n+1}/correction.json"]),approved_attempt=r["merge/approved.json"]["attempt"],
            approved_review=pin(r["merge/approved.json"]["result"]))
    check(len(rows)==len(tickets)==19 and sum(len(v["requests"]) for v in rows.values())==24,"merge coverage")
    return rows,tickets,dependencies,dict(counts)


def verify():
    c=Corpus()
    c.sources()
    docs=guides(c)
    probes=preflight()
    h=handoffs(c,docs)
    s,reopen=source_returns(c)
    pages=dict(c.versions())
    m,tickets,resources,counts=merge_returns(c,docs,pages)
    base=c.finish(pages)
    check(base==dict(source_pairs=100,approved_answer_pairs=200,audited_answers=6,quotes=325,
                     groups=32,revisions=51,installed_hashes=136),"installed and approved")
    check(delivery()==read(HERE/"delivery.json"),"request delivery")
    ledger=read(CONTROL/"returns.json")
    all_rows={**s,**m}
    check(len(ledger)==len(all_rows)==52,"return count")
    for row in ledger:
        k,phase,n=row["owner"],row["phase"],row["attempt"]
        report=c.archive[k][row["record"]]
        key=f"{k}/{phase}/{n}"
        check(row["record"]==f"{phase}/{n}/reviewer/answer.json" and report["required_changes"]==row["changes"]
              and all_rows[key]["report"]==pin(report) and all_rows[key]["requests"]==[pin(q) for q in row["changes"]], key)
    check(set(all_rows)=={f"{i['owner']}/{i['phase']}/{i['attempt']}"for i in ledger},"duplicate return")
    for path,side in read(CONTROL/"payout-proof.json").items():
        check(digest(ROOT/path)==side["sha256"],path)
        verify_lines(path,{"33":side["line33"]})
    quality=dict(**base,**counts,probes=probes,source_reports=len(s),source_requests=55,merge_reports=len(m),
                 merge_requests=24,rendered_handoffs=len(h),first_handoffs_recovered=sum(v["resumed"] for v in h.values()),
                 standalone_findings=sum(v["standalone_findings"] for v in h.values()),
                 claim_findings=sum(v["claim_findings"] for v in h.values()),reopened=reopen,new_model_calls=0,
                 answer_file=digest(CONTROL/"answers.md"),archived_sessions=c.pins["verified_prompts"])
    return c,tickets,resources,quality,all_rows,h



def catalog(c,resources,quality):
    """Verify both catalog generations before allowing overlap across a refresh."""
    import re
    from stripe_ingest_preflight import conflicts, scan_index
    reopened=quality["reopened"]
    rows={}
    route=read(CONTROL/"routes.json")
    scans=[]
    changed=set()
    for name in ("wiki/stripe-index.md","wiki/companies/stripe.md"):
        current=c.pages[name]
        earlier=current
        for k in reopened:
            a=c.archive[k]
            prior=a["source/before-merge-approval.json"]["body"]["caption"].strip()
            after=a["source/approved.json"]["body"]["caption"].strip()
            if prior!=after:
                slug=Path(c.jobs[k]["source_target"]).stem
                lead="- [["+slug+"]] — "
                check(earlier.count(lead+after+"\n")==1,k)
                earlier=earlier.replace(lead+after+"\n",lead+prior+"\n")
                changed.add(k)
        projections=[]
        for i,page in enumerate((earlier,current)):
            scan=scan_index(page.encode())
            check(not conflicts(scan,route,page.encode()),"repeated selected destination")
            if name.endswith("index.md"):
                check(scan==(c.pins["initial_scan"] if i==0 else read(CONTROL/"stage-scan.json")),"catalog scan")
            headings={}; by_owner={}
            for idx,line in enumerate(page.splitlines(),1):
                if line.startswith("#"):
                    level=len(line)-len(line.lstrip("#"))
                    headings={v:w for v,w in headings.items()if v<level}
                    headings[level]=line
                match=re.match(r"^- \[\[([^#|\]]+)\]\] — ",line)
                if match:
                    by_owner[match[1]]=pin([idx,list(headings.values()),line])
            projections.append(by_owner)
        for k,j in c.jobs.items():
            stem=Path(j["source_target"]).stem
            pins=[p[stem]for p in projections]
            check((pins[0]!=pins[1])==(k in changed),k)
            rows.setdefault(k,[]).append(pins)
        scans.append([sha(s.encode())for s in (earlier,current)])
    historical={}
    versions=dict(c.versions())
    independent={}
    for (g,n),res in resources.items():
        if g in {v["group"] for v in reopened.values()}:
            continue
        key=f"{g}/{n}"
        owners=[v.split("/")[1] for v in sorted(res) if v.startswith("catalog/")]
        check(all(all(x==y for x,y in rows[k]) for k in owners),key+" catalog row drift")
        text=list(versions[key].values())
        for k,ref in c.packets[key]["contributors"].items():
            source=c.contribution(k,ref)["receipt"]["source_page"]
            text.append(source.split("\n---\n",1)[1].strip().split("\n## ",1)[0])
        for k in reopened:
            slug=Path(c.jobs[k]["source_target"]).stem
            for anchor in re.findall(r"\[\["+re.escape(slug)+r"([^|\]]*)", "\n".join(text)):
                check(anchor.startswith("#November "),key+" unresolved live cross-link")
                heading="## "+anchor[1:]+"\n"
                refs=[c.archive[k][p]["receipt"]["source_page"] for p in
                      ("source/approved.json","source/before-merge-approval.json")]
                check(all(s.count(heading)==1 for s in refs),key+" missing anchor")
                tails=[s[s.index(heading):] for s in refs]
                check(tails[0]==tails[1],key+" changed historical section")
                historical[key]=dict(owner=k,anchor=anchor,sha256=sha(tails[0].encode()))
        independent[key]=pin({o:rows[o] for o in owners})
    check(len(independent)==16 and len(changed)==3,"catalog eligibility")
    return dict(generations=scans,updated_rows=sorted(changed),unchanged_rows_by_revision=independent,
                historical_links=historical)

