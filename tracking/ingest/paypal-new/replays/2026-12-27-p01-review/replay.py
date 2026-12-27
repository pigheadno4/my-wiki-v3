"""Offline P01 control, scoped recheck replay and known-issue regression tests."""
from collections import Counter
from copy import deepcopy
from functools import partial
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
import argparse
from statistics import median
import sys
import time

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
LIVE = HERE.parents[1]/"paypal-new-campaign-01"
MR = LIVE/"merge-review"
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT/"scripts"))
from scripts.paypal_ingest_review import (PartnerPassage, completed_answer, digest,
                                          fingerprint, require, reusable, review_key)
from scripts.braintree_merge_order import ReviewOrder, next_review


def read(p):
    return json.loads(p.read_bytes())


def pin(p):
    return sha256(p.read_bytes()).hexdigest()


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def page(name):
    return "wiki/concepts/" + name + ".md"


def read_module(name, f):
    spec = importlib.util.spec_from_file_location(name, f)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def control():
    base = read(HERE/"control/pins.json")
    hashes = {str(p.relative_to(LIVE)): pin(p) for p in sorted(LIVE.rglob("*")) if p.is_file()}
    require(len(hashes) == base["files"] and digest(encode(hashes)) == base["tree_sha256"],
            "P01 archive drift")
    for n, v in base["controls"].items():
        require(pin(ROOT/n) == v, n)
    return base["tree_sha256"]


JOBS = read(LIVE/"manifest.json")["jobs"]
EVENTS = [json.loads(s) for s in (LIVE/"events.jsonl").read_text().splitlines()]
PASSES = ["initial.json", "pass-e5bd4281b3f8.json", "summary.json"]
PLAN = read(LIVE/"promotion/plan.json")
METRICS = read(LIVE/"metrics.json")["P01"]
RULE = ROOT/"rules/psp/paypal-new-ingest.md"
POLICY = fingerprint([pin(RULE), pin(ROOT/"scripts/paypal_ingest_review.py")])
F = page("paypal-fastlane")
W = page("paypal-web-sdk")


def src(i):
    return JOBS[i-1]["source_target"]


def check_version(text, path, digest_):
    require(digest(text) == digest_, "wrong version "+path)


def versions():
    """Rebuild all revisions from installed bytes and reversible approved edits."""
    final = {path:(ROOT/path).read_text() for path in PLAN["paths"]}
    edits = read(LIVE/"promotion/corrections.json")["files"]
    early = read(LIVE/"proposals/premerge.json")["changes"]["files"]
    embedded = read(LIVE/"proposals/embedded.json")
    early[embedded["target"]] = embedded["changes"]
    # Identify the approved prefix by the saved intermediate hashes, never
    # by expected defect counts or the final grade.
    middle = {}
    for item in read(MR/PASSES[1]):
        inp = read(ROOT/item["folder"]/"input.json")
        for key in ("sources", "concepts"):
            for path, value in inp[key].items():
                require(middle.setdefault(path, value) == value, path)
    states = [dict(final) for _ in PASSES]
    for path, changes in edits.items():
        if path.startswith("wiki/sources/"):
            job = next(j for j in JOBS if j["source_target"] == path)
            approved = read(LIVE/"jobs.json")["approved"][job["job_id"]]
            text = (ROOT/approved["receipt"]).with_name("candidate.md").read_text()
            start = 0
        else:
            text = final[path]
            start = len(early.get(path, []))
            for old, new in reversed(changes[start:]):
                require(new and text.count(new) == 1, "ambiguous reverse edit "+path)
                text = text.replace(new, old, 1)
        prefix = len(early.get(path, []))
        require(changes[:prefix] == early.get(path, []), "initial edits "+path)
        chain = {start:text}
        for k, (old,new) in enumerate(changes[start:], start+1):
            require(text.count(old) == 1, "ambiguous edit "+path)
            text = text.replace(old,new,1)
            chain[k] = text
        require(text == final[path], path)
        states[0][path] = chain[prefix]
        states[1][path], = [s for k,s in chain.items() if k>=prefix and digest(s)==middle[path]]
    for at, file in [(0,"plan-initial.json"), (2,"plan.json")]:
        pins = read(LIVE/"promotion"/file)["paths"]
        require(set(pins) == set(final), "promotion boundary")
        for path, cell in pins.items():
            check_version(states[at][path], path, cell["after"])
    for path, value in middle.items():
        check_version(states[1][path], path, value)
    return states


