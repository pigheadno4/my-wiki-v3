"""Replay P04 offline with the archived decisions. No live orders or wiki writes."""
from dataclasses import replace
import hashlib
import json
from pathlib import Path
from statistics import median
import sys
import tempfile
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
B = HERE.parents[1] / "paypal-new-campaign-04"
MR = B / "merge-review"
CONTROL = HERE / "control"
sys.path[:0] = [str(B), str(ROOT/"scripts")]
sys.dont_write_bytecode = True
from paypal_claim_review import (Claim, Assignment, prepare_claims, reconcile_claims,
                                 check_resolution)
from paypal_ingest_review import digest, fingerprint, require
from paypal_query_evidence import Guide, linked_guides
from paypal_review_preparation import correction, CorrectionQueue
import verify
import verify_scopes
import metrics


def read(p):
    return json.loads(p.read_bytes())


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def save(name, data):
    (HERE/name).write_text(data if isinstance(data,str) else encode(data))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def log_at_install():
    # New campaigns prepend entries. Recover the exact P04 suffix only if
    # the resulting file reproduces the original installation digest.
    log = (ROOT/"wiki/log.md").read_bytes()
    title = b"## [2026-12-27] ingest | PayPal developer portal P04\n"
    require(log.count(title)==1,"ambiguous P04 heading")
    pinned = log[:log.index(b"## [")] + log[log.index(title):]
    require(hashlib.sha256(pinned).hexdigest()==read(B/"promotion/plan.json")["paths"]["wiki/log.md"]["after"],
            "P04 log drift")
    return pinned


def guard():
    require(sha(CONTROL/"pins.json") == "a89b9c9be52f744dd133e7a7af230c5f59d1f06add4f20ac38d4a744e75931fb",
            "control manifest")
    pins = read(CONTROL/"pins.json")
    tree = {str(p.relative_to(B)):sha(p) for p in B.rglob("*") if p.is_file()}
    require(len(tree) == pins["count"] and digest(json.dumps(tree,sort_keys=True)) == pins["archive_sha256"],
            "P04 changed")
    old = read(B/"authorization.json")["controls"]
    for n, value in pins["controls"].items():
        require(value == old[n] == sha(CONTROL/(Path(n).stem+".before.md")), n)
    for n, item in read(B/"promotion/plan.json")["paths"].items():
        if n=="wiki/log.md":
            log_at_install()
        else:
            require(sha(ROOT/n) == item["after"], n)
    return {n:sha(ROOT/n) for n in [*pins["controls"],"scripts/paypal_claim_review.py",
                                    "scripts/paypal_query_evidence.py"]}


def verify_control():
    """Route the original verifier to its original policy files in a private view."""
    with tempfile.TemporaryDirectory() as tmp:
        view = Path(tmp)
        for path in ("raw","tracking","scripts","CLAUDE.md"):
            (view/path).symlink_to(ROOT/path)
        (view/"wiki").mkdir()
        (view/"wiki/log.md").write_bytes(log_at_install())
        for entry in (ROOT/"wiki").iterdir():
            if entry.name!="log.md":
                (view/"wiki"/entry.name).symlink_to(entry)
        replaced = read(CONTROL/"pins.json")["controls"]
        for name in read(B/"authorization.json")["controls"]:
            if name.startswith("rules/"):
                (view/name).parent.mkdir(parents=True, exist_ok=True)
                (view/name).symlink_to(CONTROL/(Path(name).stem+".before.md") if name in replaced else ROOT/name)
        verify.ROOT = view
        try:
            result = verify.verify()
        finally:
            verify.ROOT = ROOT
        require(result == read(B/"verification.json"), "original verifier")
    require(verify_scopes.verify() == read(MR/"scope-verification.json"), "scope transfer")
    actual = metrics.report()
    require(json.loads(encode(actual)) == read(B/"metrics.json"), "live timing")
    return result, actual["P04"]


def events():
    return sorted((json.loads(x) for x in (B/"events.jsonl").read_text().splitlines()),
                  key=lambda x:x["time"])


def documents(jobs, passes, patches):
    approved = read(B/"jobs.json")["approved"]
    originals = {j["source_target"]:read(ROOT/approved[j["job_id"]]["receipt"])["source_page"]
                 for j in jobs}
    topics = read(B/"promotion/plan.json")["groups"]
    result = []
    for i, table in enumerate(passes):
        docs = dict(originals)
        for n in topics:
            pin, = {o["concepts"][n] for r,o in table.values() if n in o["concepts"]}
            topic = read(MR/"topic-versions"/(pin+".json"))
            require(topic["path"]==n and digest(topic["body"])==pin, n)
            docs[n] = topic["body"]
        for n, edits in patches[i]["files"].items():
            if n in originals:
                for old, new in edits:
                    require(docs[n].count(old)==1, n)
                    docs[n] = docs[n].replace(old,new,1)
        for r, order in table.values():
            for p, pin in {**order["merged_files"],**order["sources"],**order["concepts"],**order["related"]}.items():
                require((digest(docs[p]) if p in docs else sha(ROOT/p)) == pin, p)
        if i != 1:
            plan = read(B/"promotion"/("plan-initial.json" if i==0 else "plan.json"))["paths"]
            require(all(digest(body)==plan[n]["after"] for n,body in docs.items()),"source reconstruction")
        result.append(docs)
    return result


def history():
    ends = [e for e in events() if e["op"] in ("merge_end","merge_correction_end")]
    passes, boards = [], []
    for e in ends:
        records = read(MR/("pass-"+e["tag"]+".json"))
        table = {}
        for record in records:
            folder = ROOT/record["folder"]
            require(sha(folder/"input.json")==record["input_sha256"] and sha(folder/"answer.json")==record["sha256"],
                    "stale review")
            table[record["target"]] = record, read(folder/"input.json")
        passes.append(table)
        boards.append(read(MR/("board-"+e["tag"]+".json")))
    patches = [read(B/"proposals/premerge.json")["proposals"]]
    patches += [read(B/"promotion"/("corrections-"+e["tag"]+".json")) for e in ends[:-1]]
    require(len(passes)==3 and patches[-1]==read(B/"promotion/corrections.json"), "pass count")
    return passes, boards, patches


