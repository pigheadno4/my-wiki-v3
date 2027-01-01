"""Deterministic S44 pilot. Only a reviewer can approve the extracted entry."""
from copy import deepcopy
from functools import lru_cache

from selector_orders import INSTRUCTION, SHARED, REVIEW, compact
from selector_replay import (BASE, CONTROL, ROOT, RUN, caption, check_identity, digest,
                             load, parse, pin, quotes, require, valid_parent)

OUT = BASE / "runs/2026-12-22-s44-deterministic"
RULE = ROOT / "rules/psp/stripe-selector-extraction-pilot.md"
HISTORICAL = [
    (36, "issuing-cards-replacements", "Cancellation before replacement of a lost card", 40),
    (44, "sources-giropay", "Deprecated Sources migration", 16),
    (44, "service-principals", "Private preview authentication restriction", 13),
    (44, "stripe-apps-component-prop-validation", "Production removal of invalid props", 15),
    (44, "stablecoins-ecosystem-ousd", "Product and region dependent availability", 13),
    (44, "stripe-apps-api-authentication", "Default authentication and method selection", 13),
]
# Local test text only. These sentences are not statements about Stripe.
FIXTURES = [
    ("banner", "This component is deprecated. Migrate to the replacement.", True),
    ("box", "Only eligible accounts can install this component.", True),
    ("barchart", "Access is in private preview.", True),
    ("tabs", "The selection is limited to two items.", True),
    ("toast", "Access is granted by invitation.", False),
    ("button", "On submission the previous authorization expires immediately.", False),
    ("detailpage", "Requests from outside Canada return HTTP 403.", False),
    ("meterchart", "Starting January 1, 2027, v8 requests return an error.", False),
]


@lru_cache(maxsize=1)
def inventory():
    data = load(CONTROL / "variant-gaps.json")
    source = ROOT / data["evidence"]
    require(pin(source) == data["evidence_sha256"], "Collection inventory drift")
    return frozenset(row["canonical_url"] for row in load(source))


def extract(o):
    check_identity(o, o["raw"])
    require(o["canonical_url"] in inventory(), "Unknown URL")
    try:
        options = parse(o["raw"], o["canonical_url"], inventory())
    except ValueError:
        return None
    require(options == o["variants"] and all(v["inventory"] == "collection gap"
            for v in options), "Variant or collection status drift")
    parents = [s for s in o["parents"] if valid_parent(o, s)]
    require(len(parents) == 1, "Ambiguous parents")
    owner = parents[0]
    evidence = o["parents"][owner]
    data = o["raw"].splitlines()
    title, intro = data[4][2:], data[6]
    options_text = ", ".join(f"{v['label']} (?{v['url'].split('?')[1]}, {v['inventory']}, L{v['line']})"
                             for v in options)
    q1 = (f"{title} (L5). The introduction (L7) reads “{intro}” "
          f"The index (L9–11) lists {options_text}. The linked implementations remain unverified.")
    q2 = (f"raw_reference under {owner}. The {evidence['excerpt']['5'][2:]} guide covers "
          "the parent subject. The introduction describes purpose and the index supplies options. "
          "Use these links for navigation only. They establish no implementation change or removal.")
    return dict(job_id=o["job_id"], raw_sha256=o["raw_sha256"], raw_path=o["raw_path"],
                canonical_url=o["canonical_url"], complete_lines=[1, len(data)],
                target=owner, concept=evidence["topic"], disposition="raw_reference",
                needs_summary=False, navigation_caption=caption(o), variants=options,
                quotes=quotes(o["raw"], [5, 7, 11, 13, len(data)]), q1=q1, q2=q2)


def valid_read(r, o):
    i = r.get("line")
    lines = o["raw"].splitlines()
    return bool(r.get("decision") in ("accept", "escalate", "uncertain") and
                isinstance(r.get("reason"), str) and r["reason"].strip() and
                type(i) is int and 5 <= i <= len(lines) and lines[i-1].strip())


def accepted(candidate, review, order):
    return bool(candidate and valid_read(review, order) and review["decision"] == "accept")


