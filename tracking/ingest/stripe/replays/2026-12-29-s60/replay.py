"""Verify S60 with saved calls. Use --measure only to replace local timing results."""
import argparse
import gzip
import json
from statistics import median
from time import perf_counter

from verify import verify, guides, catalog
from evidence import CONTROL, ROOT, HERE, check, read, digest, encoded, sha, pin, archived_files
from stripe_ingest_checks import check_claims
from stripe_refresh_review import prepare_source, source_findings
from stripe_review_flow import preflight, render_handoff
from timing import traces, play, recovery

RULE="rules/psp/stripe.md"
EXTRA=("scripts/stripe_review_flow.py","tests/test_stripe_review_flow.py")


def dependencies(c):
    rules=(ROOT/RULE).read_text()
    start=rules.index("### Test the draft handoff before dispatch")
    end=rules.index("### NetSuite conflicts and role recovery",start)
    check((rules[:start]+rules[end:]).encode()==gzip.decompress((HERE/"stripe-before.md.gz").read_bytes()),
          "unrelated rule drift")
    for f,stamp in c.manifest["rules"].items():
        if f!=RULE:
            check(digest(ROOT/f)==stamp,f)
    files=[ROOT/x for x in (RULE,*EXTRA)]
    files.extend(sorted(HERE.glob("*.py")))
    files.extend(HERE/name for name in ("control.json","stripe-before.md.gz","snapshot.json.gz","delivery.json"))
    return {str(f.relative_to(ROOT)):digest(f) for f in files}


def previous_adapter(order,guide,body,receipt,cues):
    """S60's successful resumed handoff, after the dict-plus-list failure."""
    record=check_claims(order,guide.docs["current"].text,
                        dict(summary=body["summary"],details=body["details"]+"\n"+body["change"],
                             concept_note=body["caption"]))
    alerts=source_findings(guide,body,receipt,cues)
    checks=dict(claim_checks=record,standalone_checks=alerts)
    return ("\nHANDOFF\n"+encoded(receipt).decode()+"\nANSWERS\n"+encoded(body["answers"]).decode()
            +"\nLOCAL CHECKS\n"+encoded(checks).decode())


def summary(samples):
    out={}
    for label in ("control","updated"):
        out[label]={k:round(median(r[label][k] for r in samples),6) for k in samples[0][label]}
    out["paired_change_seconds"]=round(median(r["updated"]["total"]-r["control"]["total"] for r in samples),6)
    return out


def measure(c,events,tickets,resources,reopened,control):
    docs=guides(c)
    cases=[]
    for k,r in c.archive.items():
        for n in range(1,r["source/approved.json"]["attempt"]+1):
            base=f"source/{n}/"
            cases.append((r[base+"input.json"],docs[k],r[base+"worker/answer.json"],r[base+"receipt.json"],
                          prepare_source(docs[k]),c.pins["handoffs"][f"{k}/{n}"]["suffix"]))
    def trial(updated):
        adapter=render_handoff if updated else previous_adapter
        start=perf_counter()
        if updated:
            preflight(adapter)
        p=perf_counter() if updated else start
        for order,doc,w,rec,cues,target in cases:
            check(sha(adapter(order,doc,w,rec,cues).encode())==target,order["job_id"])
        hand=perf_counter()
        # Compare the same unshifted schedule, file leases and checks on both sides.
        check(play(c,events,tickets,resources,reopened,use_flow=updated)==control,"baseline mismatch")
        finish=perf_counter()
        return dict(preflight=p-start,handoffs=hand-p,queue_replay=finish-hand,total=finish-start)
    samples=[]
    for i in range(12):
        pair={name:trial(name=="updated") for name in
              (("control","updated") if i%2==0 else ("updated","control"))}
        if i:
            samples.append(pair)
    return dict(method="One warmup pair, then 11 alternating pairs. Both replay all 139 handoffs and 333 transports with private local leases. No model calls. Control uses the recovered formatter and ReadyReviews. Updated adds preflight, handoff validation and Corrections.",samples=samples,median=summary(samples))


def run(refresh=False):
    c,tickets,resources,quality,returns,handoffs=verify()
    deps=dependencies(c)
    catalogs=catalog(c,resources,quality)
    events=traces(c)
    recovered=recovery(c,events)
    plans={str(seconds):play(c,events,tickets,resources,quality["reopened"],seconds)
           for seconds in (0,15,30,60,90,120,140)}
    actual=plans["0"]
    src=read(CONTROL/"timing.json")["comparison"]["S60"]
    check(actual["seconds"]==src["seconds"] and actual["call_seconds"]==src["summed_call_seconds"]
          and actual["no_active"]==src["no_active"] and actual["peak"]==10
          and actual["peak_after_fallback"]==8 and actual["timeout_alone"]>=140,"recorded control")
    for plan in plans.values():
        check(plan["transports"]==333 and plan["call_seconds"]==actual["call_seconds"]
              and plan["corrected_reviews"]==19 and plan["peak_after_fallback"]<=8,"work lost")
    data=measure(c,events,tickets,resources,quality["reopened"],actual) if refresh else read(HERE/"measurements.json")
    check(len(data["samples"])==11 and data["median"]==summary(data["samples"]),"measurements")
    metrics=dict(recorded=actual,conditional={k:v for k,v in plans.items() if k!="0"},timeout=recovered,
                 method="Keep the original six source reopenings, all original source, audit and first combined calls, the early correction, three catalog-dependent reviews, timeout and retry fixed. Move the other 15 corrections as a block by the indicated seconds, including their gates, waits and model intervals. Zero credit for unmeasured handoff savings. No new generation.")
    outputs={"quality.json":quality,"returns.json":returns,"answers.json":c.answers,"handoffs.json":handoffs,
             "catalogs.json":catalogs,"schedules.json":metrics,"measurements.json":data}
    outputs["pins.json"]=dict(inputs=deps,outputs={f:pin(v) for f,v in outputs.items()})
    check(deps==dependencies(c) and archived_files()==c.pins,"inputs changed during replay")
    for name,value in outputs.items():
        path=HERE/name
        if refresh:
            path.write_bytes(encoded(value)+b"\n")
        else:
            check(path.read_bytes()==encoded(value)+b"\n",name+" drift")
    print("Verified S60 with 332 saved sessions. 33 source returns, 19 combined returns, 200 answers, 6 extra audits, 136 outputs.")
    print("Verified timeout, cleanup, fallback, exact transport retry and corrected source approval.")
    print("Local seconds",data["median"])
    for name,v in plans.items():
        print(name,v["seconds"],v["pages_per_hour"],v["no_active"],v["return_to_verified_median"])


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--measure",action="store_true")
    run(parser.parse_args().measure)

