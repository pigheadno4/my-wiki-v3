"""Review reader-directed settings, prose and risk tables without inferring roles from URLs."""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass


@dataclass(frozen=True)
class Check:
    field: str
    evidence: str
    assertion: str
    question: str


_ROLE = r"\b(?:merchants?|platforms?|callers?|credential holders?|integrators?|stores?|account holders?)\b"
_OWN = _ROLE + r"(?:'s|')?(?: own)?"
_CHECKS = {
    "capture_actor": Check(
        "networkProcessingMode", r"\byou must manually capture\b",
        rf"(?:{_ROLE} (?:must |should |to |has to |needs? to |is required to )?"
        rf"(?:manually captures?|captures? (?:the funds )?manually)"
        rf"|manual capture (?:of (?:the )?funds )?(?:by|falls to|is up to) (?:the )?{_ROLE})",
        "Who must capture on auth without automatic capture? Separate transaction capture from settings access."),
    "refund_actor": Check(
        "enableUnreferencedRefunds", r"\byou(?:'re| are) fully liable for losses\b",
        rf"(?:{_ROLE} (?:must [^.?!;]{{0,80}}? and )?(?:bear|bears|accepts?|assumes?|has|have|is|are|remain|remains) "
        rf"(?:(?:all|full|fully) )?(?:liab(?:ility|le)|responsib(?:ility|le)|losses)"
        rf"|(?:assign\w*|giv\w*|ma(?:ke|de)) (?:the )?{_ROLE} full(?:y)? liab(?:ility|le)"
        rf"|(?:liability|losses) [^.?!;]{{0,95}}?to (?:the )?{_ROLE}"
        rf"|{_ROLE} liability|(?:liability|losses) (?:lies? with|falls? on|is borne by) (?:the )?{_ROLE})",
        "Does the loss warning name a party or address you? Preserve fraudulent or duplicate unreferenced refunds."),
    "tip_owner": Check(
        "skipTipConfirmationOnTerminal", r"\byour own (?:tipping app|app that handles tipping)\b",
        rf"{_OWN} (?:tipping app|app (?:that )?(?:handles|handling) tipping)\b",
        "Whose own tipping app must be installed on the same terminal? Check both true and false."),
    "support_actor": Check(
        "supportEmail", r"\byour customer support email\b.*\bafterpay\b.*\byou monitor\b",
        rf"(?:{_OWN} (?:customer )?support (?:e-?mail|address|contact)"
        rf"|{_ROLE} (?:must |should |to )?(?:use|provide|monitor) (?:its own |their own |an? )?"
        rf"(?:real,? )?(?:monitored )?(?:afterpay |customer )?support (?:e-?mail|address))",
        "Who must monitor the real support address used by Afterpay? Check this field, not a sibling contact."),
}
_FIELDS = {c.field.casefold(): name for name, c in _CHECKS.items()}
_ROW = re.compile(r"^\s*\|\s*[-* ]*`?([a-zA-Z]+)`?\s*\|")
_NEGATIVE = re.compile(r"(?:\b(?:neither|whether|incorrectly|wrongly|overstated|misstated|unsupported)\b"
                       r"|\b(?:does not|do not|doesn't|don't|cannot|can't|never) "
                       r"(?:say|specify|state|identify|assign|imply|require|establish|allocate))[^.?!;]*$")
_PATTERNS = {name: re.compile(check.assertion) for name, check in _CHECKS.items()}


def _plain(text):
    return " ".join(text.lower().replace("’", "'").replace("`", "").replace("*", "").split())


def _locations(lines):
    anchors = {}
    for i, line in enumerate(lines, 1):
        row = _ROW.match(line)
        name = _FIELDS.get(row[1].casefold()) if row else None
        # A risk table may have a human-readable heading, or no field at all.
        if "liable" in line.lower() and re.search(
                r"\byou(?:'re| are) fully liable for losses\b[^.?!;]*fraudulent or duplicate "
                r"unreferenced refunds?\b", _plain(line)):
            name = "refund_actor"
        if name and re.search(_CHECKS[name].evidence, _plain(line)):
            anchors.setdefault(name, []).append(dict(
                line=i, sha256=hashlib.sha256(line.encode()).hexdigest()))
    return anchors


class ActorChecks:
    """Index each pair once. Keep every matching row, including repeated variants."""
    def __init__(self, evidence):
        self.current = _locations(evidence.lines)
        self.previous = _locations(evidence.previous_lines)
        self.warning = any("enableunreferencedrefunds" not in evidence.lines[a["line"]-1].casefold()
                           for a in self.current.get("refund_actor", ()))

    def hints(self):
        return {name: dict(question=_CHECKS[name].question,
                           field="refund warning" if name == "refund_actor" and self.warning else _CHECKS[name].field,
                           current=anchors, previous=self.previous.get(name, []))
                for name, anchors in self.current.items()}

    def review(self, fields):
        if not self.current:
            return []
        hits = []
        for field, text in fields.items():
            for sentence in re.split(r"(?<=[.!?;])\s+|\n+", text):
                normalized = _plain(sentence)
                for name, locations in self.current.items():
                    if name == "refund_actor" and "unreferenced refund" not in normalized:
                        if not self.warning or not (field in ("caption", "combined") or
                                re.search(r"fraudulent or duplicate (?:refunds?|losses)", normalized)):
                            continue
                    if name == "support_actor" and "afterpay" not in normalized:
                        continue
                    for match in _PATTERNS[name].finditer(normalized):
                        if _NEGATIVE.search(normalized[:match.start()]):
                            continue
                        prior = self.previous.get(name)
                        hits.append(dict(rule=name, field=field, claim=sentence.strip(),
                                         current_line=locations[0]["line"],
                                         previous_line=prior[0]["line"] if prior else None,
                                         question=_CHECKS[name].question))
                        break
        return hits

    def draft(self, draft):
        first, second = draft["answers"]
        fields = {k: draft[k] for k in ("overview", "details", "change", "caption")}
        return self.review(dict(fields, answer_1=first, answer_2=second))


def shared_actors(owners, diff):
    """Use explicitly cited owners of the affected paragraph. Keep each locator separate."""
    # A context line or new hunk breaks the connection to a later citation.
    added = "\n".join(s[1:] if s.startswith("+") and not s.startswith("+++ ") else ""
                      for s in diff.splitlines())
    hits = []
    for unit in re.split(r"\n[ >]*\n|(?=\n- \[\[)", added):
        for slug in sorted(set(re.findall(r"\[\[([^#|\]]+)", unit)) & owners.keys()):
            for hit in owners[slug].review({"combined": unit}):
                hits.append(dict(hit, owner=slug))
    return hits