def orders(states):
    all_passes = []
    for j, filename in enumerate(PASSES):
        stage = {}
        for receipt in read(MR/filename):
            folder = ROOT/receipt["folder"]
            n = receipt["target"]
            require(pin(folder/"input.json") == receipt["input_sha256"]
                    and pin(folder/"answer.json") == receipt["sha256"], n)
            order = read(folder/"input.json")
            require(order["target"] == n and order["direct"] == PLAN["groups"][n], n)
            for field in ("sources", "merged_files", "concepts"):
                for p,h in order[field].items():
                    check_version(states[j][p], p, h)
            for p,h in order["related"].items():
                require(pin(ROOT/p) == h, "missing or stale partner evidence "+p)
            for pos in order["jobs"]:
                job = JOBS[pos-1]
                for ref in ("raw_path", "previous_path"):
                    require(job[ref] in order["related"], "paired evidence")
            stage[n] = (folder,order)
        require(set(stage) == set(PLAN["groups"]), filename)
        all_passes.append(stage)
    return all_passes


def partition(consumer, state, new_state):
    """Shadow partitions. Never retag the historical whole-page decisions."""
    clauses = read(HERE/"control/partitions.json")
    result = []
    for item in clauses:
        if consumer not in item["consumers"]:
            continue
        p = item["partner"]
        if state[p] == new_state[p]:
            continue
        # The entire approved pair is allowlisted. An unrecognized version of
        # the same section remains in the whole-context recheck path.
        if [digest(state[p]),digest(new_state[p])] != item["pair"]:
            continue
        for line in item["lines"]:
            a, b = [t[p].splitlines()[line-1] for t in (state,new_state)]
            result.append(PartnerPassage(consumer,p,a,b,item["consumers"][consumer]))
    return result


def compare(order1, order2, states, scopes):
    keys = []
    for order, data in zip((order1, order2),states):
        docs = {name:data[name] for name in order["concepts"]}
        keys.append(review_key(order, docs, scopes=scopes, policy=POLICY))
    return keys


def eligible(stage, states, all_orders):
    """Only look at the earlier verdict and the current inputs at decision time."""
    table = {}
    for n, (folder, old) in all_orders[stage-1].items():
        current = all_orders[stage][n][1]
        previous = read(folder/"answer.json")
        docs = states[stage-1:stage+1]
        scopes = partition(n,*docs)
        keys = compare(old, current, docs, scopes)
        whole = compare(old, current, docs, [])
        owners = sorted({s.partner for s in scopes})
        covered = all(p in all_orders[stage] and p != n and
                      all_orders[stage][p][1]["staged"] == current["concepts"][p] for p in owners)
        gates = dict(verdict=previous["verdict"],pending=bool(previous["required_changes"]),
                     ownership_verified=covered)
        reuse = reusable(*keys, **gates)
        require(reusable(*whole, **gates) ==
                (folder == all_orders[stage][n][0]), "historical replay mismatch "+n)
        reasons = [s.reason for s in scopes]
        table[n] = dict(scoped_reuse=reuse, original_reuse=folder == all_orders[stage][n][0],
                        required_owners=owners, reasons=sorted(set(reasons)), keys=keys,
                        changed=[k for k in old if old[k]!=current[k]])
        if reuse and owners:
            require(not reusable(*compare(old,dict(current,rows_sha256="drift"),docs,scopes),
                                 **gates), "stale caption")
            # A real change outside the explicit partition must reopen the order.
            for p in owners:
                revised = dict(docs[1])
                revised[p] += "\n> [!warning] Changed scope\n"
                tampered = deepcopy(current)
                tampered["concepts"][p] = digest(revised[p])
                require(not reusable(*compare(old,tampered,[docs[0],revised],scopes),**gates),
                        "stale context "+n)
    for n,item in table.items():
        if item["scoped_reuse"]:
            require(all(not table[p]["scoped_reuse"] for p in item["required_owners"]),
                    "owner coverage "+n)
    return table


