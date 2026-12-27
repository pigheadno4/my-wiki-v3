"""Offline P04 replay. Read both controls in place and write only to this directory."""
from collections import Counter
from dataclasses import replace
import json
from pathlib import Path
from statistics import median
import sys
from time import perf_counter

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
PREVIOUS = HERE.with_name("2026-12-27-p04-review")
CONTROL = HERE/"control"
sys.path.insert(0, str(PREVIOUS))
import replay as prior
from replay import B, ROOT, MR, digest, fingerprint, read, require, sha, text_at
from paypal_claim_review import check_resolution
from paypal_incremental_review import IncrementalReview
from paypal_selective_evidence import assemble, reviewed, select_links


def save(name, data):
    (HERE/name).write_text(data if isinstance(data,str) else prior.encode(data))


def plain(data):
    return json.loads(prior.encode(data))


def guard():
    require(sha(CONTROL/"baseline.json") ==
            "c45dcd79cdf6ce55cc461da318a45c8c20be7aadedf0713d4dffdcb330a8bb5a", "baseline manifest")
    pins = read(CONTROL/"baseline.json")
    require({str(p.relative_to(PREVIOUS)):sha(p) for p in PREVIOUS.rglob("*") if p.is_file()}
            == pins["replay"], "previous replay changed")
    require(pins["controls"]==read(PREVIOUS/"results.json")["controls"], "old controls")
    for n,pin in pins["controls"].items():
        require(sha(CONTROL/Path(n).name if n.startswith("rules/") else ROOT/n)==pin, n)
    return prior.guard() | {p:sha(ROOT/p) for p in (
        "scripts/paypal_incremental_review.py", "scripts/paypal_selective_evidence.py",
        "tests/test_paypal_coordination.py")}


def arrivals(passes):
    events = prior.events()
    ends = [e["time"] for e in events if e["op"] in ("merge_end","merge_correction_end")]
    begins = [e["time"] for e in events if e["op"] in ("merge_start","merge_correction_start")]
    reconciliation = [e["time"] for e in events if e["op"]=="reconciled"]
    result = []
    for i,table in enumerate(passes):
        rows = [e for e in events if begins[i]<e["time"]<ends[i]]
        ordered = [e for e in rows if e["op"] in ("merge_decision","merge_carried")]
        prepared = {e["job"]:e["time"] for e in rows if e["op"]=="proposal_end"}
        require([e["job"] for e in ordered]==list(table), "arrival order")
        timings = {}
        for row in ordered:
            g = row["job"]
            r, _ = table[g]
            require(row["verdict"]==r["verdict"] and B/row["order"]==ROOT/r["folder"]
                    and (g in prepared)==(r["verdict"]=="changes_requested"), "wrong reviewer")
            timings[g] = round(prepared.get(g,row["time"])-ends[i],6)
        require(list(timings.values())==sorted(timings.values()), "unordered")
        result.append(dict(times=timings, elapsed_s=round(ends[i]-begins[i],6),
                           reconciliation_s=round(reconciliation[i]-ends[i],6) if i<len(reconciliation) else 0))
    return result


def incremental(groups, saved, table, docs, assignments, times):
    pipeline = IncrementalReview(saved["keys"])
    active, revisions, history, released = {}, [], [], {}
    previous = {}
    for group, entries in groups.items():
        record, _ = table[group]
        for entry in entries:
            ref = entry["report"]
            if ref in assignments:
                active[ref] = assignments[ref]
        state = pipeline.receive(group,record["input_sha256"],record["verdict"],entries,docs,active)
        for key in state["changed"]:
            unit = pipeline.work[key]
            revisions.append(dict(group=group,key=key,revision=unit["revision"],
                                  supersedes=previous.get(key)))
            previous[key] = unit["revision"]
        for revision in state["withdrawn"]:
            released.pop(revision,None)
        for key in state["ready"]:
            u = pipeline.work[key]
            require(all(times[h] <= times[group] for h in u["readers"]), "early draft")
            packet = pipeline.draft(key,u["revision"])
            require(all(x["anchors"] and x["evidence"] and x["instructions"]
                        for x in packet["proposals"]), "missing evidence")
            released[u["revision"]] = dict(key=key,group=group,at_s=times[group],
                                           target=u["target"],reports=u["reports"],
                                           packet=fingerprint(packet),
                                           members=[x["proposal"] for x in packet["proposals"]],
                                           previews=sum(x["edit"] is not None for x in packet["proposals"]))
        history.append(dict(group=group,at_s=times[group],**state))
    board, work = pipeline.reconcile(saved["keys"],docs,saved["receipts"],assignments)
    require(board=={n:{k:v for k,v in item.items() if k!="proposals"} for n,item in saved["work"].items()},
            "page queue changed")
    require(set(released)=={u["revision"] for u in work.values()}, "lost revision")
    return dict(work=work,revisions=revisions),dict(arrivals=history,prepared=released,
                                                    report_visits=pipeline.rebuilt)


