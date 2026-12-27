"""Offline PayPal P02 replay. Baseline, raw, orders, results and live wiki are read only."""
import argparse
from collections import Counter
import importlib.util
import json
import re
from pathlib import Path
import statistics
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
LIVE = HERE.parents[1] / "paypal-new-campaign-02"
MR = LIVE / "merge-review"
sys.path.insert(0, str(ROOT / "scripts"))
from paypal_merge_preflight import Source, concept_questions, digest, prepare_references
from paypal_ingest_review import fingerprint, require
from braintree_merge_order import ReviewOrder, next_review
from validate_wiki import parse_frontmatter, split_frontmatter


def read(p):
    return json.loads(p.read_bytes())


def pin(p):
    from hashlib import sha256
    return sha256(p.read_bytes()).hexdigest()


def encode(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"


def short(n):
    return Path(n).stem.removeprefix("paypal-")


def page(k):
    return "wiki/concepts/" + ("" if k=="disputes" else "paypal-") + k + ".md"


def src(i):
    return JOBS[i-1]["source_target"]


def raw(i):
    return JOBS[i-1]["raw_path"] if type(i)==int else i


JOBS = read(LIVE/"manifest.json")["jobs"]
CHECK = read(HERE/"control/pins.json")
PLAN = read(LIVE/"promotion/plan.json")
EDITS = read(LIVE/"promotion/corrections.json")
EVENTS = [json.loads(line) for line in (LIVE/"events.jsonl").read_text().splitlines()]
PASSES = ["2dbca592202c", "c5c423dcb5d3", "b5a89a9136e1", "e62296da488c"]
PROFILE = "rules/psp/paypal-new-ingest.md"
HELPER = "scripts/paypal_merge_preflight.py"
METRIC = read(LIVE/"metrics.json")["P02"]
PREFIX = "wiki/sources/"
POLICY = {p:pin(ROOT/p) for p in (PROFILE, HELPER)}
PRIOR = HERE/"control/paypal-new-ingest.before.md"


def guard():
    hashes = {str(p.relative_to(LIVE)):pin(p) for p in sorted(LIVE.rglob("*")) if p.is_file()}
    require(len(hashes)==CHECK["files"] and digest(encode(hashes))==CHECK["tree_sha256"], "P02 archive")
    require(pin(LIVE/"verification.json")==CHECK["results"] and pin(LIVE/"events.jsonl")==CHECK["clock"], "control")
    require(CHECK["controls"] == read(LIVE/"authorization.json")["controls"], "authority")
    for p,h in CHECK["controls"].items():
        require(pin(PRIOR if p==PROFILE else ROOT/p)==h, "old version "+p)
    for p,h in {**POLICY, **CHECK["installed"]}.items():
        require(pin(ROOT/p)==h, "drift "+p)


def checkpoint():
    """Run the unchanged verifier, exposing just the original rule in a temporary view."""
    with tempfile.TemporaryDirectory() as temp:
        view = Path(temp)
        for name in ("wiki","raw","scripts","tracking","CLAUDE.md"):
            (view/name).symlink_to(ROOT/name)
        for name in CHECK["controls"]:
            if name.startswith("rules/"):
                (view/name).parent.mkdir(parents=True,exist_ok=True)
                (view/name).symlink_to(PRIOR if name==PROFILE else ROOT/name)
        spec=importlib.util.spec_from_file_location("p02_saved",LIVE/"verify.py")
        mod=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.ROOT=view
        v=mod.verify()
    require(v==read(LIVE/"verification.json"),"historical gates changed")
    return v


def load_passes():
    stages=[]
    for tag in PASSES:
        file=MR/("pass-"+tag+".json")
        require(pin(file)[:12]==tag,tag)
        current={}
        for rec in read(file):
            n=rec["target"]
            f=ROOT/rec["folder"]
            require(f.parent==MR/Path(n).stem and n not in current,n)
            order=read(f/"input.json")
            answer=read(f/"answer.json")
            call=read(f/"call.json")
            require(pin(f/"answer.json")==rec["sha256"]==call["answer_sha256"] and
                    pin(f/"input.json")==rec["input_sha256"] and
                    order["rules"]==CHECK["controls"] and order["full_source_review"] and
                    order["target"]==n and order["direct"]==PLAN["groups"][n] and
                    order["staged"]==order["concepts"][n] and rec["verdict"]==answer["verdict"] and
                    bool(answer["required_changes"])==(rec["verdict"]=="changes_requested"), rec)
            current[n]=(f,order,answer,call)
        require(set(current)==set(PLAN["groups"]),tag)
        stages.append(current)
    require(pin(MR/"initial.json")==pin(MR/("pass-"+PASSES[0]+".json")) and
            pin(MR/"summary.json")==pin(MR/("pass-"+PASSES[-1]+".json")), "endpoints")
    return stages


def replace(text,a,b):
    require(bool(a) and text.count(a)==1,"ambiguous edit "+repr(a[:90]))
    return text.replace(a,b,1)


def versions(stages):
    """Replay the actual edit chain and select intermediate states only by the saved pins."""
    approved=read(LIVE/"jobs.json")["approved"]
    final={k:(ROOT/k).read_text() for k in PLAN["paths"]}
    states=[dict(final) for _ in stages]
    initial_plan=read(LIVE/"promotion/plan-initial.json")["paths"]
    baseline={}
    by_source={j["source_target"]:j for j in JOBS}
    for n,body in final.items():
        changes=EDITS["files"].get(n,[])
        if n in by_source:
            a=approved[by_source[n]["job_id"]]
            body=(ROOT/a["receipt"]).with_name("candidate.md").read_text()
            require(digest(body)==a["candidate_sha256"],n)
        elif n in PLAN["groups"]:
            for a,b in reversed(changes):
                # One deleted row and one duplicate phrase need their precise neighbors.
                if not b:
                    anchor="| PayPal adjudicates | `RESOLVED` |"
                    body=replace(body,anchor,a+anchor)
                elif body.count(b)>1:
                    prefix="- 0.01 EUR minimum; "
                    body=replace(body,prefix+b,prefix+a)
                else:
                    body=replace(body,b,a)
        # Caption changes were applied in the first correction. Check both states.
        original=body
        for entry in EDITS["captions"].values():
            if entry["new"] in original:
                original=replace(original,entry["new"],entry["old"])
        require(digest(original)==initial_plan[n]["after"], "incorrect initial "+n)
        states[0][n]=original
        chain=[body]
        for a,b in changes:
            chain.append(replace(chain[-1],a,b))
        require(chain[-1]==final[n], "incorrect final "+n)
        for i,stage in enumerate(stages[1:],1):
            expected={o[block][n] for _,o,_,_ in stage.values() for block in ("sources","concepts") if n in o[block]}
            if expected:
                require(len(expected)==1,n)
                states[i][n],=[s for s in chain if digest(s) in expected]
        if n in PLAN["groups"] and PLAN["paths"][n]["before"]:
            rows=[]
            for pos in PLAN["groups"][n]:
                job=JOBS[pos-1]
                rc=read(ROOT/approved[job["job_id"]]["receipt"])
                rows.append(rc["suggestions"]["concepts"][0]["proposed_markdown"])
            marker="## Sources\n"
            baseline[n]=replace(original,marker+"\n"+"\n".join(rows)+"\n",marker)
            require(digest(baseline[n])==PLAN["paths"][n]["before"],n)
    require(states[-1]==final,"terminal versions")
    return states,baseline


class Corpus:
    """Only trusted evidence in the initial orders and the approved campaign is available."""
    def __init__(self, stages, states, baseline):
        self.states=states
        self.old=baseline
        self.pins={}
        self.text={}
        self.inventory={}
        for j in JOBS:
            self.inventory[j["source_target"]]=Source((j["raw_path"],j["previous_path"]))
            for p,q in (("raw_path","raw_sha256"),("previous_path","previous_sha256")):
                self.pin(j[p],j[q])
        for _,o,_,_ in stages[0].values():
            for p,h in o["related"].items():
                self.pin(p,h)
        for p,s in self.text.items():
            if p.startswith(PREFIX):
                fm=parse_frontmatter(split_frontmatter(s)[0] or "")
                raw_files=tuple("raw/"+f for f in fm["raw_files"])
                extras=()
                if fm.get("original_format")=="github-repo":
                    extras=tuple(q for q in self.pins if q.startswith("raw/github/") and q not in raw_files)
                self.inventory[p]=Source(raw_files,extras)
        self.trusted=[]
        for i,stage in enumerate(stages):
            pins=dict(self.pins)
            pins.update({k:digest(s) for k,s in states[i].items()})
            self.trusted.append(pins)
            for f,o,_,_ in stage.values():
                for block in ("sources","concepts","merged_files","related"):
                    for k,h in o[block].items():
                        require(pins.get(k)==h,"unexpected input "+k)
                require(o["baseline"]==PLAN["paths"][o["target"]]["before"],f)
        self.changes=[{k:(states[0][k],self.trusted[0][k]) for k,s in state.items()
                       if s!=states[0][k] and (k in self.inventory or k in PLAN["groups"])}
                      for state in states]

    def pin(self,p,h):
        require(self.pins.setdefault(p,h)==h,p)
        if p not in self.text:
            self.text[p]=(ROOT/p).read_text()
            require(digest(self.text[p])==h,p)

    def body(self,i,k):
        return self.states[i][k] if k in self.states[i] else self.text[k]

    def compare(self,n,order,i=0):
        if n not in self.old:
            return []
        # Limit the cross-provider topic to the PayPal section and shared comparison.
        selected=["## PayPal Implementation","## Stripe Implementation"] if n==page("disputes") else None
        keys={JOBS[i-1][key] for i in order["direct"] for key in ("raw_path","previous_path")}
        for p in order["related"]:
            if p.startswith("raw/") and not p.startswith(("raw/paypal-new/","raw/github/")):
                keys.add(p)
        incoming={p:self.text[p] for p in sorted(keys)}
        text=self.states[i][n] if i else self.old[n]
        version=order["staged"] if i else order["baseline"]
        return concept_questions(n,text,incoming,{n:version,**order["related"]},
                                 sections=selected)

    def expand(self,i,n,order,remove=()):
        included={**order["related"],**order["sources"],**order["concepts"]}
        for p in remove:
            included.pop(p,None)
        return prepare_references(n,self.changes[i],self.inventory,self.trusted[i],
                                  included,lambda k:self.body(i,k))


def preflight(data,stages):
    questions={n:data.compare(n,t[1]) for n,t in sorted(stages[0].items())}
    prepared=[]
    for i,stage in enumerate(stages):
        current={}
        for n,(f,order,_,_) in sorted(stage.items()):
            edges,extras=data.expand(i,n,order)
            current[n]=dict(citations=edges, added={p:digest(s) for p,s in sorted(extras.items())},
                            original=str(f.relative_to(LIVE)))
        prepared.append(current)
    return questions,prepared


# Evaluation only. The preparation code does not consume the historical reports,
# proposed edits, or the following mappings to select comparisons or evidence.
# IDs follow decision time, then position in that answer. Integers are 1-based
# edit numbers within the archived correction list for the reported destination.
FIXES = {
    1:[2], 2:[1,2], 3:[1], 4:[1], 5:["39"], 6:[1], 7:[1], 8:[1], 9:[1],
    10:["48"], 11:[1], 12:[1], 13:[1], 14:[2,3,4], 15:[5], 16:[6,7],
    17:[8], 18:[9,10,11], 19:[1], 20:[1], 21:[1], 22:[1], 23:[1],
    24:[1], 25:[1], 26:[2], 27:[3], 28:[1], 29:[2], 30:[1], 31:[1],
    32:[1], 33:[1,2], 34:[1], 35:[1], 36:[2], 37:["32"], 38:[1],
    41:[4], 42:[2], 43:[12,13], 44:[14], 47:[2], 48:[5]
}
GAPS = {39:31, 40:24, 45:24, 46:"wiki/sources/source-paypal-apm-przelewy24.md"}
# Expected scope, original line and a relevant incoming capture. A near match
# elsewhere on the page is not a hit. Follow-up cases must be scored on the
# version in which they were actually reported.
PAIRS = {
    1:("shipping settings",55,10), 3:("checkout location",10,8),
    13:("escalation clock",285,1), 14:("deadline outcome",242,1),
    15:("next dispute status",238,1), 16:("return acknowledgement",256,1),
    17:("appeal availability",259,1), 18:("adjudicator",223,1),
    21:("refund window",144,23), 25:("payment limit",36,14),
    26:("payment availability",40,"raw/paypal-payouts-reports-logs-2025.md"), 27:("return versus failure",40,14),
    30:("country terms",16,24), 35:("rate guarantee",16,32), 36:("capture compatibility",44,33),
    41:("fee and cap basis",36,14), 43:("next dispute status",239,1),
    44:("endpoint referral",296,1), 48:("fee and cap basis",36,"raw/paypal-payouts-fees.md")
}


def evidence_lines(request,order,extra,data):
    """Resolve the actual recorded line references, including free-text lists."""
    text=request["evidence"]
    if isinstance(text,list):
        text="\n".join(text)
    available={**order["related"],**extra}
    found=[]
    for m in re.finditer(r"(raw/[\w./-]+\.md)\s+lines?\s+(\d+(?:[–-]\d+)?(?:(?:,\s*|,?\s+and\s+)\d+(?:[–-]\d+)?)*)",text):
        path,spans=m.groups()
        require(path in available and data.pins.get(path)==available[path],path)
        rows=data.text[path].splitlines()
        for a,b in re.findall(r"(\d+)(?:[–-](\d+))?",spans):
            low,high=int(a),int(b or a)
            require(1<=low<=high<=len(rows),(path,low,high))
            found.append(dict(path=path,lines=[low,high],sha256=digest("\n".join(rows[low-1:high]))))
    require(found,request)
    return found


def reject_mutation(num,n,stage,states):
    """Reverse one specific change in the immediately corrected version."""
    before=states[stage][n]
    after=states[stage+1][n]
    changed=after
    probes=[]
    for k in reversed(FIXES[num]):
        if isinstance(k,str):
            row=EDITS["captions"][k]
            bad,good=row["old"],row["new"]
        else:
            bad,good=EDITS["files"][n][k-1]
        require(bad in before,(num,bad))
        if not good:
            good="| PayPal adjudicates | `RESOLVED` |"
            bad=bad+good
        if changed.count(good)>1:
            prefix="- 0.01 EUR minimum; "
            bad,good=prefix+bad,prefix+good
        changed=replace(changed,good,bad)
        probes.append(dict(edit=k,before=bad,repair=good))
    require(changed!=after and all(x["before"] in changed for x in probes),num)
    return dict(restored_sha256=digest(changed),edits=probes)


def verify_gaps(num,n,consumer,stage,order,packet,data):
    owner=GAPS[num]
    if type(owner)==int:
        owner=src(owner)
    files=(owner,)+data.inventory[owner].raw
    require(any(e["origin"]==n and e["owner"]==owner for e in packet["citations"]),num)
    for p in files:
        require(p not in order["related"] and p not in order["sources"]
                and packet["added"][p]==data.trusted[stage][p],p)
        # Restore one unavailable or stale input. Neither can clear admission.
        for failure in ("missing","changed"):
            pins=dict(data.trusted[stage])
            if failure=="missing":
                del pins[p]
            else:
                pins[p]=digest("substituted")
            try:
                prepare_references(consumer,data.changes[stage],data.inventory,pins,
                    {**order["related"],**order["sources"],**order["concepts"]},
                    lambda k:data.body(stage,k))
            except ValueError as exc:
                require(p in str(exc),str(exc))
            else:
                raise ValueError("evidence gap escaped "+p)
    return dict(cited=owner,required=list(files),rejected_missing_and_stale=len(files)*2)


def report_checks(stages,data,questions,packets):
    states=data.states
    reconciliation=read(MR/"reconciliation.json")
    records=reconciliation["first_reports"]+reconciliation["subsequent_reports"]
    checks=[]
    stage=-1
    for event in EVENTS:
        if event["op"] in ("merge_start","merge_correction_start"):
            stage+=1
        if event["op"]!="merge_decision":
            continue
        consumer=event["job"]
        f,order,answer,call=stages[stage][consumer]
        require(f==LIVE/event["order"],consumer)
        for index,request in enumerate(answer["required_changes"],1):
            num=len(checks)+1
            n=request["target"]
            r=records[num-1]
            p=LIVE/"proposals"/f"{short(consumer)}-{f.name}-{index}.json"
            require(read(p)["request"]==r["request"]==request and pin(p)==r["report_sha256"] and
                    r["reported_by"]==consumer and r["proposal"]==p.name, num)
            original=states[stage][n]
            final=states[-1][n]
            owner=next((group for group,ids in PLAN["groups"].items() if n in [src(i) for i in ids]),n)
            require(n in order["sources"] or n in order["concepts"],n)
            cleared={}
            for group in sorted({owner,consumer}):
                folder,accepted,decision,review=stages[-1][group]
                require(decision["verdict"]=="approved" and not decision["required_changes"] and
                        review["session_sha256"]!=call["session_sha256"] and
                        {**accepted["sources"],**accepted["concepts"]}.get(n)==digest(final) and
                        any(x["folder"]==str(folder.relative_to(ROOT)) and x["receipt"]==pin(folder/"answer.json")
                            for x in r["cleared_by"]), (num,group))
                cleared[group]=str(folder.relative_to(LIVE))
            packet=packets[stage][consumer]
            anchors=evidence_lines(request,order,packet["added"],data)
            route="independent review"
            if num in GAPS:
                proof=verify_gaps(num,n,consumer,stage,order,packet,data)
                route="evidence preflight"
                require(all(data.trusted[-1][k]==packet["added"][k] for k in proof["required"]),num)
            else:
                proof=reject_mutation(num,n,stage,states)
                # The next review must cover the edited page. The negative
                # control must invalidate that receipt even on a shared caption.
                follow=stages[stage+1][consumer][1]
                reviewed={**follow["sources"],**follow["concepts"]}[n]
                require(proof["restored_sha256"]!=reviewed==digest(states[stage+1][n]),num)
                if num in PAIRS:
                    topic,line,pos=PAIRS[num]
                    q,=[x for x in questions[stage][n] if x["topic"]==topic]
                    text=states[stage][n] if stage else data.old[n]
                    row=text.splitlines()[line-1]
                    # In the country table the repair qualifies the entire section.
                    affected=any(e["before"].splitlines()[0] in row or row in e["before"]
                                 for e in proof["edits"])
                    if num==30:
                        heading=text[:text.index(row)].rsplit("## ",1)[1].splitlines()[0]
                        affected=("## "+heading==proof["edits"][0]["before"] and
                                  "US" in row and "$30–$1,500" in row)
                    require(affected and q["baseline"]==digest(text),num)
                    relevant=q["evidence"][raw(pos)]["lines"]
                    require([a for a,b in q["statements"] if a==line] and
                            any(t["path"]==raw(pos) and any(t["lines"][0]<=a<=t["lines"][1]
                                for a,b in relevant)for t in anchors),("wrong location",num))
                    route="refreshed comparison" if stage else "concept preflight"
                    proof["question"]=dict(topic=topic,prior_line=line,source=raw(pos))
            checks.append(dict(report=num,pass_number=stage+1,consumer=consumer,target=n,claim=request["claim"],
                               proposal=p.name,answer=event["order"],position=index,method=route,
                               cited_passages=anchors,before=digest(original),installed=digest(final),
                               control=proof,approved_by=cleared))
    require(len(checks)==len(records)==len({x["proposal"] for x in checks})==48 and
            Counter(c["pass_number"] for c in checks)=={1:38,2:9,3:1},"missing reports")
    return checks


def admitted(stages,i):
    return sorted(n for n,(f,*_) in stages[i].items() if not i or f!=stages[i-1][n][0])


def refresh(data,stages,initial):
    # Each corrected version gets its own paired-line inventory. A group that
    # did not need re-admission must still consume the exact verified version.
    return [initial]+[{n:data.compare(n,t[1],i) for n,t in sorted(stage.items())}
                      for i,stage in enumerate(stages) if i]


def compact(obj):
    return json.dumps(obj,ensure_ascii=False,separators=(",",":"),sort_keys=True)


def appendices(stages,data,comparisons,packets):
    """Size an explicit supplement. No original prompt or approval is rewritten."""
    results=[]
    for i,stage in enumerate(stages):
        batch={}
        for n in sorted(stage):
            f,o,a,c=stage[n]
            if i and f==stages[i-1][n][0]:
                require(packets[i-1][n]==packets[i][n] and
                        all(comparisons[i-1][k]==comparisons[i][k] for k in o["concepts"]),
                        "new context requires fresh review "+n)
                continue
            prep=packets[i][n]
            flags=[q for k in sorted(o["concepts"]) for q in comparisons[i][k]]
            # Include the complete version of referenced evidence even for peer readers.
            matched={p:v["sha256"] for q in flags for p,v in q["evidence"].items()}
            supplied={**o["sources"],**o["concepts"],**o["related"]}
            missing={p:h for p,h in matched.items() if p not in supplied}
            missing.update(prep["added"])
            extras={p:data.body(i,p) for p in sorted(missing)}
            require(all(digest(extras[p])==h for p,h in missing.items()),n)
            require(all({**missing,**supplied}.get(p)==h for p,h in matched.items()),n)
            text="\n"+compact(dict(policy=POLICY,comparisons=flags,citations=prep["citations"],
                                    attachments=extras,hashes=missing))
            batch[n]=dict(order=str(f.relative_to(LIVE)),original_bytes=c["bytes"],
                          appendix_bytes=len(text.encode()),appendix_sha256=digest(text),
                          comparisons=len(flags),citation_edges=len(prep["citations"]),
                          evidence_bytes=sum(len(t.encode()) for t in extras.values()),
                          attachments=missing)
        results.append(batch)
    require([len(s) for s in results]==[11,11,8,1],"admitted orders")
    return results


def avoidable(stages,packets,checks,appendix):
    # A sensitivity only. An earlier approval under the hypothetical order
    # cannot be established from the decision on a different prompt.
    candidates={}
    for n in admitted(stages,2):
        complaints=[r for r in checks if r["pass_number"]==2 and r["consumer"]==n]
        if not complaints or any(r["method"]!="evidence preflight" for r in complaints):
            continue
        _,old,answer,_=stages[1][n]
        f,new,decision,_=stages[2][n]
        diff={k for k in old.keys()|new.keys() if old.get(k)!=new.get(k)}
        require(diff=={"related","feedback"} and decision["verdict"]=="approved" and
                len(complaints)==len(answer["required_changes"]) and
                old["related"]|packets[1][n]["added"]==new["related"] and
                old["related"]|appendix[1][n]["attachments"]==new["related"]|appendix[2][n]["attachments"],n)
        candidates[n]=dict(reports=[r["report"] for r in complaints],later_order=str(f.relative_to(LIVE)),
                           changed_fields=sorted(diff),supplied=packets[1][n]["added"])
    require(len(candidates)==3 and {x for c in candidates.values() for x in c["reports"]}==set(GAPS),
            "evidence-only follow-ups")
    return candidates


def observed(i,batch):
    begin=[e["time"] for e in EVENTS if e["op"] in ("merge_start","merge_correction_start")][i]
    finish=[e["time"] for e in EVENTS if e["op"] in ("merge_end","merge_correction_end")][i]
    events=[e for e in EVENTS if begin<=e["time"]<=finish]
    ready=[e for e in events if e["op"]=="merge_ready"]
    calls=[e for e in events if e["op"]=="dispatch"]
    orders={e["target"]:ReviewOrder(e["target"],e["first_position"],e["byte_count"],e["prompt_sha256"])
            for e in ready}
    names={e["order"]:e["target"] for e in ready}
    require(len(names)==len(calls)==len(batch) and set(orders)==set(batch)
            and max(e["time"] for e in ready)<calls[0]["time"],"ready queue")
    limit=METRIC["slots"]["final_limit"]
    require(limit==8,"fallback")
    available=[]
    pending=dict(orders)
    spans={}
    gaps=[]
    previous=begin
    for call in calls:
        n=names[call["order"]]
        require(next_review(pending.values()).target==n and orders[n].byte_count==batch[n]["original_bytes"]
                and call["prompt_sha256"]==orders[n].prompt_sha256 and call["transport"]==1 and
                call["order"]==batch[n]["order"],n)
        pending.pop(n)
        if len(available)>=limit:
            available.sort()
            previous=max(previous,available.pop(0))
        start=call["time"]
        require(start>=previous,"slot overlap")
        gaps.append(start-previous)
        previous=start
        end,=[e["time"] for e in events if e["op"]=="release" and e["order"]==call["order"]]
        available.append(end)
        spans[n]=end-start
    return orders,spans,gaps,finish-max(available),finish-begin


def schedule(observation,batch,excluded,updated,proportional):
    orders,spans,gaps,tail,measured=observation
    pending={}
    for n,o in orders.items():
        if n in excluded:
            continue
        if updated:
            # Bind the two component hashes for scheduling. This is not an approval key.
            o=ReviewOrder(n,o.first_position,o.byte_count+batch[n]["appendix_bytes"],
                          fingerprint([o.prompt_sha256,batch[n]["appendix_sha256"]]))
        pending[n]=o
    timeline=[]
    active=[]
    clock=busy=idle=last=0.
    while pending:
        if len(active)>=METRIC["slots"]["final_limit"]:
            active.sort()
            clock=max(clock,active.pop(0))
        clock+=gaps[len(timeline)]
        n=next_review(pending.values()).target
        size=pending.pop(n).byte_count
        duration=spans[n]*(size/orders[n].byte_count if proportional else 1)
        busy+=duration
        idle+=max(0,clock-last)
        end=clock+duration
        last=max(last,end)
        active.append(end)
        timeline.append(dict(target=n,bytes=size,start_s=round(clock,5),end_s=round(end,5)))
    elapsed=last+tail
    if not updated:
        require(abs(elapsed-measured)<.0001,"wrong baseline elapsed time")
    return dict(orders=timeline,elapsed_s=round(elapsed,5),observed_s=round(measured,5),
                last_to_finish=max(timeline,key=lambda x:x["end_s"])["target"],
                slot_s=round(busy,5),no_role_s=round(idle+tail,5))


def scenarios(appendix,candidates):
    originals=[observed(i,b) for i,b in enumerate(appendix)]
    out={}
    for title,reduce,scale in [("historical",False,False),("full",False,False),
                               ("earlier_clearance",True,False),("byte_sensitivity",True,True)]:
        phases=[schedule(r,appendix[i],candidates if reduce and i==2 else (),title!="historical",scale)
                for i,r in enumerate(originals)]
        saved=sum(p["observed_s"]-p["elapsed_s"] for p in phases)
        idle=sum(p["no_role_s"] for p in phases)
        base=out.get("historical",{})
        delta=idle-base.get("in_pass_no_role_s",idle)
        dur=METRIC["seconds"]-saved
        through=METRIC["through_install_s"]-saved
        used=sum(p["slot_s"] for p in phases)
        out[title]=dict(passes=phases,through_install_s=round(through,3),saved_s=round(saved,3),
                        total_s=round(dur,3),merge_through_install_s=round(METRIC["merge_through_install_s"]-saved,3),
                        before_install_no_role_s=round(METRIC["before_install_idle_s"]+delta,3),
                        merge_no_role_s=round(METRIC["windows"]["merged_page_checks_and_install"]["no_role_active_s"]+delta,3),
                        overall_no_role_s=round(METRIC["no_role_active_s"]+delta,3),
                        in_pass_no_role_s=round(idle,5),inputs_per_min=round(60*len(JOBS)/dur,4),
                        inputs_per_install_min=round(60*len(JOBS)/through,4),
                        reviews=sum(len(p["orders"]) for p in phases),rechecks=sum(len(p["orders"]) for p in phases[1:]),
                        prompt_bytes=sum(x["bytes"] for p in phases for x in p["orders"]),
                        merge_slot_s=round(used,3),slot_s_saved=round(base.get("merge_slot_s",used)-used,3))
    return out


def cost(stages,data,comparisons,packets):
    """Local incremental work with a warm, verified corpus. No service timing."""
    jobs=[(i,n,stage[n][1]) for i,stage in enumerate(stages) for n in admitted(stages,i)]

    def original():
        for i,n,o in jobs:
            for b in ("sources","concepts","related"):
                for key,h in o[b].items():
                    require(digest(data.body(i,key))==h,n)

    def pairs():
        for i,n,o in jobs:
            require(data.compare(n,o,i)==comparisons[i][n],n)

    def attachments():
        for i,n,o in jobs:
            if not i:
                continue
            edges,extra=data.expand(i,n,o)
            require(edges==packets[i][n]["citations"] and
                    {p:digest(t) for p,t in extra.items()}==packets[i][n]["added"],n)

    def serialize():
        appendices(stages,data,comparisons,packets)

    def revised():
        original()
        pairs()
        attachments()
        serialize()

    timings={}
    for label,fn in (("check_original_inputs",original),("pair_statements",pairs),
                    ("prepare_references",attachments),("serialize_supplements",serialize),
                    ("check_and_prepare",revised)):
        values=[]
        for _ in range(11):
            start=time.perf_counter_ns()
            fn()
            values.append(round((time.perf_counter_ns()-start)/1e6,3))
        timings[label]=dict(median_ms=statistics.median(values),samples_ms=values)
    incremental=timings["check_and_prepare"]["median_ms"]-timings["check_original_inputs"]["median_ms"]
    return dict(incremental_ms=round(incremental,3),measured=timings,
                scope="31 recorded admissions, including 20 correction orders. Warm corpus. "
                      "Local hash verification and preflight only. Outside the replay clock.")


def run():
    guard()
    historical=checkpoint()
    require(historical["sources"]==len(JOBS)==48 and historical["audited"]==3 and
            historical["quotes"]==239 and historical["queries_passed"]==96 and
            historical["pages"]==len(CHECK["installed"])==63,"checkpoint")
    stages=load_passes()
    states,old=versions(stages)
    data=Corpus(stages,states,old)
    initial,packets=preflight(data,stages)
    comparisons=refresh(data,stages,initial)
    additions=appendices(stages,data,comparisons,packets)
    checks=report_checks(stages,data,comparisons,packets)
    candidates=avoidable(stages,packets,checks,additions)
    times=scenarios(additions,candidates)
    counts=Counter(r["method"] for r in checks)
    require(counts=={"concept preflight":15,"refreshed comparison":4,
                     "evidence preflight":4,"independent review":25},"regression coverage")
    require(times["historical"]["reviews"]==historical["priority_checked"] and
            times["earlier_clearance"]["rechecks"]==17,"review count")
    prep=[]
    for i,stage in enumerate(stages):
        prep.append(dict(comparisons=comparisons[i],orders=additions[i],
                         references={n:packets[i][n] for n in additions[i] if i}))
    evidence={"report-checks.json":checks,"preparation.json":prep}
    summary=dict(control=CHECK["tree_sha256"],control_files=CHECK["files"],historical=historical,
                 updated=POLICY,bindings={p.name:pin(p) for p in
                     (HERE/"replay.py",HERE/"control/pins.json",ROOT/"tests/test_paypal_merge_preflight.py")},
                 evidence={k:digest(encode(v)) for k,v in evidence.items()},
                 scope="Read-only regression on saved work. No model calls, approvals, or writes to the wiki.",
                 reports=len(checks),coverage=counts,initial_concepts=len(old),
                 concepts_flagged=sum(bool(q) for q in initial.values()),
                 first_comparisons=sum(len(x) for x in initial.values()),
                 edit_reversions=sum("restored_sha256" in x["control"] for x in checks),
                 rejected_inputs=sum(x["control"].get("rejected_missing_and_stale",0) for x in checks),
                 possible_earlier_clearance=candidates,
                 assumptions="Hold measured time outside each pass fixed, preserve eight slots, "
                             "launch gaps by rank and service time by group. Reorder by augmented UTF-8 size. "
                             "Only earlier_clearance and byte_sensitivity omit the three evidence-only rechecks. "
                             "Only byte_sensitivity scales review duration in proportion to total bytes.",
                 scenarios=times)
    guard()
    return {"results.json":summary,**evidence},(stages,data,comparisons,packets)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",action="store_true",help="regenerate replay files and local measurements")
    args=parser.parse_args()
    start=time.perf_counter()
    files,inputs=run()
    elapsed=time.perf_counter()-start
    if args.record:
        local=cost(*inputs)
        local["offline_check_s"]=round(elapsed,3)
        files["local.json"]=local
        guard()
    for name,obj in files.items():
        path=HERE/name
        if args.record:
            path.write_text(encode(obj))
        else:
            require(encode(obj)==path.read_text(),"replay drift in "+name)
    guard()
    result=files["results.json"]
    print("P02 verified.",result["reports"],"reports.",dict(result["coverage"]))
    print("Reused 96 assisted answers. Matched all 63 installed hashes.")
    for key,t in result["scenarios"].items():
        print(key,t["rechecks"],"rechecks,",t["merge_slot_s"],"reviewer seconds,",
              t["through_install_s"],"seconds through install.")


if __name__=="__main__":
    main()
