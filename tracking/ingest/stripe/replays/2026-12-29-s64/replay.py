"""Offline replay of S64. Run without options to verify the saved replay."""
import argparse
from pathlib import Path
import os
import sys
import json
from statistics import median
from time import perf_counter

from capture import (CONTROL, ROOT, RULES, HERE, check, digest, encoded, inputs, read, sha)
import identity
import prepare
import capture
from validate_wiki import build_link_index, check_text, parse_frontmatter, split_frontmatter
import timing
import verify
from stripe_ingest_preflight import scan_index, conflicts


sys.path.insert(0, str(CONTROL))
import validate_round


def documents(manifest, close, snapshot, matches, linked, jobs, records):
    expected = dict(manifest["baselines"])
    for k in jobs:
        for linked_owner in [linked[k]["owners"], *(m["source_baselines"] for m in matches[k]["matches"])]:
            for name, version in linked_owner.items():
                check(expected.setdefault(name,version)==version, "inconsistent baseline "+name)
    for f,change in close.items():
        check(expected.setdefault(f,change["before"])==change["before"],f+" baseline")
    token = records["S4745"]["source/support.json"]
    expected[token["owner"]] = token["approval"]
    base = snapshot["base"]
    check({k:sha(v.encode()) for k,v in base.items()}=={k:v for k,v in expected.items() if v},
          "snapshot baseline")
    check(all(close[k]["before"]==v for k,v in expected.items() if k in close), "close baseline")
    prior = 0
    for k,j in jobs.items():
        check(k==j["job_id"] and j["provider"]=="stripe" and len(j["questions"])==2, k)
        for field,stamp in (("raw_path","raw_sha256"),("prior_raw","prior_sha256"),("diff_path","diff_sha256")):
            if not j[field]:
                check(field!="raw_path" and j["status"]=="new" and not j[stamp], k+" missing evidence")
                continue
            text = (ROOT/j[field]).read_bytes()
            check(sha(text)==j[stamp],k+" "+field)
            if field!="diff_path":
                check(text.startswith(("<!-- Source URL: "+j["canonical_url"]+" -->\n").encode()),k+" URL")
        check(bool(j["prior_raw"])==bool(j["diff_path"])==(j["status"]=="changed"), k+" pair")
        prior += bool(j["prior_raw"])
    check(prior==39 and len({j["raw_path"] for j in jobs.values()})==100,"capture count")
    return base


def routing(base, routes):
    check(not read(CONTROL/"index-repairs.json"),"unexpected index repair")
    fixed = base["wiki/stripe-index.md"].encode()
    scan = scan_index(fixed)
    lock = read(CONTROL/"routing-lock.json")
    check(scan==read(CONTROL/"routing-scan.json") and len(scan["duplicates"])==65
          and scan["index_sha256"]==lock["index"] and not conflicts(scan,routes,fixed)
          and digest(CONTROL/"routing-decisions.json")==lock["decisions"], "routing freeze")
    return dict(routes=len(routes["entries"]),other_duplicate_keys=len(scan["duplicates"]),
                conflicts=0, frozen_index=lock["index"])


def environment(manifest,snapshot,control,close):
    check(inputs()==control["inputs"] and len(control["inputs"])==368 and
          digest(HERE/"snapshot.json.gz")==control["snapshot"], "S64 control changed")
    check(len(close)==135 and control["installed"]=={k:v["after"] for k,v in close.items()}, "install")
    check(set(snapshot["original_rules"])==set(RULES), "prior rules")
    for name, expected in manifest["rules"].items():
        original = snapshot["original_rules"].get(name)
        check((sha(original.encode()) if original is not None else digest(ROOT/name))==expected, name)
    for name, key in [("selection.csv","selection_sha256"),("authorization.json","authorization_sha256")]:
        check(digest(CONTROL.parent/name)==manifest[key],name)


def state(control,read_catalogs):
    check(control["queue"]==capture.state(), "campaign changed")
    return capture.installed_status(read_catalogs,control["installed"])


def measured(original, new):
    """Alternate order to avoid giving one path a consistent cache advantage."""
    original()
    new()
    rows = []
    for n in range(11):
        row = {}
        pair = [("prior",original),("combined",new)]
        for label, run in (pair if n%2==0 else pair[::-1]):
            start = perf_counter()
            result = run()
            row[label] = round((perf_counter()-start)*1000,4)
            if label=="combined":
                row.update(result)
        row["difference"] = round(row["combined"]-row["prior"],4)
        rows.append(row)
    return dict(unit="milliseconds",warmup_pairs=1,order="alternating, prior first on pair one",
                samples=rows,medians={k:median(row[k] for row in rows) for k in rows[0]})