def validate_resolutions(work, decisions):
    for key, u in work.items():
        r = decisions[key]
        require(check_resolution(u,u["revision"],r["dispositions"],r["all_readers"],
                                 prior.encode(r["proposal"]),additional=r["additional"],
                                 rationale=r["rationale"])==r["resolution_sha256"], key)


def exercise(inputs, passes, boards, docs, patches, timing):
    saved = read(PREVIOUS/"claim-work.json")
    closed = {x["proposal"]:x for x in read(MR/"reconciliation.json")["reports"]}
    outcomes, traces = [], []
    for i, (groups,index,assignments) in enumerate(inputs):
        table, board, current = passes[i],boards[i],docs[i]
        out, trace = incremental(groups,board,table,current,assignments,timing[i]["times"])
        # No correction files or next-pass decisions enter the queue above.
        require(plain(out["work"])==saved[i]["work"] and
                sorted(out["revisions"],key=lambda r:r["revision"])==
                sorted(saved[i]["revisions"],key=lambda r:r["revision"]), "changed provisional work")
        decisions = prior.resolve(i,out["work"],out["revisions"],inputs,passes,boards,docs,patches,closed)
        require(plain(decisions)==saved[i]["decisions"], "changed resolutions")
        for item in trace["prepared"].values():
            proposals = [read(B/"prepared"/n) for n in item["members"]]
            require(fingerprint(dict(unit=out["work"][item["key"]],proposals=proposals))
                    == item["packet"], "stale preparation")
        validate_resolutions(out["work"],decisions)
        out["decisions"] = decisions
        outcomes.append(out)
        count = 0
        visits = 0
        for group, entries in groups.items():
            count += len(entries)
            if entries:
                visits += count
        trace.update(original_visits=visits,reports=count,units=len(out["work"]),
                     withdrawn=sum(len(row["withdrawn"]) for row in trace["arrivals"]),
                     reconciliation_s=timing[i]["reconciliation_s"])
        traces.append(trace)
    tests = prior.mutation_checks(inputs,passes,boards,docs,patches,outcomes)
    require(plain(tests)==read(PREVIOUS/"restorations.json"), "changed defect or reader coverage")
    # A complete, plausible but shortened list must also fail the new arrival path.
    for i, (groups,index,assignments) in enumerate(inputs):
        for (g,k), item in index.items():
            truncated = {**groups,g:[x for x in groups[g] if x["report"]!=item["report"]]}
            prior.rejects(lambda:incremental(truncated,boards[i],passes[i],docs[i],assignments,timing[i]["times"]),
                          "changed decision" if truncated[g] else "incomplete decision")
    return outcomes,traces,tests


# Coordinator assessments for exact December claims. Based on question scope,
# primary text and reviewed raw locations. No decision uses an answer or grade.
# Unlisted relationships including all four Venmo links keep both documents.
SUPPORT = [
    (5,22,6,(53,),4,(146,),
     "Both Create a cart request-header tables state the identical retry rule on December 26. "
     "Cite integration line 146 for 72 hours. The quick start itself gives no window."),
    (6,25,4,(1482,1507,1509),None,(),
     "The integration raw supplies the completion exception for 4xx, the retry window and the response after 500."),
    (21,19,22,(25,),None,(),
     "Android setup states the server token prerequisite in full. Keep the separate wallet guide and its warnings."),
    (27,19,30,(25,),None,(),
     "The complete iOS setup capture gives the server payment-token requirement for card saving."),
    (29,17,30,(25,),None,(),
     "The same iOS setup text supplies the server requirement for wallet saving. Preserve the wallet primary."),
    (30,14,27,(135,148,152),None,(),
     "The iOS card capture distinguishes saving during and outside a purchase. Keep the separate wallet conflict."),
]