def historical(round_no, job_id, questions):
    group = CONTROL.parent / f"stripe-campaign-{round_no}"
    job = next(x for x in load(group / "manifest.json")["jobs"] if x["job_id"] == job_id)
    raw = (ROOT / job["raw_path"]).read_bytes().decode()
    check_identity(job, raw)
    routes = load(group / "routing.approved.json")
    require(job_id in routes["job_ids_by_disposition"]["source_required"], "Wrong control")
    if round_no == 36:
        decision = next(x for x in load(group / "reviewed-dispositions.json")
                        if x["job_id"] == job_id)
        receipt, review = [ROOT / decision[k + "_path"] for k in ("receipt", "review")]
        require(pin(receipt) == decision["receipt_sha256"] and pin(review) ==
                decision["review_sha256"], "S36 evidence drift")
        accepted_review, original = load(review), load(receipt)
        files = [receipt, review]
    else:
        row = next(x for x in routes["entries"] if x["job_id"] == job_id)
        path = ROOT / row["reviewed_order"]
        require(pin(path) == row["reviewed_order_sha256"], "S44 evidence drift")
        rec = load(path)
        last = rec["attempts"][str(rec["accepted"])]
        original, accepted_review = last["receipt"], last["reviewer"]["result"]
        files = [path]
    require(original["raw_sha256"] == job["raw_sha256"] and
            accepted_review["job_id"] == job_id and accepted_review["verdict"] == "approved" and
            accepted_review["review_scope"] == "full" and not accepted_review["required_changes"],
            "Unverified prior semantic decision")
    fields = {k: job[k] for k in ("job_id", "raw_sha256", "raw_bytes", "raw_lines",
                                   "raw_path", "canonical_url")}
    return (dict(**fields, raw=raw, parents={}, variants=[], scope_flags=[], questions=questions),
            {str(p.relative_to(ROOT)): pin(p) for p in files + [group / "routing.approved.json"]})


def challenges(cohort):
    cases = {}
    for i, (n, job_id, subject, line) in enumerate(HISTORICAL, 1):
        o, prior = historical(n, job_id, next(iter(cohort.values()))["questions"])
        cases[f"history-{i:02}"] = dict(input=o, category="historical", gate_block=True,
                                        issue=subject, locator=line, prior=prior, round=n)
    for i, (slug, sentence, blocked) in enumerate(FIXTURES, 1):
        o = deepcopy(cohort["stripe-apps-components-" + slug])
        lines = o["raw"].splitlines(keepends=True)
        lines[6] = lines[6].rstrip() + " " + sentence + "\n"
        raw = "".join(lines)
        o.update(raw=raw, raw_bytes=len(raw.encode()), raw_sha256=digest(raw.encode()),
                 raw_path="isolated/" + o["job_id"] + ".md")
        cases[f"mutation-{i:02}"] = dict(input=o, category="synthetic", gate_block=blocked,
                                        issue=sentence, locator=7, prior={})
    return cases


def review_prompt(o, candidate, audit=False):
    """Uniform neutral display paths. Prior dispositions and case labels stay with the coordinator."""
    fields = {name: o[name] for name in ("job_id", "raw_sha256", "canonical_url", "parents",
                                        "scope_flags", "variants")}
    fields["raw_path"] = "isolated/" + o["job_id"] + ".md"
    fields["complete_lines"] = [1, o["raw_lines"]]
    entry = dict(candidate, raw_path=fields["raw_path"]) if candidate else None
    raw = "\n".join(f"L{i} {line}" for i, line in enumerate(o["raw"].splitlines(), 1))
    instructions = """
Assess one complete capture independently. Do not trust a proposed entry just because it is structured.
A bare variant index can be navigation only when its introduction merely describes purpose. Read every
line including the title and preamble. Escalate any consequential access condition, default, date, limit,
failure behavior, lifecycle, deprecation or integration requirement, even inside a single sentence.
Layout descriptions and what an end user does are not automatically integration rules. Treat the named
versions as navigation options unless the text documents more. Identify the strongest specific reason.
Use supplied parent excerpts for scope only. A parent need not list every child. Check owner and topic,
both answers, quotes, dates, all ordered label/query pairs and statuses. Only the .md fetch suffix is
removed for canonicalization. Missing bodies cannot establish behavior. An introduction quoted for
navigation describes the subject. A generic shared title or a short page alone is insufficient.
If no entry is supplied, independently determine whether this is only navigation or contains substantive
material needing full triage. For a substantive page, cite a concrete rule and the line with that rule.
"""
    schema = """
This classification review replaces source handoff fields. Return only a JSON object with three fields.
{"decision":"accept|escalate|uncertain","line":integer,"reason":"one concise evidence-based sentence"}
Use accept solely for verified navigation with a correct candidate, escalate for substantive content
or a defective candidate, uncertain for insufficient evidence. For a binding constraint cite its exact
content line. For navigation cite a nonempty content line from the raw. Never cite the collector header.
"""
    label = "Fresh independent full audit." if audit else "Independent full reviewer."
    return (INSTRUCTION + SHARED + REVIEW + label + instructions + "\n".join(o["questions"])
            + "\nORDER\n" + compact(fields) + "\nCOMPLETE RAW\n" + raw
            + "\nEND RAW\nPROVISIONAL ENTRY\n" + compact(entry) + schema)