def installed(snapshot,records,jobs,control,links):
    pages = dict(snapshot["catalogs"])
    index = pages["wiki/stripe-index.md"]
    old_sources = 0
    for k,r in records.items():
        j = jobs[k]
        if "source/approved.json" in r:
            src = j["source_target"]
            pages[src] = r["source/approved.json"]["receipt"]["source_page"]
            check("[["+Path(src).stem in index and "[["+Path(j["concept_path"]).stem in index,k+" index")
        else:
            check(index.count("[["+j["raw_path"][:-3]+"|")==1,k+" direct entry")
        if "merge/approved.json" in r:
            packet = snapshot["packets"][k+"/"+str(r["merge/approved.json"]["attempt"])]
            pages.update({f:v["context"] for f,v in packet["changes"].items()})
    check({f:sha(text.encode()) for f,text in pages.items()} == control["installed"],"reconstructed output")
    errors = []
    typed = 0
    for f,text in pages.items():
        if f not in ("wiki/stripe-index.md","wiki/log.md"):
            check_text(ROOT/f,text,links,errors)
            typed += 1
        if f.startswith("wiki/sources/") and f in snapshot["base"]:
            def raw_files(page):
                return parse_frontmatter(split_frontmatter(page)[0])["raw_files"]
            old = raw_files(snapshot["base"][f])
            check([x for x in raw_files(text) if x in old]==old,f+" prior attachments")
            old_sources += 1
    check(not errors,errors[:5])
    check((typed,old_sources)==(133,21),"validated pages")
    for k,j in jobs.items():
        if "source/approved.json" in records[k]:
            approved = records[k]["source/approved.json"]["receipt"]
            chapter = approved["source_page"].split("\n---\n",1)[1].strip().split("\n## ",1)[0].strip()
            text = pages[j["source_target"]]
            check(text.count(chapter)==1 and text.splitlines().count(chapter.splitlines()[0])==1,
                  k+" installed chapter")
    return dict(hashes=len(pages),typed=typed,prior_sources=old_sources)


