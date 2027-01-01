"""Advisory checks on Stripe refreshes. No I/O, model calls, edits or approvals.

Create the evidence index before drafting. Pass the cues to both roles and
run source_findings on a *single* submitted version. Topic preparation only
needs the assembled version, its exact contributors and the frozen evidence.
"""
from dataclasses import dataclass
from datetime import date
from hashlib import sha256
import re
from urllib.parse import urlsplit


def digest(value):
    return sha256(value.encode()).hexdigest()


def has(text, *patterns):
    return all(re.search(p, text, re.I) for p in patterns)


@dataclass(frozen=True)
class Capture:
    url: str
    path: str
    sha: str
    text: str

    def __post_init__(self):
        url = urlsplit(self.url)
        if (url.scheme != "https" or url.netloc != "docs.stripe.com"
                or not self.text.startswith(f"<!-- Source URL: {self.url} -->\n")
                or not re.fullmatch(r"raw/stripe-[^/]+-\d{4}-\d\d-\d\d\.md", self.path)
                or self.sha != digest(self.text)):
            raise ValueError("capture identity or digest")
        date.fromisoformat(self.path[-13:-3])


def normalize(s):
    return re.sub(r"\s+", " ", s.replace("’", "'").replace("`", "").replace("*", "")).strip()


class Guide:
    def __init__(self, current, previous=None, *, linked=None):
        if previous and (current.url != previous.url or current.path[-13:] <= previous.path[-13:]):
            raise ValueError("wrong predecessor")
        self.route = urlsplit(current.url).path.rstrip("/")
        self.url = current.url
        self.docs = {"current": current}
        if previous:
            self.docs["previous"] = previous
        if linked:
            if (linked.url == current.url or
                    (self.route == "/invoicing/automatic-collection" and
                     linked.url != "https://docs.stripe.com/billing/revenue-recovery/smart-retries")):
                raise ValueError("incorrect linked capture")
            self.docs["linked"] = linked
        self.rows = {side: [normalize(t) for t in doc.text.splitlines()]
                     for side, doc in self.docs.items()}
        self.pins = {side: [d.url, d.path, d.sha] for side, d in self.docs.items()}
        self._matches = {}

    def locate(self, *patterns, side="current"):
        """All requested witnesses must be present in the same capture."""
        loc = []
        for pattern in patterns:
            key = side, pattern
            if key not in self._matches:
                test = re.compile(pattern, re.I).search
                self._matches[key] = [i for i, s in enumerate(self.rows.get(side, ()), 1) if test(s)]
            hits = self._matches[key]
            if not hits:
                return []
            loc.extend(hits)
        return sorted(set(loc))

    def evidence(self, current=(), previous=(), linked=()):
        found = {}
        for side, patterns in (("current", current), ("previous", previous), ("linked", linked)):
            if patterns:
                nums = self.locate(*patterns, side=side)
                if not nums:
                    return {}
                found[side] = dict(path=self.docs[side].path, sha256=self.docs[side].sha, lines=nums)
        return found


FIRST_PASS = (
    "Check each answer on its own. For the task, name who acts, on which object, "
    "the required capability or setting, the exception, the action and what actually follows. "
    "For a change, verify both dates, retained behavior, example versus requirement, "
    "and uncertainty. Distinguish a default from an opt-out, a limit from its consequence, "
    "a request from a result, an eligibility condition from its exception, and a condition "
    "on one action from a condition on another. Check the chapter, caption, definition and "
    "each quote binding separately. Review all unflagged claims as well."
)

# Each entry asks one evidence-backed question. A lexical match cannot grant approval.
# Keys are API/document routes, never run IDs, review labels or line numbers.
@dataclass(frozen=True)
class Check:
    name: str
    fields: tuple
    question: str
    current: tuple
    required: tuple
    previous: tuple = ()
    linked: tuple = ()
    applies: str = "."


def rule(name, fields, question, current, required, **kwargs):
    return Check(name, tuple(fields.split()), question, current, required, **kwargs)


