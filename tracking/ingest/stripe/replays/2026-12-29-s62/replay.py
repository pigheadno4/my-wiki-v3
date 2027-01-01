"""Offline replay of S62. Run without options to verify the saved replay."""
import argparse
from dataclasses import asdict
import gzip
import json
from statistics import median
from time import perf_counter

from capture import (CONTROL, ROOT, RULES, HERE, check, digest, encoded, inputs, read, sha)
import preflight
import timing
import verify
from stripe_ingest_merge import section
from stripe_ingest_preflight import scan_index, conflicts


def archived(name):
    return json.loads(gzip.decompress((HERE/name).read_bytes()))


def documents(manifest, close, snapshot, matches, linked, jobs):
    expected = dict(manifest["baselines"])
    for k in jobs:
        for linked_owner in [linked[k]["owners"], *(m["source_baselines"] for m in matches[k]["matches"])]:
            for name, version in linked_owner.items():
                check(expected.setdefault(name,version)==version, "inconsistent baseline "+name)
    index = "wiki/stripe-index.md"
    expected[index] = close[index]["before"]
    old = snapshot["base"]
    more = archived("linked-before.json.gz")
    check(not old.keys() & more.keys(), "overlapping snapshots")
    base = old | more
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
    check(prior==92 and len({j["raw_path"] for j in jobs.values()})==100,"capture count")
    return base


def routing(base, routes):
    """Use the original index for early work, and reconstruct the ordinary full freeze separately."""
    key = "wiki/stripe-index.md"
    lines = base[key].splitlines(keepends=True)
    changes = read(CONTROL/"index-repairs.json")
    check(list(changes)==["S0202"],"repair scope")
    repair = changes["S0202"]
    check(lines[repair["retain"]-1]==repair["original"],"retained owner")
    for edit in repair["history"]:
        offset = edit["line"]-1
        check(lines[offset]==edit["before"],"historical line")
        lines[offset]=edit["after"]
    fixed = "".join(lines).encode()
    scan = scan_index(fixed)
    lock = read(CONTROL/"routing-lock.json")
    check(scan==read(CONTROL/"routing-scan.json") and len(scan["duplicates"])==66
          and scan["index_sha256"]==lock["index"] and not conflicts(scan,routes,fixed)
          and digest(CONTROL/"routing-decisions.json")==lock["decisions"], "routing freeze")
    return dict(routes=len(routes["entries"]),other_duplicate_keys=len(scan["duplicates"]),
                conflicts=0, repaired_index=lock["index"])


def environment(manifest,snapshot,control,close):
    check(inputs()==control["inputs"] and len(control["inputs"])==353 and
          digest(HERE/"snapshot.json.gz")==control["snapshot"], "S62 control changed")
    check(len(close)==94 and control["installed"]=={k:v["after"] for k,v in close.items()}, "install")
    check(set(snapshot["original_rules"])==set(RULES), "prior rules")
    for name, expected in manifest["rules"].items():
        original = snapshot["original_rules"].get(name)
        check((sha(original.encode()) if original is not None else digest(ROOT/name))==expected, name)
    for name, key in [("selection.csv","selection_sha256"),("authorization.json","authorization_sha256")]:
        check(digest(CONTROL.parent/name)==manifest[key],name)


def state(control):
    actual = {name:digest(ROOT/name) for name in control["installed"]}
    check(actual==control["installed"], "some S62 files have moved on, omit --live for the archived replay")
    return {k:digest(CONTROL.parent/k) for k in ("status.json","checklist.json")}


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


def check_sections(records, snapshot):
    installed = {}
    for leader,r in records.items():
        if "merge/approved.json" in r:
            p = snapshot["packets"][leader+"/"+str(r["merge/approved.json"]["attempt"])]
            for k in p["contributors"]:
                row = records[k]["source/approved.json"]["receipt"]["suggestions"]["concepts"][0]
                context = p["changes"][row["target_path"]]["context"]
                check(row["anchor"].startswith("## ") and
                      row["proposed_markdown"] in section(context,row["anchor"][3:]).splitlines(),k+" installed section")
                installed[k] = row["anchor"]
    check(len(installed)==76, "installed placements")
    return installed


