"""Advisory checks on one assembled Stripe topic, before an independent review.

Read each decision where it occurs. A correct statement in a different section
doesn't repair the local instruction. These patterns are deliberately partial.
They neither settle contradictions nor authorize a change.
"""
from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
from hashlib import sha256
from urllib.parse import urlsplit


@dataclass(frozen=True)
class Evidence:
    job: str
    url: str
    raw_path: str
    raw_sha256: str
    raw: str
    source: str
    chapter: str

    def __post_init__(self):
        parts = urlsplit(self.url)
        if (parts.netloc != "docs.stripe.com" or parts.scheme != "https"
                or not self.raw.startswith(f"<!-- Source URL: {self.url} -->\n")
                or sha256(self.raw.encode()).hexdigest() != self.raw_sha256
                or not self.job or not self.chapter.strip()):
            raise ValueError("incomplete or mismatched source " + self.job)


def _has(text, *patterns):
    return all(re.search(pattern, text, re.I) for pattern in patterns)


def _visible(line):
    return re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]",
                  lambda m: m[2] or m[1], line).replace("`", "").replace("*", "").strip()


def related_statements(before, page, *, aliases=()):
    """Find repeated fields across the whole page, including removed restrictions.

    Each alias group supplies equivalent decision terms from an approved
    comparison. The returned locations are reading aids, never issue counts.
    """
    if not page.strip():
        raise ValueError("empty topic")
    prior, current = before.splitlines(), page.splitlines()
    groups = {}
    for names in aliases:
        if isinstance(names, str) or not names or any(not name.strip() for name in names):
            raise ValueError("expected a group of nonempty decision terms")
        for term in names:
            groups[term.casefold()] = names[0].casefold()
    # Use identifiers and code spans for new subjects without provider patterns.
    identifiers = re.compile(r"\b[A-Za-z]\w*(?:[._][A-Za-z]\w*)+\b|\b[A-Z][a-z]+[A-Z]\w*\b")

    def terms(row):
        visible = _visible(row)
        words = {x.casefold() for x in identifiers.findall(visible)}
        words.update(t.casefold() for t in re.findall(r"`([a-zA-Z][.\w-]{3,})`", row))
        words.update(name for name in groups if name in visible.casefold())
        return {groups.get(t, t) for t in words if t not in {"true", "false", "null"}}

    changed = set(groups.values())
    for kind, a, b, x, y in SequenceMatcher(None, prior, current, autojunk=False).get_opcodes():
        if kind != "equal":
            for row in prior[a:b] + current[x:y]:
                changed.update(terms(row))
    found = defaultdict(list)
    heading = ""
    for num, row in enumerate(current, 1):
        if row.startswith("#"):
            heading = row
        for t in sorted(terms(row) & changed):
            found[t].append((num, heading))
    return {t: loc for t, loc in found.items() if len(loc) > 1 or t in groups.values()}


def _passage(raw_lines, *tests):
    """Every test must match a passage within the same approved capture."""
    hits = []
    for terms in tests:
        match = next((n for n, line in enumerate(raw_lines, 1) if _has(line, *terms)), None)
        if match is None:
            return ()
        hits.append(match)
    return tuple(sorted(set(hits)))


def _detail_link(line, entry, token, location):
    """Direct raw line ranges and chapter-local detail count as usable locators."""
    for dest, anchor, label in re.findall(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]+))?\]\]", line):
        if dest == entry.raw_path.removesuffix(".md"):
            if any(int(a) <= location <= int(b) <= len(entry.raw.splitlines())
                   for a, b in re.findall(r"(\d+)[–-](\d+)", label)):
                return True
            if anchor:
                headings = {}
                for row in entry.raw.splitlines()[:location]:
                    if row.startswith("#"):
                        level = len(row) - len(row.lstrip("#"))
                        headings = {i: v for i, v in headings.items() if i < level}
                        headings[level] = row.lstrip("# ").strip()
                if anchor in headings.values():
                    return True
        if dest == entry.source.rsplit("/", 1)[-1].removesuffix(".md"):
            if anchor and not any(row.startswith("#") and row.lstrip("# ").strip() == anchor
                                  for row in entry.chapter.splitlines()):
                continue
            if token in entry.chapter or any(int(a) <= location <= int(b) for a, b in
                    re.findall(r"(?:lines? |L)(\d+)[–-](\d+)", entry.chapter)):
                return True
    return False


