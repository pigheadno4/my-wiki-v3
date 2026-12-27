"""Private correction work and lossless evidence presentation for PayPal merge review."""
from copy import deepcopy
from dataclasses import dataclass
from difflib import SequenceMatcher
from pathlib import PurePosixPath
import re

if __package__:
    from .paypal_ingest_review import digest, fingerprint, require
else:
    from paypal_ingest_review import digest, fingerprint, require


@dataclass(frozen=True)
class Capture:
    owner: str
    path: str
    sha256: str

    def verify(self, body):
        p = PurePosixPath(self.path)
        require(self.owner and p.parts[:2] == ("raw", "paypal-new") and ".." not in p.parts
                and str(p) == self.path and "\\" not in self.path, self.path)
        require(body and digest(body) == self.sha256, "changed capture " + self.path)


def unpack(rows):
    """Read the two line-number columns. A hyphen is an absent line, never a deletion claim."""
    require(rows.endswith("\n"), "truncated evidence")
    recovered = ([], [])
    for row in rows[:-1].split("\n"):
        left, right, content = row.split("\t", 2)
        require((left, right) != ("-", "-"), "unbound evidence")
        for column, dest in zip((left, right), recovered):
            if column != "-":
                require(column == str(len(dest) + 1), "missing or reordered line")
                dest.append(content + "\n")
    return tuple("".join(lines) for lines in recovered)


def align(earlier, later):
    """Show each exact common line once with both locators. Preserve the two full readings."""
    if any(not s.endswith("\n") or "\r" in s or s.splitlines() != s[:-1].split("\n")
           for s in (earlier, later)):
        return None
    left, right = (s[:-1].split("\n") for s in (earlier, later))
    rows = []
    for op, a, b, c, d in SequenceMatcher(None, left, right, autojunk=False).get_opcodes():
        if op == "equal":
            rows.extend(f"{i+1}\t{c+i-a+1}\t{left[i]}\n" for i in range(a, b))
        else:
            rows.extend(f"{i+1}\t-\t{left[i]}\n" for i in range(a, b))
            rows.extend(f"-\t{i+1}\t{right[i]}\n" for i in range(c, d))
    text = "".join(rows)
    require(unpack(text) == (earlier, later), "failed to reconstruct capture pair")
    return text


class EvidencePairs:
    """One coordinator cache per pinned scope. Every consumer receives a complete rendering."""

    def __init__(self, scope, inventory):
        self.scope = fingerprint(scope)
        self.inventory = dict(inventory)
        self.cache = {}
        self.hits = 0

    def render(self, previous, current, earlier, later):
        previous.verify(earlier)
        current.verify(later)
        require(previous.path != current.path and previous.owner == current.owner and
                self.inventory.get(current.owner) == (previous, current), "identity or version mismatch")
        key = (self.scope, previous, current)
        if key not in self.cache:
            self.cache[key] = align(earlier, later)
        else:
            self.hits += 1
        rows = self.cache[key]
        if rows is None:
            return None
        a, b = unpack(rows)
        previous.verify(a)
        current.verify(b)
        return (f"\nEarlier line\tLater line\tVerbatim text. Read each column in order. "
                f"A dash skips that version only.\nEarlier\t{previous.path}\nLater\t{current.path}\n" + rows)


def replacement(text, suggestion):
    """An exact single-site edit preview. Leave free prose and ambiguity to the coordinator."""
    match = re.fullmatch(r'Replace “([^”]+)” with “([^”]*)”\.?', suggestion.strip())
    if not match or text.count(match[1]) != 1 or match[1] == match[2]:
        return None
    return dict(before=match[1], after=match[2], line=text[:text.index(match[1])].count("\n") + 1,
                preview_sha256=digest(text.replace(match[1], match[2], 1)))


def correction(report, body, supplied, dependencies):
    """Prepare an individual report using only the completed order and the current snapshot."""
    request = report["request"]
    target = request["target"]
    require(report["proposal_only"] is True and report["order_pin"] == report["review"]["input_sha256"],
            "unbound report")
    require(target in supplied and digest(body) == supplied[target], "changed target")
    advice = request.get("proposed_minimal_correction") or request.get("proposed_correction")
    require(request["claim"] and request["evidence"] and isinstance(advice, str) and advice.strip(),
            "incomplete finding")
    # Only inspect references as names. Never read a path inferred from reviewer prose.
    names = set(re.findall(r"(?:raw|wiki)/[\w./-]+\.md", str(request["evidence"]) + "\n" + advice))
    missing = sorted(names.difference(supplied))
    return dict(target=target, baseline=supplied[target], report=fingerprint(report),
                consumer=report['review']['target'], order=report['order_pin'],
                instructions=advice, claim=request["claim"], evidence=request["evidence"],
                readers=sorted(set(dependencies)), missing=missing, affected=report["affected"],
                edit=None if missing else replacement(body, advice))


class CorrectionQueue:
    """Collect private work. The barrier returns a reconciliation list, never approval."""

    def __init__(self, orders):
        require(orders and all(orders.values()), "empty orders")
        self.orders = dict(orders)
        self.completed = {}
        self.work = {}
        self.closed = False

    def receive(self, group, pin, verdict, entries):
        require(not self.closed and group in self.orders and pin == self.orders[group]
                and group not in self.completed, "late, stale or repeated order")
        require((verdict == "changes_requested" and entries) or
                (verdict == "approved" and not entries), "incomplete decision")
        require(len({entry["report"] for entry in entries}) == len(entries), "repeated report ID")
        for entry in entries:
            require(entry["order"] == pin and entry["consumer"] == group, "unrelated report")
            target = entry["target"]
            pending = self.work.get(target, [])
            require(all(row["item"]["baseline"] == entry["baseline"] for row in pending),
                    "mixed target versions")
        for entry in entries:
            self.work.setdefault(entry["target"], []).append(dict(group=group, item=deepcopy(entry)))
        self.completed[group] = fingerprint(entries)

    def reconcile(self, orders, current, receipts):
        require(not self.closed and self.orders == orders and self.completed.keys() == orders.keys(),
                "incomplete or stale pass")
        require(self.completed == receipts, "changed decision")
        result = {}
        for target, rows in self.work.items():
            items = [row["item"] for row in rows]
            require(all(x["baseline"] == current.get(target) for x in items), "stale proposal")
            groups = sorted({row["group"] for row in rows})
            missing = sorted({p for item in items for p in item["missing"]})
            # A second reporter can conflict with an earlier proposal on this page.
            # Preserve both. Give neither a shortcut to a settled replacement.
            result[target] = dict(groups=groups, reports=[x["report"] for x in items],
                                  readers=sorted({g for x in items for g in x["readers"]}),
                                  missing=missing, needs_rebuild=len(groups) > 1 or bool(missing),
                                  for_review_only=True)
        self.closed = True
        return result
