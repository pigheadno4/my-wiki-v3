"""Read-only checks for Stripe handoffs and private merge proposals.

These signals supplement the independent full read. They never approve, rewrite
or suppress an order. Pass the approved factual order to ReviewIndex.add only
after review, even when check_claims returned no findings.
"""

import re
from pathlib import Path

from stripe_ingest_coordinator import ConflictIndex, RANGE, record_hash
from stripe_ingest_merge import digest, require


_HEADER = re.compile(r"\bstripe[-_ ]context\b", re.I)
_INSTRUCTION = re.compile(
    r"\b(?:set|pass|send|include|supply|provide|add|specify|attach|use|require[sd]?|must|manual(?:ly)?)\b", re.I)


def _context_evidence(lines):
    """Locate the instruction under its own format heading. Examples are contrast only."""
    fence = section = None
    snapshot = []
    for n, line in enumerate(lines, 1):
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            if not fence:
                fence = marker[1]
            elif marker[1].startswith(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if fence:
            if snapshot and re.search(r"\bevent\.context\b|\baccount_api_keys\[context\]", line):
                snapshot.append(n)
            continue
        heading = re.match(r"^ {0,3}(#{1,6})\s+(.+)", line)
        if heading:
            title = heading[2]
            if re.search(r"\bsnapshot events?\b", title, re.I):
                snapshot = [n]
            if section and len(heading[1]) <= section[0]:
                section = None
            if re.search(r"\bthin event handlers?\b", title, re.I) and "clover+" in title.lower():
                section = len(heading[1]), n
            continue
        if not section or not _HEADER.search(line):
            continue
        # Match only a documented organization rule with both explicit SDK exceptions.
        if all(token in line.lower() for token in ("organization", "manual", "except",
                                                   "fetchrelatedobject", "fetchevent")):
            contrast = [i for i in snapshot if i < section[1]]
            yield [*contrast, section[1], n]


def _header_clause(claim):
    """Separate a snapshot credential example only when it has its own action."""
    for match in re.finditer(r"\b(?:and|but|whereas|while|versus)\b", claim, re.I):
        left, right = claim[:match.start()], claim[match.end():]
        for example, rule in ((left, right), (right, left)):
            if (_HEADER.search(rule) and not _HEADER.search(example)
                    and re.search(r"\bsnapshots?\b.*\b(?:api|account)[ -]key\b", example, re.I)):
                return rule
    return claim


def _check_webhook_context(lines, claims, flag):
    """A mention of thin events elsewhere cannot narrow a separate instruction."""
    candidates = [(field, part.strip()) for field, text in claims if _HEADER.search(text)
                  for part in text.split(";") if _HEADER.search(part) and _INSTRUCTION.search(part)]
    if not candidates:
        return
    for locations in _context_evidence(lines):
        for field, claim in candidates:
            plain = _header_clause(claim).lower().replace("`", "").replace("_", "")
            if re.search(r"\b(?:do(?:es)? not|never|don't|doesn't)\s+(?:require|set|pass|send)\b", plain):
                continue
            # An explicit count can summarize the exception set in a routing note.
            named = "fetchevent" in plain or "fetchrelatedobject" in plain
            if named:
                exceptions = ("fetchevent" in plain and "fetchrelatedobject" in plain
                              and re.search(r"\b(?:except|excluding|unless|automati\w+)\b", plain))
            else:
                exceptions = re.search(r"\b(?:two|2) automatic (?:sdk )?(?:fetch )?"
                                       r"(?:exceptions|methods|calls)\b", plain)
            checks = {
                "thin handler": re.search(r"\bthin\b", plain) and not re.search(r"\bsnapshots?\b", plain),
                "Clover+": "clover+" in plain,
                "organization": re.search(r"\borg(?:ani[sz]ation)?s?\b", plain),
                "automatic SDK exceptions": exceptions,
            }
            missing = [name for name, ok in checks.items() if not ok]
            if missing:
                flag("webhook_context", field, claim, locations,
                     "Check the " + ", ".join(missing) + " against the heading and API call rule. "
                     "Which calls need the header? " +
                     ("Compare the snapshot example's account key selection." if len(locations) > 2
                      else "Check the SDK exceptions."))


def check_claims(order, raw, result):
    """Check one worker's own claims. Keep quoted material and prior versions out."""
    job = order["job_id"]
    require(digest(raw) == order["raw_sha256"] and raw.startswith(
        "<!-- Source URL: " + order["canonical_url"] + " -->\n"), "Evidence drift " + job)
    triage = "q1" in result
    keys = ("q1", "q2") if triage else ("summary", "details", "concept_note", "concept_warning")
    require(all(isinstance(result.get(k), str) for k in keys[:2]), "Missing claims " + job)
    claims = [(k, s.strip()) for k in keys if result.get(k)
              for s in re.split(r"(?<=[.!?])\s+|\n", result[k]) if s.strip()]
    raw_lines = raw.splitlines()
    findings = {}

    def flag(kind, field, text, locations, question):
        key = kind, field, text, question
        item = findings.setdefault(key, dict(kind=kind, field=field, claim=text, question=question,
                                              lines=[], evidence=[]))
        for n in locations:
            if n not in item["lines"]:
                item["lines"].append(n)
                item["evidence"].append(raw_lines[n-1])

    if triage:
        _check_webhook_context(raw_lines, claims, flag)

    for n, line in enumerate(raw_lines, 1):
        # "For X, inspect ..." addresses the reader. It does not make X the actor.
        action = re.match(r"For (.+? accounts?), (?:before [^,]+, )?"
                          r"(inspect|check|verify|adjust)\b[^`]*`([\w.]+)`", line, re.I)
        if action:
            role, verb, param = action.groups()
            subject = r"\b" + re.escape(role) + r" (?:must|should|will|can|(?:are|were|is|was) to) "
            for key, text in claims:
                if param not in text:
                    continue
                if re.search(subject + verb + r"\b", text, re.I):
                    flag("actor", key, text, [n], "Who performs the check for " + role + "?")
                if "before" in line and re.search(r"\b" + verb + r"\b", text, re.I) and not re.search(
                        r"\bbefore\b|\bprior to\b", text, re.I):
                    flag("sequence", key, text, [n], "What must follow the check on " + param + "?")

        event = re.search(r"complete when .*?`([\w.]+)`.*confirming the following fields", line, re.I)
        if event:
            # Limit the condition to this webhook example, including inline comments.
            required, conditional = {}, {}
            for j, part in enumerate(raw_lines[n:n+40], n+1):
                if part.startswith("#") or (part.startswith("```") and (required or conditional)):
                    break
                state = re.search(r'"(\w+)":\s*"active"', part)
                if state:
                    bucket = conditional if re.search(r"only .*if request", part, re.I) else required
                    bucket[state[1]] = j
            if required and conditional:
                for key, text in claims:
                    if event[1] not in text or not re.search(r"\bcomplet", text, re.I):
                        continue
                    # A later description of sample fields does not qualify a standalone rule.
                    enough = (all(x in text for x in required) and re.search(r"\bactive\b", text, re.I)
                              and re.search(r"\brequest(?:ed|ing)\b", text, re.I)
                              and (all(x in text for x in conditional) or re.search(
                                  r"\b(?:each|all|any|applicable|every)\b[^.]*\bcapabilit", text, re.I)))
                    if not enough:
                        flag("completion", key, text, [n, *required.values(), *conditional.values()],
                             "Which additional requested capabilities must also be active?")

        preview = re.match(r"^#+ Source currency - ([A-Z]{3}) \[(Private|Public) preview\]", line)
        if preview:
            currency, access = preview.groups()
            scope = access + r"[- ]preview"
            tagged = re.compile(scope + r" (?:scope of (?:the )?)?(?:entire )?(?:[A-Z]{2} )?" +
                                currency + r"\b|\b" + currency +
                                r"(?: and intra-[A-Z]+| table (?:was|is))? " + scope, re.I)
            # Details can qualify a shared table once. Keep the two answers independent.
            covered = {k for k, s in claims if tagged.search(s)}
            for key, text in claims:
                if not re.search(r"\b" + currency + r"\b", text) or not re.search(
                        r"\b(?:routes?|networks?|arrival|eligible|available|supports?|access|"
                        r"table (?:includes|covers))\b", text, re.I):
                    continue
                # An adjacent currency's preview label cannot qualify this one.
                if key not in covered:
                    flag("preview", key, text, [n], "Check the " + currency + " table's access status.")

        version = re.search(r"The (v\d+) version of (.+?) is a legacy integration", line)
        if version:
            old, product = version.groups()
            for key, text in claims:
                if product in text and old in text and re.search(
                        r"\b(?:build|start|create|recommend)\b.{0,25}\bnew\b", text, re.I) and not re.search(
                        r"against|avoid|never|not|don['’]t|legacy", text, re.I):
                    flag("version", key, text, [n], "Does this guide recommend a new " + old + " integration?")

    return dict(job=job, stage="classification" if triage else "source", raw_sha256=order["raw_sha256"],
                result_sha256=record_hash(result), findings=list(findings.values()))


_DURATION = re.compile(r"\b(?:generally |typically )?(?:within|in|takes?) "
                       r"(an?|one|two|\d+) (business days?|hours?|minutes?)\b", re.I)
_METHOD = re.compile(r"\b(instant|standard) manual payouts?\b|\bmanual payouts? using (instant|standard)\b", re.I)
_OBJECT = re.compile(r"\b(Outbound ?Payment|Payout ?Intent)s?\b", re.I)
_FIELD = re.compile(r'`"?([\w.]+)"?\s*(?::\s*"payroll"`|`(?::\s*Set)? to `payroll`)', re.I)


def _duration(m):
    count = {"a": 1, "an": 1, "one": 1, "two": 2}.get(m[1].lower(), m[1])
    unit = m[2].lower().rstrip("s")
    if unit == "hour":
        count, unit = int(count) * 60, "minute"
    return str(count) + " " + unit + ("" if int(count) == 1 else "s")


def _pairs(raw, details):
    """Surface located comparisons. Preserve related bounds and alternative objects as context."""
    times, fields = {}, {}
    obj = None
    heading = None
    fenced = False
    for n, line in enumerate(raw.splitlines(), 1):
        if line.startswith("```"):
            fenced = not fenced
        if fenced or line.startswith(("|", ">")):
            continue
        if line.startswith("#"):
            match = _OBJECT.search(line)
            if match:
                obj = match[1].lower().replace(" ", "")
                heading = n
            elif line.startswith("# "):
                obj = None
            continue
        if "manual payout" in line.lower() and "manual payout" in details.lower():
            plain = line.replace("`", "")
            methods = {next(x for x in m.groups() if x).lower() for m in _METHOD.finditer(plain)}
            bounds = list(_DURATION.finditer(plain))
            if len(methods) == len(bounds) == 1:
                bound, = bounds
                qualifier = re.search(r"\b(generally|typically|usually) (?:arrive|move funds) "
                                      r"(?:in the financial account )?$", plain[:bound.start()], re.I)
                display = (qualifier[1] + " " if qualifier else "") + bound[0]
                times.setdefault(next(iter(methods)), []).append((n, _duration(bound), display))
        if obj and "payroll" in line.lower() and "payroll" in details.lower():
            for m in _FIELD.finditer(line):
                path = m[1]
                if re.search(r"\b" + re.escape(path.split(".")[-1]) + r"\b", details):
                    fields.setdefault(obj, []).append((n, path, heading))

    standard = times.get("standard", [])
    if standard and len({v for _, v, _ in standard}) == 1:
        related = times.get("instant", [])
        context = [n for n, _, _ in standard + related]
        yield ("timing", "standard manual payout", standard[0][1], context,
               dict(standard=standard[0][2], instant=sorted({s for _, _, s in related})))
    outbound = fields.get("outboundpayment", [])
    if outbound and re.search(r"\bACH\b", details) and len({v for _, v, _ in outbound}) == 1:
        other = fields.get("payoutintent", [])
        context = sorted({i for n, _, hdr in outbound + other for i in (hdr, n)})
        yield ("request field", "ACH payroll / OutboundPayment", outbound[0][1].split(".")[-1], context,
               dict(path=outbound[0][1], payout_intent=sorted({p for _, p, _ in other})))


_PRICE_KEY = "netsuite_service_sale_item_id"
_KEY = re.compile(r"\b" + _PRICE_KEY + r"\b")
_PRECEDENCE = "configuration precedence"
_DEPOSIT = "deposit classification"
_MATCH_FIRST = re.compile(r"\bprice matching(?: setting)?(?:, this)? "
                          r"(?:overrides?|overrode|(?:takes?|took) precedence over) [^.]*\b" + _PRICE_KEY + r"\b")
_METADATA_FIRST = re.compile(r"\bmetadata(?: linking)? (?:takes?|took) precedence over dynamic (?:linking|matching)\b")
_REVERSAL = re.compile(r"\b(?:dispute|chargeback) reversals?\b|\bdispute fees (?:and|or) reversals?\b")
_BUCKET = re.compile(r"^(?:\s*:\s*|\s+(?:used|use|appears? as|appeared as|as|under) (?:(?:an?|separate) )?)"
                     r"(cash back|other deposit)\b")


def _plain(line):
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
    return text.replace("`", "").replace("*", "").casefold().replace("’", "'")


def _bucket(line):
    """Read only the reversal's own classification, never a nearby fee account."""
    match = _REVERSAL.search(line)
    if match:
        tail = line[match.end():]
        label = _BUCKET.match(tail)
        if label:
            return label[1].title()
    return None


def _netsuite(raw, details):
    """Require both an operative raw passage and a corresponding reviewed takeaway."""
    passages = {}
    fenced = False
    lines = raw.splitlines()
    for n, text in enumerate(lines, 1):
        if text.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        elif not fenced and not text.lstrip().startswith("#"):
            passages[n] = _plain(text)
    priorities, scopes, one_time, buckets = {}, set(), {}, {}
    for claim in details.splitlines():
        line = _plain(claim)
        if not (_KEY.search(line) or "one-time" in line or _REVERSAL.search(line)):
            continue
        for a, b in RANGE.findall(claim):
            lo, hi = int(a), int(b or a)
            require(1 <= lo <= hi <= len(lines), "NetSuite locator outside capture")
            for n in range(lo, hi + 1):
                text = passages.get(n, "")
                if _KEY.search(text) and _KEY.search(line) and re.search(r"\bprices?\b", text):
                    choice = None
                    if _MATCH_FIRST.search(text) and _MATCH_FIRST.search(line):
                        choice = "price matching"
                    elif _METADATA_FIRST.search(text) and _METADATA_FIRST.search(line):
                        choice = "metadata"
                    if choice:
                        priorities.setdefault(choice, {})[n] = claim
                        named = {x for x in ("recurring", "one-time") if x in text}
                        scopes.update(named or {"unspecified"})
                if ("one-time price" in line and "one-time price" in text and "metadata" in line
                        and re.search(r"(?:can't|cannot|could not) use metadata", text)
                        and re.search(r"\b(?:could not|cannot|can't)\b[^.]*metadata", line)):
                    one_time[n] = claim
                bucket = _bucket(text)
                if bucket and bucket == _bucket(line):
                    buckets.setdefault(bucket, {})[n] = claim
    # A guide that is internally ambiguous needs full review. Do not pick a side.
    if len(priorities) == 1:
        side, pairs = next(iter(priorities.items()))
        if side == "price matching":
            pairs.update(one_time)
        attributes = dict(scopes=sorted(scopes, reverse=True), denies_one_time=bool(one_time and side == "price matching"))
        yield (_PRECEDENCE, "NetSuite Price / " + _PRICE_KEY, side, sorted(pairs), attributes,
               "\n".join(dict.fromkeys(pairs.values())))
    if len(buckets) == 1:
        bucket, pairs = next(iter(buckets.items()))
        context = [i for i in range(max(1, min(pairs) - 6), min(pairs))
                   if re.search("winning a dispute|fee refund appears", passages.get(i, ""))]
        yield (_DEPOSIT, "NetSuite deposit / dispute reversal", bucket, sorted([*pairs, *context]), {},
               "\n".join(dict.fromkeys(pairs.values())))


def _overlap(a, b):
    if a["side"] == b["side"] or a["job"] == b["job"]:
        return False
    left, right = [set(v["attributes"]["scopes"]) for v in (a, b)]
    return "unspecified" in (left | right) or bool(left & right)


def _price_text(evidence):
    attr = evidence["attributes"]
    types = attr["scopes"]
    scope = "" if "unspecified" in types else " for " + " and ".join(types) + " prices"
    key = "`" + _PRICE_KEY + "`"
    if evidence["side"] == "metadata":
        return key + " metadata takes priority over dynamic linking" + scope
    text = "price matching overrides " + key + scope
    if attr["denies_one_time"]:
        text += ". It also rules out one-time item selection by metadata"
    return text


class ReviewIndex(ConflictIndex):
    """Retain the original index and invalidate all dependent proposals on an input change."""

    def add(self, order, attempt, raw):
        super().add(order, attempt, raw)
        job = order["job_id"]
        lines = raw.splitlines()
        body = attempt["worker"]["result"]
        try:
            details = body["details"]
            matches = []
            for kind, subject, side, locations, attributes in _pairs(raw, details):
                term = "manual payout" if kind == "timing" else "payroll"
                claim = "\n".join(s for s in details.splitlines() if term in s.lower())
                matches.append((kind, subject, side, locations, attributes, claim))
            if order["canonical_url"].startswith("https://docs.stripe.com/use-stripe-apps/netsuite/"):
                matches.extend(_netsuite(raw, details))
            for kind, subject, side, locations, attributes, claim in matches:
                self.sources[job][kind, subject, side] = dict(
                    job=job, side=side, attributes=attributes, title=body["title"], summary=body["summary"],
                    claim=claim, capture_date=re.search(r"^<!-- Fetched: (.+?) -->$", raw, re.M)[1],
                    target=order["target"], baseline=order["target_sha256"], concept=order["concept"],
                    concept_sha256=order["concept_sha256"], url=order["canonical_url"],
                    raw_path=order["raw_path"], raw_sha256=order["raw_sha256"],
                    receipt_sha256=record_hash(attempt["receipt"]),
                    review_sha256=record_hash(attempt["reviewer"]["result"]),
                    lines=[(i, i) for i in locations],
                    excerpts=[dict(line=i, text=lines[i-1]) for i in locations])
        except Exception:
            self.invalidate(job)
            raise

    def candidates(self):
        groups = []
        for item in super().candidates():
            if item["kind"] == _PRECEDENCE:
                all_rows = item["evidence"]
                paired = [v for v in all_rows if any(_overlap(v, w) for w in all_rows)]
                if not paired:
                    continue
                item.update(evidence=paired, dependency=record_hash([self.rules_hash, paired]))
            groups.append(item)
        return groups

    def proposals(self):
        """Build review-only text and reciprocal placements from the current evidence."""
        proposals = []
        for group in self.candidates():
            if group["kind"] not in ("timing", "request field", _PRECEDENCE, _DEPOSIT):
                continue
            notes, paths = [], set()
            for e in group["evidence"]:
                paths.update([e["target"], e["concept"]])
                attr = e["attributes"]
                if group["kind"] == _PRECEDENCE:
                    claim = _price_text(e)
                elif group["kind"] == _DEPOSIT:
                    claim = "a dispute reversal under " + e["side"]
                elif "standard" in attr:
                    claim = "standard manual arrival " + attr["standard"]
                    if attr["instant"]:
                        claim += ", eligible instant " + " / ".join(attr["instant"])
                else:
                    claim = "ACH payroll on OutboundPayment `" + attr["path"] + "`"
                    if attr["payout_intent"]:
                        claim += ", Payout Intent `" + "` / `".join(attr["payout_intent"]) + "`"
                source = f"[[{Path(e['target']).stem}|{e['title']}]]"
                notes.append(f"{e['capture_date']} {source} reports {claim}.")
            question = {
                "timing": "Check eligibility and distinguish conflicting standard estimates from overlapping instant windows.",
                "request field": "Check the version, operation and full ACH field path in each guide.",
                _PRECEDENCE: "Compare the Price field and settings for each workflow. Check one-time metadata support separately.",
                _DEPOSIT: "Compare deposit lines for the reversal of a won dispute. Separate fees and fee refunds.",
            }[group["kind"]]
            proposals.append(dict(dependency=group["dependency"], subject=group["subject"],
                                  targets=sorted(paths), question=question, review_required=True,
                                  draft="> [!warning] Contradiction\n> " + " ".join(notes) +
                                        " The applicable guidance remains unresolved."))
        return proposals
