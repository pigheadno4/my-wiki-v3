"""Build versioned Stripe correction evidence while independent review runs.

The coordinator supplies exact pre-review bytes. This module is pure and
cannot approve, edit or dispatch a packet. A changed input invalidates it.
"""
import re
from collections import defaultdict
from stripe_merge_queue import fingerprint
from stripe_refresh_review import digest, has, normalize

# Scope each check by its governing documentation and its local claim. Use
# one joined evidence set per decision, even with many affected placements.
_BILL = "/billing/quickstart"
_PRICE = "/connect/platform-pricing-tools"
_LIFE = "/disputes/how-disputes-work"
_APPEAL = "/disputes/arbitration"
_SMART = "/disputes/set-up-smart-disputes"
_REASON = "/disputes/categories"

# Rule, review question, evidence by operation, local triggers and safeguards.
# A page may contain multiple independent claims and unrelated historical notes.
DECISIONS = [
    ("metered_quantity", "Which line items must omit quantity?",
     {_BILL: ("usage.based billing.*pass quantity",), "/api/plans/create": ("metered.*licensed.*quantity",)},
     [("topic", r"checkout session.*(?:quantity|line_items.*price)", ("licensed", "metered|usage.based", "omit|do not|don't"))]),
    ("customer_reference", "Does this storage or portal step support both customer representations?",
     {_BILL: ("customer.configured account.*customer", "customer: checkoutSession.customer", "customer_account: checkoutSession.customer_account")},
     [("topic", r"checkout.session.completed.*sav.{0,80}customer|^store.*subscription.*customer", ("customer_account|customer.configured account",))]),
    ("coupon_target", "Which object receives the recalculated discount after quote acceptance?",
     {"/billing/scripts/discount-calculation": ("extension.backed.*recalculates",)},
     [("topic", "coupon.*recalculat|recalculat.*coupon", ("resulting invoice", "subscription"))]),
    ("override_scope", "Does the charge model allow an individual pricing override even if the platform pays?",
     {_PRICE: ("standard connect.*destination charges.*override",),
      _PRICE+"/pricing-groups": ("individual account.*override",),
      _PRICE+"/pricing-schemes": ("override.*fee payer",)},
     [("topic", "account overrides.*platform.*pay", ("standard connect", "destination charge")),
      ("chapter", r"(?:use|apply|choose) an? (?:individual|account.specific) override", ("standard connect", "destination charge", "platform.*pay"))]),
    ("issuer_case", "Can issuers initiate a compliance claim?",
     {"/disputes/api/visa-compliance": ("card issuer believes", "filed by issuers"),
      _REASON: ("card issuer believes", "filed by issuers")},
     [("topic", r"^a dispute .*buyer|^- (?:the )?buyer .*bank", ("typical|usually|often", "issuer.*initiat|issuer.initiated"))]),
    ("auto_response", "Is response preparation distinct from submission at the deadline?",
     {"/disputes/smart-disputes": ("auto.respond.*available.*deadline.*accepted",),
      _SMART: ("available.*auto.respond.*deadline", "not available.*manual")},
     [("topic", r"^\| smart disputes \|.*(?:auto|submit)", ("available", "deadline", "auto.respond", "prior|already", "accept"))]),
    ("smart_status", "What is the API version, recommended field path and fallback when evidence cannot help?",
     {_SMART: (r"2025-10-29.preview.*smart_disputes.recommended_evidence", "unavailable.*additional", "falls back.*manual", "requires_evidence.*required")},
     [("topic", "smart disputes api.*prefer_smart_disputes",
       (r"smart_disputes\.recommended_evidence", r"\d{4}-\d\d-\d\d\.preview", "unavailable", "manual", "cannot change|won't change"))]),
    ("response_fees", "Does each fee statement preserve method, country and network conditions?",
     {_LIFE: ("received fee.*Mexico.*Cartes Bancaires", "countered fee.*manually", "smart disputes fee.*manual")},
     [("topic", r"accepting disputes.*fee", ("applicable", "received fee")),
      ("topic", r"stripe fee distinction|stripe fees.*received fee", ("manual", "Smart Disputes", "Mexico", "SEPA", "Cartes Bancaires"))]),
    ("unchallengeable", "Separate an inquiry from a later unchallengeable dispute and check network scope.",
     {_LIFE: ("inquiry.*escalate", "generally closes.*lost", "Cartes Bancaires.*processed", "Discover.*unanswered")},
     [("topic", r"^immediately closed.*lost|^when network rules.*challenge", ("generally",)),
      ("topic", r"^- (?:an unanswered )?discover inquir", ("escalat",)),
      ("topic", r"^- (?:cartes bancaires|businesses in SEPA.*cartes bancaires)", ("processed", "SEPA"))]),
    ("initial_decider", "Who makes the initial decision and who decides arbitration?",
     {_LIFE: ("issuer reviews.*decides",), _APPEAL: ("card network.*final decision",)},
     [("topic", r"initial decision.*appeal eligibility", ("issuer.{0,8}initial decision",))]),
    ("response_deadline", "What is the actual deadline and can a late recovery occur?",
     {_LIFE: ("7.21 days.*deadline", "can open as.*lost", "late withdrawal", "late win")},
     [("topic", r"^(?:stripe )?deadline.*7.21 days", ("can respond|if eligible", "late", "withdraw|win"))]),
    ("counter_right", "Can this business still counter after withdrawal or inquiry escalation?",
     {_LIFE: ("inquiry.*escalate", "withdrew.*still counter", "Discover.*unanswered")},
     [("topic", r"withdrawn.*submit evidence|^withdrawn.*send evidence|inquiry.*separate response",
       ("can (?:still )?counter|if you can|response is allowed",))]),
    ("appeal_stage", "Does one final submission refer to the initial stage only?",
     {_LIFE: ("appeals enabled.*eligible",), _APPEAL: ("issuer|issuing bank","final, binding","appeal response deadline", "evidence.appeal")},
     [("topic", "dashboard evidence submission.*final submission", ("initial", "appeal", "network"))]),
    ("fraud_eligibility", "Can the business challenge the fraud claim and should it accept it?",
     {_REASON: ("believe the payment was fraudulent.*accept", r"10\.5.*challenged")},
     [("topic", r"authorization.*(?:fraud|AVS).*3DS", ("accept", r"10\.5", "eligible|can challenge"))]),
    ("appeal_actor", "Which Connect account can appeal and through which channels?",
     {_APPEAL: ("indirect charges.*on_behalf_of", "direct charges.*Express.*embedded", "Stripe.Account.*both")},
     [("topic", "dashboard evidence submission.*appeal evidence",
       ("indirect", "platform", "direct charges", "Express", "embedded", "API", "both"))]),
]