CHECKS = {
    "/api/v2/core/accounts/update": [
        rule("request_scope", "task", "Does an example response establish when configurations were applied?",
             (r'"defaults"', r'"applied_configurations"', r'"customer"', r'"merchant"'),
             (r"does not (?:specify|establish)|cannot (?:infer|determine)|unclear", r"response"))],
    "/activity-logs": [
        rule("method_events", "comparison", "Separate additions, removals and resets from an existing update event.",
             ("authentication_method_added", "authentication_method_removed", "authentication_method_reset"),
             ("add", "remov", "reset", "updat"), previous=("authentication_method_updated",))],
    "/agentic-commerce/monetize-mcp": [
        rule("purchase_scope", "task", "Is the experimental purchase one-time or recurring?",
             ("one-time purchases", "experimental.*MCP"), ("one.time|single purchase", "experimental"))],
    "/agentic-commerce/sellers/use-cases/booking": [
        rule("wallet_choice", "summary", "Which payment flow depends on enabling Link?",
             ("existing search and checkout", "typical booking", "authorizes.*Link"),
             ("typical|when .*link|with link|if .*link|link enabled",)),
        rule("sandbox_token", "details", "Is this event check specific to an SPT sandbox test?",
             ("sandbox.*SPT", r"PaymentIntent.*granted_token.deactivated"),
             ("sandbox.{0,28}(?:SPT|shared payment token)|SPT.{0,22}sandbox",)),
        rule("resolution_access", "task", "Is contacting Stripe advice about availability or an access guarantee?",
             ("resolve the SPT.*[Cc]ontact",), ("contact|ask|consult", "availab", "access"))],
    "/billing/scripts/discount-calculation": [
        rule("coupon_result", "change", "Which object is recalculated when a quote is accepted?",
             ("extension-backed.*recalculates",), ("extension.backed", "invoice", "subscription"),
             previous=("extension-backed.*recalculates",))],
    "/billing/scripts/prorations": [
        rule("runtime", "task", "Separate the extension point ID from the managed runtime.",
             (r"billing\.prorations.*managed", r"billing\.prorations.*extension point"),
             ("extension point", "managed", r"billing\.prorations")),
        rule("period_exclusion", "change", "To which kind of invoice item does the period exclusion apply?",
             ("one.off invoice items.*service periods",), ("one.off invoice", "period"),
             previous=("one.off invoice items.*service periods",)),
        rule("factor_risk", "chapter task", "Does the maximum factor explain the customer risk of extreme factors?",
             (r"maximum.*1,000", "over.credit.*over.debit"), ("over.credit", "over.debit"))],
    "/billing/subscriptions/usage-based/analytics": [
        rule("invalid_range", "change", "Separate invalid example values from the stated order of the endpoints.",
             (r"ends_at.*must be later",), (r"\bstart_time\b", r"\bend_time\b", "invalid|earlier", "later|after"),
             previous=(r"start_time.*end_time",))],
    "/climate/orders/quickstart": [
        rule("offline_creation", "comparison", "Which operation moves offline and which events require deduplication?",
             ("creating.*order.*offline.*duplicate",), ("creat.{0,35}order.{0,15}offline|offline.{0,25}order creation", "duplicate"),
             previous=("creating.*order.*offline.*duplicate",))],
    "/connect/custom-accounts": [
        rule("regional_access", "chapter", "Check platform country, self-service, charge and settlement exceptions.",
             ("platform in a supported country", "self.serve.*India.*Thailand", "UAE.*charge", "Mexico.*settlement"),
             ("support", "UAE|United Arab Emirates", "India", "Thailand", "Mexico", "review", "charge"))],
    "/connect/customize-express-dashboard": [
        rule("remediation", "task", "Where does the connected account submit remediation information?",
             ("eventually_due.*Express Dashboard.*remediation",),
             ("eventually.due.{0,110}Express Dashboard", "remediation"))],
    "/connect/dashboard/change-connected-account-owner": [
        rule("ownership_fallback", "definition", "Who can transfer ownership for each Dashboard and under which fallback?",
             ("Full Stripe Dashboard.*only", "Express Dashboard.*unreachable.*loss liability", "No Stripe.hosted Dashboard"),
             ("unreachable|unavailable", "liability", "full", "express", "without|no stripe"))],
    "/connect/identity-verification": [
        rule("ongoing_duties", "chapter", "Which fraud and independent verification duties survive verification?",
             ("fraud.*(?:KYC|verif)",), ("fraud", "independent", "KYC|legal")),
        rule("collection_choices", "comparison change", "Did the collection choices change or only their documentation by API version?",
             ("up.front|upfront", "incremental", "accounts v2", "accounts v1"),
             ("incremental", "up.front|upfront", "unversioned|one section|single section"),
             previous=("up.front|upfront", "incremental"))],
    "/connect/platform-pricing-tools/pricing-schemes": [
        rule("condition_order", "chapter", "Does first mean first metadata condition or first key in the object?",
             ("one key.value|single key.value", "first key.value condition"),
             ("first.{0,30}condition", "one key.value|single key.value")),
        rule("invoice_snapshot", "change", "Which invoice metadata snapshot controls the fee after later edits?",
             ("invoice metadata.*finaliz",), ("available|snapshot|as of", "later|subsequent|after"),
             applies="invoice metadata.{0,66}finaliz|finaliz.{0,48}invoice metadata")],
    "/connect/required-verification-information": [
        rule("rare_capability", "task", "Does recipient status remove other capabilities and what is the rare exception?",
             ("recipient.*remove.*crypto_transfers.*rare",), ("remov|only", "rare", "crypto_transfers")),
        rule("reserve_threshold", "task", "How do unprovided and unverified thresholds affect incoming payments?",
             ("settlement.reserve limits.*held.*provided.*verified",),
             ("not provided|not supplied|missing|fail.{0,15}provide", "not verified|unverified|verified_", "held|hold"))],
    "/connect/risk-management": [
        rule("sdk_version", "change", "Is the configured version the API preview or the SDK release?",
             ("Express Dashboard",), ("preview API version|API (?:preview |version)|API.{0,16}preview", "SDK"),
             previous=("Express Dashboard.*preview.*SDK",))],
    "/connect/supported-embedded-components/account-management": [
        rule("auth_opt_out", "chapter task", "Who explicitly sets the authentication exception and for which account?",
             ("external_account_collection.*enabled", "disable_stripe_user_authentication.*requires", "only be true.*application"),
             ("platform.{0,30}(?:set|enable).{0,16}disable_stripe_user_authentication.{0,10}true", "application"))],
    "/connect/supported-embedded-components/business-profile-management": [
        rule("callback_input", "task", "What does the callback receive and which fields identify the saved profile and action?",
             ("id: string.*action:.*void.*callback",), ("receiv|passed|called with", r"\bid\b", "action", "created", "updated"))],
    "/disputes/categories": [
        rule("claim_actor", "definition", "Does the definition allow issuer-initiated claims?",
             ("groups the codes", "issuer believes", "filed by issuers"),
             (r"issuer|type of claim|claim type|reason for|nature of",))],
    "/disputes/set-up-smart-disputes": [
        rule("evidence_transition", "comparison", "What triggers re-evaluation and what makes the response available?",
             ("re.evaluate.*scoped rules.*available",), ("trigger|causes?|prompt", "available", "rules|criteria"))],
    "/financial-connections/relink/api/payments-or-payouts": [
        rule("secret_recipient", "task", "Who alone may receive the Session secret?",
             ("client_secret.*other than your end user",), ("only.{0,32}end user|end user only",)),
        rule("holder_binding", "task", "When is customer required, omitted or repeated for payments, payouts and token creation?",
             (r"account_holder\.customer.*don.t set", "token.*provided.*customer.*creating the token"),
             (r"account_holder\.customer", "omit|do not set", "same.{0,18}customer", "token"))],
    "/financial-connections/relink/hosted": [
        rule("relink_retry", "task", "Does the waiting period apply to the account and a new request? When can it be waived?",
             ("48 hours.*previous.*complete",), ("48 hours", "previous|prior", "complete", "another|new request|ineligible|again")),
        rule("relink_recipient", "caption", "Which accounts qualify and who receives email after confirmation?",
             ("accounts.*eligible", "confirm.*email.*each selected account"),
             ("eligible.{0,40}account", "confirm", "customer", "email"))],
    "/get-started/account/set-up": [
        rule("verification_channel", "task", "Separate Dashboard verification from the capabilities and information operations in the CLI plugin.",
             ("verify your business in the Dashboard", "CLI.*plugin|tools plugin"),
             ("verif.{0,35}in the dashboard", "CLI", "plugin", "capabilit"))],
    "/global-payouts/send-money/paper-checks": [
        rule("payout_scope", "task", "Which account, currency and API options does the check use?",
             ("USD payout.*financial account.*paper check",), ("USD", "financial account", "payout intents", "outbound payments")),
        rule("write_permission", "chapter", "What restricted key and permission does the live create operation require?",
             ("live requests.*restricted", "Payout Intents: Write"), ("restricted", "Payout Intents: Write", "live"))],
    "/identity/access-verification-results": [
        rule("image_limits", "chapter task", "Do technical permissions allow sharing or retaining document images everywhere?",
             ("Germany.*ID Document images",), ("Germany", "shar", "retain|retention|stor"))],
    "/identity/use-cases": [
        rule("business_ban", "task", "What baseline restriction precedes the stand-alone exception?",
             ("prohibited or restricted business.*stand.alone",), ("prohibited", "barred|generally|not allow|cannot"))],
    "/invoicing/automatic-collection": [
        rule("automation_event", "chapter task change", "Does the automatic collection guide settle the earlier Automations event exception?",
             (r"next_payment_attempt.*invoice.payment_failed",), ("Automations", r"invoice\.updated", "earlier|November|11-07"),
             linked=(r"invoice\.updated", r"next_payment_attempt"))],
    "/invoicing/customize": [
        rule("field_lock", "change", "Which custom fields lock at finalization while PDF page size remains editable?",
             ("custom fields.*invoice finalizes|invoice finalizes.*custom fields", "page size.*finalized"),
             ("lock|no longer|cannot|can't", "finaliz", "page size"), previous=("invoice finalizes.*custom fields", "page size.*finalized")),
        rule("quote_scope", "caption_quotes definition_quotes", "Do the selected quotes support the caption and definition respectively?",
             ("statements of amounts owed", "rendering template.*reorder", "finalize.*business name"), ())],
    "/invoicing/integration/programmatic-credit-notes": [
        rule("negative_total", "chapter", "Is the bound cumulative for each negative line and is the note total positive?",
             ("total amount credited.*negative", "total amount credited.*less than"),
             ("(?:total|cumulative).{0,56}negative.{0,20}line", "positive"),
             previous=("total amount credited.*negative",))],
}


