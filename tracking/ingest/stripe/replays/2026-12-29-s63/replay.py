"""Offline replay of S63. Run without options to verify the saved replay."""
import argparse
from pathlib import Path
import gzip
import json
from statistics import median
from time import perf_counter

from capture import (CONTROL, ROOT, RULES, HERE, check, digest, encoded, inputs, read, sha)
import preflight
import capture
from validate_wiki import build_link_index, check_text, parse_frontmatter, split_frontmatter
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
    for f,change in close.items():
        check(expected.setdefault(f,change["before"])==change["before"],f+" baseline")
    for witness in read(CONTROL/"disputes-prior.json").values():
        expected[witness["owner"]] = witness["owner_sha"]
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
    check(prior==96 and len({j["raw_path"] for j in jobs.values()})==100,"capture count")
    return base


def routing(base, routes):
    """Reconstruct the full routing freeze with the approved historical link."""
    key = "wiki/stripe-index.md"
    lines = base[key].splitlines(keepends=True)
    changes = read(CONTROL/"index-repairs.json")
    check(list(changes)==["S2807"],"repair scope")
    repair = changes["S2807"]
    check(lines[repair["retain"]-1]==repair["original"],"retained owner")
    for edit in repair["history"]:
        offset = edit["line"]-1
        check(lines[offset]==edit["before"],"historical line")
        lines[offset]=edit["after"]
    fixed = "".join(lines).encode()
    scan = scan_index(fixed)
    lock = read(CONTROL/"routing-lock.json")
    check(scan==read(CONTROL/"routing-scan.json") and len(scan["duplicates"])==65
          and scan["index_sha256"]==lock["index"] and not conflicts(scan,routes,fixed)
          and digest(CONTROL/"routing-decisions.json")==lock["decisions"], "routing freeze")
    return dict(routes=len(routes["entries"]),other_duplicate_keys=len(scan["duplicates"]),
                conflicts=0, repaired_index=lock["index"])


def environment(manifest,snapshot,control,close):
    check(inputs()==control["inputs"] and len(control["inputs"])==363 and
          digest(HERE/"snapshot.json.gz")==control["snapshot"], "S63 control changed")
    check(len(close)==113 and control["installed"]=={k:v["after"] for k,v in close.items()}, "install")
    check(set(snapshot["original_rules"])==set(RULES), "prior rules")
    for name, expected in manifest["rules"].items():
        original = snapshot["original_rules"].get(name)
        check((sha(original.encode()) if original is not None else digest(ROOT/name))==expected, name)
    for name, key in [("selection.csv","selection_sha256"),("authorization.json","authorization_sha256")]:
        check(digest(CONTROL.parent/name)==manifest[key],name)


def state(control):
    actual = {name:digest(ROOT/name) for name in control["installed"]}
    check(actual==control["installed"], "some S63 files have moved on, omit --live for the archived replay")
    check(capture.state()==control["queue"], "queue has moved on")
    return capture.state()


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
    check(len(installed)==98, "installed placements")
    return installed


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
    check((typed,old_sources)==(111,55),"validated pages")
    for k,j in jobs.items():
        if "source/approved.json" in records[k]:
            approved = records[k]["source/approved.json"]["receipt"]
            chapter = approved["source_page"].split("\n---\n",1)[1].strip().split("\n## ",1)[0].strip()
            text = pages[j["source_target"]]
            check(text.count(chapter)==1 and text.splitlines().count(chapter.splitlines()[0])==1,
                  k+" installed chapter")
    dispute = pages["wiki/concepts/stripe-disputes.md"]
    fee = pages[jobs["S2661"]["source_target"]]
    check(all(x in dispute for x in ("> [!warning] Contradiction","**before** the deadline",
          "**at** the deadline","already answered or accepted","manual response"))
          and all(x in fee for x in ("> [!warning] Contradiction","losses_collector=application",
          "fees_collector=application","remain unresolved")), "missing disagreements")
    return dict(hashes=len(pages),typed=typed,old_sources=old_sources,documented_conflicts=2)