def main(record=False, live=False, measure=False):
    os.chdir(ROOT)
    control,snapshot,manifest,routes,jobs,records = prepare.load()
    close = read(CONTROL/"close-plan.json")
    environment(manifest,snapshot,control,close)
    before = state(control,snapshot["catalogs"]) if live else None
    check(validate_round.verify(CONTROL,False)==read(CONTROL/"quality.json"),"original ledger")
    base = documents(manifest,close,snapshot,read(CONTROL/"matches-all.json"),read(CONTROL/"linked.json"),
                     jobs,records)
    scan = routing(base,read(CONTROL/"routes.json"))
    classification = read(CONTROL/"classification-plan.json")
    check(len(classification["direct"])==22 and len(classification["review_first"])==78 and
          set(classification["review_first"])=={k for k,r in records.items() if "triage/approved.json" in r}
          ==set(jobs)-set(classification["direct"]),"routing partition")

    # A regular archival replay uses the pinned text versions. Live verification
    # additionally requires the rule files still to match the new versions.
    helper = "scripts/stripe_correction_order.py"
    implementation = {f:digest(ROOT/f) for f in (*RULES,helper)}
    frozen = implementation if live or record else read(HERE/"pins.json")["implementation"]
    check(frozen[helper]==implementation[helper],"helper drift")
    def rebuild():
        return prepare.frozen_inputs(manifest,routes,base,records,frozen)
    p = rebuild()
    owners, prepared = prepare.plan(p)
    commitment = capture.pin(prepared)
    # The keys below are for evaluation only. The preparer sees no returned reports.
    cases = identity.compare(p,records,prepared["legacy_checks"])
    current, checked = prepare.plan(rebuild())
    check(capture.pin(checked)==commitment,"plan drift")
    attempts = prepare.validate_attempts(p,records,owners,current,identity.project,identity.validate)
    events = [json.loads(line) for line in (CONTROL/"events.jsonl").read_text().splitlines()]
    calls = timing.trace(events,records,control)
    first_merge = min(a for key,(a,b) in calls.items() if key[1]=="merge")
    check(all(calls[k,"source",a["attempt"],"reviewer",1][1] <= first_merge
              for k,a in p["approvals"].items())
          and all(b<=first_merge for key,(a,b) in calls.items() if key[1]=="route-audit"),
          "preparation needed a later approval")
    handoffs = verify.submissions(jobs,records,close,control,attempts)
    groups,versions = verify.versions(snapshot,jobs,records,close)
    reports = verify.returns(records,control)
    reports["affected"] = verify.affected_fields(records,reports)
    dependencies = verify.dependencies(prepared,checked,records,reports,snapshot,calls)
    schedules = timing.compare(events,calls,dependencies)
    sample = manifest["audit_job_ids"]
    pairs,repairs,quotes = verify.answers(jobs,records,snapshot,sample)
    validation = installed(snapshot,records,jobs,control,build_link_index())
    first = sum(a["attempt"]==1 for a in p["approvals"].values())
    first_merge_pass = sum(r.get("merge/approved.json",{}).get("attempt")==1 for r in records.values())
    quality = dict(verified=validation, routing=scan, captures=len(jobs), groups=groups,
                   first_draft=first, factual_jobs=len(p["jobs"]), first_combined=first_merge_pass,
                   combined_versions=versions, full_handoffs=len(handoffs), attempts=len(attempts),
                   returns=reports["reports"], requests=reports["requests"], reopened=len(reports["reopened"]),
                   coverage_repairs=repairs, identities=cases, quotes=quotes, answers=len(pairs),
                   factual=sum(p["coverage"] is None for p in pairs.values()),
                   direct=sum(p["coverage"] is not None for p in pairs.values()),
                   additional=sum(bool(p["audit"]) for p in pairs.values()),
                   companions=sum(len(e) for e in prepared["data"]["evidence"].values()),
                   paired_deliveries=len(dependencies["matches"]), report_deliveries=len(control["delivery"]),
                   new_model_calls=0)
    check((quality["factual"],quality["direct"],quality["additional"],first,first_merge_pass)==(194,6,6,81,36),
          "answer or acceptance counts")
    check(capture.pin(prepared)==commitment,"prepared inputs were modified")
    artifacts = dict(plan=prepared,attempts=attempts,schedules=schedules,answers=pairs,
                     corrections=reports,quality=quality,handoffs=handoffs,dependencies=dependencies)
    def store(name,data):
        path = HERE/(name+".json")
        raw = encoded(data)+b"\n"
        if record and not path.exists():
            path.write_bytes(raw)
        check(path.read_bytes()==raw, "output differs "+name)
    for name,data in artifacts.items():
        store(name,data)
    if measure or (record and not (HERE/"measurements.json").exists()):
        def original():
            check(verify.submissions(jobs,records,close,control,attempts)==handoffs,"handoff drift")
        def combined():
            original()
            start = perf_counter()
            owner_map,early = prepare.plan(p)
            one = perf_counter()
            refreshed,now = prepare.plan(p)
            check(prepare.validate_attempts(p,records,owner_map,refreshed,identity.project,
                                           lambda *args:None)==attempts,"order mismatch")
            two = perf_counter()
            check(verify.dependencies(early,now,records,reports,snapshot,calls)==dependencies,"binding drift")
            end = perf_counter()
            return dict(plan_ms=round((one-start)*1000,4),refresh_and_identity_ms=round((two-one)*1000,4),
                        attachment_ms=round((end-two)*1000,4))
        observed = measured(original,combined)
        if record:
            store("measurements",observed)
        print("New local paired checks in ms",observed["medians"])
    data = read(HERE/"measurements.json")
    check(len(data["samples"])==11 and all(r["difference"]==round(r["combined"]-r["prior"],4)
          for r in data["samples"]) and data["medians"]=={k:median(r[k] for r in data["samples"])
          for k in data["samples"][0]}, "local timings")
    if live:
        check(before==state(control,snapshot["catalogs"]), "live changes")
        print("Updates outside S64",before)
    environment(manifest,snapshot,control,close)
    files = [p for p in HERE.iterdir() if p.suffix in {".py",".gz",".json"} and p.name!="pins.json"]
    store("pins",dict(artifacts={p.name:digest(p) for p in sorted(files)}, implementation=frozen,
                      tests=digest(ROOT/"tests/test_stripe_correction_order.py")))
    print("S64 verified",quality["returns"],"answers",len(pairs),"reopened",quality["reopened"],
          "approved output hashes",validation["hashes"])
    print("Observed seconds",schedules["observed"]["seconds"],"conditional seconds",
          schedules["scenarios"]["full_window"]["seconds"],"local ms added",data["medians"]["difference"])


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",action="store_true",help="create missing replay artifacts once")
    parser.add_argument("--live",action="store_true",help="also check the live S64 checkpoint and new rules")
    parser.add_argument("--measure",action="store_true",help="repeat local timing checks without replacing results")
    main(**vars(parser.parse_args()))