def coverage(jobs, inventory, old_orders):
    def guide(i):
        return inventory[jobs[i-1]["source_target"]]
    result = {}
    for pos,line,owner,locators,other,alt,reason in SUPPORT:
        g, own = guide(pos), guide(owner)
        cite, = [row for order in old_orders for row in order["citations"].get(str(pos),[])
                 if row["owner"]==own.source and row["line"]==line]
        require(cite["source"]==g.source and cite["raw"]==own.raw and not cite["heading"], "owner")
        proof = reviewed(g,jobs[pos-1]["questions"],cite,own,reason,locators,
                         alternate=guide(other) if other else None,alternate_lines=alt)
        result.setdefault(pos,{})[line,own.source,""] = proof
    return result


def route(batch, inv, proofs, read_input=text_at):
    base = {}
    def add(n, pin):
        require(base.setdefault(n,pin)==pin, "conflicting input")
    for q in batch:
        add(q["source"],q["source_sha256"])
        add(q["current"],q["current_hash"])
        if q["comparison"]:
            add(q["comparison"],q["comparison_hash"])
        for name,pin in q["supplement"].items():
            add(name,pin)
    choices, routes = {}, {}
    for q in batch:
        pos = q["position"]
        g = inv[q["source"]]
        require(g.raw==q["current"] and g.url==q["canonical_url"],"wrong guide")
        needs, cites = select_links(g,q["questions"],inv,read_input,base,proofs.get(pos,{}))
        if cites:
            choices[pos],routes[pos] = needs,cites
    added = assemble(base,choices.values(),read_input)
    return dict(base=base,added=added,required=choices,citations=routes)


def queries(jobs, inv, batches, linked):
    saved = read(PREVIOUS/"queries.json")
    plans = coverage(jobs,inv,saved["orders"])
    routes = []
    kinds = Counter()
    for (receipt,batch,_),original in zip(batches,saved["orders"],strict=True):
        order = route(batch,inv,plans)
        original_links = original["citations"]
        require(receipt==original["receipt"] and order["base"]==original["base"] and
                order["added"].items()<=original["added"].items(), "base changed")
        require({str(p) for p in order["citations"]}==original_links.keys(), "missing question")
        for pos,links in order["citations"].items():
            for row,cite in zip(links,original_links[str(pos)],strict=True):
                require(all(row[k]==v for k,v in cite.items()), "Lost a citation")
                kinds[row["mode"]] += 1
                full = order["base"] | order["added"]
                g = inv[row["owner"]]
                if row["mode"] == "already_covered":
                    require(row["alternate"] in order["base"] and row["raw"] not in full, "missing alternate")
                    for path,key in ((row["raw"],"owner_lines"),(row["alternate"],"alternate_lines")):
                        lines = text_at(path).splitlines()
                        require([digest(lines[i-1]) for i in row[key]]==row["line_hashes"], "rule lost")
                else:
                    require(full[g.raw]==g.raw_hash, "missing complete raw")
                    if row["mode"]=="full":
                        require(full[g.source]==g.source_hash, "missing supporting source")
        omitted = {n:pin for n,pin in original["added"].items() if n not in order["added"]}
        order.update(positions=receipt["positions"],input_sha256=receipt["input_sha256"],
                     omitted=omitted,removed_bytes=sum((ROOT/n).stat().st_size for n in omitted),
                     added_bytes=sum((ROOT/n).stat().st_size for n in order["added"]))
        routes.append(order)

    # Replay the original queries only after planning. The accepted 125 answers
    # retain every original input. The one rescued answer retains its whole order.
    ledger = prior.grade(batches,linked,jobs,inv)
    require(plain(ledger)==saved, "previous evidence or result changed")
    (follow,), (answer,) = prior.query_record(linked)
    first = next(q for _,batch,_ in batches for q in batch if q["position"]==56)
    venmo, = [order for order in routes if 56 in order["positions"]]
    require(dict(first,supplement=venmo["required"][56])==follow and len(follow["supplement"])==8
            and follow["supplement"].items()<=(venmo["base"]|venmo["added"]).items()
            and answer["detail_grade"]=="PASS" and "USD-only" in answer["detail"],"Venmo rescue")
    require(jobs[3]["raw_path"] in next(o for o in routes if 6 in o["positions"])["added"]
            and "4xx" in text_at(jobs[3]["raw_path"]).splitlines()[1508], "payment retry exception")
    for i in plans:
        batch = next(qs for _,qs,_ in batches if i in [q["position"] for q in qs])
        altered = [dict(q,questions=["Which restrictions change across dates?"]) if q["position"]==i else q for q in batch]
        prior.rejects(lambda:route(altered,inv,plans),"changed scope")
    cart = next(qs for _,qs,_ in batches if any(q["position"]==5 for q in qs))
    prior.rejects(lambda:route([q for q in cart if q["position"]!=4],inv,plans),"alternate absent")
    wrong = {**plans,5:{k:replace(v,alternate_lines=(822,)) for k,v in plans[5].items()}}
    prior.rejects(lambda:route(cart,inv,wrong),"changed scope")
    check = next(o for o in routes if 5 in o["positions"])
    require(jobs[5]["raw_path"] in check["omitted"],"cart coverage")
    stats = dict(full_order_count=len(routes),linked_claims=sum(kinds.values()),modes=dict(kinds),
                 primary_bytes=saved["stats"]["primary_and_comparison_bytes"],
                 previous_extra=saved["stats"]["additional_bytes"], previous_files=saved["stats"]["attachments"],
                 added_bytes=sum(x["added_bytes"] for x in routes),added_files=sum(len(x["added"]) for x in routes),
                 orders_with_additions=sum(bool(x["added"]) for x in routes),
                 changed_orders=sum(bool(x["omitted"]) for x in routes),
                 first=sum(x["initial_grade"]=="PASS" for x in ledger["questions"]),
                 final=sum(x["saved_grade"]=="PASS" for x in ledger["questions"]))
    require(stats["added_bytes"]+sum(x["removed_bytes"] for x in routes)==stats["previous_extra"]
            and stats["final"]==126 and stats["first"]==125, "coverage count")
    return dict(stats=stats,orders=routes,questions=ledger["questions"],venmo=ledger["venmo"]),plans