REACT = "raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/files/packages/react-paypal-js/README.md"
V = page("paypal-vault")
A = page("paypal-apm")
# Group, contributing positions, page under test, defective wording (or missing
# qualification), repaired wording and independent primary evidence anchors.
# Negative numbers reference the July capture. Only the fixed corpus is graded.
CASES = {
 "prefetched eligibility": ("web-sdk",[11],11,"require `useEligibleMethods`","eligibleMethodsResponse",[(11,868,"requires"),(REACT,505,"eligibleMethodsResponse")]),
 "Apple Pay order exception": ("web-sdk",[11],11,"One-time buttons accept an order ID","excludes `ApplePayOneTimePaymentButton`",[(11,2307,"orderId"),(REACT,912,"createOrder")]),
 "package entry points": ("web-sdk",[9,11],W,"Check the SDK version before","/sdk-v5",[(9,61,"PayPalScriptProvider"),(REACT,2559,"/sdk-v5")]),
 "guest presentation": ("web-sdk",[7,11],11,None,"leaving React prop support unresolved",[(11,938,"doesn't accept"),(REACT,553,"presentationMode")]),
 "direct Orders and Venmo": ("vault",[1,8],V,"Orders API supports PayPal and card only","standalone Venmo vaulting",[(1,74,"only"),(8,236,"ON_SUCCESS")]),
 "Venmo testing": ("vault",[8,18],V,"**No sandbox**","excludes later vault purchases",[(18,54,"Vault setup"),(18,78,"Vault subsequent purchases")]),
 "Venmo request field": ("vault",[8],V,"`customer_type` field is absent","payment_source.venmo.attributes.vault.customer_type",[(8,43,"CONSUMER")]),
 "standard payment eligibility": ("vault",[10],10,"existing standard or advanced card integration","standard payments or Advanced Credit",[(10,73,"standard payments")]),
 "approved browser": ("vault",[14,50],14,"a manually rendered secure webview","prohibits displaying PayPal pages",[(14,52,"AS-WAS"),(50,89,"must not use a WebView")]),
 "reference priority": ("expanded-checkout",[4],4,"Lines 128–156 distinguish","automatically",[(4,150,"previous_transaction_reference"),(4,154,"previous_network_transaction_reference")]),
 "authentication order": ("fastlane",[17,23,24],F,"2. PayPal retrieves stored","Authenticate the member before",[(17,82,"authenticate before")]),
 "guest opt-in": ("fastlane",[16,23,24],F,"4. Buyer becomes a Fastlane member","Guests can check out without joining",[(23,32,"can opt to save")]),
 "embedded app type": ("platforms|embedded-integration",[31,41],41,"Create a Platform REST app in the sandbox","select **Merchant** under **Type**",[(41,73,"Platform REST app"),(31,29,"select **Merchant**")]),
 "token lifetime citation": ("embedded-integration",[34],34,"July line 145, December line 145","July line 139, December line 145",[(-34,139,"32400"),(34,145,"32400")]),
 "invoice terms": ("apm",[20],A,"buyer pays Ratepay within 30 days","14-day term arranged with PayPal",[(20,29,"14 days"),(20,63,"30-day")]),
 "shipment scope": ("apm",[20],A,"ship within 7 days","For simplified integrations",[(20,104,"simplified integration")]),
 "reversal scope": ("apm",[15,19,20],A,"webhook unique to PUI","missed captures across payment methods",[(15,17,"CHECKOUT.PAYMENT-APPROVAL.REVERSED")]),
 "Agent Ready routes": ("agentic-commerce",[52],page("agentic-commerce"),"Agent Ready — Braintree-only","either Braintree or PayPal Orders v2",[(52,21,"Orders v2"),(52,45,"Orders v2")]),
 "stale flow comparison": ("fastlane",[17],17,"reversing the concept’s member-flow sequence","before Fastlane retrieves saved details",[(17,82,"authenticate before")]),
 "capture intent": ("fastlane",[22,24],F,"Capture follows.","with `CAPTURE` intent",[(24,541,"CAPTURE"),(24,544,"single_use_token"),(22,190,"CAPTURE")]),
 "Android interface": ("android-sdk",[6],6,"Android calls `vault()`","separate v3 interface",[(6,204,"PayPalWebVaultRequest"),(6,218,"PayPalWebCheckoutClient")]),
}