# Coordinator decisions based on original report language, supporting evidence
# and pre-edit lines. No patch positions or outcome grades participate in grouping.
SHARED = (
    ("payouts", (50,), "India and Mexico", "December merchant send origin versus destination",
     ("payouts-api",1,""), ("payouts-channels",1,"")),
    ("payouts", (54,), "Currency conversion", "December Caribbean and Latin American payout destinations, local exclusion versus USD exclusivity",
     ("payouts-api",4,""), ("payouts-channels",2,"")),
    ("payouts", (22,80,81), "US Venmo payouts", "December API recipient identifiers, mobile notification and wallet spelling",
     ("payouts-api",2,""), ("payouts-channels",4,"Preserve the Web and DropZone restrictions and correct the position 56 caption.")),
    ("vault", (151,), "Venmo without purchase", "Merchant eligibility in historical versus December guides",
     ("vault-platform",1,"Also qualify the off-session matrix."), ("vault-purchase",3,"")),
    ("vault", (176,224), "Android vault on purchase", "December purchase flows, applicability of token creation webhooks",
     ("vault-platform",3,""), ("vault-purchase",4,"")),
)


def collect(table, board, docs):
    groups, index = {}, {}
    for group, (record, order) in table.items():
        folder = ROOT/record["folder"]
        answer = read(folder/"answer.json")
        require(answer["verdict"] == record["verdict"] and board["keys"][group] == record["input_sha256"],group)
        entries = groups[group] = []
        for k, request in enumerate(answer["required_changes"],1):
            name = f"{group}-{folder.name}-{k}.json"
            target = request["target"]
            proposal, prep = (read(B/sub/name) for sub in ("proposals","prepared"))
            require(proposal["request"] == request and proposal["order_pin"] == record["input_sha256"]
                    and proposal["review"]["sha256"] == record["sha256"], name)
            readers = sorted(g for g, (_, other) in table.items()
                             if any(target in other[key] for key in ("concepts","sources","related")))
            supplied = order["concepts"] | order["sources"] | order["related"]
            item = correction(proposal, docs[target], supplied, readers)
            require(all(prep[key] == v for key,v in item.items()) and prep["proposal"] == name
                    and board["proposals"][item["report"]] == name, "prepared "+name)
            index[group,k] = prep
            entries.append(prep)
        require(fingerprint(entries)==board["receipts"][group], "receipt "+group)
    require(set(board["proposals"])=={x["report"] for x in index.values()}, "proposals")
    return groups, index


def assess(index, docs):
    assignments = {}
    for topic, lines, subject, scope, *members in SHARED:
        path = "wiki/concepts/paypal-"+topic+".md"
        claim = Claim.locate(path, docs[path], subject, scope, lines)
        for g, k, extra in members:
            item = index[g,k]
            require(item["target"]==path and item["report"] not in assignments, "match "+g)
            assignments[item["report"]] = Assignment(claim, subject+" — "+scope, extra)
    return assignments


def process(groups, saved, table, docs, assignments=None):
    queue = CorrectionQueue(saved["keys"])
    current, seen, provisional, revisions = {}, [], {}, []
    for group, entries in groups.items():
        record, order = table[group]
        queue.receive(group, record["input_sha256"], record["verdict"], entries)
        current.update({r["target"]:digest(docs[r["target"]]) for r in entries})
        if entries and assignments is not None:
            seen.extend(entries)
            latest = prepare_claims(seen, docs, assignments)
            for key, unit in latest.items():
                if key not in provisional or provisional[key]["revision"] != unit["revision"]:
                    revisions.append(dict(group=group, key=key, revision=unit["revision"],
                                          supersedes=provisional.get(key,{}).get("revision")))
            provisional = latest
    board = queue.reconcile(saved["keys"], current, saved["receipts"])
    require(set(board) == set(saved["work"]) and all(
        page == {k:v for k,v in saved["work"][n].items() if k!="proposals"} for n,page in board.items()),
        "original board")
    if assignments is not None:
        return reconcile_claims(board,seen,docs,assignments,provisional), revisions
    return board


# Independent, hand-checked defect fixtures. For each report in the original
# response, omit these zero-based target edits from the cumulative correction.
# A repeated index across reporters is intentional. Never use these for grouping.
RESTORE = [
    {"agentic-commerce":[(0,)],
     "android-sdk":[(0,1),(0,),(0,1),(0,1,2),(0,),(2,3,4)],
     "commerce-cart":[(0,),(1,),(0,),(0,)],
     "expanded-checkout":[(0,1),(2,)],
     "ios-sdk":[(0,)]*7,
     "pay-later":[(0,),(1,2),(3,),(0,1),(1,),(0,1)],
     "payouts-api":[(0,),(3,5,6),(0,),(1,)],
     "payouts-channels":[(0,),(1,),(0,),(3,4,5,6,"caption56"),(0,),(2,),(0,),(7,8)],
     "subscriptions":[(0,),(0,1),(2,),(3,4),(5,)],
     "vault-platform":[(0,6),(1,2),(3,4),(5,),(0,)],
     "vault-purchase":[(10,11),(7,8,9),(0,),(3,4)],
     "web-sdk":[(0,)]},
    {"agentic-commerce":[(1,)],"android-sdk":[(0,),(0,),(1,),(5,6),(3,)],
     "pay-later":[(4,)],"payouts-channels":[(0,),(1,)],"subscriptions":[(6,),(7,),(8,)]},
    {},
]


