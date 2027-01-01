"""Offline checks for the December Stripe and Metronome refresh pilot.

These helpers never call a model, change a receipt or authorize a write.
All line numbers are one-based in the pinned UTF-8 input.
"""
from collections import Counter
import hashlib
import json
import re


def require(condition, label):
    if not condition:
        raise ValueError(label)


def sha(data):
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def object_hash(value):
    """Serialization used by the original coordinator's JSON handoffs."""
    return sha(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def lines_for(lines, term):
    return [n for n, line in enumerate(lines, 1) if term in line]


def verify_quotes(body, receipt, lines):
    quotes = body["quotes"]
    require(3 <= len(quotes) <= 5, "quote count")
    for q in quotes:
        n, literal = q["line"], q["text"]
        require(type(n) is int and 0 < n <= len(lines) and literal.strip()
                and literal in lines[n-1], f"quote L{n}")
    require(receipt["quotes"] == [
        dict(text=q["text"], location=f"L{q['line']}") for q in quotes
    ], "receipt quotes")
    return [q["line"] for q in quotes]


def prior_body(job, old, include_previous=True):
    """Rebuild only the pre-existing chapter and its authorized link insertions."""
    fm, body = old.split("\n---\n", 1)
    marker = "\n## Raw Sources\n"
    require(body.count(marker) == 1, "ambiguous prior evidence")
    text, tail = body.split(marker)
    prev, name = job["prior_raw"], job["raw_path"]
    title = re.sub(r"[\[\]]", "", job["title"]).replace("|", "-").replace("\n", " ")
    links = [f"- [[{name[:-3]}|December 29, 2026 · {title}]]"]
    if include_previous and prev and prev[4:] not in fm:
        links.append(f"- [[{prev[:-3]}|Previous capture for comparison]]")
    return text.lstrip("\n") + marker + "\n" + "\n\n".join(links) + "\n\n" + tail.lstrip("\n")


def verify_history(job, old, receipt):
    key = job["id"]
    page = receipt["source_page"]
    fm, body = page.split("\n---\n", 1)
    require(job["raw_path"][4:] in fm and "[[" + job["raw_path"][:-3] + "|"
            in body.split("\n## Raw Sources\n")[-1], key + " raw link")
    require(receipt["job_id"] == key and receipt["raw_path"] == job["raw_path"]
            and receipt["raw_sha256"] == job["raw_sha256"], key + " identity")
    if old:
        require(sha(old) == job["source_sha256"], key + " prior baseline")
        intro = ("## Earlier documentation\n\nThe following notes reflect earlier captures. "
                 "Use the dated update above for changed guidance.\n\n")
        has_prior = job["prior_raw"][4:] in fm
        require(body.count(intro) == 1 and body.split(intro)[1] == prior_body(job, old, has_prior),
                key + " historical body")
        return [] if has_prior else ["prior comparison missing from frontmatter and evidence links"]
    else:
        require(not job["source_sha256"], key + " missing baseline")
        return []


# Only compare scalar schema properties in one unambiguous query-parameter
# block. Never join nearby operations or infer that omitted fields were removed.
def query_schema(lines, name):
    positions = [i for i, s in enumerate(lines) if s.strip() == "name: " + name]
    if len(positions) != 1:
        return None
    i, = positions
    indent = len(lines[i]) - len(lines[i].lstrip())
    values, loc = {}, {}
    for n, line in enumerate(lines[i + 1:], i + 2):
        if line.strip() and len(line) - len(line.lstrip()) < indent:
            break
        match = re.fullmatch(r"(\s*)(in|type|minimum|maximum|enum|default): (.+?)\s*", line)
        if match:
            space, prop, value = match.groups()
            if prop in values or len(space) != indent + (0 if prop == "in" else 2):
                return None
            values[prop], loc[prop] = value, n
    if values.get("in") == "query" and "type" in values:
        return {"at": i + 1, "values": values, "locators": loc}


def parameter_pairs(prior, current):
    names = {line.strip()[6:] for line in current if line.strip().startswith("name: ")}
    pairs = {}
    for name in sorted(names & {"limit", "next_page", "sort", "page_size", "cursor"}):
        left, right = query_schema(prior, name), query_schema(current, name)
        if left and right:
            pairs[name] = dict(before=left, after=right, same=left["values"] == right["values"])
    return pairs


def clauses(body):
    for key in ("summary", "details", "change", "caption", "definition"):
        yield key, body[key]
    for i, answer in enumerate(body["answers"], 1):
        yield f"answer {i}", answer


def literal_checks(body, prior, current, pairs):
    """Collect prompts only. An equal token never resolves a semantic issue."""
    prompts = []
    for field, text in clauses(body):
        def emit(kind, terms, passage):
            witnesses = {t: [lines_for(prior, t), lines_for(current, t)] for t in sorted(terms)}
            prompts.append(dict(kind=kind, field=field, evidence=witnesses,
                                passage=passage.strip()[:650]))

        for match in re.finditer(r"(?:chang\w*|renam\w*|mov\w*) from `([^`]+)`"
                                 r"[^.\n]{0,140}?\bto `([^`]+)`", text, re.I):
            if match[1] == match[2]:
                emit("same_name", [match[1]], match[0])
        if pairs.get("limit", {}).get("same") and "`limit`" in text:
            kind = pairs["limit"]["before"]["values"]["type"]
            if re.search(r"(?:but|now|became|becomes|changed to)\s+(?:`limit`\s+)?"
                         r"(?:(?:is|requires)\s+)?(?:an? )?" + re.escape(kind) + r"\b", text, re.I):
                emit("same_limit_schema", ["name: limit", "type: " + kind], text)
        for warning in re.findall(r"(?m)^> \[!warning\][^\n]*\n(?:>[^\n]*(?:\n|$))+", text):
            terms = Counter(re.findall(r"`([^`\n]+)`", warning))
            repeated = {s for s, count in terms.items() if count >= 2}
            if repeated and re.search(r"spell|instead prints|also (?:calls|names)", warning, re.I):
                emit("repeated_spelling", repeated, warning)
            matches = {s for s in repeated if lines_for(prior, s) and lines_for(current, s)}
            if len(matches) >= 2 and re.search(r"examples?|fields?|uses?", warning, re.I):
                emit("same_warning_fields", matches, warning)
    return prompts


def reviewer_literals(review, lines):
    """Identify repeated quoted text in a dispute, never erase the dispute."""
    text = json.dumps([review.get(k) for k in ("reason", "changes", "required_changes")],
                      ensure_ascii=False)
    terms = Counter(re.findall(r"`([^`\n]+)`|“([^”\n]+)”", text))
    result = {}
    for ((left, right), count) in terms.items():
        term = left or right
        if count >= 2 and len(term) > 2 and (where := lines_for(lines, term)):
            result[term] = where
    return result


def select_audit(job, sample, drafts_before_audit, held):
    why = []
    if job["id"] in sample:
        why.append("fixed")
    if job["provider"] == "metronome":
        if held:
            why.append("open")
        if job["priority"][:2] in ("01", "02", "03"):
            why.append("priority")
        if re.search(r"\binvoic(?:e|es|ing)\b|notif|credits?|prioriti[sz]|billing|migration"
                     r"|access control|single sign-on|role-based|threshold|lifecycle|archive|delete",
                     job["title"], re.I):
            why.append("sensitive")
        if drafts_before_audit > 1:
            why.append("revised")
    return why


def expand(selected, verdicts, disputed_and_cleared=()):
    """An unknown outcome is never a clean sample. Keep open jobs open."""
    return any(verdicts.get(k) != "pass" and
               (k not in disputed_and_cleared or verdicts.get(k) not in ("partial", "fail"))
               for k in selected)


def correction(before, after, prior_review, same_evidence, reopened):
    fields = sorted(k for k in before.keys() | after.keys() if before.get(k) != after.get(k))
    require(len(before["answers"]) == len(after["answers"]) == 2, "incomplete answer pair")
    answers = [i for i, (a, b) in enumerate(zip(before["answers"], after["answers"]), 1)
               if a != b]
    narrow = fields == ["answers"] and len(answers) == 1
    # Capability to prepare a bounded packet is distinct from permission to use one.
    candidate = (narrow and not reopened and same_evidence
                 and prior_review.get("verdict") == "changes_requested"
                 and prior_review.get("retry_review_scope") == "targeted")
    return dict(changed=fields, answers=answers, reopened=reopened,
                same_evidence=same_evidence, narrow=narrow,
                scope="targeted candidate" if candidate else "full")


# These profiles are retrospective regression prompts. Select the passages
# by scope and content from scratch, without using a rejection or patch as input.
# Each rule selects two independently located lines or sets of lines.
TOPIC_RULES = (
    ("stripe-terminal-apps-on-devices", "device ordering", "5 per user", r"order.*limit|limit.*order"),
    ("stripe-terminal-apps-on-devices", "serverless access", "serverless initialization", "self-service adoption"),
    ("stripe-refunds", "cancellation window", r"processing.*US Bank Account", r"processing.*ACH.*SEPA"),
    ("stripe-sepa-debit", "notice trigger", r"14 calendar days.*creation", r"14 calendar days.*debit"),
    ("stripe-sepa-debit", "mandate revocation", "only learns", r"revoke a mandate|detach.*PaymentMethod"),
    ("stripe-terminal-gift-cards", "reload discrepancy", r"reload.*(conflict|balance)|conflict.*reload",
     r"reload.previous_balance|previous_balance.*null"),
    ("stripe-nz-becs-debit", "retry period", "30 days after", r"retry.*(?:five|5) calendar days"),
    ("stripe-twint", "mandate authority", "Customer-initiated", r"off-session.*private preview"),
    ("stripe-twint", "descriptor", "forwarded custom descriptor", "Customized statement descriptors"),
    ("stripe-adobe-commerce", "refund and observer", r"credit memo examples.*refund",
     r"amount_tax.*taxAmount|AddAdditionalFeeForCreditmemo\b"),
    ("stripe-treasury-financial-accounts", "payments balance", "separately from the Payments balance",
     "shares the same balance"),
    ("stripe-reserves", "release versus disable", r"disabled.*releas|releas.*disabled",
     r"plan_disabled.*releases|disabled.*funds"),
    ("metronome-spend-trackers", "access channel", "representative", "support portal"),
    ("metronome-alerts-and-notifications", "alert spelling", "ContractCreditOrCommit", "ContractCreditOrCommit"),
    ("metronome-alerts-and-notifications", "credit type", "credit_type", "QUANTITY"),
    ("metronome-billable-metrics", "filter requirements", r"Exists.*In\b", r"exists.*true"),
    ("metronome-custom-fields", "entity names", "19", r"recurring"),
)
# Each clause is evaluated within one topic on the exact dated captures.
# Do not infer a rule, or combine meanings, from a keyword match.
SIBLING_RULES = (
    ("stripe-apps", "event permissions", r"webhook events.*read", "webhook_read"),
    ("stripe-apps", "session versions", r"/v1/account_sessions", r"Account Sessions v2"),
    ("stripe-apps", "app ID change", r"update-public-id|upload after an app ID change",
     r"uploads must submit|plugin.*1\.25\.0"),
    ("metronome-credits-and-commits", "rollover order", r"prepaid commit gets consumed first",
     r"rollover before prepaid|before a rollover"),
    ("metronome-credits-and-commits", "tie breakers", r"only used for monetary commitments in fiat",
     r"post-paid commits.*order logic"),
)
WITHIN_GUIDE = (
    ("stripe-netsuite-reconciliation", "minimum versus zero total", "less than the minimum", "non-zero line items"),
    ("metronome-invoicing", "preview operation", "/previewEvents", "draft invoices?"),
    ("metronome-billable-metrics", "minimum interval", "midnight", r"one hour|1 hour|one day"),
    ("metronome-webhooks", "enablement and scope", r"/v2/notifications/edit", "is_enabled"),
)


def evidence_pairs(job, chapter, current, siblings, schema):
    """Return a locator index for complete pinned documents, never replacement snippets."""
    result = []
    key, topic = job["id"], job["concept"]

    def hits(rows, pattern):
        match = re.compile(pattern, re.I).search
        return [n for n, s in enumerate(rows, 1) if match(s)]

    def collect(label, left, right, a, b, before, after):
        lhs, rhs = hits(a, before), hits(b, after)
        if lhs and rhs:
            result.append(dict(subject=label, left=left, right=right, lines=[lhs, rhs]))
    for name, label, old, new in TOPIC_RULES:
        if topic == name:
            collect(label, topic, key, chapter, current, old, new)
    for name, label, phrase, contrast in WITHIN_GUIDE:
        if topic == name:
            collect(label, key, key, current, current, phrase, contrast)
    for name, label, phrase, contrast in SIBLING_RULES:
        if topic == name and hits(current, phrase):
            for other, lines in siblings.items():
                if other != key:
                    collect(label, key, other, current, lines, phrase, contrast)
    if topic == "metronome-spend-trackers":
        for field in ("counts_as_discounted", "payment_fraction"):
            collect("contract field " + field, key, "contract schema", current, schema, field,
                    rf"^\s*{field}:")
    return result