def locator(ref):
    if isinstance(ref,str):
        return ref
    return JOBS[abs(ref)-1]["raw_path" if ref>0 else "previous_path"]


def exercise(states, inputs, decisions):
    """Find a failing claim and its evidence *before* consulting review outputs."""
    probes = []
    changes=read(LIVE/"promotion/corrections.json")["files"]
    for label,(groups,positions,target,bad,good,anchors) in CASES.items():
        path = src(target) if isinstance(target,int) else target
        def defective(text):
            return (bad in text) if bad else (good not in text)
        matches = [i for i in range(2) if defective(states[i][path])
                   and not defective(states[i+1][path]) and good in states[i+1][path]]
        require(len(matches)==1 and not defective(states[-1][path]) and good in states[-1][path],
                "missing before/after distinction "+label)
        stage, = matches
        if label=="stale flow comparison":
            require("Authenticate the member before" in states[stage][F], label)
        if label=="capture intent":
            require(states[-1][F].count(good) >= 2, label)
        if label=="reference priority":
            require("required for all subsequent charges" in states[stage][V] and
                    "For a different processor" in states[-1][V], label)
        # Inject one historical defect at a time into its just-repaired
        # snapshot. Do not apply dependent edits from later passes.
        before,after=next((a,b) for a,b in changes[path] if
                          (bad in a if bad else good in b))
        repaired=states[stage+1][path]
        if after:
            require(repaired.count(after)==1, "mutation anchor "+label)
            mutant=repaired.replace(after,before,1)
        else:
            require(len(changes[path])==1 and before in states[stage][path],label)
            mutant=states[stage][path]
        require(defective(mutant) and digest(mutant)!=digest(repaired),label)
        rows=[]
        for group in groups.split("|"):
            n=page(group if group=="agentic-commerce" else "paypal-"+group)
            require(stage==0 or not decisions[stage-1][n]["scoped_reuse"],"skipped finding "+label)
            require(not decisions[stage][n]["scoped_reuse"],"skipped correction "+label)
            folder,order=inputs[stage][n]
            require(set(positions)<=set(order["jobs"]) and
                    path in (order["sources"] | order["concepts"]),label)
            correct=inputs[stage+1][n][1]
            altered=deepcopy(correct)
            for field in ("concepts","sources","merged_files"):
                if path in altered[field]:
                    altered[field][path]=digest(mutant)
            if path==n:
                altered["staged"]=digest(mutant)
            variants=[states[stage+1],dict(states[stage+1],**{path:mutant})]
            require(not reusable(*compare(correct,altered,variants,partition(n,*variants)),
                                 verdict="approved",pending=False,ownership_verified=True),
                    "mutation falsely reusable "+label)
            evidence=[]
            for ref,line,needle in anchors:
                f=locator(ref)
                require(f in order["related"] and pin(ROOT/f)==order["related"][f], f)
                text=(ROOT/f).read_text().splitlines()[line-1]
                require(needle in text,(label,line,text[:120]))
                evidence.append(dict(file=f,line=line,sha256=digest(text)))
            rows.append(dict(group=n,order=str(folder.relative_to(LIVE)),
                             positions=positions,evidence=evidence))
        probes.append(dict(issue=label,stage=stage,target=path,reports=rows,
                           rejected_mutation=digest(mutant),detected_on=digest(states[stage][path]),repaired_on=digest(states[stage+1][path])))
    # Cross-check the complete set of saved human-readable findings, including
    # both independent reports for the app-type mismatch. No result drives reuse.
    distinctive={"prefetched eligibility":"useEligibleMethods", "Apple Pay order exception":"Apple Pay",
                 "invoice terms":"30 days", "shipment scope":"ship within seven"}
    available={}
    for stage,orders_ in enumerate(inputs[:-1]):
        for n,(folder,order) in orders_.items():
            for i,item in enumerate(read(folder/"answer.json")["required_changes"]):
                key=(stage,n,item["target"],tuple(item["positions"]))
                available.setdefault(key,[]).append((i+1,item))
    for case in probes:
        for row in case["reports"]:
            key=(case["stage"],row["group"],case["target"],tuple(row["positions"]))
            signal=distinctive.get(case["issue"],"")
            match, = [i for i,(_,entry) in enumerate(available[key]) if signal in entry["claim"]]
            number,item=available[key].pop(match)
            require(item["claim"] and item["evidence"],key)
            row.update(number=number,claim=item["claim"])
    require(not any(available.values()) and len(probes)==21,"unmatched finding")
    return probes