def prepare_source(guide):
    """Cues for the worker and reviewer, before any draft or decision is available."""
    cues, unresolved = {}, []
    for policy in CHECKS.get(guide.route, ()):
        evidence = guide.evidence(policy.current, policy.previous, policy.linked)
        if evidence:
            cues[policy.name] = dict(question=policy.question, fields=list(policy.fields), evidence=evidence)
        else:
            unresolved.append(dict(rule=policy.name, question=policy.question))
    # Surface conditional instructions for unfamiliar products, too. These are
    # reading aids, never detections or substitutes for complete evidence.
    conditional = re.compile(r"\b(?:unless|only|required|must|except|cannot|can't|instead|no longer|warning|by default)\b", re.I)

    def ranked(side, other):
        seen = set(guide.rows.get(other, ()))
        choices = [(i, s in seen) for i, s in enumerate(guide.rows.get(side, ()), 1) if conditional.search(s)]
        return [i for i, _ in sorted(choices, key=lambda row: row[1])[:8]]
    return dict(pins={k: list(v) for k, v in guide.pins.items()}, instruction=FIRST_PASS,
                cues=cues, conditional_lines=ranked("current", "previous"),
                previous_lines=ranked("previous", "current"), unresolved=unresolved)


def submitted_fields(body, receipt):
    """Read answers separately. Check each suggested use of a quote against its own indexes."""
    if (not isinstance(body["answers"], list) or len(body["answers"]) != 2
            or not all(isinstance(a, str) and a.strip() for a in body["answers"])):
        raise ValueError("expected two standalone answers")
    fields = {k: body[k] for k in ("summary", "details", "caption", "definition")}
    fields.update(task=body["answers"][0], change=body["answers"][1], comparison=body["change"],
                  chapter="\n".join(body[k] for k in ("summary", "details", "change")))
    for row in receipt["suggestions"]["concepts"]:
        indexes = row["quote_indexes"]
        if not indexes or any(type(i) is not int or not 0 <= i < len(receipt["quotes"]) for i in indexes):
            raise ValueError("invalid quote binding")
        selected = [receipt["quotes"][i]["text"] for i in indexes]
        key = "caption_quotes" if row["update_kind"] == "reciprocal_source_link" else "definition_quotes"
        if key in fields:
            raise ValueError("ambiguous quote bindings require individual checks")
        fields[key] = "\n".join(selected)
    return fields


def source_findings(guide, body, receipt, prepared):
    """One submitted version only. Do not read a reviewer verdict or another attempt."""
    if (prepared != prepare_source(guide) or receipt["raw_sha256"] != guide.docs["current"].sha
            or receipt["raw_path"] != guide.docs["current"].path):
        raise ValueError("stale evidence")
    fields = submitted_fields(body, receipt)
    findings = []
    for policy in CHECKS.get(guide.route, ()):
        if policy.name not in prepared["cues"]:
            continue
        for name in policy.fields:
            claim = normalize(fields.get(name, ""))
            required = policy.required
            if name == "caption_quotes":
                required = ("rendering template", "business name")
            if name == "definition_quotes":
                required = ("amounts owed|track the status",)
            if re.search(policy.applies, claim, re.I) and not has(claim, *required):
                findings.append(dict(rule=policy.name, field=name, claim=claim,
                                     evidence=prepared["cues"][policy.name]["evidence"]))
    return findings

