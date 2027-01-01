"""Constrained replay. Only the timing of disjoint corrected topics can move."""
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from evidence import check, read, pin, CONTROL
from stripe_review_flow import Corrections
from stripe_ingest_scheduler import CallPool

FIELDS=("job","phase","attempt","role","transport")
TIMEOUT=("S3174","source",2,"reviewer",1)


def key(e):
    return tuple(e[k] for k in FIELDS)


def review(group,attempt):
    return group,"merge",attempt,"reviewer",1


def traces(c):
    events=defaultdict(dict)
    check(all(a["clock"]<=b["clock"] for a,b in zip(c.events,c.events[1:])),"event order")
    for e in c.events:
        bucket=events[key(e)]
        check(e["op"] not in bucket,"duplicate event")
        bucket[e["op"]]=e
    check(len(events)==333,"transports")
    for ident,bucket in events.items():
        k,phase,n,role,tr=ident
        failed=ident==TIMEOUT
        check(list(bucket)==["dispatch","fallback" if failed else "result","release"],ident)
        rec=c.archive[k][f"{phase}/{n}/{role}/transport{tr}.json"]
        check(all(e["prompt"]==rec["prompt"] and e["deadline"]==rec["deadline"]
                  for e in bucket.values()),ident)
        if not failed:
            check(bucket["result"]["session"]==rec["thread_sha256"] and rec["exit"]==0,ident)
    return events


def recovery(c, events):
    retry=TIMEOUT[:-1]+(2,)
    start,second=events[TIMEOUT],events[retry]
    folder=c.archive["S3174"]
    pre="source/2/reviewer/"
    bad,good=folder[pre+"transport1.json"],folder[pre+"transport2.json"]
    rec=bad["recovery"]
    check(bad["failed"] and "answer" not in bad and "thread_sha256" not in bad
          and rec["reaped"] and rec["group_gone"] and rec["exit_code"]!=0
          and rec["deadline"]==bad["deadline"]==165 and rec["stopped"]>=rec["deadline"]
          and 0<=rec["cleanup"]<=2 and rec["elapsed"]>=rec["stopped"]
          and start["fallback"]["reason"]==bad["error"]==rec["reason"]=="deadline","cleanup")
    check(start["dispatch"]["clock"]+rec["elapsed"]<=start["fallback"]["clock"]<=start["release"]["clock"]
          <second["dispatch"]["clock"] and good==folder[pre+"call.json"] and good["exit"]==0
          and good["prompt"]==bad["prompt"] and good["bytes"]==bad["bytes"]
          and good["deadline"]==390 and good["attempt"]==bad["attempt"]==2
          and good["answer"]==pin(folder[pre+"answer.json"]),"retry changed or premature")
    check(folder[pre+"answer.json"]["verdict"]=="changes_requested"
          and folder["source/approved.json"]["attempt"]==3
          and folder["source/3/reviewer/answer.json"]["verdict"]=="approved","semantic retry")
    return dict(job="S3174",attempt=2,deadline=165,transport_seconds=bad["elapsed"],
                cleanup_seconds=rec["cleanup"],reaped=True,group_gone=True,retry_prompt=good["prompt"],
                retry_seconds=good["elapsed"],retry_deadline=390,retry_verdict="changes_requested",
                full_review_approved_attempt=3,release_to_retry=second["dispatch"]["clock"]-start["release"]["clock"])


