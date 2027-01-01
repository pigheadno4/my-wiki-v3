"""Rank existing Stripe concept lines for a human or model reviewer.

This provides locators only. The caller supplies both complete captures and
checks the full page before approving any edit. Line numbers are one-based.
"""
import hashlib
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher

_WORD = re.compile(r"[a-z][a-z0-9]*(?:[._-][a-z0-9]+)*|\d+(?:[.,]\d+)*", re.I)
_GUARD = re.compile(
    r"\b(?:only|except|unless|after|before|always|never|must|cannot|requires?|"
    r"supported|unsupported|preview|default|automatically|optional|days?|"
    r"minimum|maximum|all|any|available|disabled|enabled|instead)\b|\d+\s*(?:%|days?|hours?)", re.I
)
_STOP = frozenset("""
the and with that from for this stripe than then when its are was were your
you they can have has will into where use using also through see docs https
www com source raw api november december may 2026 2025 new old payment payments
""".split())


def _terms(line):
    words = set()
    for term in _WORD.findall(line.lower()):
        if term in _STOP:
            continue
        if len(term) > 2 or term.isnumeric():
            words.add(term)
        for part in re.split(r"[._-]", term):
            if len(part) > 3 and part not in _STOP:
                words.add(part)
                if part.endswith("s"):
                    words.add(part[:-1])
    return words


def _lines(body):
    heading = ""
    for number, line in enumerate(body.splitlines(), 1):
        if line.startswith("#"):
            heading = line
        if line.strip() and not line.startswith(("<!--", "```")):
            yield number, heading, line


def _changed(before, after):
    matcher = SequenceMatcher(None, before.splitlines(), after.splitlines(), autojunk=False)
    old, new = set(), set()
    for tag, i, j, a, b in matcher.get_opcodes():
        if tag != "equal":
            old.update(range(i + 1, j + 1))
            new.update(range(a + 1, b + 1))
    return old, new


def concept_check(concept, previous, current, title, *, aliases=(), limit=8):
    """Return a reproducible shortlist. Empty results never constitute approval."""
    if not all((concept.strip(), previous.strip(), current.strip())) or limit < 1:
        raise ValueError("Expected a topic, both dated captures and a positive limit")
    subject = _terms(" ".join([title, *aliases]))
    changed = _changed(previous, current)
    indices = []
    for raw in (previous, current):
        postings = defaultdict(list)
        rows = {}
        for i, heading, line in _lines(raw):
            terms = _terms(line)
            rows[i] = (heading, line, terms)
            for word in terms:
                postings[word].append(i)
        indices.append((rows, postings))

    def match(terms, side):
        rows, postings = indices[side]
        scores = Counter()
        for word in sorted(terms):
            locations = postings.get(word, ())
            weight = 5 if "_" in word or "." in word else 2
            weight += 2 if word in subject else 0
            for i in locations:
                scores[i] += weight / (1 + len(locations) ** 0.5 / 4)
        if not scores:
            return 0, None
        def score(i):
            return scores[i] + (2 if i in changed[side] else 0) + bool(_GUARD.search(rows[i][1]))
        best = max(scores, key=lambda i: (score(i), -i))
        heading, line, _ = rows[best]
        return score(best), dict(line=best, heading=heading, text=line, changed=best in changed[side])

    candidates = []
    for i, heading, line in _lines(concept):
        if line.startswith(("#", "---", "title:", "type:", "category:", "tags:")):
            continue
        plain = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", r"\2", line)
        if not plain.strip(" -*|>"):
            continue
        terms = _terms(plain)
        before, old = match(terms, 0)
        after, new = match(terms, 1)
        if not (old or new):
            continue
        rank = max(before, after) + min(before, after) * .2
        rank += 3 * bool(_GUARD.search(plain)) + 2 * bool(terms & subject)
        rank += bool(_terms(heading) & subject)
        rank /= max(1, len(terms) / 12) ** .5
        candidates.append((rank, dict(line=i, heading=heading, text=line, previous=old, current=new)))
    candidates.sort(key=lambda pair: (-pair[0], pair[1]["line"]))
    return dict(hashes={name: hashlib.sha256(value.encode()).hexdigest()
                        for name, value in (("concept", concept), ("previous", previous), ("current", current))},
                title=title, aliases=list(aliases), matches=[value for _, value in candidates[:limit]],
                compared=len(candidates))