def edits(n, prior, later):
    orig = prior["files"].get(n,[])
    full = later["files"][n]
    require(orig == full[:len(orig)], "not cumulative "+n)
    changes = dict(enumerate(full[len(orig):],len(orig)))
    if n == "wiki/concepts/paypal-payouts.md" and "56" not in prior["captions"]:
        row = later["captions"]["56"]
        changes["caption56"] = row["old"], row["new"]
    return changes


def apply_edits(text, changes, omit):
    require(set(omit) <= set(changes), f"fixture {omit} vs {list(changes)}")
    for index, (old, new) in changes.items():
        if index not in omit:
            require(text.count(old) == 1, "ambiguous edit "+old[:100])
            text = text.replace(old,new,1)
    return text


def reopened(table, docs, partitions, n, mutant):
    """Give each next-pass scope its strongest possible prior confirmation.

    This isolates the edit from historical pending status. No pending reports,
    discretionary scope exceptions or reviewer verdicts drive this selection.
    """
    from paypal_topic_review import TopicPlan, Passage, rechecks
    required = set()
    expected = {g for g, (r,o) in table.items() if any(n in o[k] for k in ("sources","concepts","related"))}
    for primary in {partitions[g]["primary"] for g in expected}:
        part = next(p["plan"] for p in partitions.values() if p["primary"] == primary)
        plan = TopicPlan(primary, tuple(part["groups"]),
                         tuple(Passage(**dict(row,readers=tuple(row["readers"]))) for row in part["passages"]))
        deps = {g:table[g][1]["dependencies"] for g in plan.groups}
        keys = {g:plan.key(docs[primary],g,deps[g]) for g in plan.groups}
        require(all(keys[g] == table[g][1]["scope_key"] for g in keys), "scope baseline")
        require(not rechecks(plan,docs[primary],docs[primary],deps,deps,keys,{},set()), "clean control")
        # Replace all occurrences of the pinned page in the dependency graph.
        after = json.loads(json.dumps(deps).replace(digest(docs[n]),digest(mutant)))
        changed = mutant if n==primary else docs[primary]
        required |= rechecks(plan,docs[primary],changed,deps,after,keys,{},set())
    require(expected and expected <= required, f"missed {expected-required} on {n}")
    return sorted(required)


def rejects(fn, reason):
    try:
        fn()
    except ValueError as error:
        require(reason in str(error), f"{reason} vs {error}")
        return str(error)
    raise AssertionError("accepted "+reason)


def mutation_checks(inputs, passes, boards, docs, patches, outcomes):
    partitions = read(B/"partitions.json")
    results = []
    for i, (groups, index, assignments) in enumerate(inputs):
        cases = {(g,k):ids for g, rows in RESTORE[i].items() for k,ids in enumerate(rows,1)}
        require(index.keys()==cases.keys(), "fixture coverage")
        board = boards[i]["work"]
        items = list(index.values())
        units = outcomes[i]["work"]
        for (g,k), omit in cases.items():
            item = index[g,k]
            n, ref, name = item["target"], item["report"], item["proposal"]
            changes = edits(n,patches[i],patches[i+1])
            before, corrected = docs[i][n], docs[i+1][n]
            require(apply_edits(before,changes,[]) == corrected, name)
            def restore(ids):
                mutant = apply_edits(before,changes,ids)
                require(mutant != corrected, name)
                affected = reopened(passes[i+1],docs[i+1],partitions,n,mutant)
                require(g in affected and set(item["readers"]) <= set(affected), name)
                return dict(omitted=ids, restored_sha256=digest(mutant), recheck=affected)
            test = restore(omit)
            # Also withhold every component on its own, especially side requirements.
            components = [restore([one]) for one in omit] if len(omit)>1 else []
            old, _ = passes[i][g]
            new, order = passes[i+1][g]
            require(old["input_sha256"] != new["input_sha256"]
                    and read(ROOT/old["folder"]/"answer.json") in order["feedback"], name)
            unit, = [u for u in units.values() if ref in u["reports"]]
            reduced = [x for x in items if x["report"] != ref]
            # Remove the assignment as well. The original board alone must detect the loss.
            reduced_map = {k:v for k,v in assignments.items() if k!=ref}
            error = rejects(lambda:reconcile_claims(board,reduced,docs[i],reduced_map,units),
                            "missing page" if len(board[n]["reports"])==1 else "lost requirement")
            dispositions = {r:"reviewed" for r in unit["reports"] if r != ref}
            missing = rejects(lambda:check_resolution(unit, unit["revision"], dispositions,
                                                      unit["readers"],"review"),"missing report")
            results.append(dict(proposal=name,group=g,number=k,review_pass=i+1,target=n,
                                request=ref, unit_revision=unit["revision"], original_sha256=digest(before),
                                corrected_sha256=digest(corrected), **test, components=components,
                                dropped_report=error, dropped_disposition=missing,
                                next_order=new["input_sha256"],final_approval=passes[-1][g][0]["sha256"]))
    require(len(results)==65 and len({r["target"] for r in results})==33, "mutation coverage")
    return results


def inventory():
    guides = {}
    for i in range(1,5):
        arc = B.with_name(f"paypal-new-campaign-{i:02}")
        paths = read(arc/"promotion/plan.json")["paths"]
        for j in read(arc/"manifest.json")["jobs"]:
            n = j["source_target"]
            if n in paths:
                require(n not in guides, "duplicate source")
                guides[n] = Guide(n,paths[n]["after"],j["raw_path"],j["raw_sha256"],
                                  j["canonical_url"],"2026-12-26")
    require(len(guides)==247, "inventory size")
    return guides