def assignments(c, events, tickets, resources, reopened, shift):
    """Keep all source work fixed, including blocked approvals and the timeout.

    An assumed head start moves the *same sequence* of independent coordinator
    edits. Preserve their spacing, successor lags and gate times. Apply limits
    at every event. No inference of available human time from the model log.
    """
    queue=read(CONTROL/"coordination.json")["queue"]
    initial={g for g,n in tickets if n==2}
    check({(r["group"],r["attempt"]) for r in queue}==set(tickets),"queue coverage")
    first_release=max(b["release"]["clock"] for (k,p,n,role,tr),b in events.items() if p=="merge" and n==1)
    slow=events[TIMEOUT]["dispatch"]["clock"]
    late={k for k,q in reopened.items()}
    changed={c.jobs[k]["source_target"] for k in late} | {"catalog/"+k for k in late}
    gate=min(r["clock"]["correction_recorded"] for r in queue if r["group"] in {v["group"] for v in reopened.values()})
    check(gate>max(events[k,"source",v["final"],"reviewer",1]["release"]["clock"]
                   for k,v in reopened.items()),"catalog readiness")
    result={};adjust={};movable=set()
    for r in sorted(queue,key=lambda row:row["clock"]["correction_recorded"]):
        g,n=r["group"],r["attempt"]
        ticket=tickets[g,n]
        check(ticket.key==r["key"],"wrong revision")
        old=r["clock"]
        check(g in initial and old["returned"]>=events[review(g,n-1)]["release"]["clock"]
              and old["released"]==events[review(g,n)]["release"]["clock"],(g,n))
        blocked=bool(changed & resources[g,n])
        eligible=not blocked and old["correction_recorded"]>slow
        if eligible:
            movable.add((g,n))
        adjusted=shift if eligible else 0
        times={field:v-adjusted for field,v in old.items()}
        times["returned"]=old["returned"]-adjust.get(review(g,n-1),0)
        times["preparation_packet"]=old["preparation_packet"]-adjust.get(review(g,n-1),0)
        check(times["returned"]<=times["correction_recorded"]<=times["checking"]<=times["verified"]
              <=times["submitted"]<=times["admitted"]<=times["dispatched"],"insufficient predecessor time")
        check(not eligible or times["correction_recorded"]>=first_release,"initial review incomplete")
        check(not blocked or times["correction_recorded"]>=gate,"unready contributors")
        for owner in c.packets[f"{g}/{n}"]["contributors"]:
            approval=c.archive[owner]["source/approved.json"]
            check(events[owner,"source",approval["attempt"],"reviewer",1]["release"]["clock"]
                  <=times["correction_recorded"],owner+" not approved")
        adjust[review(g,n)]=adjusted
        result[g,n]=dict(times=times,source_dependent=blocked,eligible=eligible)
    check(len(movable)==15 and sum(i["source_dependent"]for i in result.values())==3,"dependency split")
    # The single writer cannot simultaneously record two edits.
    intervals=sorted((a["times"]["correction_recorded"],a["times"]["verified"])for a in result.values())
    check(all(i[1]<=j[0] for i,j in zip(intervals,intervals[1:])),"overlapping correction work")
    return result,adjust,gate,changed


