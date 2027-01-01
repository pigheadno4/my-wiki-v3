"""Candidate checks. No scores, grades, corrected prose or result lookups."""
from evidence import ROOT, check, pin
from stripe_correction_prep import prepare
from stripe_refresh_review import Capture, Guide, prepare_source, source_findings

LINK = "raw/stripe-billing-revenue-recovery-smart-retries-2026-11-07.md"


def guides(c):
    out = {}
    for k, j in c.jobs.items():
        current, previous = (Capture(j["canonical_url"], j[path], j[stamp], (ROOT / j[path]).read_text())
                             for path, stamp in (("raw_path", "raw_sha256"), ("prior_raw", "prior_sha256")))
        linked = None
        if j["canonical_url"].endswith("/invoicing/automatic-collection"):
            linked = Capture("https://docs.stripe.com/billing/revenue-recovery/smart-retries", LINK,
                             "e20040b66fb0ff1f0960435f3d6485f9b99bdee8f101e54cd6f0f99ac2fa0d79",
                             (ROOT / LINK).read_text())
        out[k] = Guide(current, previous, linked=linked)
    return out


def source_scan(c, docs):
    rows = {}
    for k, guide in docs.items():
        cues = prepare_source(guide)
        check(not cues["unresolved"], k + " incomplete witnesses")
        raw = guide.docs["current"].text.splitlines()
        for filename, receipt in c.archive[k].items():
            if filename.startswith("source/") and filename.endswith("/receipt.json"):
                prefix = filename.removesuffix("receipt.json")
                body = c.archive[k][prefix + "worker/answer.json"]
                call = c.archive[k][prefix + "worker/call.json"]
                check(pin(body) == call["answer"] and receipt["job_id"] == k == call["job"]
                      and call["attempt"] == receipt["attempt"] == int(prefix.split("/")[1])
                      and all(body[x] in receipt["source_page"] for x in ("summary", "details", "change"))
                      and all(1 <= q["line"] <= len(raw) and q["text"] in raw[q["line"]-1] for q in body["quotes"])
                      and receipt["quotes"] == [{"text": q["text"], "location": f'L{q["line"]}'}
                                                for q in body["quotes"]], [k, prefix])
                if guide.docs.get("linked"):
                    check(LINK[:-3] in receipt["source_page"].split("## Earlier documentation")[-1], "link origin")
                flags = source_findings(guide, body, receipt, cues)
                rows[k+"/"+prefix.split("/")[1]] = dict(input=pin(receipt), cues=pin(cues), findings=flags)
    return rows


def inputs(c, docs, key, pages):
    # Bind to exactly what the reviewer saw. No final approvals replace old inputs.
    pkt = c.packets[key]
    chapters, audits = {}, {}
    for k, sha in pkt["contributors"].items():
        a = c.contribution(k, sha)
        page = a["receipt"]["source_page"]
        chapters[c.jobs[k]["source_target"]] = page.split("\n---\n", 1)[1].strip().split("\n## ", 1)[0]
        if k in c.manifest["audit_job_ids"]:
            audit = c.archive[k]["route-audit/approved.json"]
            check(audit["approval"] == sha and audit["result"]["verdict"] == "pass", k)
            audits[k] = pin(audit)
    pins = dict(packet=pkt["packet_sha256"], contributors=pkt["contributors"],
                rules=pin(c.manifest["rules"]), audits=pin([c.manifest["audit_job_ids"], audits]),
                routes=pin([c.pins["inputs"][n] for n in ("routes.json", "matches.json")]),
                baselines={k: v["before"] for k,v in pkt["changes"].items()})
    return ({k:docs[k] for k in pkt["contributors"]}, pages, chapters, pins)


def topic_scan(c, docs, versions):
    return {key: prepare(*inputs(c, docs, key, pages)) for key,pages in versions.items()}


def compact(items):
    return {k:dict(checksum=v["checksum"], **{a:b for a,b in v["data"].items() if a != "locations"})
            for k,v in items.items()}

