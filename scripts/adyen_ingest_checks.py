"""Adyen first-pass evidence cues. Offline, advisory, no wiki writes.

Build Evidence once per verified capture pair. Inspect the structured fields
before rendering and pass findings into the existing independent review.
No campaign IDs, prior verdicts or approved text are inputs to these checks.
"""
from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


def plain(text: str) -> str:
    return " ".join(text.casefold().replace("’", "'").replace("`", "").replace("*", "").split())


# Match only the relevant evidence on this page. No cross-SDK inference.
CUES = {
    "manual": r"(?:when|if) you use manual capture.{0,90}\btest\b",
    "missed": r"cancel\w* the payment and refunds? the first instal{1,2}ment",
    "reference": r"shopperreference.*unique reference.*shopper",
    "account": r"paymentmethod\.sepa\.(?:ownername|ibannumber)",
    "stored": r"storedpaymentmethodid",
    "country": r"billing address.{0,110}iban",
    "measures": r"take measures to reduce (?:your |the )?fraud",
    "exclusions": r"\bmoto\b",
    "interaction": r"first payment.{0,90}shopperinteraction.{0,50}ecommerce",
    "activation": r"before you can accept live alipay\+.*request for alipay\b",
    "cancel_key": r"(?:select\w*|press\w*) (?:the )?cancel key.*textinput.*empty",
    "timeout": r"timeout|timed? out",
}
QUESTIONS = {
    "manual": "Separate authorization expiry from the deadline if capture is manual. Test both dates and the caption.",
    "missed": "If the deadline passes, what is canceled, what is refunded and to whom?",
    "reference": "Specify whether the identifier is for the shopper or the order.",
    "account": "Does the ordinary bank-detail request have different requirements from token reuse?",
    "stored": "Check subsequent payments using the stored payment method and the standard token fields.",
    "country": "Whose country determines whether a billing address is needed?",
    "measures": "Distinguish taking measures from guaranteeing the result.",
    "exclusions": "Check exclusions before applying the authentication rule to non-exempt transactions.",
    "interaction": "Keep the first-payment condition independent of the interaction and SEC code.",
    "activation": "Distinguish test setup from the separate live request and retain the exact product labels.",
    "cancel_key": "Is the empty field documented for the user pressing Cancel or for every cancellation?",
    "timeout": "Distinguish a timeout from an explicit Cancel action.",
}
PATTERNS = {key: re.compile(pattern) for key, pattern in CUES.items()}


def locate(lines):
    # One-based locators always refer to the unmodified Markdown.
    hits = {}
    for n, line in enumerate(lines, 1):
        s = plain(line)
        for key, pattern in PATTERNS.items():
            if key not in hits and pattern.search(s):
                hits[key] = n
    return hits


@dataclass(frozen=True)
class Finding:
    rule: str
    field: str
    cue: str
    current_line: int
    previous_line: int | None
    text: str


class Evidence:
    def __init__(self, current: str, previous: str = ""):
        self.lines = current.splitlines()
        self.current = locate(self.lines)
        self.previous = locate(previous.splitlines())
        self.examples = []
        if "account" in self.current:
            # A citation may point inside a sample without including its heading.
            headings = [n for n, line in enumerate(self.lines, 1) if re.match(r"^#{2,6} ", line)]
            for start, stop in zip(headings, headings[1:] + [len(self.lines) + 1]):
                if re.match(r"^#{3,6} (?:Java|NodeJS|TypeScript|PHP|C\\?#|Go|Python|Ruby)(?:\s|$)",
                            self.lines[start - 1], re.I):
                    # A response block after the final SDK can share its heading.
                    # Count only the body of the sample, never the later response.
                    fences = [n for n in range(start + 1, stop)
                              if self.lines[n - 1].lstrip().startswith(("```", "~~~"))]
                    if len(fences) >= 2:
                        self.examples.append((fences[0] + 1, fences[1] - 1))
                    elif not fences and start + 1 < stop:
                        self.examples.append((start + 1, stop - 1))

    def hints(self):
        return {key: dict(question=QUESTIONS[key], current_line=n, previous_line=self.previous.get(key))
                for key, n in self.current.items()}

    def finding(self, rule, field, cue, text):
        return Finding(rule, field, cue, self.current[cue], self.previous.get(cue), text.strip()[:320])


def quote_errors(evidence, quotes):
    """A mechanical failure blocks handoff. Never replace an invalid quote."""
    errors = []
    if not 3 <= len(quotes) <= 5:
        errors.append("quote_count")
    seen = set()
    for quote in quotes:
        line, text = quote.get("line"), quote.get("text")
        if (type(line) is not int or not 1 <= line <= len(evidence.lines)
                or not isinstance(text, str) or not text.strip() or text not in evidence.lines[line - 1]):
            errors.append("quote_locator")
            continue
        if text in seen:
            errors.append("duplicate_quote")
        seen.add(text)
    return errors


def sentences(text):
    return re.split(r"(?<=[.!?])\s+|\n+", text)


def manual_unqualified(sentence):
    """Only flag an apparent obligation. 'Partial capture requires manual capture' is separate."""
    s = plain(sentence)
    if not (re.search(r"\btest\b", s) and re.search(r"manual(?:ly)? (?:test )?capture", s)):
        return False
    if re.search(r"\bneither\b|\b(?:does not|never) require manual|\bcapture is not mandatory", s):
        return False
    if re.search(r"\b(?:using|use|uses|with a|configured for|choose|select) manual capture\b"
                 r"|manual capture (?:is|was) (?:used|configured|selected|enabled)"
                 r"|\b(?:if|when|for) manual capture\b", s):
        return False
    return bool(re.search(r"\brequir\w* manual (?:test )?capture"
                          r"|manual (?:test )?capture (?:is |was )?(?:required|mandatory)"
                          r"|\bmust (?:use manual capture|manually capture)", s))