def query_record(record):
    folder = ROOT/record["path"]
    for key in ("input","answer"):
        require(sha(folder/(key+".json"))==record[key+"_sha256"], key)
    q, a = read(folder/"input.json"), read(folder/"answer.json")
    require(record["positions"] == q["positions"] == [r["position"] for r in q["inputs"]]
            == [r["position"] for r in a["results"]], "query positions")
    return q["inputs"],a["results"]


def text_at(n):
    return (ROOT/n).read_bytes().decode("utf-8")


def attach(batch, inv=None):
    """Keep the original batch, comparison and explicit supplements, then deduplicate."""
    present, added, citations, support = {}, {}, {}, {}
    def include(n, pin):
        if n not in present:
            require(sha(ROOT/n)==pin, n)
            present[n] = pin
        require(present[n]==pin,"version collision")
    for q in batch:
        include(q["source"],q["source_sha256"])
        include(q["current"],q["current_hash"])
        if q["comparison"]:
            include(q["comparison"],q["comparison_hash"])
        for n,pin in q["supplement"].items():
            include(n,pin)
    if inv is not None:
        for q in batch:
            g = inv[q["source"]]
            require(g.url==q["canonical_url"] and g.raw==q["current"] and
                    g.raw_hash==q["current_hash"] and g.source_hash==q["source_sha256"], "wrong edition")
            files, cites = linked_guides(g,q["questions"],inv.values(),text_at)
            if not files:
                continue
            citations[q["position"]] = cites
            support[q["position"]] = {n:digest(body) for n,body in files.items()}
            for n,pin in support[q["position"]].items():
                if n not in present:
                    added[n] = pin
                else:
                    require(present[n]==pin,"wrong version")
    def size(paths):
        return sum((ROOT/n).stat().st_size for n in paths)
    return dict(primary_and_comparison_bytes=size(present),base=present,additional_bytes=size(added),
                added=added,linked_by_position=support,citations=citations,
                linked_before_dedup_bytes=sum(size(rows) for rows in support.values()))


def grade(batches, linked, jobs, inv):
    ledger, pairs = [], {}
    for rec, questions, answers in batches:
        order = attach(questions,inv)
        ledger.append(dict(receipt=rec,**order))
        for q,a in zip(questions,answers,strict=True):
            pos = q["position"]
            require(pos not in pairs and q["questions"]==jobs[pos-1]["questions"]
                    and len(q["questions"])==2 and a["guide"].strip() and a["detail"].strip()
                    and a["december"] and all(1<=i<=jobs[pos-1]["raw_lines"] for i in a["december"]), "identity")
            pairs[pos] = q,a,rec,order
    require(sorted(pairs)==list(range(1,64)), "coverage")
    (follow,), (answer,) = query_record(linked)
    q56,a56,_,route = pairs[56]
    evidence = route["linked_by_position"][56]
    require(dict(q56,supplement=evidence)==follow and len(evidence)==8 and
            all((route["base"]|route["added"])[n]==pin for n,pin in evidence.items()), "different rescue")
    overview = jobs[50]["raw_path"]
    line = text_at(overview).splitlines()[39]
    require(line=="* Venmo payouts are available in the US and in US dollars only."
            and any(row["raw"]==overview and row["line"]>0 for row in route["citations"][56])
            and evidence[overview]==jobs[50]["raw_sha256"] and "USD-only" in answer["detail"]
            and "line 40" in answer["guide"] and answer["position"]==56
            and answer["detail_grade"]==answer["route_grade"]=="PASS", "incomplete rescue")
    grades = []
    for pos, (q,a,rec,order) in sorted(pairs.items()):
        for question,kind in zip(q["questions"],("route","detail"),strict=True):
            first = a[kind+"_grade"]
            exception = (pos,kind)==(56,"detail")
            require(first==("FAIL" if exception else "PASS"), "initial grade")
            last = answer if exception else a
            grades.append(dict(position=pos,kind=kind,question=question,initial_grade=first,
                               initial_receipt=rec["answer_sha256"],saved_grade=last[kind+"_grade"],
                               saved_receipt=(linked if exception else rec)["answer_sha256"],
                               answer_sha256=digest(last["guide" if kind=="route" else "detail"])))
    require(len(grades)==126 and all(x["saved_grade"]=="PASS" for x in grades), "stored answers")
    stats = dict(first=sum(x["initial_grade"]=="PASS" for x in grades),saved=len(grades),
                 batches=len(ledger),affected=sum(bool(o["added"]) for o in ledger),
                 positions=sorted(k for o in ledger for k in o["citations"]),
                 attachments=sum(len(o["added"]) for o in ledger),
                 **{k:sum(row[k] for row in ledger) for k in (
                     "primary_and_comparison_bytes","additional_bytes","linked_before_dedup_bytes")})
    return dict(stats=stats,orders=ledger,questions=grades,
                venmo=dict(followup=linked,original_finding=a56["finding"],evidence=evidence,
                           path=overview,line=40,text=line))


# Read only at the barrier, after matching the original incoming findings.
# Reuse the actual edits and approved resolutions. These notes explain how
# differing recommendations were handled, without selecting a reviewer by rank.
RESOLUTIONS = {
    "India and Mexico": "Both reviewers distinguish the sender's location from the recipient's.",
    "Currency conversion": "Keep the documented USD option and local withdrawal. Lack of conversion does not imply USD exclusivity.",
    "US Venmo payouts": "Qualify mobile notifications separately from addressing. Keep conflicting handle instructions and dated wallet spellings visible.",
    "Venmo without purchase": "Keep the old exclusion and distinguish the later US purchase-later flows by product and version.",
    "Android vault on purchase": "Remove the universal analogy in both purchase sections. Restrict the webhook guidance to its documented flow.",
}
EXTRA = {
    "US Venmo payouts": "Distinguish API, Web and DropZone and apply the new caption in the topic, company page and index.",
    "Venmo without purchase": "Retain the historical matrix and add the December US off-session qualification.",
}