def main(record=False, live=False, measure=False):
    control, snapshot = read(HERE/"control.json"), archived("snapshot.json.gz")
    manifest, close = read(CONTROL/"manifest.json"), read(CONTROL/"close-plan.json")
    environment(manifest,snapshot,control,close)
    before = state(control) if live else None
    jobs = {j["id"]:j for j in manifest["jobs"]}
    records = {k:read(CONTROL/"reviews"/(k+".json")) for k in jobs}
    classification,matches,linked,routes,placements = (read(CONTROL/(name+".json")) for name in
                 ("classification-plan","matches-all","linked","routing-decisions","placement-orders"))
    base = documents(manifest,close,snapshot,matches,linked,jobs)
    scan = routing(base,read(CONTROL/"routes.json"))
    direct = classification["direct"]
    check(len(direct)==63 and len(classification["review_first"])==37 and
          set(classification["review_first"])=={k for k,r in records.items() if "triage/approved.json" in r}
          ==set(jobs)-set(direct),"routing partition")

    def freeze():
        return preflight.reservation(manifest,routes,direct,matches,linked,base,jobs)
    plan = freeze()
    events = [json.loads(line) for line in (CONTROL/"events.jsonl").read_text().splitlines()]
    schedules = timing.compare(events,records,control,plan)
    links = build_link_index()
    def original():
        return preflight.reconstruct(plan,jobs,records,base,links,False)
    def proposed():
        current = freeze()
        check(current==plan,"reservation drift")
        return preflight.reconstruct(current,jobs,records,base,links,True)
    def retries():
        return preflight.feedback(records,jobs,base,placements,snapshot)
    serial, parallel = original(), proposed()
    check(parallel["assembled"] == serial["assembled"] == close[plan.owner]["after"]
          and parallel["chapter_pins"]==serial["chapter_pins"],"assembly drift")
    feedback = retries()
    approvals = preflight.check_updates(jobs,records,base,placements)
    handoffs = verify.submissions(jobs,records,close,control)
    reports = verify.returns(records,control)
    reports["affected"] = verify.affected_fields(records,reports)
    groups,versions = verify.versions(snapshot,jobs,records,close)
    sections = check_sections(records,snapshot)
    pairs,reversals,quotes = verify.answers(jobs,records,snapshot,set(manifest["audit_job_ids"])|{"S2730"})
    checks = installed(snapshot,records,jobs,control,links)
    quality = dict(verified=checks, routing=scan, approved_placements=approvals,
                   groups=groups, combined_versions=versions, full_handoffs=len(handoffs),
                   returns=reports["reports"], requests=reports["requests"], reopened=len(reports["reopened"]),
                   local_returns=len(feedback["S2730"]), quotes=quotes, answers=len(pairs),
                   factual=sum(p["coverage"] is None for p in pairs.values()),
                   direct=sum(p["coverage"] is not None for p in pairs.values()),
                   additional=sum(bool(p["audit"]) for p in pairs.values()), reversals=reversals)
    check((quality["factual"],quality["direct"],quality["additional"])==(196,4,8),"answers")
    artifacts = {"chapters":parallel,"feedback":feedback,"schedules":schedules,
                 "answers":pairs,"corrections":reports,"quality":quality,"handoffs":handoffs,"sections":sections}
    def store(name,data):
        path = HERE/(name+".json")
        raw = encoded(data)+b"\n"
        if record and not path.exists():
            path.write_bytes(raw)
        check(path.read_bytes()==raw, "output differs "+name)
    for name,data in artifacts.items():
        store(name,data)
    if measure:
        def combined():
            start = perf_counter()
            proposed()
            one = perf_counter()
            retries()
            preflight.check_updates(jobs,records,base,placements)
            end = perf_counter()
            return dict(projections_ms=round((one-start)*1000,4),retry_and_placement_ms=round((end-one)*1000,4))
        observed = measured(original,combined)
        if record:
            store("measurements",observed)
        print("Local paired check ms",observed["medians"])
    data = read(HERE/"measurements.json")
    check(len(data["samples"])==11 and
          data["medians"]=={k:median(r[k] for r in data["samples"]) for k in data["samples"][0]},
          "stored paired checks")
    if live:
        check(before==state(control), "live changes")
    environment(manifest,snapshot,control,close)
    files = [p for p in HERE.iterdir() if p.suffix in {".py",".gz",".json"} and p.name!="pins.json"]
    pins = dict(artifacts={p.name:digest(p) for p in sorted(files)},
                implementation={f:digest(ROOT/f) for f in (*RULES,"scripts/stripe_section_review.py")})
    if record or live:
        store("pins",pins)
    else:
        saved = read(HERE/"pins.json")
        check(saved["artifacts"]==pins["artifacts"] and
              saved["implementation"]["scripts/stripe_section_review.py"]==
              pins["implementation"]["scripts/stripe_section_review.py"],"archive or helper changed")
    best = schedules["variants"][schedules["fastest_smallest"]]
    print("S63 verified",quality)
    print("Observed",schedules["control"]["seconds"],"projected",best["seconds"],
          "saved",best["saved"],"idle",best["idle"],"local ms added",data["medians"]["difference"])


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true",help="write missing replay artifacts only")
    parser.add_argument("--live", action="store_true",help="also verify the S63 checkpoint, queue and updated rules")
    parser.add_argument("--measure", action="store_true",help="time 11 paired local checks")
    args = parser.parse_args()
    main(args.record,args.live,args.measure)
