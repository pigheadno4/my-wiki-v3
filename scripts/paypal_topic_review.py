"""PayPal primary-topic review safeguards. Pure checks, no dispatch or publication."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import re


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def _key(value):
    return digest(json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False))


def _check(ok, message):
    if not ok:
        raise ValueError(message)


# These are prompts for independent review. No lexical rule assigns a reader
# or authorizes a carry. In particular an empty match never proves eligibility.
_PATTERNS = {
    "shared restrictions": re.compile(
        r"\b(?:same|identical|equivalent|common|uniform)\s+(?:\w+[- ]+){0,3}"
        r"(?:restrictions?|requirements?|rules?|limits?|eligibility|coverage)\b"
        r"|\b(?:eligibility|restrictions?|coverage|requirements?)\b.{0,45}"
        r"\b(?:same as|identical|as for|all other|appl(?:y|ies) to (?:all|every))\b", re.I),
    "geographic scope": re.compile(
        r"\b(?:global(?:ly)?|worldwide|all|every|any|unrestricted)\s+(?:eligible\s+)?"
        r"(?:sellers?|merchants?|countries|markets?|regions?)\b(?!-)"
        r"|\b(?:all|every|other) (?:APMs?|payment methods?)\b.{0,50}"
        r"\b(?:eligible|eligibility|restrictions?|supported countries)\b"
        r"|\b(?:sellers?|merchants?|available|eligib\w*)\b.{0,40}"
        r"\b(?:worldwide|globally|all countries|every market)\b", re.I),
    "buyer versus seller": re.compile(
        r"\b(?:(?:merchants?|sellers?) and (?:buyers?|payers?)|"
        r"(?:buyers?|payers?) and (?:merchants?|sellers?))\s+(?:located |based )?(?:in|from)\b"
        r"(?! (?:listed|\d+ eligible) countries)", re.I),
}
_ELIGIBILITY = re.compile(
    r"\b(?:(?:seller|merchant|buyer|payer)(?: relevant)? countr(?:y|ies)|"
    r"eligible (?:merchants?|sellers?|countries)|(?:sellers?|merchants?) (?:must|can|in|from)|"
    r"(?:global|worldwide) (?:merchants?|sellers?)|(?:merchants?|sellers?) (?:globally|worldwide)|"
    r"bank redirect|progressive onboarding)\b", re.I)


def eligibility_questions(documents, evidence, pins):
    """Index the complete pages, including inherited source captions and tables.

    The caller supplies the verified method evidence for this consumer. Every
    returned location indexes that unmodified document, counting from one.
    """
    _check(documents and not documents.keys() & evidence.keys(), "invalid inputs")
    for path, body in {**documents, **evidence}.items():
        _check(body and digest(body) == pins.get(path), "unverified input " + path)
    comparisons = {}
    for path, body in evidence.items():
        rows = [[i, digest(line)] for i, line in enumerate(body.splitlines(), 1)
                if _ELIGIBILITY.search(line)]
        if rows:
            comparisons[path] = dict(sha256=pins[path], lines=rows)
    questions = []
    for path, body in documents.items():
        heading = ""
        for i, line in enumerate(body.splitlines(), 1):
            if re.match(r"^#{1,6} ", line):
                heading = line
            for label, pattern in _PATTERNS.items():
                if pattern.search(line):
                    questions.append(dict(target=path, page=pins[path], heading=heading,
                                          line=i, claim=digest(line), check=label))
    return dict(questions=questions, comparisons=comparisons,
                needs_evidence=bool(questions and not comparisons))


@dataclass(frozen=True)
class Passage:
    """One predeclared caption or a whole method subsection, never an arbitrary span."""
    heading: str
    owner: str
    readers: tuple[str, ...]
    purpose: str
    source: str = ""  # nonempty for an exact source row under heading


@dataclass(frozen=True)
class TopicPlan:
    topic: str
    groups: tuple[str, ...]
    passages: tuple[Passage, ...]

    def split(self, body):
        """Every unassigned byte remains shared. Reject overlapping or moved anchors."""
        members = set(self.groups)
        _check(len(members) == len(self.groups) and members and all(members)
               and self.topic.startswith("wiki/concepts/") and self.passages, "invalid plan")
        lines = body.splitlines(keepends=True)
        headers = [i for i, s in enumerate(lines) if re.match(r"^#{1,6} ", s)]
        marked = list(lines)
        parts = {}
        for part in self.passages:
            _check(part.owner in part.readers and set(part.readers) <= members
                   and len(part.readers) == len(set(part.readers)) and part.purpose.strip(),
                   "unbound owner or readers")
            starts = [i for i in headers if lines[i].rstrip("\n") == part.heading]
            _check(len(starts) == 1 and part.heading.startswith("### "), "ambiguous subsection")
            first = starts[0] + 1
            end = next((i for i in headers if i >= first), len(lines))
            if part.source:
                _check(re.fullmatch(r"source-[a-z0-9-]+", part.source), "invalid source")
                prefix = "- [[" + part.source + "]]"
                found = [i for i, line in enumerate(lines) if line.startswith(prefix)]
                _check(len(found) == 1 and first <= found[0] < end, "missing or moved caption")
                first, end = found[0], found[0]+1
            else:
                _check(end == len(lines) or not lines[end].startswith("####"), "nested section")
            block = "".join(lines[first:end])
            _check(block.strip() and all(isinstance(s, str) for s in marked[first:end]),
                   "empty or overlapping scope")
            # Keep positions, links, structural markup and any warning in shared scope.
            # A new heading, target, line break or admonition must invalidate every key.
            for i in range(first, end):
                line = lines[i]
                if (not line.strip() or re.match(r"^\s*(?:>|~~~|```|---|\||<!--|#)", line)):
                    continue
                marked[i] = [part.heading, part.source, re.findall(r"\[\[.*?\]\]|\[[^]]*\]\([^)]*\)", line),
                             line.endswith("\n")]
            _check(part not in parts, "duplicate passage")
            parts[part] = block
        return _key(marked), parts

    def key(self, body, group, inputs):
        """inputs are the complete nonprojected scope dependencies, verified by the caller."""
        _check(group in self.groups and all(inputs.get(k) for k in
               ("rules", "role", "baseline", "receipts", "evidence", "sources", "routes", "checks"))
               and "feedback" in inputs, "missing dependency")
        shared, parts = self.split(body)
        return _key([asdict(self), group, inputs, shared,
                     [digest(text) for p, text in parts.items() if group in p.readers]])


@dataclass(frozen=True)
class Change:
    """Coordinator determination on the exact before and after bodies of a passage."""
    before: str
    after: str
    reason: str
    readers: tuple[str, ...]


def rechecks(plan, old, new, previous, current, confirmed, changes, pending):
    """Select rechecks, never grant approval. Unknown changes default to every reader.

    confirmed maps a group to the prior independently confirmed scope key.
    Only supply an approved, issue-free decision for this exact pinned version.
    changes is separate from the immutable plan and can only expand its readership.
    """
    groups = set(plan.groups)
    _check(set(previous) == set(current) == groups and set(confirmed) <= groups
           and set(pending) <= groups, "missing or foreign group")
    a, left = plan.split(old)
    b, right = plan.split(new)
    dirty = {p for p in left if left[p] != right[p]}
    if a != b or set(changes) != dirty:
        return groups
    rerun = set(pending)
    for part in dirty:
        edit = changes[part]
        if (edit.before != digest(left[part]) or edit.after != digest(right[part])
                or not edit.reason.strip()
                or not set(part.readers) <= set(edit.readers) <= groups):
            return groups
        rerun.update(edit.readers)
    for group in groups:
        old_key = plan.key(old, group, previous[group])
        if confirmed.get(group) != old_key or old_key != plan.key(new, group, current[group]):
            rerun.add(group)
    return rerun