def resolve(i, units, revisions, inputs, passes, boards, docs, patches, closed):
    by_ref = {x["report"]:x for x in inputs[i][1].values()}
    decisions = {}
    for key, unit in units.items():
        n = unit["target"]
        subject = unit["claim"]["subject"] if unit["claim"] else None
        notes, extra, refs, selected = {}, {}, {}, set()
        readers = set(unit["readers"])
        for ref in unit["reports"]:
            item = by_ref[ref]
            name = boards[i]["proposals"][ref]
            g, k = item["consumer"], int(name.rsplit("-",1)[-1].split(".")[0])
            result = closed[name]
            require(item["proposal"]==name and result["reporter"]==g and result["target"]==n
                    and result["before"]==item["baseline"] and result["after"]==digest(docs[-1][n])
                    and result["request"]==read(B/"proposals"/name)["request"]
                    and unit["obligations"][ref]["original"]==fingerprint(item), name)
            approvals = {h:r["sha256"] for h,(r,o) in passes[-1].items()
                         if any(n in o[f] for f in ("sources","related","concepts"))
                         and r["verdict"]=="approved"}
            require(result["cleared_by"]==approvals and set(item["readers"])<=set(approvals), name)
            readers.update(approvals)
            notes[ref] = result["disposition"]
            require(notes[ref]==patches[i+1]["disposition"][name], name)
            refs[ref] = dict(proposal=name, source_order=item["order"], reporter=g,
                             evidence=item["evidence"], advice=item["instructions"],
                             affected=item["affected"], final_approvals=approvals)
            if unit["obligations"][ref]["additional"]:
                extra[ref] = EXTRA[subject]
            selected.update(RESTORE[i][g][k-1])
        rationale = RESOLUTIONS.get(subject,"")
        changes = edits(n,patches[i],patches[i+1])
        proposal = [dict(index=k,before=old,after=new) for k,(old,new) in changes.items() if k in selected]
        require(len(proposal)==len(selected) and all(x["before"]!=x["after"] for x in proposal), key)
        def check(revision=unit["revision"], groups=sorted(readers), extras=extra, why=rationale):
            return check_resolution(unit,revision,notes,groups,encode(proposal),additional=extras,rationale=why)
        decision = check()
        for reader in unit["readers"]:
            rejects(lambda:check(groups=readers-{reader}),"omitted reader")
        if extra:
            rejects(lambda:check(extras={}),"unresolved additional")
        if unit["differing_advice"]:
            rejects(lambda:check(why=""),"differing advice")
        history = [v for v in revisions if v["key"]==key]
        for rev in history[:-1]:
            rejects(lambda:check(revision=rev["revision"]), "obsolete")
        require(history[-1]["revision"]==unit["revision"], "late change")
        decisions[key] = dict(members=refs,proposal=proposal,dispositions=notes,rationale=rationale,
                              additional=extra,all_readers=sorted(readers),resolution_sha256=decision)
    return decisions


def negative_checks(inputs, docs, inv, jobs):
    _, index, assignments = inputs[0]
    items = list(index.values())
    first = next(iter(assignments))
    item = next(row for row in items if row["report"]==first)
    anchor = assignments[first]
    n = item["target"]
    checks = {}
    def case(label, fn, expected):
        checks[label] = rejects(fn,expected)
    case("changed target",lambda:prepare_claims(items,{**docs[0],n:docs[0][n]+"!"},assignments), "unbound")
    corrupt = replace(anchor,claim=replace(anchor.claim,lines=((50,"invalid"),)))
    case("stale line",lambda:prepare_claims(items,docs[0],{**assignments,first:corrupt}),"stale claim")
    case("duplicate report",lambda:prepare_claims(items+[item],docs[0],assignments),"duplicate report")
    require(len(prepare_claims(items,docs[0],{}))==53, "implicit grouping")
    primary, overview = (inv[jobs[pos-1]["source_target"]] for pos in (56,51))
    rest = [v for v in inv.values() if v!=overview]
    def lookup(*others, read=text_at):
        return linked_guides(primary,jobs[55]["questions"],rest+list(others),read)
    case("missing overview",lambda:lookup(),"unknown or ambiguous")
    case("ambiguous overview",lambda:lookup(overview,overview),"unknown or ambiguous")
    case("different edition",lambda:lookup(replace(overview,day="2026-07-15")),"unknown or ambiguous")
    case("wrong URL",lambda:lookup(replace(overview,url=primary.url)),"unknown PayPal route")
    for k in ("source","raw"):
        name = getattr(overview,k)
        case("changed "+k,lambda:lookup(overview,read=lambda n:text_at(n)+("!" if n==name else "")),
             "evidence drift")
    return checks


def benchmark(inputs, passes, boards, docs, outcomes, batches, inv, linked):
    def measure(before, after):
        before()
        after()
        samples = {"original_ms":[],"updated_ms":[]}
        pair = [("original_ms",before), ("updated_ms",after)]
        for i in range(11):
            for key,fn in (pair[::-1] if i%2 else pair):
                start = perf_counter()
                fn()
                samples[key].append(round(1000*(perf_counter()-start),4))
        med = {k:median(s) for k,s in samples.items()}
        return dict(**med,increment_ms=round(med["updated_ms"]-med["original_ms"],4),samples=samples)

    def review(i, new):
        groups, index, _ = inputs[i]
        assignments = (assess(index,docs[i]) if i==0 else {}) if new else None
        res = process(groups,boards[i],passes[i],docs[i],assignments)
        # The human decisions and text are saved. Time only their new validation.
        if new:
            units, _ = res
            for key, u in units.items():
                v = outcomes[i]["decisions"][key]
                require(check_resolution(u,u["revision"],v["dispositions"],v["all_readers"],
                                         encode(v["proposal"]),additional=v["additional"],
                                         rationale=v["rationale"])==v["resolution_sha256"],"resolution")
    def orders(new):
        for r, questions, a in batches:
            attach(questions, inv if new else None)
        if not new:
            attach(follow)
    (q,), _ = query_record(linked)
    follow = [q]
    return dict(review_passes=[measure(lambda:review(i,False),lambda:review(i,True)) for i in range(3)],
                query=measure(lambda:orders(False),lambda:orders(True)),
                inventory=measure(lambda:None,inventory))


