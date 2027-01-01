"""P03 saved-evidence regression. Run with Python 3.12 -B. No role or wiki writes."""
from collections import Counter
from copy import deepcopy
import heapq
from dataclasses import asdict, replace
from difflib import unified_diff
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import re
import statistics
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
B = HERE.parents[1] / "paypal-new-campaign-03"
M = B / "merge-review"
C = HERE / "control"
T = "wiki/concepts/paypal-apm.md"
PROFILE = "rules/psp/paypal-new-ingest.md"
HELPER = "scripts/paypal_topic_review.py"
OWNER = "wiki/sources/source-paypal-apm-przelewy24.md"
sys.path.insert(0, str(ROOT / "scripts"))
from paypal_topic_review import Change, Passage, TopicPlan, digest, eligibility_questions, rechecks
from paypal_merge_preflight import concept_questions
from paypal_ingest_review import fingerprint, review_key
from paypal_review_preparation import Capture, EvidencePairs
from braintree_merge_order import next_review, ReviewOrder
from validate_wiki import parse_frontmatter, split_frontmatter


def check(value, label):
    if not value:
        raise ValueError(label)


def read(p):
    return json.loads(p.read_bytes())


def encode(x):
    return json.dumps(x, ensure_ascii=False, indent=2) + "\n"


def save(name, data):
    (HERE/name).write_text(encode(data) if not isinstance(data,str) else data)


def pin(p):
    return sha256(p.read_bytes()).hexdigest()