def compare(before, after):
    samples = [[],[]]
    before()
    after()
    for i in range(15):
        for k in ((0,1) if i%2==0 else (1,0)):
            start = perf_counter()
            (before,after)[k]()
            samples[k].append(round((perf_counter()-start)*1000,4))
    a,b = map(median,samples)
    return dict(previous_ms=a,updated_ms=b,delta_ms=round(b-a,4),change_pct=round(100*(b/a-1),2),
                previous_samples_ms=samples[0],updated_samples_ms=samples[1])


def benchmark(inputs,passes,boards,docs,timing,outcomes,batches,inv,plans,query):
    def run(i,new):
        groups,index,_ = inputs[i]
        assignments = prior.assess(index,docs[i]) if i==0 else {}
        args = groups,boards[i],passes[i],docs[i],assignments
        if new:
            out,_ = incremental(*args,timing[i]["times"])
            work = out["work"]
        else:
            work,_ = prior.process(*args)
        validate_resolutions(work,outcomes[i]["decisions"])
    def all_passes(new):
        for i in range(3):
            run(i,new)
    def route_all(new):
        for _,batch,_ in batches:
            if new:
                route(batch,inv,plans)
            else:
                prior.attach(batch,inv)
    previous = read(PREVIOUS/"queries.json")["orders"]
    def materialize(orders):
        for order in orders:
            assemble(order["base"],[order["added"]],text_at)
    return dict(coordinator=compare(lambda:all_passes(False),lambda:all_passes(True)),
                by_pass=[compare(lambda:run(i,False),lambda:run(i,True)) for i in range(3)],
                query=compare(lambda:route_all(False),lambda:route_all(True)),
                read_only=compare(lambda:materialize(previous),lambda:materialize(query["orders"])))


def idle_for_private_work():
    """Eligible intervals only. Exclude recovery and reserve 1 s either side of events."""
    events = prior.events()
    windows = []
    for end in [e["time"] for e in events if e["op"] in ("merge_end","merge_correction_end")]:
        begin = max(e["time"] for e in events if e["time"]<end
                    and e["op"] in ("merge_start","merge_correction_start","resume_dispatch"))
        active = sum((e["op"]=="dispatch")-(e["op"]=="release") for e in events if e["time"]<=begin)
        last, intervals, preparing = begin, [], False
        for row in events:
            now = row["time"]
            if not begin<now<=end:
                continue
            if active and not preparing and now-last>2:
                intervals.append((round(last+1-end,6),round(now-1-end,6)))
            active += (row["op"]=="dispatch")-(row["op"]=="release")
            if row["op"] in ("proposal_start","proposal_end"):
                preparing = row["op"]=="proposal_start"
            last = now
        require(not active and not preparing,"unfinished pass")
        windows.append(intervals)
    return windows