def schedule(live, outcomes, local, linked):
    ev = events()
    def rows(op):
        return [e for e in ev if e["op"]==op]
    def stamp(op):
        row, = rows(op)
        return row["time"]
    starts = [stamp("merge_start")]+[e["time"] for e in rows("merge_correction_start")]
    ends = [stamp("merge_end")]+[e["time"] for e in rows("merge_correction_end")]
    gaps = [starts[i+1]-ends[i] for i in (0,1)]
    ready = []
    for i, (a,b) in enumerate(zip(starts,ends)):
        times = {e["job"]:e for e in rows("proposal_end") if a<e["time"]<b}
        revs = outcomes[i]["revisions"]
        require([v["group"] for v in revs] == [g for g,row in times.items() for _ in range(row["items"])],
                "arrival order")
        for key,u in outcomes[i]["work"].items():
            if len(u["reports"])>1:
                last = max(times[g]["time"] for g in u["consumers"])
                ready.append(dict(subject=u["claim"]["subject"],review_pass=i+1,
                                  lead_s=round(b-last,4),members=len(u["reports"])))
    require(len(ready)==5 and all(v["review_pass"]==1 and v["members"]==2 for v in ready),"pairs")
    query = stamp("query_start"),stamp("query_end")
    order = str((ROOT/linked["path"]).relative_to(B))
    start,end = [e["time"] for e in ev if e.get("order")==order and e["op"] in ("dispatch","release")]
    keep = [e for e in ev if e.get("order")!=order]
    queries = [r for r in rows("dispatch") if r["phase"]=="query"]
    covered = [r for r in queries if r["time"]<start and any(
        x.get("order")==r["order"] and x["transport"]==r["transport"] and x["time"]>end
        for x in rows("release"))]
    require(covered and metrics.window(keep,*query)["no_role_active_s"]==live["windows"]["query"]["no_role_active_s"]
            and metrics.window(keep,stamp("activation"),stamp("install_end"))==live["windows"]["through_install"],
            "unexpected timing change")
    overhead = sum(v["increment_ms"] for v in local["review_passes"])/1000
    routing = (local["query"]["increment_ms"]+local["inventory"]["increment_ms"])/1000
    def model(cost, extra, credit):
        install = live["through_install_s"] + cost - credit
        idle = live["before_install_idle_s"] + cost - credit
        return dict(through_install_s=round(install,4), pages_per_min=round(60*live["sources"]/install,5),
                    no_role_to_install_s=round(idle,4), idle_per_guide_s=round(idle/live["sources"],4),
                    merge_to_install_s=round(live["merge_through_install_s"]+cost-credit,4),
                    query_s=round(live["windows"]["query"]["seconds"]+extra,4),
                    close_s=round(live["seconds"]+cost-credit+extra,4),
                    assumed_shared_work_credit_s=round(credit,4))
    # A sensitivity test, not an inference about unobserved editing labor.
    assumption = gaps[0] * len(ready) / live["first_reports"]
    return dict(ready=ready,original_gaps_s=[round(x,4) for x in gaps],
                observed=model(0,0,0),fixed_service_plus_checks=model(overhead,routing,0),
                half_of_equal_share=model(overhead,routing,assumption/2),
                equal_share=model(overhead,routing,assumption),
                extra_local_review_s=round(overhead,6),extra_local_query_s=round(routing,6),
                original_query_attempts=len(queries),query_attempts_without_rescue=len(queries)-1,
                rescue_occupied_s=round(end-start,5),concurrent=[(r["job"],r["transport"]) for r in covered],
                query_window_without_rescue=metrics.window(keep,*query),
                followup_bytes=attach(query_record(linked)[0])["primary_and_comparison_bytes"])


