"""Private, versioned Adyen contributions. Only the coordinator combines or dispatches them."""
from __future__ import annotations

from dataclasses import dataclass, replace
import json
from pathlib import PurePosixPath

if __package__:
    from .adyen_routes import digest
else:
    from adyen_routes import digest


def encode(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


@dataclass(frozen=True)
class Scope:
    target: str
    baseline: str
    owners: tuple[str, ...]  # manifest order
    controls: str
    dependencies: str  # frozen context, routes, evidence selection policy and manifest

    def __post_init__(self):
        if (not self.owners or len(set(self.owners)) != len(self.owners)
                or not all((self.target, self.baseline, self.controls, self.dependencies))):
            raise ValueError("Incomplete or ambiguous scope")


@dataclass(frozen=True)
class Binding:
    owner: str
    receipt: str
    review: str
    answers: str
    candidate: str
    current: str
    previous: str
    route: str


def binding(job, decision, route):
    if (decision["state"] != "approved" or decision["job_id"] != job["job_id"]
            or decision["source_target"] != job["source_target"] or route.source_target != job["source_target"]
            or decision["raw_sha256"] != job["raw_sha256"] or route.packet() not in job["route_pins"]):
        raise ValueError("Approval no longer matches the owner and route")
    return Binding(job["job_id"], decision["receipt_sha256"], decision["review_sha256"],
                   decision["pair_sha256"], decision["candidate_sha256"], job["raw_sha256"],
                   job.get("previous_sha256", ""), digest(encode(route.packet())))


@dataclass(frozen=True)
class Contribution:
    scope: Scope
    pin: Binding
    evidence: str
    projection: str
    supplement: str
    complete: bool

    @property
    def owner(self):
        return self.pin.owner


def prepare(scope, job, decision, route, receipt, review, answers, edit, pair, *, complete):
    """Do this only after the normal independent approval and receipt checks."""
    pin = binding(job, decision, route)
    current, previous = pair
    if (pin.owner not in scope.owners or route.target_path != scope.target
            or route.baseline_sha256 != scope.baseline or pin.receipt != digest(encode(receipt))
            or pin.review != digest(encode(review)) or pin.answers != digest(encode(answers))
            or pin.current != digest(current) or pin.previous != (digest(previous) if previous else "")
            or pin.candidate != digest(receipt["source_page"]) or len(answers) != 2
            or receipt["job_id"] != pin.owner or review["job_id"] != pin.owner
            or review["verdict"] != "approved" or review["review_scope"] != "full"
            or review["required_changes"] or receipt["attempt"] != review["attempt"]
            or decision["attempt"] != review["attempt"] or receipt["raw_sha256"] != pin.current
            or receipt["raw_path"] != job["raw_path"]
            or [a["question"] for a in answers] != list(job["questions"])):
        raise ValueError("Changed or unreviewed contribution")
    route.check(edit)
    primary, = receipt["suggestions"]["concepts"]
    if edit != dict(primary, target_path=scope.target, anchor=route.heading):
        raise ValueError("Changed projected suggestion")
    proof = dict(id=pin.owner, path=job["source_target"], current=[job["raw_path"], pin.current],
                 previous=[job["previous_path"], pin.previous] if previous else [],
                 chapter=receipt["source_page"].split("## Historical snapshot")[0],
                 row=edit["proposed_markdown"], quotes=receipt["quotes"],
                 answers=[a["answer"] for a in answers], approval=pin.review)
    if len(scope.owners) == 1 or not previous:
        complete = True
    docs = [(path, text.splitlines()) for path, text in
            ((job.get("previous_path"), previous), (job["raw_path"], current)) if text]
    if complete:
        excerpt = numbered(docs)
    else:
        excerpt = matched_lines(pin.owner, docs, receipt["quotes"])
    return Contribution(scope, pin, encode(proof), encode(edit), excerpt, complete)


def numbered(docs):
    return "\n".join(path + "\n" + "\n".join(f"{i}\t{s}" for i, s in enumerate(lines, 1))
                     for path, lines in docs)


def expand(contribution, pair):
    """Use the dated paths in the staged proof. No selection based on a future request."""
    proof = json.loads(contribution.evidence)
    current, previous = pair
    if digest(current) != contribution.pin.current or digest(previous) != contribution.pin.previous:
        raise ValueError("Evidence changed during expansion")
    excerpt = numbered([(proof["previous"][0], previous.splitlines()),
                        (proof["current"][0], current.splitlines())])
    return replace(contribution, supplement=excerpt, complete=True)


def matched_lines(owner, docs, quotes):
    """Keep C76's paired extracts policy. This subset never proves missing coverage."""
    (old_path, old), (new_path, new) = docs
    numbers = {int(q["location"].removeprefix("line ")) for q in quotes}
    if not numbers or min(numbers) < 1 or max(numbers) > len(new):
        raise ValueError("Invalid quote locations")
    selected = [set(), numbers]
    for n in numbers:
        choices = [i for i, line in enumerate(old, 1) if line == new[n - 1]]
        if choices:
            selected[0].add(min(choices, key=lambda i: abs(i / len(old) - n / len(new))))
        else:
            heading = next((s for s in reversed(new[:n]) if s.startswith("#")), "")
            if heading in old:
                selected[0].add(old.index(heading) + 1)
    parts = [owner + " matched extracts (coverage limited to these lines)"]
    for (path, lines), other, nums in zip(docs, (new, old), selected, strict=True):
        known = set(other)
        changed = [n for n, s in enumerate(lines, 1) if s.strip() and len(s) > 30
                   and s not in known and not s.startswith(("url:", "fetched", "---", "raw_"))]
        nums.update(changed[:2])
        if not nums:
            nums.add(next(i for i, s in enumerate(lines, 1) if s.startswith("#")))
        parts.extend((path, "\n".join(f"{i}\t{lines[i-1]}" for i in sorted(nums))))
    return "\n".join(parts)


class Proposal:
    """Private coordinator cache. Recompute live bindings at each read and again before dispatch."""
    def __init__(self, scope):
        self.scope = scope
        self._parts = {}

    def stage(self, contribution):
        if contribution.scope != self.scope or contribution.owner not in self.scope.owners:
            raise ValueError("Wrong target or stale scope")
        prior = self._parts.get(contribution.owner)
        if prior and (prior.pin != contribution.pin or (prior.complete and not contribution.complete)):
            raise ValueError("Invalidate superseded contribution first")
        self._parts[contribution.owner] = contribution

    def discard(self, owner):
        return self._parts.pop(owner, None) is not None

    def expand(self, owner, pair):
        if not self._parts[owner].complete:
            self.stage(expand(self._parts[owner], pair))

    def preview(self, scope, pin):
        """One owner only, for preparing comparisons before the full group is ready."""
        part = self._parts.get(pin.owner)
        if scope != self.scope or not part or part.pin != pin:
            raise ValueError("Missing or superseded contribution")
        edit = json.loads(part.projection)
        return dict(source=pin.owner, target=scope.target, heading=edit["anchor"],
                    row=edit["proposed_markdown"], warnings=edit["warnings"], receipt=pin.receipt)

    def finish(self, scope, live, *, require_complete=()):
        required = set(require_complete)
        if (scope != self.scope or set(live) != set(scope.owners) or set(live) != self._parts.keys()
                or not required.issubset(live)):
            raise ValueError("Incomplete, stale or unexpected owners")
        parts = [self._parts[k] for k in scope.owners]
        if any(p.pin != live[p.owner] or (p.owner in required and not p.complete) for p in parts):
            raise ValueError("Changed approval or missing evidence")
        proof = [json.loads(p.evidence) for p in parts]
        return dict(evidence=proof, projections=[json.loads(p.projection) for p in parts],
                    supplement="\n".join(p.supplement for p in parts),
                    complete={PurePosixPath(rec["path"]).stem: digest(p.supplement)
                              for rec, p in zip(proof, parts, strict=True) if p.complete})