def module(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def historical_log():
    # A concurrent provider prepended a log entry after this checkpoint.
    # Only use the complete original suffix under the installed digest.
    body = (ROOT/"wiki/log.md").read_bytes()
    head = b"# Wiki Log\n\n"
    anchor = b"## [2026-12-27] ingest | PayPal developer portal P03\n"
    check(body.startswith(head) and body.count(anchor)==1, "history boundary")
    restored = head+body[body.index(anchor):]
    expected = read(B/"promotion/plan.json")["paths"]["wiki/log.md"]["after"]
    check(sha256(restored).hexdigest()==expected,"historical log")
    return restored


def guard():
    check(pin(C/"pins.json")=="56cb04ee40035c97b0d0042718bfee61e855cc724bcfc02bebee0f5d86b77e89", "pins")
    frozen = read(C/"pins.json")
    tree = {str(p.relative_to(B)):pin(p) for p in B.rglob("*") if p.is_file()}
    check(len(tree)==frozen["count"]==2069 and digest(json.dumps(tree,sort_keys=True))==
          frozen["archive_sha256"], "P03 archive drift")
    check(pin(C/"paypal-apm.before.md")==frozen["topic"]==read(B/"baselines.json")[T], "old topic")
    check(pin(C/"paypal-new-ingest.before.md")==frozen["profile"]==
          read(B/"authorization.json")["controls"][PROFILE], "old policy")
    for name, pair in read(B/"promotion/plan.json")["paths"].items():
        if name=="wiki/log.md":
            historical_log()
        else:
            check(pin(ROOT/name)==pair["after"], name)
    for item in read(B/"evidence.json"):
        check(pin(ROOT/item["raw_path"])==item["sha256"], item["raw_path"])
    return {p:pin(ROOT/p) for p in (PROFILE,HELPER)}


def historical():
    """Use the original verifier and all 17 original controls in a read-only view."""
    old = module(B/"verify.py","original_p03")
    with tempfile.TemporaryDirectory() as tmp:
        view = Path(tmp)
        for name in ("raw","tracking","scripts","CLAUDE.md"):
            (view/name).symlink_to(ROOT/name)
        (view/"wiki").mkdir()
        for p in (ROOT/"wiki").iterdir():
            if p.name!="log.md":
                (view/"wiki"/p.name).symlink_to(p)
        (view/"wiki/log.md").write_bytes(historical_log())
        for name in read(B/"authorization.json")["controls"]:
            if name.startswith("rules/"):
                (view/name).parent.mkdir(parents=True,exist_ok=True)
                (view/name).symlink_to(C/"paypal-new-ingest.before.md" if name==PROFILE else ROOT/name)
        old.ROOT = view
        result = old.verify()
        check(result == read(B/"verification.json"), "original verification")
    measures = module(B/"metrics.py","original_p03_times").report()
    check(json.loads(encode(measures)) == read(B/"metrics.json"), "timing drift")
    return result,measures["P03"]


# A prospective, conservative assignment. Keep ambiguous banking and transfer
# families, not just the reporter. These declarations do not read any reviews.
BANK = ("online","blik","regional","banks","mobile")
P24 = Passage("### Other sources", "blik", BANK,
              "Legacy Polish redirect, named BLIK comparison and bank-linked eligibility",
              "source-paypal-apm-przelewy24")
PLAN = TopicPlan(T,tuple(sorted(read(B/"support.json"))),(
    P24,
    Passage("### BLIK (Poland)","blik",BANK,"BLIK integration, coverage and linked bank comparisons"),
    Passage("### Pay upon Invoice / Rechnungskauf mit Ratepay (Germany)","invoice",
            ("invoice","deferred"),"Invoice integration and deferred checkout"),
))
BASE = (C/"paypal-apm.before.md").read_text()
JOBS = read(B/"manifest.json")["jobs"]
EVENTS = [json.loads(s) for s in (B/"events.jsonl").read_text().splitlines()]
STARTS = [e for e in EVENTS if e["op"] in ("merge_start","merge_correction_start")]
ENDS = [e for e in EVENTS if e["op"] in ("merge_end","merge_correction_end")]
POLICY = {n:pin(ROOT/n) for n in (PROFILE,HELPER)}
ALL = set(PLAN.groups)


def reconstruct():
    approved = read(B/"jobs.json")["approved"]
    initial = read(B/"promotion/plan-initial.json")["paths"]
    original, rows = {}, {}
    for j in JOBS:
        receipt = read(ROOT/approved[j["job_id"]]["receipt"])
        original[j["source_target"]] = receipt["source_page"]
        rows[j["position"]] = receipt["suggestions"]["concepts"][0]["proposed_markdown"]
    patches = [read(B/"premerge-refinement.json")["proposals"]]
    patches.extend(read(B/"promotion"/("corrections-"+e["tag"]+".json")) for e in ENDS[:-1])
    check(len(patches)==3 and patches[-1]==read(B/"promotion/corrections.json"), "three passes")
    docs = []
    for i, patch in enumerate(patches):
        captions = dict(rows)
        for n, row in patch["captions"].items():
            check(captions[int(n)]==row["old"], n)
            captions[int(n)] = row["new"]
        current = dict(original)
        section = "### December 2026 payment method guides\n\n"+"\n".join(captions.values())+"\n\n### Other sources"
        current[T] = BASE.replace("## Sources\n","## Sources\n\n"+section+"\n",1)
        for name,pairs in patch["files"].items():
            for a,b in pairs:
                check(current[name].count(a)==1, (name,a))
                current[name] = current[name].replace(a,b,1)
        if i==0:
            check(all(digest(text)==initial[n]["after"] for n,text in current.items()), "initial hashes")
        if i==2:
            check(all(digest(text)==pin(ROOT/n) for n,text in current.items()), "installed files")
        docs.append(current)
    return docs


def order_book():
    book = []
    for event in ENDS:
        decisions = read(M/("pass-"+event["tag"]+".json"))
        check(digest(encode(decisions))[:12]==event["tag"],"pass tag")
        group = {}
        for record in decisions:
            folder = ROOT/record["folder"]
            order = read(folder/"input.json")
            check(pin(folder/"input.json")==record["input_sha256"] and
                  pin(folder/"answer.json")==record["sha256"],folder)
            group[record["target"]] = (order,read(folder/"answer.json"),record)
        check(len(decisions)==10 and set(group)==ALL, "incomplete pass")
        book.append(group)
    return book



# Reconstruct the original P03 checks. Validate against each historical scan hash.
signals={
 'failure and fulfillment':(r'All APMs use these|return to the merchant|payment completed inline',r'PAYMENT\.CAPTURE\.(?:DENIED|DECLINED|COMPLETED)|CHECKOUT\.ORDER\.DECLINED|(?:after|before|wait|only).{0,45}fulfill'),
 'voucher versus payment':(r'voucher|payment completed inline',r'voucher|pay.{0,22}days later|expire|retail location'),
 'BLIK actors and payment fields':(r'Poland/PLN only|BLIK \||email.*Bancontact|global merchants',r'full name|email|seller countries|onboard|PLN|chargeback|v6'),
 'Pay Upon Invoice terms and state':(r'Ratepay|PENDING_APPROVAL|FraudNet|notify_buyer|Digital/virtual|EUR min, 2,500',r'Risk check|PENDING_APPROVAL|[Ss]hip|[Ff]raud[Nn]et|14 days|30 days|notify_buyer|[Aa]pprov|NOT_ELIGIBLE|[Rr]eview|[Ee]ligibility'),
 'automatic completion and capture':(r'capture.only|auto.capture|Standard APM Webhooks',r'ORDER_COMPLETE_ON_PAYMENT_APPROVAL|ORDER_COMPLETION_IN_PROGRESS|automatic.{0,30}captur|do not call|don.t call|separate.{0,25}captur')
}

def historical_scans(topic, positions):
    data = {}
    for i in positions:
        j = JOBS[i-1]
        path = B/"conflict-scan"/f"{i:02}.json"
        prior = read(path)
        raw = {p:(ROOT/p).read_text() for p in (j["raw_path"],j["previous_path"]) if p}
        generic = concept_questions(T,topic,raw,prior["pins"]|{T:digest(topic)})
        def hits(text,pattern):
            return [n for n,s in enumerate(text.splitlines(),1) if re.search(pattern,s,re.I)]
        paired = []
        for label,(a,b) in signals.items():
            if label.startswith("BLIK") and j["family"]!="blik":
                continue
            if label.startswith("Pay Upon") and j["family"]!="pay-upon-invoice":
                continue
            left = hits(topic.split("## Sources\n")[0],a)
            right = hits(raw[j["raw_path"]],b)
            if left and right:
                paired.append(dict(topic=label,existing=left,incoming=right))
        data[i] = dict(original=pin(path),original_pairs=prior["questions"],
                       original_general=prior["generic"],refreshed=paired,general=generic)
    return data


def source_bundle():
    meta = parse_frontmatter(split_frontmatter((ROOT/OWNER).read_text())[0])
    files = [OWNER]+["raw/"+p for p in meta["raw_files"]]
    check(len(set(files))==4 and all(p.startswith("raw/paypal-apm-przelewy24") for p in files[1:]),
          "legacy evidence")
    result = {n:pin(ROOT/n) for n in files}
    authoritative = read(B/"promotion/corrections.json")["related"]["blik"]
    check(all(authoritative[n]==h for n,h in result.items()),"comparison evidence")
    return result


def portal_comparison():
    prior = B.with_name("paypal-new-campaign-02")
    owner = "https://developer.paypal.com/przelewy24"
    j, = [j for j in read(prior/"manifest.json")["jobs"] if j["canonical_url"]==owner]
    n = j["source_target"]
    pair = tuple(Capture(owner,j[x+"_path"],j[x+"_sha256"]) for x in ("previous","raw"))
    files = {n:read(prior/"promotion/plan.json")["paths"][n]["after"]}
    files.update({k.path:k.sha256 for k in pair})
    check(all(pin(ROOT/p)==h for p,h in files.items()),"portal comparison")
    a,b = pair
    left,right = [(ROOT/p.path).read_text() for p in pair]
    check(all(owner+".md" in s.splitlines()[0] for s in (left,right)), "URL mismatch")
    aligned = EvidencePairs(POLICY,{owner:pair}).render(a,b,left,right)
    separate = "".join("\n"+p.path+"\n"+"\n".join(f"{i}\t{line}" for i,line in
                       enumerate(s.splitlines(),1))+"\n" for p,s in zip(pair,(left,right)))
    body = min([separate,aligned] if aligned else [separate],key=lambda t:len(t.encode()))
    return files,"\n"+n+"\n"+(ROOT/n).read_text()+"\n"+body


def catalogs(i):
    pages = {}
    for file in ("wiki/paypal-index.md","wiki/companies/paypal.md"):
        text = (ROOT/file).read_text()
        if i == 0:
            for row in read(B/"promotion/corrections.json")["captions"].values():
                check(text.count(row["new"])==1, file)
                text = text.replace(row["new"],row["old"])
            check(digest(text)==read(B/"promotion/plan-initial.json")["paths"][file]["after"],file)
        pages[file] = text
    return pages


def make_checks(docs, i, inputs):
    legacy = source_bundle() | portal_comparison()[0]
    assembled = docs|catalogs(i)
    primary = {j["raw_path"]:j["raw_sha256"] for j in JOBS}
    # All captures and approved prior versions for evidence indexing. Include the
    # provider's table too. New locators in a packet refer only to supplied files.
    pins = {r["raw_path"]:r["sha256"] for r in read(B/"evidence.json")}
    pins.update({n:h for order in inputs.values() for n,h in order["related"].items()
                 if n.startswith("raw/")})
    pins.update({n:h for n,h in legacy.items() if n.startswith("raw/")})
    check(all(pins[n]==sha for n,sha in primary.items()),"primary hashes")
    full = {n:(ROOT/n).read_text() for n in pins}
    bundle = {**assembled, "prior/"+T:BASE}
    return eligibility_questions(bundle,full,pins|{n:digest(s) for n,s in bundle.items()})


def scoped_input(group, order, docs, scans, preflight):
    """Verify the full order, then derive the prospective, narrower dependency set."""
    topic = docs[T]
    current = digest(topic)
    check(order["target"]==T and order["group"]==group and
          order["baseline"]==digest(BASE) and order["scans"]==digest(encode(scans)),
          "scope or scan drift "+group)
    check(order["delta_sha256"]==digest("".join(unified_diff(
          BASE.splitlines(True),topic.splitlines(True),n=2))),"stale full diff")
    complete = dict(order)
    key = complete.pop("review_key")
    check(review_key(complete,{T:topic},scopes=[],policy=order["rules"])==key,"old review key")
    for block in ("related","sources","concepts","merged_files"):
        for n,h in order[block].items():
            check((digest(docs[n]) if n in docs else pin(ROOT/n))==h,n)

    # Pre-attach the old comparison and all three captures *before* any approval.
    # A later mechanical move from supplied to cited must not hide new bytes.
    legacy = source_bundle()
    portal, body = portal_comparison()
    check(not portal.keys() & order["related"].keys(),"unexpected prior comparison")
    evidence = order["related"]|legacy|portal
    check(all(order["related"][p]==h for p,h in order["supplementary"].items()), "evidence subset")
    dep = []
    for edge in order["citations"]:
        edge = dict(edge)
        if edge["origin"]==T:
            check(edge["origin_sha256"]==current,"origin")
            edge["origin_sha256"]="bound by topic projection"
            line = topic.splitlines()[edge["line"]-1]
            if edge["owner"]==OWNER and line.startswith("- [["+P24.source+"]]"):
                check(not edge["anchor"] and edge["evidence"]==legacy,"legacy evidence edge")
                if group not in P24.readers:
                    continue
        dep.append(edge)
    for row in scans.values():
        for flag in row["general"]:
            check(flag["target"]==T and flag["baseline"]==current,"scan origin")
            flag["baseline"]="bound by topic projection"
    # Unknown order fields stay in scope. Only replace verified topic-derived
    # digests, and retain the hashes of all other documents and ordered evidence.
    for k in ("staged","delta_sha256","scans","citations","related","supplementary"):
        complete.pop(k)
    for k in ("merged_files","concepts"):
        check(complete[k][T]==current,k)
        complete[k]={p:s for p,s in complete[k].items() if p!=T}
    questions = []
    for q in preflight["questions"]:
        if q["target"] not in (T,"prior/"+T) and q["target"] not in order["sources"]:
            continue
        if q["target"]==T:
            if group not in P24.readers and topic.splitlines()[q["line"]-1].startswith("- [["+P24.source+"]]"):
                continue
            q=dict(q,page="bound by topic projection")
        questions.append(q)
    checks = dict(legacy=fingerprint(scans),questions=questions,
                  evidence={p:r for p,r in preflight["comparisons"].items() if p in evidence})
    ctx = dict(rules=POLICY,role=order["role"],baseline=order["baseline"],receipts=order["receipts"],
               evidence=evidence,sources=order["sources"],routes=order["rows_sha256"],checks=checks,
               feedback=order["feedback"],other=complete,citations=dep)
    scope_key = PLAN.key(topic,group,ctx)
    message = dict(plan=asdict(PLAN),group=group,policy=POLICY,key=scope_key,topic=current,
                   task="Confirm scope explicitly. Check every flag and all other claims. Preserve all material reports.",
                   checks=checks,legacy_evidence=legacy,portal_evidence=portal)
    appendix = "\n"+encode(message)+body
    for p in sorted(legacy.keys()-order["related"].keys()):
        s = (ROOT/p).read_text()
        if p.startswith("raw/"):
            s = "\n".join(f"{k}\t{x}" for k,x in enumerate(s.splitlines(),1))
        appendix+="\n"+p+"\n"+s+"\n"
    return ctx,dict(key=scope_key,extra_bytes=len(appendix.encode()),appendix=digest(appendix),
                    complete_order=key,legacy_questions=len(questions),checked=digest(encode(checks)))


def decision_keys(docs, contexts, book, i, *, prospective):
    selected = {}
    for g,(order,ans,record) in book[i].items():
        if ans["verdict"]!="approved" or ans["required_changes"]:
            continue
        if prospective or ans["scope_confirmed"]:
            selected[g] = PLAN.key(docs[i][T],g,contexts[i][g])
    return selected


def evaluate(docs, book, saved=None):
    contexts, orders, checks = [],[],[]
    for i,groups in enumerate(book):
        inp = {g:a[0] for g,a in groups.items()}
        scan = make_checks(docs[i],i,inp)
        checks.append(scan)
        ctx, sizes = {}, {}
        for g,x in inp.items():
            flags = (deepcopy(saved[i][g]) if saved else historical_scans(docs[i][T],x["direct"]))
            ctx[g],sizes[g] = scoped_input(g,x,docs[i],flags,scan)
        contexts.append(ctx)
        orders.append(sizes)

    changes = {}
    for i in range(2):
        def state(k):
            return PLAN.split(docs[k][T])[1]
        if i:
            check([p for p,body in state(i).items() if body!=state(i+1)[p]]==[P24],"different edit")
            old,new = state(i)[P24],state(i+1)[P24]
            check("same restrictions as other bank redirect APMs" in old and
                  "EUR support distinguishes" in new and "same restrictions" not in new,
                  "unreviewed scope change")
            changes[P24] = Change(digest(old),digest(new),
                "Only the legacy Poland caption changed. Keep the owner, explicit comparison,"
                " PayU and Verkkopankki, bank and ambiguous mobile/transfer readers. Other"
                " methods use cash vouchers, wallets, prepaid, invoices or deferred payments.",BANK)
        pending = {g for g,(_,a,_) in book[i].items() if a["required_changes"]}
        for prospective in (False,True):
            confirmed = decision_keys(docs,contexts,book,i,prospective=prospective)
            required = rechecks(PLAN,docs[i][T],docs[i+1][T],contexts[i],contexts[i+1],
                                confirmed,changes,pending)
            if not prospective:
                check(required==ALL and not confirmed,"retrospective consent")
                continue
            check(required == (ALL if i==0 else set(BANK)), (i,required))
            for group,meta in orders[i+1].items():
                meta["projected_recheck"] = group in required
    return contexts,orders,checks


def early_check(docs,checks):
    prior = "prior/"+T
    hits = []
    for i,doc in enumerate(docs):
        match = []
        for q in checks[i]["questions"]:
            if q["target"] not in (prior,T):
                continue
            line = (doc[T] if q["target"]==T else BASE).splitlines()[q["line"]-1]
            if line.startswith("- [["+P24.source+"]]") and q["check"]=="shared restrictions":
                match.append(q)
        check([q["target"] for q in match]==([T,prior] if i<2 else [prior]), "late question drift")
        hits.append(match)
    direct = [JOBS[k-1]["raw_path"] for k in (64,79)]
    contrasts = {}
    for path in direct+["raw/paypal-new/przelewy24-2026-12-26.md","raw/paypal-new/payment-methods-2026-12-26.md"]:
        body = (ROOT/path).read_text().splitlines()
        signal = checks[0]["comparisons"][path]
        matches = [[n,h] for n,h in signal["lines"] if digest(body[n-1])==h and
                   (("przelewy24-" in path and "merchants globally" in body[n-1]) or
                    ("payment-methods-" in path and "Verkkopankki" in body[n-1]) or
                    (path in direct and "Seller countries" in body[n-1] and "33 countries" in body[n-1]))]
        check(matches, path)
        contrasts[path] = dict(sha256=signal["sha256"],lines=matches)
    line, = [x["line"] for x in hits[0] if x["target"]==prior]
    old_checks = [read(p) for p in (B/"conflict-scan").glob("*.json")]
    check(len(old_checks)==84 and not any(
        line in [k for k,h in q["statements"]] for entry in old_checks for q in entry["generic"]
    ) and not any(line in q["existing"] for entry in old_checks for q in entry["questions"]),
          "legacy preflight already checked this caption")
    return dict(caption=hits,contrast=contrasts,original_late_owner="online",
                counts=[Counter(q["target"] for q in scan["questions"]) for scan in checks],
                baseline_caption_excluded=True)


def controls(docs,contexts,book):
    old,new = docs[1][T],docs[2][T]
    before,after = [PLAN.split(s)[1][P24] for s in (old,new)]
    change = Change(digest(before),digest(after),"bank eligibility comparison",BANK)
    valid = decision_keys(docs,contexts,book,1,prospective=True)
    def select(**extra):
        params = dict(plan=PLAN,old=old,new=new,previous=contexts[1],current=contexts[2],
                      confirmed=valid,changes={P24:change},pending={"online"})
        return rechecks(**(params|extra))
    cases = {}
    def verify(label, actual, expected=ALL):
        check(actual==expected, label)
        cases[label]=sorted(actual)
    verify("only declared comparison changes",select(),set(BANK))
    verify("unconfirmed scopes",select(confirmed={}))
    verify("pending reader",select(pending={"online","voucher"}),set(BANK)|{"voucher"})
    verify("missing change assessment",select(changes={}))
    verify("stale diff", select(changes={P24:replace(change,after="stale")}))
    verify("added dependent",select(changes={P24:replace(change,readers=BANK+("invoice",))}),set(BANK)|{"invoice"})
    verify("owner omitted",select(changes={P24:replace(change,readers=("online",))}))
    for field in ("evidence","role","rules","checks","routes","sources","receipts","feedback"):
        other = contexts[2]|{"invoice":contexts[2]["invoice"]|{field:"changed"}}
        verify(field+" drift", select(current=other),set(BANK)|{"invoice"})
    for name,token in [("privacy","Inform buyers that PayPal processes"),("fulfillment","Check the method guide for capture confirmation before fulfillment."),
                       ("warning","> [!warning]"),("anchor","## Standard APM Webhooks")]:
        check(token in new,token)
        verify(name+" change",select(new=new.replace(token,token+" altered",1)))
    for name,bad in [("ambiguous",new+after),("missing",new.replace(after,""))]:
        try:
            select(new=bad)
        except ValueError:
            cases[name+" anchor"]="blocked"
        else:
            raise ValueError(name)
    return cases


# Labelled regression fixtures only. Neither the preflight nor the scope plan
# consumes this mapping. Each entry selects an exact reversible edit in the
# immutable coordinator patch. Preserve duplicate reports and joint edits.
CASES = {
    "banks": [(8,), (5,), ("s41",)],
    "blik": [(10,), (12,13,14,15,18,19,20), (16,17), (8,), (5,)],
    "cross-border": [(5,)],
    "deferred": [(7,), (5,), ("s24",), ("s72",)],
    "invoice": [(6,), (21,"vat"), (24,), ("legal",), ("invoice",), ("deadline",)],
    "online": [(27,)],
    "regional": [("c15",), (7,), (8,)],
    "voucher": [(7,), ("s6",), ("c53",), (9,)],
}


def fixture(edit, patch, path):
    if isinstance(edit,int):
        old,new = patch["files"][T][edit]
        if edit==15:
            prefix = "- Austria/EUR only, 1 EUR minimum\n"
            return prefix+old,prefix+new
        if edit==8:  # deleted parenthetical, retain the unique neighboring field
            field = "`experience_context` inside `payment_source.ideal`"
            return field+old,field
        return old,new
    if edit.startswith("s"):
        check(JOBS[int(edit[1:])-1]["source_target"]==path,edit)
        return patch["files"][path][0]
    if edit.startswith("c"):
        row = patch["captions"][edit[1:]]
        return row["old"],row["new"]
    if edit in ("vat","deadline"):
        old,new = patch["files"][T][26]
        idx = 0 if edit=="vat" else -1
        return old.split(", ")[idx],new.split(", ")[idx]
    old,new = patch["files"][T][25]
    if edit=="legal":
        return "Integrate the FraudNet JS library and PUI Legal Component for `PHYSICAL_GOODS`.", \
               new[2:new.index(" The successful")]
    check(edit=="invoice",edit)
    return old[old.index("The response status"):],new[new.index("The successful"):new.index(" See also")]


def regressions(docs, book, contexts):
    patch = read(B/"promotion/corrections.json")
    final = docs[-1]
    approved = decision_keys(docs,contexts,book,2,prospective=True)
    check(set(approved)==ALL,"incomplete final decisions")
    archived = read(M/"reconciliation.json")["reports"]
    examples = []
    for report in archived:
        g = report["reporter"]
        proposal = report["proposal"]
        issue = report["request"]
        index = int(Path(proposal).stem.split("-")[-1])-1
        number = next(i for i,groups in enumerate(book) if
                      Path(groups[g][2]["folder"]).name==proposal.split("-")[-2])
        order,answer,record = book[number][g]
        path = report["target"]
        material = docs[number][path]
        anchors = read(B/"prepared"/proposal)["anchors"]
        check(number<2 and answer["required_changes"][index]==issue and
              digest(material)==report["before"] and digest(final[path])==report["after"]
              and report["disposition"] and record["sha256"]==read(B/"proposals"/proposal)["review"]["sha256"]
              and set(issue["positions"]) <= set(order["direct"]),proposal)
        check(anchors and all(a["in_bounds"] and a["sha256"]==order["related"][n]
                              for n,points in anchors.items() for a in points),proposal)
        check(book[-1][g][2]["sha256"]==report["cleared_by"][g] and
              any(issue in a["required_changes"] for a in book[-1][g][0]["feedback"]),proposal)
        # Restore just the reported assertion on the approved copy. Split the two
        # distinct invoice defects sharing a paragraph and the two caption errors.
        test = final[path]
        locations = []
        for edit in CASES[g][index]:
            old,new = fixture(edit,patch,path)
            check(old and new and old in material and test.count(new)==1 and old not in final[path],
                  (proposal,edit,old[:40],test.count(new)))
            test = test.replace(new,old,1)
            locations.append(dict(old=old,new=new,line=material[:material.index(old)].count("\n")+1))
        check(digest(test)!=digest(final[path]),proposal)
        changes = {}
        after = dict(contexts[2])
        if path==T:
            mutant = test
            # Use the declared scope even for a reversal. Give it no pending
            # reporter hint and no change to feedback, scans or evidence.
            left,right = [PLAN.split(page)[1] for page in (final[T],mutant)]
            for p in PLAN.passages:
                if left[p]!=right[p]:
                    changes[p]=Change(digest(left[p]),digest(right[p]),"reverse regression",p.readers)
        else:
            mutant = final[T]
            for reader,ctx in contexts[2].items():
                for field in ("sources","evidence"):
                    if path in ctx[field]:
                        after[reader]=after[reader]|{field:ctx[field]|{path:digest(test)}}
        required = rechecks(PLAN,final[T],mutant,contexts[2],after,approved,changes,set())
        check(g in required and all(k in report["cleared_by"] for k in required),proposal)
        if CASES[g][index][0] in (5,6,7):
            check(required==ALL,"shared guidance bypass")
        if number==1:
            check({64,79}<=set(issue["positions"]) and required==set(BANK), "late eligibility lost")
        # Credit an early prompt only on a direct, issue-specific comparison.
        # The broad pattern alone is never credited as detecting a semantic error.
        flagged = []
        if (g,index) in {("blik",1),("online",0),("voucher",2)}:
            flagtype = "buyer versus seller" if g=="voucher" else "shared restrictions"
            original = docs[0][T]
            seed = {JOBS[pos-1]["raw_path"]:(ROOT/JOBS[pos-1]["raw_path"]).read_text()
                    for pos in issue["positions"]}
            flags = eligibility_questions({T:original},seed,{n:digest(s) for n,s in (seed|{T:original}).items()})
            flagged = [q["line"] for q in flags["questions"] if q["check"]==flagtype and
                       any(x["old"] in original.splitlines()[q["line"]-1] for x in locations)]
            check(flagged and flags["comparisons"], "eligibility control "+proposal)
        examples.append(dict(proposal=proposal,reviewer=g,pass_number=number+1,original=record["sha256"],
                             target=path,old_hash=report["before"],reverted_hash=digest(test),
                             verified_hash=report["after"],original_evidence=anchors,
                             confirmed_by=report["cleared_by"][g],reopened=sorted(required),
                             initial_eligibility_lines=flagged,locations=locations,
                             resolution=report["disposition"]))
    check(len(set(x["proposal"] for x in examples))==len(examples)==27 and
          Counter(x["pass_number"] for x in examples)=={1:26,2:1},"report coverage")
    return examples


def slots(records):
    """Union of occupied intervals, and the integral of occupied slots."""
    occupied = end = slot_seconds = 0
    for start,stop in sorted(records):
        occupied += max(0,stop-max(end,start))
        end = max(end,stop)
        slot_seconds += stop-start
    return occupied,slot_seconds


def schedule(i, orders, active, augmented=True):
    """Preserve each launch lag by admission rank and service by order, including cleanup."""
    start, finish = STARTS[i]["time"],ENDS[i]["time"]
    records = [r for r in read(M/"schedule.json")["admissions"] if start<=r["admitted"]<=finish]
    by_group = {r["target"]:r for r in records}
    reduced = [e for e in EVENTS if e["op"]=="fallback" and e["time"]<start]
    check(reduced and all(e["limit"]==8 for e in reduced), "fallback")
    def lease(heap):
        return heapq.heappop(heap) if len(heap)==8 else start
    heap = []
    last = start
    lags = []
    for r in records:
        lags.append(r["dispatched"]-max(last,lease(heap)))
        heapq.heappush(heap,r["released"])
        last = r["dispatched"]
    check(min(lags)>=0 and len(by_group)==10,"lease")
    ready = []
    for g in sorted(active):
        r = by_group[g]
        size = r["size"]+(orders[g]["extra_bytes"] if augmented else 0)
        # Saved digest plus supplement ID for simulation only. No live order is built.
        ident = fingerprint([r["digest"],orders[g]["appendix"]]) if augmented else r["digest"]
        ready.append(ReviewOrder(g,min(read(B/r["order"]/"input.json")["direct"]),size,ident))
    queued, timeline, intervals = [],[],[]
    last = start
    while ready:
        order = next_review(ready)
        ready.remove(order)
        at = max(last,lease(queued))+lags[len(timeline)]
        r = by_group[order.target]
        dispatched = [e for e in EVENTS if e.get("order")==r["order"] and e["op"]=="dispatch"]
        released = [e for e in EVENTS if e.get("order")==r["order"] and e["op"]=="release"]
        for a,b in zip(dispatched,released,strict=True):
            # Keep the retry wait in this order's slot reservation. Exclude
            # the gap between calls from actual occupied time.
            intervals.append((at-start+(a["time"]-r["dispatched"]),at-start+(b["time"]-r["dispatched"])))
        until = at+(r["released"]-r["dispatched"])
        decision = until+(r["decision"]-r["released"])
        heapq.heappush(queued,until)
        last = at
        timeline.append(dict(group=order.target,bytes=order.byte_count,order=order.prompt_sha256,
                             start=at-start,release=until-start,decision=decision-start,
                             transports=len(dispatched)))
    if not timeline:
        return dict(elapsed=0,slot_seconds=0,idle=0,bytes=0,admissions=[])
    end = max(t["decision"] for t in timeline)+finish-max(r["decision"] for r in records)
    active_s,busy = slots(intervals)
    if not augmented:
        check(abs(end-(finish-start))<.001 and all(
            abs(row["start"]-(r["dispatched"]-start))<.001 and row["group"]==r["target"]
            for row,r in zip(timeline,records,strict=True)),"schedule calibration")
    return dict(elapsed=round(end,6),slot_seconds=round(busy,6),idle=round(end-active_s,6),
                bytes=sum(r["bytes"] for r in timeline),admissions=timeline)


def timings(orders,actual,measured):
    cases = dict(live=[ALL,ALL,ALL],unconfirmed=[ALL,ALL,ALL],
                 scoped=[ALL,ALL,{g for g,m in orders[2].items() if m["projected_recheck"]}],
                 early_resolution=[ALL,ALL,set()])
    schedules, rows = {},{}
    for label,scopes in cases.items():
        extra = 0 if label=="live" else measured
        passes = [schedule(i,orders[i],groups,label!="live") for i,groups in enumerate(scopes)]
        schedules[label]=passes
        def total(key):
            return sum(p[key] for p in passes)
        first = schedules["live"]
        change = total("elapsed")-sum(p["elapsed"] for p in first)+extra
        idle_delta = total("idle")-sum(p["idle"] for p in first)+extra
        install = actual["through_install_s"]+change
        idle = actual["before_install_idle_s"]+idle_delta
        rows[label]=dict(orders=sum(len(x["admissions"]) for x in passes),
                         transports=sum(r["transports"] for x in passes for r in x["admissions"]),
                         bytes=total("bytes"),occupied_review_s=round(total("slot_seconds"),3),
                         last_review_s=round(passes[2]["elapsed"],3),
                         merge_s=round(actual["merge_through_install_s"]+change,3),
                         installation_s=round(install,3),guides_per_min=round(84*60/install,4),
                         no_role_active_s=round(idle,3),no_role_per_guide=round(idle/84,4),
                         idle_during_merge_s=round(actual["merge_idle_s"]+idle_delta,3),
                         through_close_s=round(actual["seconds"]+change,3),
                         delta_s=round(change,3),throughput_pct=round(100*(actual["through_install_s"]/install-1),3))
    check(rows["live"]["bytes"]==actual["merge_review_bytes"] and
          rows["live"]["orders"]==30 and rows["scoped"]["orders"]==25, "coverage")
    return rows, schedules


def run():
    started = time.perf_counter()
    check(guard()==POLICY,"active policy")
    verification,actual = historical()
    docs,book = reconstruct(),order_book()
    saved = [{g:historical_scans(doc[T],x[0]["direct"]) for g,x in groups.items()}
             for doc,groups in zip(docs,book,strict=True)]
    setup = time.perf_counter()-started
    durations = []
    stable = None
    for iteration in range(5):
        when = time.perf_counter()
        contexts,orders,scans = evaluate(docs,book,saved)
        durations.append(time.perf_counter()-when)
        result = fingerprint([orders,scans])
        check(stable is None or stable==result, "unstable replay")
        stable = result
    now = time.perf_counter()
    preflight = early_check(docs,scans)
    negative = controls(docs,contexts,book)
    issues = regressions(docs,book,contexts)
    regression_s = time.perf_counter()-now
    elapsed = statistics.median(durations)
    rows,schedules = timings(orders,actual,elapsed)
    for r in issues:
        p = r["pass_number"]-1
        for pass_id in (p,p+1):
            check(r["reviewer"] in {v["group"] for v in schedules["scoped"][pass_id]["admissions"]},
                  "lost original reviewer "+r["proposal"])
        g = r["reviewer"]
        followup,answer,record = book[p+1][g]
        report = read(B/"proposals"/r["proposal"])["request"]
        check(any(report in prior["required_changes"] for prior in followup["feedback"]) and
              answer["verdict"]=="approved" and not answer["required_changes"],
              "unresolved report "+r["proposal"])
        r["first_approval_after_fix"] = record["sha256"]
        r["conditional_carry"] = not orders[2][g]["projected_recheck"]
        if r["conditional_carry"]:
            check(p==0 and orders[1][g]["key"]==orders[2][g]["key"] and
                  g not in P24.readers,"unverified carry")
    check(guard()==POLICY, "drift during replay")
    result = dict(original=verification,live=actual["windows"]["through_install"]["seconds"],
                  original_profile=pin(C/"paypal-new-ingest.before.md"),policy=POLICY,script=pin(Path(__file__)),
                  reports=len(issues),eligibility_questions=sum(bool(i["initial_eligibility_lines"]) for i in issues),
                  retained_by_review=sum(not i["initial_eligibility_lines"] for i in issues),
                  scenarios=rows,negative_controls=negative)
    save("local.json",dict(setup_s=round(setup,6),incremental_runs_s=durations,median_s=elapsed,
                           regressions_s=regression_s,stable=stable))
    save("cases.json",issues)
    save("preflight.json",preflight)
    save("orders.json",dict(plan=asdict(PLAN),orders=orders))
    save("schedule.json",schedules)
    save("results.json",result)
    print(encode(rows))


if __name__=="__main__":
    run()