def sensitivity(traces, windows, seconds):
    """Hypothetical, nonpreemptive, one coordinator. No overlapping credits."""
    result = []
    for trace, intervals in zip(traces,windows,strict=True):
        pending = sorted((item["at_s"],item["target"],rev)
                         for rev,item in trace["prepared"].items())
        work = []
        for left,right in intervals:
            while pending:
                ready,target,rev = pending[0]
                start = max(left,ready)
                if start+seconds > right:
                    break
                pending.pop(0)
                left = start+seconds
                work.append(dict(revision=rev,start=start,finish=left))
        credit = seconds*len(work)
        require(credit<=trace["reconciliation_s"], "credit exceeds interval")
        result.append(dict(seconds=credit,work=work))
    return result


def estimate(live, costs, traces):
    old = read(PREVIOUS/"results.json")["schedule"]
    require(old["observed"]["through_install_s"]==live["through_install_s"]
            and old["observed"]["no_role_to_install_s"]==live["before_install_idle_s"]
            and old["observed"]["query_s"]==live["windows"]["query"]["seconds"], "schedule drift")
    baseline = old["fixed_service_plus_checks"]
    intervals = idle_for_private_work()
    delta = costs["coordinator"]["delta_ms"]/1000
    routing = costs["query"]["delta_ms"]/1000
    def model(seconds):
        jobs = sensitivity(traces,intervals,seconds) if seconds else []
        saving = sum(j["seconds"] for j in jobs)
        change = delta-saving
        install = baseline["through_install_s"]+change
        idle = baseline["no_role_to_install_s"]+change
        return dict(through_install_s=round(install,4),per_minute=round(60*63/install,5),
                    no_role_to_install_s=round(idle,4),no_role_per_guide=round(idle/63,4),
                    query_s=round(baseline["query_s"]+routing,4),
                    close_s=round(baseline["close_s"]+change+routing,4),
                    assumed_s_per_unit=seconds,hypothetical_saving_s=saving,work_by_pass=jobs)
    return dict(live=old["observed"],previous=baseline,updated=model(0),
                one_second=model(1),two_seconds=model(2),eligible_intervals_s=intervals,
                recorded_gaps_s=old["original_gaps_s"], recorded_no_job_s=live["before_install_idle_s"])


def run():
    pins = guard()
    original,live = prior.verify_control()
    jobs = read(B/"manifest.json")["jobs"]
    passes, boards, patches = prior.history()
    docs = prior.documents(jobs,passes,patches)
    timing = arrivals(passes)
    inputs = []
    for i,table in enumerate(passes):
        groups,index = prior.collect(table,boards[i],docs[i])
        inputs.append((groups,index,prior.assess(index,docs[i]) if i==0 else {}))
    outcomes,traces,cases = exercise(inputs,passes,boards,docs,patches,timing)
    inv = prior.inventory()
    negative = prior.negative_checks(inputs,docs,inv,jobs)
    batches = [(r,*prior.query_record(r)) for r in read(B/"queries/summary.json")]
    query,plans = queries(jobs,inv,batches,read(B/"queries/linked-56.json"))
    validation = read(HERE/"validation.json")
    require(validation["before"]["failures"]==validation["after"]["failures"] and
            validation["focused"]==dict(tests=48,failures=[]) and
            validation["test_file_sha256"]==pins["tests/test_paypal_coordination.py"], "tests")
    costs = benchmark(inputs,passes,boards,docs,timing,outcomes,batches,inv,plans,query)
    schedule = estimate(live,costs,traces)
    stats = dict(reports=[x["reports"] for x in traces],units=[x["units"] for x in traces],
                 visits_before=[x["original_visits"] for x in traces],
                 visits_after=[x["report_visits"] for x in traces],
                 early=[sum(p["at_s"]<=-10 for p in x["prepared"].values()) for x in traces],
                 superseded=sum(x["withdrawn"] for x in traces),
                 reconciliation_s=[x["reconciliation_s"] for x in traces],
                 readers=sum(len(u["readers"]) for r in outcomes for u in r["work"].values()),
                 restored=len(cases),components=sum(len(x["components"]) for x in cases),
                 missing_reports_rejected=len(cases),approvals=original["merge_groups"],
                 targets=len({x["target"] for x in cases}),questions=query["stats"])
    require(stats["reports"]==[53,12,0] and stats["units"]==[48,12,0]
            and stats["approvals"]==17 and stats["components"]==47, "regression")
    require(guard()==pins,"input drift")
    save("arrivals.json",traces)
    save("questions.json",query)
    save("restorations.json",cases)
    require(sha(HERE/"restorations.json")==sha(PREVIOUS/"restorations.json"),"different checks")
    results = dict(summary=stats,schedule=schedule,benchmarks=costs,negative=negative,
                   baseline_manifest=sha(CONTROL/"baseline.json"),controls=pins,new_calls=0,
                   artifacts={n:sha(HERE/n) for n in ("arrivals.json","questions.json",
                                                      "restorations.json","validation.json","coordination.py")})
    save("results.json",results)
    save("report.md",report(results))
    print(prior.encode(dict(summary=stats,updated=schedule["updated"])))