def main(write=False, live=False, measure=False):
    control, snapshot = read(HERE/"control.json"), archived("snapshot.json.gz")
    manifest, close = read(CONTROL/"manifest.json"), read(CONTROL/"close-plan.json")
    environment(manifest,snapshot,control,close)
    before = state(control) if live else None
    jobs = {j["id"]:j for j in manifest["jobs"]}
    plan, matches, linked, routes = (read(CONTROL/(name+".json")) for name in
                                    ("classification-plan","matches-all","linked","routing-decisions"))
    base = documents(manifest,close,snapshot,matches,linked,jobs)
    check(len(plan["review_first"])==68 and len(plan["direct"])==32,"partition")
    # Eligibility sees only original input. No classification results or answers.
    def windows():
        return preflight.windows(manifest,base,matches,linked,plan)
    early = windows()
    eligible = [k for k,w in early.items() if not w.reasons]
    check(len(eligible)==13 and len({early[k].target for k in eligible})==10,"early destinations")
    catalog = routing(base,read(CONTROL/"routes.json"))
    records = {k:read(CONTROL/"reviews"/(k+".json")) for k in jobs}
    check(set(plan["review_first"])=={k for k,r in records.items() if "triage/approved.json" in r}
          and all(routes[k]["chosen_owner"]==early[k].target for k in eligible), "route partition")
    orders = preflight.placements(jobs,base,records,routes)
    flags = preflight.inspect(jobs,records,snapshot,orders)
    check(windows()==early, "dependency recheck")
    check(len(flags["blocks"])==95 and all(row["replayed_lines"]==
          ([60,61] if row["owner"]=="S0633" else list(range(7,30))) for row in flags["evidence"].values()),
          "paired inputs")
    events = [json.loads(line) for line in (CONTROL/"events.jsonl").read_bytes().splitlines()]
    calls = timing.trace(events,records,control)
    pool = read(CONTROL/"pool.json")
    check(pool["peak"]==10 and not pool["fallback"] and not pool["failures"],"shared pool")
    schedule = timing.compare(calls,jobs,records,early)
    def original():
        return verify.submissions(jobs,records,close,control)
    submitted = original()
    groups, versions = verify.versions(snapshot,jobs,records,close)
    headings = check_sections(records,snapshot)
    returned = verify.returns(records,control)
    pairs, reversals, quotes = verify.answers(jobs,records,snapshot,manifest["audit_job_ids"])
    findings = preflight.evaluate(flags,returned)
    check(findings["reports_with_mechanical_signal"]==["S0633/1","S0633/2","S0868/1","S0868/2","S0868/3","S2534/2"]
          and len(findings["additional_placement_checks"])==5
          and findings["review_pairs_with_missing_evidence"]==["S0631/2","S2534/2","S2534/3"]
          and findings["duplicate_delivery"]==["S2534/4"],"regression signals")
    check(records["S0868"]["source/4/initial-validation.json"]==["KeyError('replace')"]
          and not records["S0868"]["source/4/validation.json"], "formatter recovery")
    returned["known_case_checks"] = verify.posthoc(records,snapshot,returned)
    quality = dict(captures=len(jobs),changed=92,new=8,direct=len(early),eligible=eligible,
                   review_first=68, source_attempts=len(submitted), combined_groups=groups,
                   combined_versions=versions, approved_source_answers=sum(p["coverage"] is None for p in pairs.values()),
                   approved_raw_answers=sum(p["coverage"] is not None for p in pairs.values()),
                   answer_book=digest(CONTROL/"answers.md"), fixed_audits=sum(p["audit"] is not None for p in pairs.values()),
                   installed_hashes=len(close), final_quotes=quotes, coverage_reversals=reversals,
                   reports=returned["reports"], requests=returned["requests"], catalog=catalog, **findings)
    check((quality["approved_source_answers"],quality["approved_raw_answers"],quality["fixed_audits"])==(152,48,6),
          "answer partition")
    outputs = {"quality":quality,"returns":returned,"answers":pairs,"schedules":schedule,"handoffs":submitted,
               "preflight":dict(windows={k:asdict(w) for k,w in early.items()},orders=orders,
                                installed_headings=headings, **flags)}
    if measure:
        def combined():
            original()
            start = perf_counter()
            check(windows()==early, "decision drift")
            split = perf_counter()
            proposal = preflight.placements(jobs,base,records,routes)
            check(proposal==orders and preflight.inspect(jobs,records,snapshot,proposal)==flags, "inspection drift")
            return dict(window_ms=round((split-start)*1000,4), placement_and_evidence_ms=round((perf_counter()-split)*1000,4))
        costs = measured(original,combined)
        print("Local medians (ms)", costs["medians"])
        if write:
            outputs["measurements"]=costs
    environment(manifest,snapshot,control,close)
    if live:
        check(state(control)==before,"live queue changed")
        print("All 94 current files match. Queue and checklist unchanged.")
    print("Source, combined, triage",quality["reports"],"answers",len(pairs),"extra checks",quality["fixed_audits"])
    print("S62 seconds", schedule["recorded"]["seconds"],"projected",schedule["estimates"]["spare"]["seconds"])
    if write:
        check(live and measure,"regeneration requires --live --measure")
        for label,value in outputs.items():
            (HERE/(label+".json")).write_bytes(encoded(value)+b"\n")
        pins = dict(queue=before, rules={name:digest(ROOT/name) for name in RULES},
                    original_rules=manifest["rules"], helper=digest(ROOT/"scripts/stripe_draft_preflight.py"),
                    tests=digest(ROOT/"tests/test_stripe_draft_preflight.py"),
                    replay={p.name:digest(p) for p in sorted(HERE.iterdir()) if p.name!="pins.json"
                            and p.suffix in (".json",".gz",".py")})
        (HERE/"pins.json").write_bytes(encoded(pins)+b"\n")
    pins = read(HERE/"pins.json")
    check(all(digest(HERE/name)==v for name,v in pins["replay"].items()) and
          pins["helper"]==digest(ROOT/"scripts/stripe_draft_preflight.py") and
          pins["original_rules"]==manifest["rules"],"replay pins")
    if live:
        check(before==pins["queue"] and all(digest(ROOT/name)==v for name,v in pins["rules"].items()) and
              pins["tests"]==digest(ROOT/"tests/test_stripe_draft_preflight.py"), "checkout changed")
    for label,value in outputs.items():
        check((HERE/(label+".json")).read_bytes()==encoded(value)+b"\n", label+" mismatch")
    print("Verified original records and replay outputs.")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live",action="store_true",help="also verify current installed files, rules and queue")
    parser.add_argument("--measure",action="store_true",help="benchmark again and print local medians")
    parser.add_argument("--write",action="store_true",help="regenerate replay outputs here only")
    main(**vars(parser.parse_args()))
