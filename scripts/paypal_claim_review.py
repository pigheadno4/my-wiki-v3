"""Group verified PayPal review requests without granting any approval."""
from collections import defaultdict
from dataclasses import asdict, dataclass

if __package__:
    from .paypal_ingest_review import digest, fingerprint, require
else:
    from paypal_ingest_review import digest, fingerprint, require


@dataclass(frozen=True)
class Claim:
    """Coordinator-owned scope. Reviewers supply findings, never identities."""
    target: str
    baseline: str
    subject: str
    scope: str
    lines: tuple[tuple[int, str], ...]

    @classmethod
    def locate(cls, target, body, subject, scope, numbers):
        rows = body.splitlines()
        ids = tuple(numbers)
        require(target and subject.strip() and scope.strip() and ids
                and all(type(i) is int and 0 < i <= len(rows) and rows[i-1].strip() for i in ids)
                and ids == tuple(sorted(set(ids))), "incomplete or ambiguous claim")
        return cls(target, digest(body), subject, scope,
                   tuple((i, digest(rows[i-1])) for i in ids))

    def verify(self, item, body):
        require(self.target == item["target"] and self.baseline == item["baseline"]
                and self == self.locate(self.target, body, self.subject, self.scope,
                                        [i for i, _ in self.lines]), "stale claim")


@dataclass(frozen=True)
class Assignment:
    claim: Claim
    reason: str
    # Additional requirements apply to this member even after a shared fix.
    additional: str = ""


def prepare_claims(items, current, assignments):
    """Rebuild a provisional claim view from one pass of CorrectionQueue.

    items are the original verified corrections, including pending proposals.
    A caller may rebuild this view as reports arrive. It has no side effects.
    """
    groups = defaultdict(list)
    seen = set()
    for item in items:
        ref, target = item["report"], item["target"]
        require(ref and ref not in seen, "duplicate report")
        seen.add(ref)
        require(target in current and digest(current[target]) == item["baseline"]
                and item["consumer"] in item["readers"], "unbound input")
        match = assignments.get(ref)
        if match is not None:
            require(match.reason.strip(), "no scope assessment")
            match.claim.verify(item, current[target])
        # Even identical prose on the same page is independent by default.
        key = fingerprint(["claim", asdict(match.claim)] if match else ["report", ref])
        groups[key].append(item)

    work = {}
    for key, members in groups.items():
        first = members[0]
        refs = [r["report"] for r in members]
        match = assignments.get(refs[0])
        readers = sorted({g for r in members for g in r["readers"]})
        require(all(r["target"] == first["target"] and r["baseline"] == first["baseline"]
                    for r in members), "mixed revisions")
        unit = dict(target=first["target"], baseline=first["baseline"],
                    claim=asdict(match.claim) if match else None,
                    reports=refs, readers=readers,
                    consumers=sorted({r["consumer"] for r in members}),
                    orders={r["report"]:r["order"] for r in members},
                    obligations={r["report"]:dict(
                        original=fingerprint(r),
                        assessment=assignments[r["report"]].reason if match else "",
                        additional=assignments[r["report"]].additional if match else "")
                        for r in members},
                    missing=sorted({p for r in members for p in r["missing"]}),
                    differing_advice=len({r["instructions"] for r in members}) > 1,
                    for_review_only=True)
        unit["revision"] = fingerprint(unit)
        work[key] = unit
    return work


def reconcile_claims(board, items, current, assignments, provisional):
    """Require the reconciled original queue and the latest claim revisions."""
    by_page = defaultdict(set)
    for item in items:
        by_page[item["target"]].add(item["report"])
    require(set(by_page) == set(board) and set(assignments) <= {r["report"] for r in items},
            "missing page or stray assignment")
    for target, refs in by_page.items():
        page = board[target]
        members = [r for r in items if r["target"] == target]
        require(refs == set(page["reports"]) and len(refs) == len(page["reports"])
                and page["readers"] == sorted({g for r in members for g in r["readers"]})
                and page["groups"] == sorted({r["consumer"] for r in members})
                and not page["missing"], "lost requirement or missing evidence")
    latest = prepare_claims(items, current, assignments)
    require(latest == provisional and not any(u["missing"] for u in latest.values()),
            "proposal changed or incomplete")
    return latest


def check_resolution(unit, revision, dispositions, readers, proposal, *,
                     additional=None, rationale=""):
    """Check a coordinator proposal before submitting for independent review."""
    require(revision == unit["revision"] == fingerprint({k:v for k,v in unit.items() if k != "revision"})
            and not unit["missing"] and proposal.strip(), "obsolete or empty correction")
    require(set(dispositions) == set(unit["reports"]) and all(v.strip() for v in dispositions.values()),
            "missing report disposition")
    require(set(unit["readers"]) <= set(readers), "omitted reader")
    additional = additional or {}
    required = {ref for ref, item in unit["obligations"].items() if item["additional"]}
    require(set(additional) == required and all(text.strip() for text in additional.values()),
            "unresolved additional requirement")
    require(not unit["differing_advice"] or rationale.strip(), "unresolved differing advice")
    return fingerprint([revision, dispositions, sorted(readers), proposal, additional, rationale])