def report(results):
    stats = results["summary"]
    q, schedule = stats["questions"], results["schedule"]
    local = results["benchmarks"]
    live, before, after = (schedule[k] for k in ("live","previous","updated"))
    one,two = schedule["one_second"],schedule["two_seconds"]
    def mm(seconds):
        return f"{int(seconds//60)}m {seconds%60:05.2f}s"
    def row(label,key):
        return f"| {label} | {mm(live[key])} | {mm(before[key])} | {mm(after[key])} |"
    def ms(label,r):
        return f'| {label} | {r["previous_ms"]:.2f} | {r["updated_ms"]:.2f} | {r["change_pct"]:+.1f}% |'
    original_bytes = q["primary_bytes"]+q["previous_extra"]
    new_bytes = q["primary_bytes"]+q["added_bytes"]
    return f"""# P04 replay of incremental review and selective query evidence

**All 65 restored reports reopened review. All 126 saved answers retain their final passing grades.** Incremental preparation reduced repeat processing by {100*(1-sum(stats["visits_after"])/sum(stats["visits_before"])):.1f}%. The 27 query orders carried {original_bytes-new_bytes:,} fewer bytes of evidence. End-to-end time is essentially unchanged when recorded model and editing times stay fixed.

## Timing for the same 63 PayPal guides

| Measure | [Live P04](../../paypal-new-campaign-04/retrospective.md) | [First replay](../2026-12-27-p04-review/report.md) | This replay |
|---|---:|---:|---:|
{row("Activation to installation","through_install_s")}
{row("No job active before installation","no_role_to_install_s")}
{row("Assisted query batch","query_s")}
{row("Activation through close","close_s")}
| Guides per minute to installation | {live["pages_per_min"]:.3f} | {before["pages_per_min"]:.3f} | {after["per_minute"]:.3f} |

The first column is observed. Both replays keep the same 10-job peak and fallback to eight, the 17 + 13 + 7 fresh merge reviews, 14 transfers and recorded bottlenecks. The right column applies the paired local timing differences to the previous replay. It gives no time credit for shorter prompts or potentially earlier writing. The original Venmo follow-up ran entirely within a retry. Neither replay subtracts it from elapsed time.

### Local measurements in milliseconds

| Cost | First workflow remeasured | Updated | Change |
|---|---:|---:|---:|
{ms("All coordinator passes",local["coordinator"])}
{ms("First pass",local["by_pass"][0])}
{ms("Second pass",local["by_pass"][1])}
{ms("Query selection and verification",local["query"])}
{ms("Reading the selected files alone",local["read_only"])}

Medians from 15 alternating runs after warm-up. Both coordinator paths include receipt checks, provisional grouping, full reconciliation and validation of saved resolutions. The smaller second pass takes slightly longer because it has less repeated work to remove. Incremental timing includes creating the cited draft packets. The query comparison starts with the same prepared inventory and coordinator assessments. Candidate verification still checks complete documents. File reading alone is a diagnostic and is excluded from the elapsed calculation. These local timings exclude judgment, service time, regression fixtures and test execution. See [samples and timing assumptions](results.json).

## Where the coordinator can save time

The [new queue](../../../../../scripts/paypal_incremental_review.py) rebuilds only affected pages on each arrival. Before the final full check it visited 60 reports instead of 334 in pass one and 12 instead of 27 in pass two. The final pass had no findings. Every complete pass still runs a fresh full check.

The [arrival trace](arrivals.json) shows 43 of 48 first-pass corrections and 7 of 12 later corrections ready for private preparation at least ten seconds before the corresponding pass ended. Five superseded revisions were withdrawn. Waiting for all known readers preserves the other reviewer's input, including conflicting proposals. The coordinator retains all 65 individual dispositions.

The live [event log](../../paypal-new-campaign-04/events.jsonl) shows 221.92 and 36.21 seconds from the respective pass ends to reconciliation. It does not isolate time spent writing. To test sensitivity, the replay schedules a single coordinator, oldest ready first, only while another job is active. It excludes the recovery interval, proposal collection, and one second on each side of every event. Each hypothetical task must fit uninterrupted before the barrier.

| Assumed movable work per correction | Corrections that fit | Conditional saving | Installation | No active job |
|---|---:|---:|---:|---:|
| 1 second | {sum(len(x["work"]) for x in one["work_by_pass"])} | {one["hypothetical_saving_s"]}s | {mm(one["through_install_s"])} | {mm(one["no_role_to_install_s"])} |
| 2 seconds | {sum(len(x["work"]) for x in two["work_by_pass"])} | {two["hypothetical_saving_s"]}s | {mm(two["through_install_s"])} | {mm(two["no_role_to_install_s"])} |

These scenarios assume each early task displaces exactly that much previously serial work. The first workflow also permitted early preparation. Any work already done early earns no additional saving. Measure actual draft start, end and rework times in the next live run before claiming a gain.

## Query evidence and quality

| Evidence, same 27 batches | First replay | Updated |
|---|---:|---:|
| Extra files across orders | 38 | {q["added_files"]} |
| Orders needing additions | 11 | {q["orders_with_additions"]} |
| Added document bytes | {q["previous_extra"]:,} | {q["added_bytes"]:,} |
| Total document bytes | {original_bytes:,} | {new_bytes:,} |

Across 34 linked claims, the [selector](../../../../../scripts/paypal_selective_evidence.py) keeps the source summary and full capture for 28, the full capture for five and an identical rule already present for one. Repeated links are deduplicated within each order. This cuts supplemental bytes by {100*(1-q["added_bytes"]/q["previous_extra"]):.1f}% and total bytes by {100*(1-new_bytes/original_bytes):.1f}%. Counts exclude instructions, metadata and outputs. Primary guides, older comparisons and required supplements remain intact.

- **Commerce Cart** accounts for 101,984 bytes from one repeated reference pair alone. This one case supplies 92% of the reduction, so other batches may see smaller gains. The December Create a cart header row in the [reference at line 53](../../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26.md#L53) exactly matches the [integration guide at line 146](../../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/integrate-2026-12-26.md#L146) already in the same order. Attribute the 72-hour rule to the integration guide. The quick start gives no window. The separate payment-completion question retains the full integration raw, including the 4xx exception at line 1509.
- **Venmo** retains all four linked guides and four raw captures from the original follow-up, including [the USD restriction on line 40](../../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md#L40). The [question ledger](questions.json) records 63/63 routes and 62/63 details initially, then 63/63 details after the original follow-up. No fresh first-call answers were generated.
- **Regression coverage** includes 53 initial and 12 follow-up reports on 33 targets. The [restoration results](restorations.json) match the previous replay byte for byte. All 47 component edits reopened review. Withholding any report blocked the incremental pass. The original reader sets, approvals, resolutions, 315 quote checks and three fixed audits were verified. These checks establish retention of known findings. Fresh reviewer recall remains unmeasured.

## Reproduce

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p04-coordination/coordination.py` at the repository root. The [script](coordination.py) verifies the [frozen first replay](control/baseline.json) and 2,030 live-run archive files before and after. The historical verifier uses original rule files and the exact original log hash beneath later entries. The remaining 81 installed files match directly. [Tests](validation.json) passed all 48 focused checks. Full discovery expanded from 981 to 991 tests with the same six GitHub registry failures. No new service calls, wiki edits or publication occurred.
"""


if __name__=="__main__":
    run()