# Match corrected claims to the original completed first responses, including
# differences from the semantic reports in the retry-based live checkpoint.
FIRST = {
    "paypal-fastlane": [
        ("before authentication","authentication order"), ("membership","guest opt-in"),
        ("token is passed","order creation versus capture")],
    "paypal-vault": [
        ("limitation excludes Venmo","direct Orders and Venmo"),
        ("only in live","Venmo testing"),("customer_type","Venmo request field"),
        ("both IDs","pending vault IDs"),("advanced card integration","standard payment eligibility"),
        ("secure webview","approved browser")],
    "paypal-web-sdk": [
        ("server-prefetched","prefetched eligibility"),("Apple Pay","Apple Pay order exception"),
        ("components prop","optional components"),("presentationMode","guest presentation"),
        ("package roots","package entry points")]
}


def structural(v, folder, kind):
    context = read(folder.parent/"input.json") if kind in ("worker","reviewer") else read(folder/"input.json")
    if kind == "worker":
        lines = (ROOT/context["raw_path"]).read_text().splitlines()
        return (set(v)=={"current","change","caption","quotes"} and
                all(v[k].strip() for k in ("current","change","caption"))
                and 3 <= len(v["quotes"]) <= 5 and all(q["text"] and 0<q["line"]<=len(lines)
                and q["text"] in lines[q["line"]-1] for q in v["quotes"]))
    if kind == "reviewer":
        from ingest_pilot.coordinator import _validate_review_result
        receipt = read(folder.parent/"receipt.json")
        _validate_review_result(v,"full",{u["update_id"] for u in receipt["suggestions"]["concepts"]})
        original = read(folder/"answer.json")
        return (v["job_id"]==context["job_id"] and v["attempt"]==context["attempt"]
                and v["reason"] and all(v[k]==original[k] for k in original if k!="reason"))
    if "results" in v:
        return v == read(folder/"answer.json") and [r["position"] for r in v["results"]]==context["positions"]
    return (v["verdict"]=="changes_requested" and bool(v["reason"]) and bool(v["required_changes"])
            and all(x["target"] in (context["sources"] | context["concepts"]) and x["claim"] and x["evidence"]
                    and set(x["positions"]) <= set(context["jobs"]) for x in v["required_changes"]))


