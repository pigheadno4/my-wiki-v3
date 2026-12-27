"""Read-only PayPal portal merge preparation. Neither check grants approval."""
from dataclasses import dataclass
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import PurePosixPath
import re

if __package__:
    from .validate_wiki import parse_frontmatter, split_frontmatter
else:
    from validate_wiki import parse_frontmatter, split_frontmatter


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def _check(test, message):
    if not test:
        raise ValueError(message)


def _verified(path, text, pins):
    _check(isinstance(text, str) and text.strip() and digest(text) == pins.get(path),
           "missing or changed input " + path)
    return text


def _safe(path, base):
    p = PurePosixPath(path)
    _check(path.startswith(base + "/") and str(p) == path and ".." not in p.parts
           and "\\" not in path and not p.is_absolute(), "unsafe path " + path)


@dataclass(frozen=True)
class Source:
    """Coordinator inventory, including all versions and any required repository files."""
    raw: tuple
    supplements: tuple = ()


_LINK = re.compile(r"\[\[([^\]\n|]+)(?:\|[^\]\n]*)?\]\]")


def _source_links(line):
    for match in _LINK.finditer(line):
        ref, _, anchor = match[1].partition("#")
        if PurePosixPath(ref).name.startswith("source-"):
            yield ref.removesuffix(".md"), anchor


def _changed_rows(before, after):
    left, right = before.splitlines(), after.splitlines()
    if left == right:
        return
    for op, _, _, start, end in SequenceMatcher(None, left, right, autojunk=False).get_opcodes():
        if op in {"replace", "insert"}:
            for i in range(start, end):
                yield i + 1, right[i]


def prepare_references(consumer, changes, inventory, pins, supplied, read, *, declared=()):
    """Expand the changed factual text visible to one consumer from its trusted inventory.

    changes is {path: (prior_text, prior_sha256)} for ALL visible changes since
    the uncorrected order. Read staged text by exact path. Never use a link as
    a filesystem path. supplied maps files already in this order to their pins.
    Return supplemental bytes separately so the caller can serialize them once.
    """
    _safe(consumer, "wiki/concepts")
    _check(consumer in supplied and supplied[consumer]==pins.get(consumer), "missing consumer")
    names = {}
    for name in inventory:
        _safe(name, "wiki/sources")
        names.setdefault(PurePosixPath(name).stem, []).append(name)
    cache, additions, edges, seen = {}, {}, [], set()

    def checked(path):
        if path not in cache:
            _check(path in pins, "unverified input " + path)
            cache[path] = _verified(path, read(path), pins)
        return cache[path]

    def attach(path):
        text = checked(path)
        if path in supplied:
            _check(supplied[path] == pins[path], "stale attachment " + path)
        else:
            additions[path] = text
        return text

    queue = sorted(set(changes).intersection(supplied))
    explicit = list(declared)
    while queue or explicit:
        if queue:
            path = queue.pop()
            if path in seen:
                continue
            seen.add(path)
            _safe(path, "wiki")
            before, prior_hash = changes[path]
            _check(digest(before) == prior_hash, "changed baseline " + path)
            current = checked(path)
            _check((path in additions or supplied[path] == pins[path]), "stale staged input " + path)
            for line, text in _changed_rows(before, current):
                for ref, anchor in _source_links(text):
                    explicit.append((path, line, ref, anchor))
            continue
        path, line, ref, anchor = explicit.pop()
        _check(path in seen and 0 < line <= len(checked(path).splitlines()), "invalid citation site")
        candidates = names.get(PurePosixPath(ref).name, [])
        if "/" in ref:
            _safe(ref, "wiki/sources")
            candidates = [p for p in candidates if p == ref + ".md"]
        _check(len(candidates) == 1, "unknown or ambiguous reference " + ref)
        target, = candidates
        if target in changes and target not in seen:
            queue.append(target)
        item = inventory[target]
        text = attach(target)
        if anchor:
            headers = [s.lstrip("#").strip() for s in text.splitlines() if re.match(r"^#+ ", s)]
            _check(headers.count(anchor) == 1, "absent or ambiguous anchor " + ref)
        meta = parse_frontmatter(split_frontmatter(text)[0] or "")
        _check(meta.get("type") == "source" and item.raw and
               tuple("raw/" + p for p in meta.get("raw_files", ())) == item.raw,
               "incomplete evidence inventory " + target)
        _check(len(set(item.raw)) == len(item.raw), "duplicate capture " + target)
        if meta.get("original_format") == "github-repo":
            _check(item.supplements, "missing repository file evidence " + target)
        files = (target,) + item.raw + item.supplements
        for dep in files[1:]:
            _safe(dep, "raw")
            attach(dep)
        edges.append(dict(consumer=consumer, origin=path, line=line, owner=target, anchor=anchor,
                          origin_sha256=pins[path], evidence={k:pins[k] for k in files}))
    return sorted(edges, key=lambda x: (x['origin'],x['line'],x['owner'],x['anchor'])), additions


