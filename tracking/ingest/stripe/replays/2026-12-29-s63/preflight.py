"""Read-only chapter replay and retry checks. Never issue role calls or change a receipt."""
from collections import defaultdict
from dataclasses import asdict
from pathlib import Path

from capture import CONTROL, ROOT, check, pin, read, sha
import stripe_section_review as ss
from stripe_draft_preflight import Placement, companion, fingerprint, place, shared_block, verify_pair
from stripe_ingest_merge import digest
from validate_wiki import check_text


def reservation(manifest,routes,direct,matches,linked,base,jobs):
    owner = jobs["S2795"]["source_target"]
    cleared = {k:[] for k,j in jobs.items() if j["source_target"] == owner}
    # Treat the two disputes components as related. Payout details waits on
    # the routed payouts list as well as any links found on either date.
    cleared["S2804"] = ["S2803"]
    cleared["S2818"] = ["S2821"]
    return ss.reserve(manifest,routes,direct,matches,linked,base[owner],
                      base[jobs["S2795"]["concept_path"]],lambda f:(ROOT/f).read_text(),cleared)


def chapter(job,body):
    parts = ["## "+ss.chapter_title(job), body["summary"].strip(), body["details"].strip()]
    if body["change"]:
        parts.append(body["change"].strip())
    parts.append("Evidence — [["+job["raw_path"][:-3]+"|"+job["title"]+", December 29]] · "+body["locator"])
    return "\n\n".join(parts)


def reconstruct(plan,jobs,records,base,links,independent):
    """Build from the saved worker fields, checking the historical serial output at every step."""
    origin = base[plan.owner]
    old = origin
    chapters, pins, attempts = {}, {}, {}
    for k in plan.order:
        r,j = records[k],jobs[k]
        approved = r["source/approved.json"]
        for n in range(1,approved["attempt"]+1):
            p = f"source/{n}/"
            part = chapter(j,r[p+"worker/answer.json"])
            control = ss.render(old,j,part)
            check(control == r[p+"receipt.json"]["source_page"], k+" serial render")
            single = ss.render(origin,j,part) if independent else control
            errors = []
            check_text(ROOT/plan.owner,single,links,errors)
            check(not errors,errors)
            verdict = r[p+"reviewer/answer.json"]["verdict"]
            check((verdict=="approved") == (n==approved["attempt"]), k+" reviewed sequence")
            attempts[k+"/"+str(n)] = dict(text=digest(part), projected_candidate=digest(single),
                                         original_candidate=digest(control), original_verdict=verdict,
                                         original_review=pin(r[p+"reviewer/answer.json"]))
        chapters[k] = part
        pins[k] = fingerprint([plan.version,j,part])
        old = control
    check(len(chapters)==11 and len(attempts)==15, "shared source attempts")
    if independent:
        merged = ss.assemble(plan,plan,origin,jobs,dict(reversed(list(chapters.items()))),pins)
        check(merged == old and all(merged.count(v)==1 for v in chapters.values()),"assembled page")
        errors = []
        check_text(ROOT/plan.owner,merged,links,errors)
        check(not errors,errors)
    return dict(plan=asdict(plan), attempts=attempts, chapter_pins=pins, assembled=digest(old))


def heading_scan(jobs,records,base):
    by_owner = defaultdict(dict)
    for k,j in jobs.items():
        if "source/approved.json" in records[k]:
            by_owner[j["source_target"]][k] = ss.chapter_title(j)
    return {k:issues for f,titles in by_owner.items()
            for k,issues in ss.collisions(base.get(f,""),titles).items()}


def unresolved(reports, hits=()):
    try:
        ss.retry_check(reports,{},prior_hits=hits)
    except ValueError:
        return True
    return False