def warnings(states, probes):
    checked = []
    matched = set()
    for case in read(HERE/"control/diagnostics.json"):
        path,t = case["order"],case["transport"]
        folder = LIVE/path
        ticket=folder/f"transport-{t}.json"
        require(pin(ticket)==case["ticket_sha256"],path)
        m=read(ticket)
        trail=[e["op"] for e in EVENTS if e.get("order")==path and e.get("transport")==t]
        require(trail[0]=="dispatch" and trail[-1]=="release" and m["end"]>m["start"],path)
        records=case["records"]
        # These minimized fixtures replace thread IDs with the P01 session
        # digest. Check that alias before passing its digest to the parser.
        require(records[0]["thread_id"]==m["session_sha256"] and records[-1]["usage"]==m["usage"],path)
        answer,diag=completed_answer(records,exit_code=m["exit_code"],reaped=True,
            expected_session=digest(m["session_sha256"]),expected_prompt=m["prompt_sha256"],
            actual_prompt=case["prompt"], blocked=False,
            validate=lambda a:structural(a,folder,m["kind"]))
        require(diag==case["diagnostic"] and digest(encode(answer))==case["response_sha256"],path)
        labels=[]
        if m["phase"]=="merge" and t==1:
            for signal,label in FIRST[m["job"]]:
                findings=[x for x in answer["required_changes"] if signal in x["claim"]]
                require(len(findings)==1 and label not in matched,(label,signal))
                if label in CASES:
                    require(set(CASES[label][1]) & set(findings[0]["positions"]), label)
                matched.add(label)
                labels.append(label)
            require(len(labels)==len(answer["required_changes"]),path)
        checked.append(dict(order=path,transport=t,warning=diag,first_reports=labels,
                            seconds=round(m["end"]-m["start"],4),same_as_live=answer==read(folder/"answer.json")))
    needed={x["issue"] for x in probes if x["stage"]==0 and
            any(Path(r["group"]).stem in FIRST for r in x["reports"])}
    require(needed<=matched and len(needed)==11,"lost original finding")
    for path,needle in [(F,"when creating the Orders v2 order"),(V,"the vault ID is pending"),
                        (src(11),"treats `components` as optional")]:
        require(needle in states[2][path] and needle not in states[0][path],needle)
    require(len(checked)==8 and len({x["order"] for x in checked})==6,"warning coverage")
    return dict(transports=checked,first_reports_matched=len(needed),
                extra_first_response_observations=sorted(matched-needed))


def timing_release(order, transport):
    mark,=[e for e in EVENTS if e["op"]=="release" and e["order"]==order and e["transport"]==transport]
    return mark["time"]


def admission_schedule(index, exclusions, clean):
    """Re-list each ready queue. Replay durations, never use latency as priority."""
    begin=[e for e in EVENTS if e["op"] in ("merge_start","merge_correction_start")][index]["time"]
    finish=[e for e in EVENTS if e["op"] in ("merge_end","merge_correction_end")][index]["time"]
    events=[e for e in EVENTS if begin<=e["time"]<=finish]
    ready={}
    calls={}
    dispatch=[]
    for e in events:
        if e.get("op")=="merge_ready":
            n=e["target"]
            require(n not in ready,n)
            ready[n]=ReviewOrder(n,e["first_position"],e["byte_count"],e["prompt_sha256"])
            calls[n]=e["order"]
        if e.get("op")=="dispatch" and e["transport"]==1:
            dispatch.append(e)
    require(len(dispatch)==len(ready) and max(e["time"] for e in events if e["op"]=="merge_ready")
            <dispatch[0]["time"],"not simultaneously ready")
    # Preserve measured coordinator gaps by admission rank. This exactly
    # reproduces the historical clock, including wait for one of eight leases.
    available, overhead, spans, busy = [], [], {}, {}
    for call in dispatch:
        p=call["order"]
        start=call["time"]
        n,=[k for k,v in calls.items() if v==p]
        require(n==next_review(ready.values()).target, "priority "+n)
        ready.pop(n)
        base=max(begin,dispatch[len(overhead)-1]["time"] if overhead else begin)
        if len(available)>=8:
            available.sort()
            base=max(base,available.pop(0))
        require(start>=base,"overlap")
        overhead.append(start-base)
        ends=[e["time"] for e in events if e["op"]=="release" and e["order"]==p]
        available.append(max(ends))
        spans[n]=(max(ends)-start,min(ends)-start)
        if len(ends)>1:
            require(index==0 and Path(n).stem in FIRST and len(ends)==2,p)
            retry,=[e for e in events if e["op"]=="dispatch" and e["order"]==p and e["transport"]==2]
            require(retry["time"]>=min(ends) and retry["prompt_sha256"]==call["prompt_sha256"], p)
            busy[n] = min(ends)-start + max(ends)-retry["time"]
        else:
            busy[n] = max(ends)-start
    tail=finish-max(available)
    ready={e["target"]:ReviewOrder(e["target"],e["first_position"],e["byte_count"],e["prompt_sha256"])
           for e in events if e["op"]=="merge_ready" and e["target"] not in exclusions}
    timeline=[]
    active=[]
    clock=begin
    used=0.
    while ready:
        if len(active)>=8:
            active.sort()
            clock=max(clock,active.pop(0))
        clock+=overhead[len(timeline)]
        n=next_review(ready.values()).target
        ready.pop(n)
        seconds=spans[n][int(clean)]
        active.append(clock+seconds)
        timeline.append(dict(target=n,dispatch=round(clock-begin,4),release=round(clock+seconds-begin,4)))
        used+=seconds if clean else busy[n]
    if not exclusions and not clean:
        require(abs(max(active)+tail-finish)<.001,"baseline clock")
    return dict(orders=timeline,elapsed=round(max(active)+tail-begin,4),slot_seconds=round(used,4),
                retained_tail=round(tail,4),observed=round(finish-begin,4))