def claim_checks(ev, field, text):
    """Check a standalone instruction without borrowing a condition from a sibling field."""
    flags = []
    for part in sentences(text):
        s = plain(part)
        if "manual" in ev.current and manual_unqualified(part):
            flags.append(ev.finding("capture_condition", field, "manual", part))
        if ("cancel_key" in ev.current and "timeout" in ev.current and "cancel" in s
                and re.search(r"empty|no entered amount|no amount|blank", s)
                and not re.search(r"(?:user|shopper|customer|press|select|tap|cancel key)", s)):
            flags.append(ev.finding("cancel_trigger", field, "cancel_key", part))
        if "measures" in ev.current and re.search(r"(?:must|required to|has to) reduce (?:the |their )?fraud", s):
            flags.append(ev.finding("action_vs_outcome", field, "measures", part))
        if ("interaction" in ev.current and re.search(r"\bfirst e-?commerce payment", s)
                and not re.search(r"first payment\b|does not establish|should not infer", s)):
            flags.append(ev.finding("first_payment", field, "interaction", part))
        if "reference" in ev.current and re.search(r"\bunique reference\b", s) and not re.search(
                r"shopper ?reference|reference (?:for|of|identifying) (?:the )?shopper", s):
            flags.append(ev.finding("reference_owner", field, "reference", part))
        if "missed" in ev.current and re.search(r"\bcancel uncaptured payments? or refund captured", s):
            flags.append(ev.finding("refund_intent", field, "missed", part))
        if "account" in ev.current and "stored" in ev.current:
            if ("/payments" in s and "iban" in s and re.search(r"requir|supply|must|include", s)
                    and not re.search(r"bank (?:account )?details|initial |ordinary |table |non-token|without a token", s)):
                flags.append(ev.finding("bank_vs_token", field, "account", part))
            if ("country" in ev.current and "billing address" in s and "iban" not in s
                    and re.search(r"countr|territor|non-eea", s)):
                flags.append(ev.finding("iban_country", field, "country", part))
    return flags


def check_draft(ev, draft):
    current = draft["overview"] + "\n" + draft["details"]
    answers = draft["answers"]
    if len(answers) != 2 or not all(a.strip() for a in answers):
        raise ValueError("Two complete answers required")
    flags = []
    for field in ("overview", "details", "change", "caption"):
        flags.extend(claim_checks(ev, field, draft[field]))
    for n, answer in enumerate(answers, 1):
        flags.extend(claim_checks(ev, f"answer_{n}", answer))
    cap = plain(draft["caption"])
    if ("measures" in ev.current and "exclusions" in ev.current and "non-exempt" in cap
            and re.search(r"\bsca\b|strong customer authentication", cap)
            and not re.search(r"\bscope\b|in-scope|covered|excluding|subject to", cap)):
        flags.append(ev.finding("framework_scope", "caption", "exclusions", draft["caption"]))
    s = plain(current)
    if "activation" in ev.current and not re.search(
            r"live.{0,90}request.{0,55}\balipay\b(?!\+)|request.{0,55}\balipay\b(?!\+).{0,60}live"
            r"|live.{0,70}\balipay\b(?!\+).{0,40}request", s):
        flags.append(ev.finding("live_request", "current", "activation", current))
    if "missed" in ev.current:
        if not re.search(r"first instal{1,2}ment", s) or "refund" not in s or "cancel" not in s:
            flags.append(ev.finding("missed_deadline", "current", "missed", current))
        elif re.search(r"\bcancels?(?: the payment)? and refunds? it\b", s):
            flags.append(ev.finding("refund_object", "current", "missed", current))
    for paragraph in draft["details"].split("\n\n"):
        if ev.examples and re.search(r"\b(?:several|multiple) sdk examples omit\b", paragraph, re.I):
            spans = [(int(a), int(b)) for a, b in re.findall(r"\b(\d+)[–-](\d+)\b", paragraph)]
            if sum(any(a <= end and start <= b for a, b in spans) for start, end in ev.examples) < 2:
                flags.append(ev.finding("example_coverage", "details", "account", paragraph))
    return flags


def check_merge(evidence, diff):
    """Use source slugs as keys. Preserve evidence for every applicable variant."""
    findings = []
    for n, line in enumerate(diff.splitlines(), 1):
        if not line.startswith("+") or line.startswith("+++"):
            continue
        explicit = set(re.findall(r"\[\[(source-[^|\]#]+)", line))
        for key, ev in evidence.items():
            if explicit and key not in explicit:
                continue
            for hit in claim_checks(ev, f"diff:{n}", line[1:]):
                findings.append({"contributor": key, **asdict(hit)})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("current", type=Path)
    parser.add_argument("--previous", type=Path)
    parser.add_argument("--source-slug", help="Exact source slug for linked claims in a merge diff")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--draft", type=Path)
    group.add_argument("--diff", type=Path)
    args = parser.parse_args()
    if args.diff and not args.source_slug:
        parser.error("--diff requires --source-slug")
    ev = Evidence(args.current.read_text(), args.previous.read_text() if args.previous else "")
    result = {"cues": ev.hints()}
    if args.draft:
        draft = json.loads(args.draft.read_text())
        result["mechanical_errors"] = quote_errors(ev, draft["quotes"])
        result["review"] = [asdict(f) for f in check_draft(ev, draft)]
    if args.diff:
        result["review"] = check_merge({args.source_slug: ev}, args.diff.read_text())
    print(json.dumps(result, ensure_ascii=False, indent=2))
    if result.get("mechanical_errors"):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