def decision_findings(page, evidence):
    """Return version-local concerns with exact claim and evidence locations.

    Search all sections, including tables and warnings. Group by operation but
    never borrow a qualifier from another version or join partial variants.
    """
    if not page.strip():
        raise ValueError("empty topic")
    entries = list(evidence)
    if len({e.job for e in entries}) != len(entries):
        raise ValueError("duplicate evidence owner")
    sources = [(e, urlsplit(e.url).path.rstrip("/"), e.raw.splitlines()) for e in entries]
    rows = page.splitlines()
    shown = [_visible(row) for row in rows]
    results = []
    section = ""
    cache = {}

    def find(path, *tests):
        key = (path, tests)
        if key not in cache:
            cache[key] = {e.job: list(hits) for e, route, raw in sources if route == path
                          and (hits := _passage(raw, *tests))}
        return cache[key]

    def peer(*patterns):
        return next((i for i, text in enumerate(shown, 1)
                     if i != n and _has(text, *patterns)), None)

    def flag(code, decision, *proofs, related=()):
        if not proofs or not all(proofs) or not all(related):
            return
        proof = {}
        for p in proofs:
            for job, lines in p.items():
                proof[job] = sorted(set(proof.get(job, [])) | set(lines))
        results.append(dict(rule=code, question=decision, line=n, heading=section,
                            claim=rows[n-1], related_lines=list(related), evidence=proof))

    # Order matters only for presentation. Decisions are evaluated per statement.
    for n, line in enumerate(shown, 1):
        if line.startswith("#"):
            section = line
            continue
        if not line or line.startswith(("tags:", "title:")):
            continue
        low = line.casefold()
        if ("incomplete_expired" in low and "23" in low and "automatic" in low
                and not _has(line, "(allow|default)_incomplete.{0,7}path")):
            if not _has(line, "error_if_incomplete", "(allow|default)_incomplete", "delay|processing"):
                flag("initial_collection", "Which creation modes can fail outright or activate before settlement?",
                     find("/api/subscriptions/object", ("charge_automatically", "incomplete_expired", "23 hours")),
                     related=(peer("error_if_incomplete", "creat"), peer("active", "processing", "fail")))

        if (_has(line, "entitlement", "paid access|paid features|granting access|fulfill")
                and not _has(line, r"invoice\.paid") and not _has(line, "delay", "succe")):
            flag("delayed_fulfillment", "Is payment success required before paid access for delayed methods?",
                 find("/billing/subscriptions/build-subscriptions",
                      ("delayed", "fulfill", "payment is successful")),
                 related=(peer("processing", "active", "fail"),))

        if _has(line, "intent", "2023-08-16", "from |on or after|later|since"):
            route = "/payments/payment-methods/dynamic-payment-methods"
            if _has(line, "omit|remove") and not _has(line, "allow_redirects", "never"):
                flag("redirect_policy", "Preserve intentional redirect exclusions and return URL conditions?",
                     find(route, ("omit", "allow_redirects"), ("allow_redirects=never", "return URL")))
            if _has(line, "creat", r"(updates?|confirmations?)\b", "remove|omit"):
                flag("update_scope", "Does the dynamic creation check also govern updates on older versions?",
                     find(route, ("PaymentIntent", "SetupIntent", "update", "only after", "created")))

        if _has(line, "surcharge", "incremental", "reduc|decreas") and not _has(
                line, "less than|lower than|below", "authoriz", "cannot increase|never increase|can’t increase"):
            flag("capture_limit", "Is the decrease at capture limited by the amount authorized?",
                 find("/payments/cards/surcharge", ("incremental", "capture less", "increase")))
        if _has(line, "receipt", "surcharge", "disclos|show|itemiz") and not _has(line, "custom", "prebuilt"):
            flag("receipt_type", "Separate custom receipt requirements from automatic display and conditional disclosure?",
                 find("/payments/cards/surcharge", ("prebuilt", "custom receipts", "separately"),
                      ("requirements vary", "might include")))

        if _has(line, r"non.card", "setupintents?", "exclud|doesn.t screen|not screen"):
            if not _has(line, "supported payment methods", "enabl"):
                flag("screening_scope", "Is the non-card exclusion still current when setup screening is enabled?",
                     find("/radar/how-radar-works", ("enable", "setupintents", "all", "supported payment methods")))

        if "maximum" in low and "bank" in low and not _has(line, r"\d[,\d]*\.\d{2} EUR maximum"):
            flag("maximum", "Is the stated maximum still determined by the bank?",
                 find("/payments/wero", ("maximum amount", r"[\d,]+[.]00 EUR")))
        if _has(line, r"scan.*qr") and not _has(line, "desktop", "mobile", "banking app"):
            flag("authorization_channel", "Do desktop scanning and mobile app selection differ?",
                 find("/payments/wero", ("desktop", "QR", "mobile", "banking app")))
        if _has(line, r"(under|within) \d+ seconds", "payment|redirect"):
            flag("confirmation", "Is the timing measured after authorization or over the entire flow?",
                 find("/payments/wero", ("after authorization", "immediately", "returns")))
        if _has(line, r"\b(disputes?\s*[:|]\s*no\b|no disputes\b|disputes? (are )?unsupported)") and not _has(
                line, "partial", "bank"):
            flag("dispute_scope", "Are full and partial disputes available depending on the customer's bank?",
                 find("/payments/wero", ("full disputes", "✓"), ("partial disputes", "✓"),
                      ("disputes", "vary", "bank")))

        if "[[" in rows[n-1] and ("{CUSTOMER_EMAIL}" in line or "test+location" in line):
            for token, code in (("{CUSTOMER_EMAIL}", "template_locator"), ("test+location", "currency_locator")):
                if token not in line:
                    continue
                for entry, path, raw in sources:
                    if path != "/payments/checkout/pricing-table":
                        continue
                    hits = _passage(raw, (re.escape(token),))
                    if hits and not _detail_link(rows[n-1], entry, token, hits[0]):
                        flag(code, "Does the linked chapter or raw passage actually locate " + token + "?",
                             {entry.job: list(hits)})

        if not _has(line, "tax|checkout|ship.from|origin") and not line.startswith(">"):
            continue
        standalone = "/tax/standalone-tax-api"
        checkout = "/tax/checkout/page"
        basic = "/tax/payment-intent/simplified"
        if (_has(line, "tax_code", "product", "price", "tax_behavior")
                and not _has(line, "line.item", "default") and not line.startswith(">")):
            flag("catalog_scope", "Do standalone calculations use line-item amounts, behavior and code precedence?",
                 find(standalone, ("tax_code", "already populated", "amount", "tax_behavior", "Price"),
                      ("default tax code", "settings")))
        if _has(line, "tax api", "address", "directly.*request") and not _has(line, "customer id", "associated"):
            flag("calculation_customer", "Does the direct-address rule omit Customer IDs and v2 lookup?",
                 find("/api/tax/calculations/create", ("customer", "required unless customer_details")),
                 find(standalone, ("customer_account", "associated", "Customer", "ID")))
        if _has(line, "checkout", "payment links", "address collected") and not _has(
                line, "saved|existing", "never"):
            flag("checkout_precedence", "When do saved shipping and the billing update setting override collected billing?",
                 find(checkout, ("existing shipping address", "available"),
                      ("customer_update.address", "never", "billing")),
                 related=(peer("customer_update.shipping", "customer_update.address", "never"),))
        if _has(line, "customer_update.shipping", "customer_update.address") and not _has(
                line, "shipping_address_collection", "replaces.*shipping", "replaces.*billing"):
            flag("address_overwrite", "Do both update actions state the stored data replaced and shipping prerequisite?",
                 find("/tax/checkout/tax-ids", ("customer_update.address", "replaces", "billing"),
                      ("customer_update.shipping", "replaces", "shipping_address_collection")))

        if (_has(line, "paymentintent", "basic", "custom", "tax", "attach|choose|set |calculate|use ")
                and not line.startswith(">")):
            if not _has(line, "amount_total", r"hooks\.inputs\.tax\.calculation", "metadata",
                        "succe", "flat.amount", "destination charge", "connected.account"):
                flag("intent_recording", "Check total, hook versus metadata, success, refund allocation and connected liability.",
                     find(basic, ("amount_total", "hooks.inputs.tax.calculation", "metadata"),
                          ("tax transaction", "succeeded"), ("refund reversals", "flat-amount"),
                          ("destination charge", "connected account", "custom integration")))
        if line.startswith(">") and not _has(line, r"\bearlier wiki|\bprevious (summary|wiki)|formerly|older summary"):
            if _has(line, "concept", "paymentintent", "automatic_tax", "instruction|lists"):
                flag("prior_enablement", "Is the warning still attributing the old enablement rule to the revised page?",
                     find(basic, ("amount_total", "hooks.inputs.tax.calculation")),
                     related=(peer("paymentintent", "tax separately", "basic"),))
            if _has(line, "general customer.address priority", "overlook|omit"):
                flag("prior_location", "Does the warning reflect the revised performance-location exception?",
                     find("/tax/calculating", ("performance location", "place of taxation")),
                     related=(peer("performance location", "destination", "taxation"),))
            if _has(line, "concept", "no manual rate management"):
                flag("prior_rates", "Does the current standard-rate rule already distinguish custom rates?",
                     find("/tax/tax-customizations", ("custom rate", "responsibility")),
                     related=(peer("custom rates", "standard rates", "maintain"),))
        if _has(line, "ship.from|origin", "illinois", "beta") and not line.startswith(">"):
            flag("origin_preview", "Check preview status, qualifying states, physical goods and unresolved sourcing scope.",
                 find("/tax/payment-intent/custom", ("preview", "states", "physical goods")),
                 find(standalone, ("Naperville", "Springfield", "origin")),
                 related=(peer("Illinois", "sourcing conflict"),))
    return results