def run():
    controls = guard()
    original, live = verify_control()
    jobs = read(B/"manifest.json")["jobs"]
    passes, boards, patches = history()
    docs = documents(jobs,passes,patches)
    inputs, outcomes = [], []
    for i, (table,board,text) in enumerate(zip(passes,boards,docs,strict=True)):
        groups, index = collect(table,board,text)
        assignments = assess(index,text) if i==0 else {}
        inputs.append((groups,index,assignments))
        work, revisions = process(groups,board,table,text,assignments)
        outcomes.append(dict(work=work,revisions=revisions))
    require([len(x["work"]) for x in outcomes]==[48,12,0], "bundle counts")
    closed = {x["proposal"]:x for x in read(MR/"reconciliation.json")["reports"]}
    for i, result in enumerate(outcomes):
        result["decisions"] = resolve(i,result["work"],result["revisions"],inputs,passes,boards,docs,patches,closed)
    tests = mutation_checks(inputs,passes,boards,docs,patches,outcomes)
    require(set(closed)=={r["proposal"] for r in tests}, "missing report")
    caption = patches[1]["captions"]["56"]["new"]
    destinations = ["wiki/companies/paypal.md","wiki/paypal-index.md","wiki/concepts/paypal-payouts.md"]
    require(all(text_at(n).count(caption)==1 for n in destinations), "Venmo propagation")
    inv = inventory()
    controls_tested = negative_checks(inputs,docs,inv,jobs)
    batches = [(rec,*query_record(rec)) for rec in read(B/"queries/summary.json")]
    linked = read(B/"queries/linked-56.json")
    ledger = grade(batches,linked,jobs,inv)
    local = benchmark(inputs,passes,boards,docs,outcomes,batches,inv,linked)
    costs = schedule(live,outcomes,local,linked)
    units = [u for r in outcomes for u in r["work"].values()]
    validation = read(HERE/"validation.json")
    require(validation["before"]["failures"]==validation["after"]["failures"] and
            validation["test_file_sha256"]==sha(ROOT/"tests/test_paypal_claim_review.py"), "test evidence")
    require(controls==guard(),"live controls changed during replay")
    measures = dict(reports=len(tests), targets=len({r["target"] for r in tests}),
                    reports_by_pass=[len(x[1]) for x in inputs], prepared=len(units),
                    page_queue_by_pass=[len(board["work"]) for board in boards],
                    units_by_pass=[len(r["work"]) for r in outcomes],
                    distinct_requirements=sum(bool(a.additional) for _,_,am in inputs for a in am.values()),
                    differing_advice=sum(u["differing_advice"] for u in units),
                    members_checked=sum(len(u["reports"]) for u in units),
                    reader_omissions_checked=sum(len(u["readers"]) for u in units),
                    extra_mutations=sum(len(t["components"]) for t in tests),
                    caption_destinations=destinations)
    save("claim-work.json",outcomes)
    save("restorations.json",tests)
    save("queries.json",ledger)
    data = dict(controls=controls,control_manifest=read(CONTROL/"pins.json"),measures=measures,
                archived_verification=original, negative_checks=controls_tested,queries=ledger["stats"],
                schedule=costs,local=local,live_passes=live["passes"],new_service_calls=0,
                artifacts={n:sha(HERE/n) for n in ("claim-work.json","restorations.json","queries.json",
                                                    "validation.json","replay.py")})
    save("results.json",data)
    save("report.md",report(data))
    print(encode(dict(coverage=measures,questions=ledger["stats"]["saved"],live=costs["observed"],
                      replay=costs["fixed_service_plus_checks"])))