def scenarios(tables):
    exclude=[set()] + [{n for n,r in d.items() if r["scoped_reuse"] and not r["original_reuse"]}
                        for d in tables]
    variants={}
    for title,scoped,clean in [("historical",False,False),("scopes",True,False),
                               ("diagnostics",False,True),("combined",True,True)]:
        phases=[admission_schedule(i,exclude[i] if scoped else set(),clean) for i in range(3)]
        saved=sum(p["observed"]-p["elapsed"] for p in phases)
        dur=METRICS["seconds"]-saved
        through=METRICS["through_install_s"]-saved
        variants[title]=dict(passes=phases, saved_s=round(saved,3),
            total_s=round(dur,3),through_install_s=round(through,3),
            merge_s=round(METRICS["merge_through_install_s"]-saved,3),
            before_install_no_role_s=METRICS["windows"]["through_install"]["no_role_active_s"],
            overall_no_role_s=METRICS["no_role_active_s"],
            input_per_min=round(60*53/dur,4),source_per_min=round(60*52/dur,4),
            inputs_per_install_min=round(60*53/through,4),
            rechecks=sum(len(p["orders"]) for p in phases[1:]),
            merge_slot_s=round(sum(p["slot_seconds"] for p in phases),3))
    historical=variants["historical"]
    reduced=variants["combined"]
    for k in ("merge_slot_s","total_s","merge_s","input_per_min","through_install_s"):
        reduced[k+"_change_pct"]=round(100*(reduced[k]/historical[k]-1),3)
    # No automatic credit for simultaneously prepared corrections or time off
    # the critical path. Show idle hold separately as an optimistic sensitivity.
    release=max(x["time"] for x in EVENTS if x["op"]=="release" and x.get("phase")=="merge")
    recovery=min(x["time"]for x in EVENTS if x["op"]=="recovered_findings")-release
    reduced["recovery_sensitivity"]=dict(gap_s=round(recovery,3),total_s=round(reduced["total_s"]-recovery,3),
        preinstall_no_role_s=round(reduced["before_install_no_role_s"]-recovery,3))
    return variants