# Each triple matches an existing statement and an incoming passage. Matches
# are navigation aids for an independent reviewer, never contradiction verdicts.
_PAIRS = (
    ("shipping settings", r"shipping.*(?:ignore|override|not apply|doesn't apply)",
     r"shipping from my settings|shipping.{0,50}(?:profile|preferences?)"),
    ("checkout location", r"hosted (?:checkout|page)|complete payment on",
     r"without leaving|on.site checkout|redirect.*checkout"),
    ("escalation clock", r"inquiry.{0,100}(?:escalat|additional time)|post.escalation",
     r"escalated (?:before|after|within)|additional time to submit"),
    ("deadline outcome", r"deadline missed|seller_response_due_date|response window",
     r"seller_response_due_date|(?:miss|fail).{0,50}deadline"),
    ("next dispute status", r"evidence.{0,40}WAITING_FOR_BUYER_RESPONSE|escalat.{0,45}UNDER_REVIEW",
     r"transitional|escalat.{0,120}(?:chargeback|claim)"),
    ("return acknowledgement", r"acknowledge.returned.item|waiting_for_seller_response.*provide.evidence",
     r"acknowledge-return-item|acknowledge returned item"),
    ("appeal availability", r"resolved.{0,15}none", r"appeal.{0,50}resolved|appeal.{0,90}HATEOAS"),
    ("adjudicator", r"chargeback.{0,110}(?:adjudicat|internal claim)",
     r"(?:issuer|bank|card network).{0,140}(?:decide|adjudicat|resolve|decision)|adjudicat.{0,80}issuer"),
    ("endpoint referral", r"full endpoint reference|all endpoints",
     r"/(?:acknowledge|provide|accept|appeal|send|escalate)[-_a-z]+"),
    ("refund window", r"(?:longest|shortest).{0,25}(?:APM|refund)|refund.{0,55}(?:longest|shortest)",
     r"(?:within|up to) \d+ (?:days|months)"),
    ("payment limit", r"individual (?:max|limit)|maximum.{0,24}(?:payment|payout)",
     r"default.{0,75}(?:individual|limit)|higher.{0,30}(?:payment|amount)"),
    ("payment availability", r"(?:instant|immediate).{0,55}(?:account|recipient)",
     r"unconfirmed|unclaimed|not confirmed"),
    ("return versus failure", r"failed.{0,55}returned|returned.{0,55}failed",
     r"return.{0,60}(?:money|funds)|unclaimed.{0,55}return"),
    ("fee and cap basis", r"(?:\d+%|percentage|variable rate).{0,100}(?:cap|maximum fee)",
     r"flat.rate|(?:cap|maximum fee).{0,65}(?:currenc|domestic|international)|percentage of each payment"),
    ("country terms", r"^\| (?:US|UK|GB|CA|DE|ES|IT|FR|AU) \|.*(?:Pay|Crédit|instal|Raten)",
     r"^\| (?:Pay |PayPal |Payer |Paga |Raten|Paiement ).{0,120}(?:\$|€|£|USD|EUR|CAD|GBP)"),
    ("rate guarantee", r"guarantee.{0,100}(?:captur|expir)|locked.{0,35}until",
     r"market.moving|grace period|suspend.{0,50}(?:lock|guarantee)"),
    ("capture compatibility", r"(?:any|all) orders v2.{0,30}payment method",
     r"payment methods.{0,90}orders v2.{0,30}captur"),
)
_PATTERNS = tuple((label, re.compile(a, re.I), re.compile(b, re.I)) for label, a, b in _PAIRS)


def concept_questions(consumer, baseline, incoming, pins, *, sections=None):
    """Return exact, pinned passage pairs. Limit excerpts, never the full review."""
    _safe(consumer, "wiki/concepts")
    _verified(consumer, baseline, pins)
    for n, text in incoming.items():
        _safe(n, "raw")
        _verified(n, text, pins)
    topics = set(sections or ())
    _check(topics <= set(baseline.splitlines()), "missing scope heading")
    heading = ""
    old = []
    for i, line in enumerate(baseline.splitlines(), 1):
        if line.startswith("## "):
            heading = line
        if heading == "## Sources" or (topics and heading not in topics):
            continue
        if line.strip() and not line.startswith("#"):
            old.append((i, line))
    questions = []
    for label, pattern, contrast in _PATTERNS:
        hits = [(i, digest(t)) for i,t in old if pattern.search(t)]
        if not hits:
            continue
        matches = {}
        for n, text in incoming.items():
            locators = [(i,digest(t)) for i,t in enumerate(text.splitlines(),1) if contrast.search(t)]
            if locators:
                matches[n] = dict(sha256=pins[n], lines=locators)
        if matches:
            questions.append(dict(topic=label, target=consumer, baseline=pins[consumer],
                                  statements=hits, evidence=matches))
    return questions