def report(result):
    s, q, local = result["schedule"], result["queries"], result["local"]
    before, after = s["observed"], s["fixed_service_plus_checks"]
    half, full = s["half_of_equal_share"], s["equal_share"]
    def minutes(seconds):
        return f"{int(seconds//60)}m {seconds%60:05.2f}s"
    def comparison(title, key, fmt=minutes):
        return "| "+title+" | "+" | ".join(fmt(x[key]) for x in (before,after))+" |"
    rows = "\n".join([
        comparison("Activation to installation", "through_install_s"),
        comparison("Guides per minute to installation", "pages_per_min", lambda n:f"{n:.4f}"),
        comparison("Merge review through installation", "merge_to_install_s"),
        comparison("Time without an active job before installation", "no_role_to_install_s"),
        comparison("Seconds without an active job per guide", "idle_per_guide_s", lambda n:f"{n:.3f}"),
        comparison("Assisted query batch", "query_s"),
        comparison("Activation through close", "close_s")])
    def timing(label, r):
        return f'| {label} | {r["original_ms"]:.2f} | {r["updated_ms"]:.2f} | {r["increment_ms"]:+.2f} |'
    checks = "\n".join([timing(f"Pass {i}",r) for i,r in enumerate(local["review_passes"],1)]+[
        timing("Verify and assemble query evidence",local["query"]),
        timing("Load the linked guide inventory once",local["inventory"])])
    base, more = q["primary_and_comparison_bytes"], q["additional_bytes"]
    saved, linked = s["followup_bytes"], q["linked_before_dedup_bytes"]
    leads = {r["subject"]:r["lead_s"] for r in s["ready"]}
    return f"""# P04 replay of shared corrections and linked eligibility evidence

**All 65 saved reports still trigger review. All 126 saved answers retain a passing result after the original follow-up.** Five pairs of reports can share a correction, leaving 60 separate proposals inside the same page queues. The first Venmo order now includes the missing evidence. The replay establishes no live speedup.

## Speed and coordinator overhead

| Measure | [Live P04](../../paypal-new-campaign-04/retrospective.md) | Replay estimate with fixed service times |
|---|---:|---:|
{rows}
| New merge reviews by pass | 17 + 13 + 7 | 17 + 13 + 7 |
| Original reports by pass | 53 + 12 + 0 | 53 + 12 + 0 |
| Page queue entries by pass | 30 + 9 + 0 | 30 + 9 + 0 |
| Individual report proposals versus grouped corrections | 53 + 12 + 0 | 48 + 12 + 0 |
| Query orders including targeted follow-up | 28 | 27 if no follow-up is needed |
| Query attempts including retries | {s["original_query_attempts"]} | {s["query_attempts_without_rescue"]} under that assumption |

The replay holds the [recorded schedule](../../paypal-new-campaign-04/events.jsonl) fixed across the same 63 guides. It preserves the 10-job peak, fallback to eight, 14 approval transfers, retries, all review waits and overlapping query and validation work. It charges the measured incremental local checks serially and credits no unmeasured editing time. Time without active jobs includes waits, checks and coordination. The original page queue could already share some manual editing.

**The first pause accounts for 82% of the time between passes.** Of 298.11 seconds between review passes, 243.61 followed the first 53 reports and 54.50 followed the next 12. Both reports in each pair were available {leads["India and Mexico"]:.1f} seconds before the first pass ended for Payouts and {leads["Android vault on purchase"]:.1f} seconds before it ended for Vault. The replay credits no savings for that overlap. The five matches reduce the number of separately prepared corrections by 9.4% in the first pass and 7.7% across all passes. The 33 distinct pages, 65 separate decisions and 37 fresh reviews stay the same.

The archive records no editing times for individual claims. As a sensitivity check, allocate the entire first pause equally among 53 reports. If half of five such shares disappeared, the saving would be {half["assumed_shared_work_credit_s"]:.1f} seconds before local overhead and installation would finish in {minutes(half["through_install_s"])}. Removing five whole shares would credit {full["assumed_shared_work_credit_s"]:.1f} seconds and give {minutes(full["through_install_s"])}. Both assumptions include work that could already be shared or fixed. Use these scenarios only to assess sensitivity to that assumption.

### Measured local costs in milliseconds

| Stage | Original | Updated | Change |
|---|---:|---:|---:|
{checks}

Medians of 11 alternating runs after warm-up. Both paths replay the original queue from verified records. The updated path also reconstructs the five coordinator assignments, updates work as responses arrive and validates the saved resolutions. The query comparison verifies the original 27 batches plus the follow-up against 27 batches with first-call evidence. These timings exclude human judgment, model generation, archive verification and regression tests. See the [samples and schedule](results.json).

## What the review still catches

The [ingestion rule](../../../../../rules/psp/paypal-new-ingest.md#prepare-one-correction-for-a-shared-claim) groups only coordinator-confirmed matches on the same page version, statements and scope. The [claim helper](../../../../../scripts/paypal_claim_review.py) retains original instructions and evidence through their pinned report records. It invalidates provisional work when another report arrives. Approval still requires independent review.

| Shared assertion | Required treatment |
|---|---|
| India and Mexico | Preserve the distinction between sending from and sending to these countries. |
| Currency conversion | Distinguish an unavailable conversion from a USD-only restriction. |
| Venmo recipient and wallet fields | Preserve conflicting instructions and distinguish mobile notifications. Also fix Web and DropZone qualifications and the caption in all three destinations. |
| Saving Venmo without purchase | Keep earlier exclusions and the later US scope. Also qualify the off-session matrix. |
| Android vault webhooks | Remove the universal claim in both purchase sections. |

Four pairs had different proposed wording. Two had additional requirements. The [decision ledger](claim-work.json) keeps each original reporter, evidence, proposed wording, disposition, revision and final approval, including dependencies added in later orders.

The [restoration tests](restorations.json) rebuild each pass from the pinned drafts and topics. For each report they withhold just its correction from the next version while applying the other edits. Clean controls require no recheck. All **53 initial and 12 later** cases reopened the expected readers through the existing scope rules. All 47 separate component tests also reopened review. The 65 cases count reports. Multiple reporters can identify the same defect.

All 65 cases blocked when a report or its disposition was removed. The replay rejected 100 reader omissions, five superseded revisions, missing side requirements, unresolved differences, changed pages and stale anchors. All 17 groups have [original approvals](../../paypal-new-campaign-04/merge-review/reconciliation.json). The [original verification](../../paypal-new-campaign-04/verification.json) also confirms 26 amended guides, 315 quote checks and three fixed audits. Fresh reviewer recall remains unmeasured.

## Knowledge quality and query cost

| Assisted checks | Original first delivery | Saved final | Replay with saved answers |
|---|---:|---:|---:|
| Guide and route | 63/63 | 63/63 | 63/63 |
| Detail | 62/63 | 63/63 | 63/63 |
| Total | 125/126 | 126/126 | 126/126 |

The [query rule](../../../../../rules/query-and-synthesis.md#linked-evidence-for-eligibility-and-restrictions) checks dated supporting guides before answering. The [router](../../../../../scripts/paypal_query_evidence.py) found all four guides and four raw files from the saved position 56 follow-up. The [primary Venmo guide](../../../../../raw/paypal-new/payouts/use-payouts/venmo-2026-12-26.md) establishes US availability. The [Payouts overview at line 40](../../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md#L40) establishes USD exclusivity. Missing, ambiguous, stale, wrong-date and wrong-owner evidence failed automatic routing.

The [question ledger](queries.json) keeps the first failure and maps only its detail answer to the verified follow-up. Its two questions, primary inputs and eight evidence hashes match that order. The other 125 outcomes come from the original responses. No fresh answer was generated. A 126/126 first-call result remains untested.

- Supporting links appeared for {len(q["positions"])} guides. After deduplication, {q["affected"]} of {q["batches"]} batches gain {q["attachments"]} file attachments. The added evidence falls from {linked:,} to {more:,} bytes.
- First orders rise from {base:,} to {base+more:,} bytes of full evidence, up {100*more/base:.1f}%. Even if the {saved:,}-byte follow-up disappears, total evidence grows by {more-saved:,} bytes or {100*(more-saved)/(base+saved):.1f}%. These counts exclude prompts, indexes, metadata and model outputs.
- The original follow-up occupied one job for {s["rescue_occupied_s"]:.2f} seconds, fully inside the retry for positions 13–15. Omitting it frees capacity and saves **zero batch seconds** at fixed service times. Larger inputs may change latency or require splitting a future batch.

**Keep separate decisions for every report.** On the next comparable run, time preparation and reconciliation per shared claim and record query input size, first-answer grades and latency. Prioritize reducing avoidable evidence expansion while retaining every material restriction. Increasing concurrency would leave the long between-pass waits untouched.

## Reproduce the offline checks

From the repository root run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p04-review/replay.py`. The [replay](replay.py) verifies all 2,030 archived files against the [control manifest](control/pins.json) before and after. The original verifier runs in a temporary view with the pinned [ingestion profile](control/paypal-new-ingest.before.md) and [query rules](control/query-and-synthesis.before.md). It checks 81 installed files directly and reconstructs the exact installation hash of the shared log beneath newer entries. The live wiki, newer log entries and archived P04 files are unchanged by the replay.

[Validation](validation.json) records 38 passing focused tests. The full suite grew from 975 to 981 tests with the same six GitHub registry failures. The replay checks the recorded validation evidence separately from those test runs. No collection, model calls, live installation or publication ran.
"""


if __name__ == "__main__":
    run()