def read_locations(pages, chapters):
    """Index the whole version, including rows and cross-page references."""
    for kind, mapping in (("topic", pages), ("chapter", chapters)):
        for path, text in mapping.items():
            if not text.strip():
                raise ValueError("missing material")
            heading = ""
            for line, original in enumerate(text.splitlines(), 1):
                if original.startswith("#"):
                    heading = original
                if original.strip():
                    visible = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", r"\2", original)
                    yield kind, path, line, heading, original, normalize(visible)


def binding(guides, pages, chapters, pins):
    """Caller supplies the reverified order, approvals, routes, audits and rule pins."""
    if (not guides or not pages or not chapters or set(pages) & set(chapters)
            or list(guides) != list(pins.get("contributors", {})) or len(guides) != len(chapters)
            or set(pages) != set(pins.get("baselines", {}))):
        raise ValueError("missing or reordered dependencies")
    stamps = [pins.get(n) for n in ("packet", "rules", "audits", "routes")]
    stamps.extend(pins["contributors"].values())
    stamps.extend(pins["baselines"].values())
    if any(not isinstance(s, str) or not re.fullmatch("[0-9a-f]{64}", s) for s in stamps):
        raise ValueError("invalid dependency digest")
    return fingerprint([pins, list(guides), {k: v.pins for k, v in guides.items()},
                        {p: digest(s) for p, s in {**pages, **chapters}.items()}])


