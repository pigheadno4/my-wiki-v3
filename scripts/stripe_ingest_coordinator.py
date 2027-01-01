"""Read-only scheduling advice and evidence preparation for approved Stripe rounds."""

from collections import defaultdict
from hashlib import sha256
import json
import re

from stripe_ingest_merge import require


def routing_allowance(*, limit, active, reviewing, unfinished, queued, audit_slots, hold=False):
    """Extra ready checks to admit now. Still acquire each lease from the shared CallPool.

    active counts every live call, reviewing counts the overlap/coverage subset.
    unfinished includes queued and in-progress classifications through review.
    audit_slots includes fixed audits still running or owed at the barrier.
    """
    require(limit > 0 and 0 <= reviewing <= active and 0 <= queued <= unfinished
            and audit_slots >= 0, "Invalid routing counters")
    if hold or active >= limit or audit_slots >= limit:
        return 0
    reserved = max(unfinished, audit_slots)
    budget = min(limit - audit_slots, 2 if queued else max(2, limit - reserved))
    return max(0, min(limit - active, budget - reviewing))


def record_hash(value):
    return sha256((json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode()).hexdigest()


# Opposite signals are leads for the reviewer, never approval or an automatic correction.
MODEL = r"\b[A-Z]{1,4}\d{2,4}[a-z]?\b"
BOUND = re.compile(r"\b(less than |under |at most |up to |at or below )?([\d,]+(?:\.\d+)?) "
                   r"([A-Z]{3})\b( or less)?")
WORD = r"[A-Z][a-z]+(?: [A-Z][a-z]+)*"
STATUS = re.compile(r"\b(generally available|in public preview|in private preview) "
                    r"(?:in|for) (?:the )?(" + WORD + r")\b")
RANGE = re.compile(r"\bL(\d+)(?:[–-]L?(\d+))?")


def _claims(body, raw):
    """Yield (dimension, subject, side, reviewed claim, raw line ranges).

    Use a source's own evidence, excluding historical text from an updated page.
    A second guide can supply a different scope even across concept boundaries.
    """
    details = body["details"].splitlines()
    for line in details:
        spans = [(int(a), int(b or a)) for a, b in RANGE.findall(line)]
        if not spans:
            continue
        plain = line.replace("*", "").strip("- >")
        for sentence in re.split(r"(?<=[.!?])\s+", plain):
            for match in BOUND.finditer(sentence):
                prefix, value, unit, suffix = match.groups()
                if not (prefix or suffix) or not value[0].isdigit():
                    continue
                side = "exclusive" if prefix in ("less than ", "under ") else "inclusive"
                yield "threshold", value.replace(",", "") + " " + unit, side, line, spans
            code = re.search(r"`([a-z][a-z0-9_]+)` (.*)", sentence)
            if code:
                name, claim = code.groups()
                if re.search(r"\beither\b.+\bor\b", claim):
                    yield "diagnosis", name, "alternatives", line, spans
                elif re.match(r"(?:indicated|indicates|means|meant)\b", claim):
                    yield "diagnosis", name, "single", line, spans
            if re.search(r"shipping origin|shipped from|ship-from", plain, re.I):
                for place in re.findall(r"\b(" + WORD + r") example\b", sentence):
                    yield "origin", place.removeprefix("The "), "example", line, spans
                for place in re.findall(r"identify (" + WORD + r") as a ship-from .*?exception", sentence):
                    if re.search(r"\b(?:not|never) identify\b", sentence):
                        yield "origin", place, "exception absent", line, spans
        if re.search(r"did not confirm|unconfirmed", plain, re.I) and re.search(
                r"initial.charge|minimum.battery", plain, re.I):
            for model in set(re.findall(MODEL, plain)):
                yield "charging", model, "unconfirmed", line, spans

    lines = raw.splitlines()
    footnotes = [i for i, line in enumerate(lines, 1)
                 if "asterisk" in line and "only Tap to Pay" in line]
    for i, line in enumerate(lines, 1):
        # Keep every matched guide, but avoid repeating identical multi-platform blocks.
        country = re.fullmatch(r"- ([A-Z]{2})\\?\*", line)
        if country and len(footnotes) == 1:
            yield "reader access", country[1], "Tap to Pay only", line, [(i, i), (footnotes[0], footnotes[0])]
        row = re.match(r"\|\s*([A-Z]{2})\s*\|(.+)", line)
        if row and re.search(MODEL + r"|\bWise(?:Pad|POS)\b", row[2]):
            stop = i
            while stop < len(lines) and lines[stop].startswith("- "):
                stop += 1
            yield "reader access", row[1], "physical reader", line, [(i, stop)]
        if "initial use" in line or "first use" in line:
            if re.search(r"\bcharg(?:e|ing)\b", line, re.I):
                for model in re.findall(MODEL, line):
                    yield "charging", model, "instructions", line, [(i, i)]
        if "preview" not in line and "generally available" not in line:
            continue
        for sentence in line.replace("*", "").split(". "):
            # Only the explicit subject and its first market. Do not transfer a
            # later list of preview countries to the first model in a paragraph.
            status = STATUS.search(sentence)
            if not status:
                continue
            for model in re.findall(MODEL, sentence[:status.start()]):
                yield "availability", model + " / " + status[2], status[1], line, [(i, i)]


class ConflictIndex:
    """One instance per pinned rule set. Replace a corrected order or invalidate a stale one."""

    def __init__(self, rules_hash):
        require(bool(rules_hash), "Missing rule version")
        self.rules_hash = rules_hash
        self.sources = {}

    def invalidate(self, job):
        self.sources.pop(job, None)

    def add(self, order, attempt, raw):
        """Consume one accepted, independently reviewed factual attempt and verified raw text."""
        job = order["job_id"]
        self.invalidate(job)
        receipt, review = attempt["receipt"], attempt["reviewer"]["result"]
        worker, reviewer = attempt["worker"], attempt["reviewer"]
        data = worker["result"]
        pin = record_hash(receipt)
        require(job == receipt["job_id"] == review["job_id"] == attempt["input"]["job_id"]
                and job == worker["call"]["job"] == reviewer["call"]["job"]
                and review["attempt"] == receipt["attempt"] == attempt["input"]["attempt"]
                and receipt["status"] == "candidate_ready" and review["verdict"] == "approved"
                and review["review_scope"] == "full" and not review["required_changes"]
                and job in review["shared_update_decisions"]
                and worker["call"]["session_sha256"] and reviewer["call"]["session_sha256"]
                and worker["call"]["session_sha256"] != reviewer["call"]["session_sha256"]
                and all(record_hash(r["result"]) == r["call"]["answer_sha256"]
                        for r in (worker, reviewer)), "Missing independent approval for " + job)
        require(order["raw_sha256"] == receipt["raw_sha256"] == sha256(raw.encode()).hexdigest()
                and order["raw_path"] == receipt["raw_path"]
                and raw.startswith("<!-- Source URL: " + order["canonical_url"] + " -->\n")
                and all(order[k] == attempt["input"][k] for k in
                        ("canonical_url", "raw_path", "raw_sha256", "concept", "concept_sha256", "target"))
                and order["target_sha256"] == attempt["input"]["baseline_sha256"]
                and data["details"].strip() in receipt["source_page"], "Evidence drift for " + job)
        lines = raw.splitlines()
        fetched = re.search(r"^<!-- Fetched: (.+?) -->$", raw, re.M)
        require(fetched and attempt["input"]["complete_lines"] == [1, len(lines)],
                "Missing capture date or incomplete evidence for " + job)
        found = {}
        for kind, subject, side, claim, spans in _claims(data, raw):
            key = kind, subject, side
            require(all(1 <= a <= b <= len(lines) for a, b in spans), "Bad locator for " + job)
            if key in found:
                continue
            found[key] = dict(job=job, side=side, capture_date=fetched[1], target=order["target"],
                              raw_path=order["raw_path"],
                              url=order["canonical_url"], claim=claim, lines=spans,
                              excerpts=[{"line": a, "text": lines[a-1]} for a, b in spans if a == b],
                              raw_sha256=order["raw_sha256"], receipt_sha256=pin,
                              review_sha256=record_hash(review), baseline=order["target_sha256"],
                              concept=order["concept"], concept_sha256=order["concept_sha256"])
        self.sources[job] = found

    def candidates(self):
        groups = defaultdict(list)
        for job in sorted(self.sources):
            for (kind, subject, _), entry in self.sources[job].items():
                groups[kind, subject].append(entry)
        result = []
        for (kind, subject), evidence in sorted(groups.items()):
            if any(a["job"] != b["job"] and a["side"] != b["side"]
                   for i, a in enumerate(evidence) for b in evidence[:i]):
                result.append(dict(kind=kind, subject=subject, evidence=evidence,
                                   dependency=record_hash([self.rules_hash, evidence])))
        return result