def settle(states,inputs,tables):
    # A projected receipt cannot be a whole-page approval. Require that the
    # skipped historical reviews really approved AND the independent owner
    # reviewed the entire changed peer at that stage. Rebuild all complete
    # pages and compare to the installed checkpoint, including both catalogs.
    checked = []
    for stage, table in enumerate(tables,1):
        for n,item in table.items():
            if not item["scoped_reuse"] or item["original_reuse"]:
                continue
            folder,order = inputs[stage][n]
            ref=read(folder/"answer.json")
            require(ref["verdict"]=="approved" and not ref["required_changes"],"missed negative "+n)
            for path in item["required_owners"]:
                owner,owner_input=inputs[stage][path]
                require(owner_input["staged"]==digest(states[stage][path]),path)
                require(read(owner/"answer.json")["verdict"]=="approved", "unresolved owner "+path)
            checked.append([stage,n])
    for n,(folder,order) in inputs[-1].items():
        require(read(folder/"answer.json")["verdict"]=="approved" and
                order["staged"]==PLAN["paths"][n]["after"], n)
    require(len(checked)==4,"scope regression")
    return checked


def benchmark(fn, count):
    samples=[]
    for _ in range(count):
        start=time.perf_counter()
        fn()
        samples.append((time.perf_counter()-start)*1000)
    return round(median(samples),3)


def files():
    return {str(p.relative_to(ROOT)):pin(p) for p in [
        RULE,ROOT/"scripts/paypal_ingest_review.py",ROOT/"tests/test_paypal_ingest_review.py",
        HERE/"replay.py",HERE/"control/partitions.json",HERE/"control/pins.json",
        HERE/"control/diagnostics.json"]}


def run():
    begin=time.perf_counter()
    start_hash=control()
    verifier=read_module("verify_p01",LIVE/"verify.py")
    live=verifier.verify()
    require(live==read(LIVE/"verification.json"),"historical verification changed")
    states=versions()
    inputs=orders(states)
    def decide():
        return [eligible(k,states,inputs) for k in (1,2)]
    tables=decide()
    probes=exercise(states,inputs,tables)
    recovered=warnings(states,probes)
    chosen=settle(states,inputs,tables)
    summary=scenarios(tables)
    require(len(read(MR/"reconciliation.json")["first_pass"])==18 and
            Counter(x["stage"] for x in probes)=={0:18,1:3} and
            sum(len(x["reports"]) for x in probes)==22,"raw defect coverage")
    require(live["queries_passed"]==106 and live["quotes"]==260 and
            live["audited"]==3 and live["raw_only"]==1 and live["sources"]==52,"knowledge checks")
    require(start_hash==control(), "P01 changed")
    elapsed=(time.perf_counter()-begin)*1000
    # Matched local coordinator work, measured separately from the model clock.
    def keys(partitioned):
        for k in (1,2):
            data=states[k-1:k+1]
            for n,(folder,old) in inputs[k-1].items():
                scopes=partition(n,*data) if partitioned else []
                compare(old,inputs[k][n][1],data,scopes)
    costs = dict(measured_reconciliation_ms=round(elapsed,3),samples=11,
                 original_keys_ms=benchmark(partial(keys,False),11),
                 scoped_keys_ms=benchmark(partial(keys,True),11),
                 diagnostic_check_ms=benchmark(partial(warnings,states,probes),11))
    output=dict(baseline=start_hash,bindings=files(),reused=chosen,decisions=tables,
                original_result=live,regressions=probes,diagnostics=recovered,estimates=summary,
                live_scope="Historical verifier and read-only regression checks. No inference or ingestion.",
                clock="Measured original intervals. Retain the source, audit, coordination and close clocks, "
                      "including the observed fallback. Remove duplicate merge transports only. "
                      "Reschedule approved scoped rechecks with eight slots and measured launch gaps by rank.")
    return output,costs


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",action="store_true",help="write only replay results and local timing")
    args=parser.parse_args()
    result,costs=run()
    if args.record:
        (HERE/"results.json").write_text(encode(result))
        (HERE/"local.json").write_text(encode(costs))
    else:
        require(result==read(HERE/"results.json"),"saved replay drift")
    print("P01 verified. Retained 21 findings, 106 assisted checks, 68 installed hashes.")
    print("Local timings",costs)
    for name,m in result["estimates"].items():
        print(name,m["total_s"],"seconds,",m["rechecks"],"rechecks,",m["merge_slot_s"],"slot seconds")