def feedback(records,jobs,base,placements,snapshot):
    flagged = {}
    # Scan all original returns without the later resolutions.
    for k,r in records.items():
        for f,review in r.items():
            if not f.endswith("/reviewer/answer.json") or review["verdict"] != "changes_requested":
                continue
            holds = ss.retry_holds(review)
            if holds:
                check(unresolved([review]),"missing hold")
                flagged[k+"/"+f.split("/reviewer/")[0]] = holds
    check(flagged=={"S2980/source/1":["evidence"],"S2980/source/2":["evidence"],
                    "S3009/source/1":["placement"]}, "unmatched retry check")
    # Check title reservations across all 98 chapters. Do not use the final
    # title for the initial check.
    aliases = heading_scan(jobs,records,base)
    check(aliases=={"S3009":[16]},"unexpected title collision")
    k = "S3009"
    r,j = records[k],jobs[k]
    report = r["source/1/reviewer/answer.json"]
    amendment = read(CONTROL/"amended-headings.json")[k]
    title = amendment["title"]
    order = r["source/3/input.json"]
    old = base[j["source_target"]]
    check(amendment == r["source/2/superseded-heading.json"]
          and amendment["report"] == amendment["evidence"] == pin(report)
          and amendment["approval_superseded"] == pin(r["source/2/reviewer/answer.json"])
          and amendment["pin"] == order["coordinator_order"] and title == order["chapter_title"]
          and amendment["concept_sha256"] == placements[k]["version"]
          and amendment["section"] == placements[k]["heading"]
          and amendment["target"] == placements[k]["target"]
          and amendment["prior_title"] == j["title"] and "chapter_title" not in r["source/2/input.json"]
          and not heading_scan(jobs|{k:j|dict(title=title)},records,base), "unresolved title")
    new_title = ss.chapter_title(j|dict(title=title))
    page = r["source/approved.json"]["receipt"]["source_page"]
    check(page.splitlines().count("## "+new_title)==1 and old.splitlines()[15] in page.splitlines()
          and r["source/approved.json"]["attempt"]==3, "ambiguous final guide")
    decision = ss.retry_check([report],{(fingerprint(report),"placement"):fingerprint(amendment)})

    # Local validator stops are separate from independent reviewer returns.
    hints = []
    r = records["S2730"]
    for n in range(1,6):
        prefix = f"source/{n}/"
        body = r[prefix+"worker/answer.json"]
        matches = ss.placeholder_hits(body["details"])
        if n == 5:
            check(not matches and not r[prefix+"validation.json"] and "route-audit/approved.json" in r,
                  "targeted correction")
            continue
        check(len(matches)==1 and matches[0]["inside_word"] and matches[0]["match"]=="fill in"
              and "prefill information" in matches[0]["context"] and unresolved([],matches)
              and r[prefix+"validation.json"] == [jobs["S2730"]["source_target"]+":18: leftover placeholder text"],
              "missed placeholder")
        guide = dict(findings=matches, field="details", rendered_line=18,
                     instruction="Paraphrase the surrounding prose about supplying known information. Keep quotes exact.")
        hints.append(dict(attempt=n, feedback=guide,
                          decision=ss.retry_check([],{},prior_hits=matches,guide=guide)))

    # Rebuild both role inputs privately for the missing-evidence case.
    # Neither the synthesized pair nor this hold is a new content approval.
    k = "S2980"
    r = records[k]
    history = read(CONTROL/"disputes-prior.json")
    check(set(history)=={"S2983","S2984","S2986"} and
          snapshot["packets"]["S2968/1"]["proof"][k]["earlier_december_captures"]==history,
          "earlier Smart Disputes proofs")
    proof = {}
    for key,item in history.items():
        root = CONTROL.parent/item["archive"]
        a = read(root/"reviews"/(key+".json"))["source/approved.json"]
        job, = [j for j in read(root/"manifest.json")["jobs"] if j["id"]==key]
        issued = read(root/"provenance.json")[key]
        historical = a["receipt"]["source_page"].split("\n---\n",1)[1].strip().split("\n## ",1)[0]
        check(issued["review_sha256"]==item["review"] and issued["chapter_sha256"]==digest(historical)
              and historical.splitlines()[0] == item["heading"]
              and historical.split("\n",1)[1].strip() in
              base[item["owner"]].split(item["heading"]+"\n",1)[1].split("\n## ",1)[0]
              and "> [!warning] Contradiction" in base[item["owner"]].split(item["heading"]+"\n",1)[1].split("\n## ",1)[0]
              and
              issued["evidence_sha256"]==item["sha"], key+" prior approval")
        proof[key] = ss.prior_companion(job,a,item,base[item["owner"]],(ROOT/item["raw"]).read_text())
    required = {key:fingerprint(value) for key,value in proof.items()}
    pairs = {}
    for n in (2,3):
        name = k+"/"+str(n)
        order = r[f"source/{n}/input.json"]
        old_block = snapshot["blocks"][name]
        route = Placement(**placements[k])
        check(old_block == shared_block(route,order,[],{}), "unexpected original evidence")
        expected = shared_block(route,order,list(proof.values()),required)
        actual = [snapshot["actual"][name+"/"+role] for role in ("worker","reviewer")]
        check(not any(line in prompt for value in proof.values() for line in value["lines"].values()
                      for prompt in actual), "prior excerpts already supplied")
        verify_pair(old_block,old_block,*actual)
        revised = [p.replace(old_block,expected) for p in actual]
        matched = verify_pair(expected,expected,*revised)
        reports = [r[f"source/{i}/reviewer/answer.json"] for i in range(1,n)]
        cleared = ss.retry_check(reports,{(fingerprint(rv),"evidence"):fingerprint(required) for rv in reports})
        pairs[name] = dict(old=digest(old_block), proposed=matched, decision=cleared)
    check(r["source/approved.json"]["attempt"]==3 and
          "prepares a tailored evidence packet" in r["source/approved.json"]["body"]["answers"][0],
          "preserve narrower approved answer")

    # Positive control. Check the actual frozen prompts on both sides.
    k = "S2718"
    r = records[k]
    side = r["source/1/downstream.json"]["linked_current_evidence"]["S2661"]
    linked = companion(jobs["S2661"],records["S2661"]["source/approved.json"],side["approval"],
                       sorted(map(int,side["passages"])),(ROOT/side["path"]).read_text())
    check(linked["lines"]==side["passages"] and linked["owner"]==side["owner"]
          and linked["heading"]==side["dated_heading"] and linked["sha256"]==side["sha"],k)
    block = shared_block(Placement(**placements[k]),r["source/2/input.json"],
                         [linked],{"S2661":fingerprint(linked)})
    paired = verify_pair(block,snapshot["blocks"]["S2718/2"],snapshot["actual"]["S2718/2/worker"],
                         snapshot["actual"]["S2718/2/reviewer"])
    return dict(detected=flagged, collisions=aliases, S3009=decision, S2730=hints,
                S2980=dict(pairs=pairs,required=required,lines=sum(len(p["lines"]) for p in proof.values())),
                S2718=paired)


def check_updates(jobs,records,base,placements):
    clean = 0
    for k,r in records.items():
        if "source/approved.json" in r:
            j = jobs[k]
            rec = r["source/approved.json"]["receipt"]
            update, = rec["suggestions"]["concepts"]
            place(Placement(**placements[k]),j,base[j["concept_path"]],update)
            check(not ss.placeholder_hits(rec["source_page"]) and
                  not ss.placeholder_hits(update["proposed_markdown"]), k+" final validator")
            clean += 1
    check(clean==98,"approved proposals")
    return clean