def prepare(guides, pages, chapters, pins):
    """Prepare at assembly, before any return. No verdict, diff to a later version or final page."""
    key = binding(guides, pages, chapters, pins)
    by_route = defaultdict(list)
    for owner, doc in guides.items():
        by_route[doc.route].append((owner, doc))
    rows = list(read_locations(pages, chapters))
    claims, evidence, unresolved = [], {}, []
    for rule, question, tests, predicates in DECISIONS:
        if not any(route in by_route for route in tests):
            continue
        locations = []
        for kind, trigger, requirements in predicates:
            match = re.compile(trigger, re.I).search
            for src, path, line, heading, original, visible in rows:
                if kind == src and match(visible) and not has(visible, *requirements):
                    locations.append(dict(rule=rule, kind=kind, path=path, line=line,
                                          heading=heading, claim=original))
        if not locations:
            continue
        witnesses = {}
        for route, patterns in tests.items():
            # No joining unrelated query variants or silently choosing an owner.
            possible = by_route[route]
            if len(possible) != 1:
                break
            owner, guide = possible[0]
            match = guide.evidence(patterns)
            if not match:
                break
            witnesses[owner] = match["current"]
        if len(witnesses) != len(tests):
            unresolved.append(dict(rule=rule, locations=locations, question=question))
            continue
        evidence[rule] = dict(question=question, witnesses=witnesses)
        claims.extend(locations)
    # A compact lookup for novel findings. Keep original line numbers,
    # including instructions without explicit wikilinks.
    anchors = defaultdict(dict)
    for kind, path, line, heading, original, _ in rows:
        anchors[path][str(line)] = [heading, digest(original)]
    data = dict(binding=key, locations=dict(anchors), findings=claims,
                evidence=evidence, unresolved=unresolved)
    return dict(data=data, checksum=fingerprint(data))


def _terms(text):
    # Keep API paths like invoice.updated intact, strip sentence punctuation.
    return {t.strip(".-") for t in re.findall(r"[\w.-]+", normalize(text).lower())
            if len(t.strip(".-")) >= 4}


def attach(prepared, current, report, report_pin):
    """Bind every returned request. Never infer resolution from a suggested anchor."""
    data = prepared["data"]
    if fingerprint(data) != prepared["checksum"] or data["binding"] != current:
        raise ValueError("stale preparation")
    if (fingerprint(report) != report_pin or report.get("verdict") != "changes_requested"
            or not isinstance(report.get("required_changes"), list) or not report["required_changes"]):
        raise ValueError("unverified return")
    tasks = []
    for i, request in enumerate(report["required_changes"], 1):
        if not isinstance(request, (dict, str)) or not request or not str(request).strip():
            raise ValueError("missing change request")
        text = str(request)
        tokens = _terms(text)
        ranked = []
        for index, finding in enumerate(data["findings"]):
            terms = _terms(finding["claim"])
            overlaps = len((terms & tokens) - {"that", "this", "with", "into", "only", "stripe", "from"})
            named = finding["path"] in text
            line = re.search(r"\b(?:lines?|and)\s+" + str(finding["line"]) + r"\b", text, re.I)
            if overlaps or named and line:
                ranked.append((overlaps + 3 * named + 5 * bool(line), index))
        # Rank decisions, never truncate the occurrences of a selected decision.
        choices = list(dict.fromkeys(data["findings"][j]["rule"]
                                     for _, j in sorted(ranked, reverse=True)))[:3]
        tasks.append(dict(number=i, request=request, needs_review=True,
                          possible_decisions=choices,
                          possible_locations=[j for rule in choices for j, f in
                                              enumerate(data["findings"]) if f["rule"] == rule]))
    return dict(binding=current, report=report_pin, tasks=tasks,
                unresolved=data["unresolved"], verified=False)