def play(c, events, tickets, resources, reopened, shift=0, use_flow=True):
    planned,adjust,gate,changed=assignments(c,events,tickets,resources,reopened,shift)
    stream=[]
    for k,b in events.items():
        for op,e in b.items():
            if op!="result":
                stream.append((e["clock"]-adjust.get(k,0),op,k))
    for (g,n),row in planned.items():
        for name in ("returned","submitted","admitted"):
            stream.append((row["times"][name],name,review(g,n)))
    flow=Corrections() if use_flow else None
    if not use_flow:
        from stripe_merge_queue import ReadyReviews
        old=ReadyReviews()
    # The same ticket hashes were regenerated from the full packets in verify.py.
    queue_item={};active=set();leases={};slots=10;after=0;peak=0;durations=Counter()
    timeout_alone=0;busy=0;drain=0;verified=[];ledger=[]
    zero=c.events[0]["clock"];prev=zero
    with TemporaryDirectory() as folder:
        pool=CallPool(Path(folder),10,8)
        try:
            for t,op,ident in sorted(stream):
                g,p,n,role,tr=ident
                dt=t-prev
                check(dt>=0,"time order")
                durations[len(active)]+=dt
                if active=={TIMEOUT}: timeout_alone+=dt
                if len(active)>slots: drain+=dt
                if TIMEOUT in active and any(i[1]=="merge" and i[2]>1 for i in active): busy+=dt
                prev=t
                corrected=p=="merge" and n>1
                if op=="returned":
                    if flow:
                        prior=c.archive[g][f"merge/{n-1}/reviewer/answer.json"]
                        flow.returned(g,n-1,prior,c.archive[g][f"merge/{n-1}/reviewer/call.json"]["answer"],
                                      resources[g,n],limit=4)
                elif op=="submitted":
                    if flow:
                        # Disjoint work can be verified only after its actual edit exists.
                        blocked=set(changed) if t<gate else set()
                        for other in flow.waiting.values():
                            if planned[other.group,other.attempt]["times"]["submitted"]>t:
                                blocked.add(c.jobs[other.group]["concept_path"])
                        next_task=flow.next_ready(blocked)
                        check(next_task and (next_task.group,next_task.attempt)==(g,n),ident)
                        flow.submit(next_task,tickets[g,n],blocked,
                                    previous=c.archive[g][f"merge/{n}/correction.json"]["report"])
                    else:
                        old.submit(tickets[g,n])
                elif op=="admitted":
                    queue=flow if flow else old
                    admission=queue.take(pool,lambda group:tickets[group,queue_item[group]])
                    check(admission and admission[0]==tickets[g,n],("invalid admission",ident))
                    leases[ident]=admission[1]
                elif op=="dispatch":
                    if not corrected:
                        leases[ident]=pool.try_acquire()
                    check(leases[ident] and len(leases)<=slots and ident not in active,("no lease",ident))
                    active.add(ident)
                    peak=max(peak,len(active))
                    if slots==8: after=max(after,len(active))
                elif op=="fallback":
                    check(ident==TIMEOUT and ident in active and slots==10,ident)
                    pool.reduce()
                    slots=8
                elif op=="release":
                    active.remove(ident)
                    leases.pop(ident).close()
                    if corrected:
                        queue=flow if flow else old
                        check(queue.finish(tickets[g,n],lambda group:tickets[group,n]),ident)
                        verified.append((g,n))
                if op=="submitted":
                    queue_item[g]=n
            check(not active and not leases and set(verified)==set(tickets) and slots==8,"release coverage")
            if flow:
                check(not flow.waiting and not flow.dependencies,"unresolved work")
        finally:
            for lease in leases.values():
                if lease: lease.close()
    end=prev-zero
    for (g,n),v in planned.items():
        t=v["times"]
        ledger.append(dict(group=g,attempt=n,eligible=v["eligible"],source_dependent=v["source_dependent"],
                           head_start=adjust[review(g,n)],returned=round(t["returned"]-zero,5),
                           verified=round(t["verified"]-zero,5),dispatch=round(t["dispatched"]-zero,5),
                           release=round(t["released"]-zero,5),return_to_verified=round(t["verified"]-t["returned"],4),
                           verified_to_dispatch=round(t["dispatched"]-t["verified"],4)))
    check(abs(sum(durations.values())-end)<.00001,"elapsed accounting")
    return dict(assumed_overlap_seconds=shift,seconds=round(end,3),pages_per_hour=round(360000/end,2),
                no_active=round(durations[0],3),no_active_percent=round(durations[0]*100/end,2),
                time_with_1_or_2=round(durations[1]+durations[2],3),active=round(end-durations[0],3),
                timeout_alone=round(timeout_alone,4),timeout_with_corrections=round(busy,4),
                call_seconds=round(sum(k*v for k,v in durations.items()),3),
                return_to_verified_median=median(x["return_to_verified"] for x in ledger),
                verified_to_dispatch_median=median(x["verified_to_dispatch"] for x in ledger),
                peak=peak,peak_after_fallback=after,seconds_draining_above_cap=round(drain,5),
                admissions_over_limit=0,transports=len(events),corrected_reviews=len(verified),
                corrections_shifted=sum(bool(t) for t in adjust.values()),timeline=ledger)

