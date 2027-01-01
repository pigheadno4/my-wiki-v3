"""Freeze S64 prerequisites from routing, raw documents and first approvals only."""
from collections import defaultdict
from pathlib import Path
import gzip
import json
import re

from capture import HERE, CONTROL, ROOT, RULES, check, digest, pin, read, sha
import stripe_correction_order as orders
from stripe_draft_preflight import fingerprint
from stripe_section_review import chapter_title
from stripe_ingest_merge import section


def load():
    control = read(HERE/"control.json")
    check(digest(HERE/"snapshot.json.gz") == control["snapshot"], "snapshot")
    snapshot = json.loads(gzip.decompress((HERE/"snapshot.json.gz").read_bytes()))
    manifest = read(CONTROL/"manifest.json")
    routes = read(CONTROL/"routing-decisions.json")
    jobs = {j["id"]:j for j in manifest["jobs"]}
    records = {k:read(CONTROL/"reviews"/(k+".json")) for k in jobs}
    return control, snapshot, manifest, routes, jobs, records


def frozen_inputs(manifest, routes, base, records, pinned_rules=None):
    """Expose no reviewer returns, downstream evidence lists, final pages or timing to preparation."""
    approved, texts, pins, audits, facts = {}, {}, {}, {}, {}
    for j in manifest["jobs"]:
        k = j["id"]
        if routes[k]["disposition"] == "raw_reference":
            continue
        facts[k] = j
        r = records[k]
        a = min((v for f,v in r.items() if f in ("source/before-merge-approval.json",
                                                   "source/approved.json")), key=lambda v:v["attempt"])
        p = f'source/{a["attempt"]}/'
        check(a["job"] == k and a["receipt"] == r[p+"receipt.json"] and a["review"] == r[p+"reviewer/answer.json"]
              and a["review"]["verdict"]=="approved" and a["review"]["review_scope"]=="full"
              and not a["review"]["required_changes"], k+" first approval")
        approved[k] = a
        pins[k] = pin(a)
        texts[j["raw_path"]] = (ROOT/j["raw_path"]).read_text()
        if k in manifest["audit_job_ids"]:
            audit = r["route-audit/approved.json"]
            check(audit["approval"] == pins[k] and audit["result"]["verdict"] == "pass",k+" sample")
            audits[k] = pin(audit)
    check(len(facts)==97 and set(audits)==set(manifest["audit_job_ids"]),"initial inputs")

    # Two earlier references available on the original topics or linked owners.
    # The preview article's filename is misleading. Use the title, version and raw URL.
    preview, = (name for name in read(CONTROL/"linked.json")["S2473"]["owners"]
                if "signals-api" in name)
    token = "wiki/sources/source-stripe-terminal-locations-and-zones.md"
    earlier = []
    for key, owner, title, url, stamp in [
        ("S2506", preview, "December 29, 2026 · Updates the Signals API preview",
         "https://docs.stripe.com/changelog/endive/2026-12-16/makes-the-signals-api-generally-available",
         "2026-12-29"),
        ("terminal-token-november", token, "November 2026 Terminal Connection Token Object",
         "https://docs.stripe.com/api/terminal/connection_tokens/object", "2026-11-07")
    ]:
        page = base[owner]
        if owner == token:
            check(Path(owner).stem+"#"+title in base["wiki/concepts/stripe-terminal.md"], "token link")
        else:
            check(sha(page.encode()) == manifest["baselines"][owner], "preview baseline")
        matches = []
        for path in re.findall(r"\[\[(raw/stripe-[^|\]]+)",section(page,"Raw Sources")):
            if not path.endswith("-"+stamp):
                continue
            path += ".md"
            raw = (ROOT/path).read_text()
            if raw.startswith("<!-- Source URL: "+url+" -->\n"):
                matches.append((path,raw))
        check(len(matches)==1, key)
        path, text = matches[0]
        texts[path] = text
        earlier.append((key,owner,sha(page.encode()),page,title,url,path,sha(text.encode())))
    active = pinned_rules or {f:digest(ROOT/f) for f in (*RULES, "scripts/stripe_correction_order.py")}
    scope = dict(rules=fingerprint([manifest["rules"], active]),
                 routes=fingerprint(routes), audits=fingerprint(audits),
                 catalog=digest(CONTROL/"routing-lock.json"), approvals=fingerprint(pins),
                 topics=fingerprint({j["concept_path"]:manifest["baselines"][j["concept_path"]]
                                     for j in facts.values()}))
    return dict(manifest=manifest, routes=routes, jobs=facts, base=base,
                approvals=approved, pins=pins, earlier=earlier, texts=texts, scope=scope)


def plan(inputs):
    p = inputs
    access = p["texts"].__getitem__
    owners = orders.owners(p["manifest"],p["routes"],p["base"],access)
    historical = [orders.earlier_document(*args, access(args[-2])) for args in p["earlier"]]
    links = orders.prepare_links(p["jobs"],access,p["approvals"],p["pins"],historical)
    # S64 orders were serial within a physical owner. Confirm no other linked
    # same-round inputs on the first approved attempts in the separate audit.
    explicit = {k:[] for k in p["jobs"]}
    data = orders.dependencies(owners, explicit, links, p["scope"])
    flags = {}
    for owner in owners.values():
        for i,k in enumerate(owner.order):
            j = p["jobs"][k]
            if owner.inherited and i and owner.url != j["canonical_url"]:
                flags[k] = dict(page=owner.url, chapter=j["canonical_url"], predecessor=owner.order[i-1])
    data["legacy_checks"] = flags
    return owners, data


def validate_attempts(inputs, records, owners, current, projected, validator):
    """Use the actual predecessor in each attempt, including obsolete approvals."""
    by_version = defaultdict(dict)
    for k in inputs["jobs"]:
        for name in ("source/before-merge-approval.json","source/approved.json"):
            if name in records[k]:
                approval = records[k][name]
                by_version[k][sha(approval["receipt"]["source_page"].encode())] = approval
    rows = {}
    for path, owner in owners.items():
        for i,k in enumerate(owner.order):
            j,r = inputs["jobs"][k], records[k]
            for n in range(1,r["source/approved.json"]["attempt"]+1):
                key = f"{k}/{n}"
                p = f"source/{n}/"
                order = r[p+"input.json"]
                check(order["attempt"]==n and r[p+"chapter-preflight.json"]["title"]==chapter_title(j),key)
                previous = by_version[owner.order[i-1]][order["source_baseline"]] if i else None
                old = previous["receipt"]["source_page"] if i else inputs["base"].get(path,"")
                kwargs = dict(approved=previous,approval_hash=pin(previous) if previous else None)
                args = (owner,current[path],j,order,inputs["texts"][j["raw_path"]],old)
                page_url = orders.check_order(*args,**kwargs)
                rebuilt = p+"receipt.json" not in r
                if rebuilt:
                    check(r[p+"validation.json"] == ["ValueError('canonical url')"] and
                          page_url != j["canonical_url"] and owner.inherited and previous,key+" old failure")
                    receipt = projected(j, order, old, r[p+"worker/answer.json"])
                else:
                    receipt = r[p+"receipt.json"]
                orders.check_order(*args,candidate=receipt["source_page"],**kwargs)
                validator(j, order, receipt, page_url, rebuilt)
                rows[key] = dict(owner=path, page_url=page_url, chapter_url=j["canonical_url"],
                                 prior=order["source_baseline"], candidate=pin(receipt),
                                 rebuilt_for_local_check_only=rebuilt)
    check(len(rows)==120 and sum(x["rebuilt_for_local_check_only"] for x in rows.values())==2,
          "attempt coverage")
    return rows
