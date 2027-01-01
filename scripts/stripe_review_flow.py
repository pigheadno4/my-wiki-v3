"""Stripe coordinator helpers. No model calls, file edits or semantic decisions."""
from dataclasses import dataclass
import json

from stripe_ingest_checks import check_claims
from stripe_refresh_review import Capture, Guide, digest, prepare_source, source_findings
from stripe_merge_queue import ReadyReviews


def _json(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2, allow_nan=False)


def render_handoff(order, guide, body, receipt, cues):
    """Append this block to the pinned full-review instructions and evidence."""
    doc = guide.docs["current"]
    if (order["canonical_url"] != doc.url or order["raw_path"] != doc.path
            or order["raw_sha256"] != doc.sha
            or any(order[k] != receipt[k] for k in ("job_id", "attempt", "raw_path", "raw_sha256"))
            or receipt["status"] != "candidate_ready"):
        raise ValueError("inconsistent source handoff")
    claims = check_claims(order, doc.text, dict(summary=body["summary"],
                          details=body["details"] + "\n" + body["change"],
                          concept_note=body["caption"]))
    alerts = source_findings(guide, body, receipt, cues)
    if (not isinstance(claims, dict) or claims.get("job") != order["job_id"]
            or claims.get("stage") != "source" or claims.get("raw_sha256") != doc.sha
            or not isinstance(claims.get("findings"), list) or not isinstance(alerts, list)):
        raise ValueError("unexpected source checks")
    checks = dict(claim_checks=claims, standalone_checks=alerts)
    return ("\nHANDOFF\n" + _json(receipt) + "\nANSWERS\n" + _json(body["answers"])
            + "\nLOCAL CHECKS\n" + _json(checks))


def preflight(render=render_handoff):
    """Exercise the actual handoff adapter with empty and nonempty results.

    The probe is local and discarded. Only its status and digests are logged.
    """
    url = "https://docs.stripe.com/agentic-commerce/monetize-mcp"
    raw = ("<!-- Source URL: " + url + " -->\nExperimental MCP\nSupports one-time purchases.\n"
           "For connected accounts, inspect `probe`.\n")
    doc = Capture(url, "raw/stripe-probe-2026-12-29.md", digest(raw), raw)
    guide = Guide(doc)
    proofs = []
    for flagged in (False, True):
        order = dict(job_id="local-probe", attempt=1+int(flagged), raw_path=doc.path,
                     raw_sha256=doc.sha, canonical_url=url)
        body = dict(summary="Connected accounts must inspect `probe`." if flagged else "Local example",
                    details="Details", change="Date comparison", caption="Guide", definition="Example",
                    answers=["Use MCP to buy it." if flagged else "Experimental single purchase.",
                             "Earlier and current conditions."])
        quotes = [dict(text=s, location=f"L{i}") for i,s in enumerate(raw.splitlines()[1:], 2)]
        link = dict(update_id="probe-route", target_path="probe.md", anchor="## Sources",
                    proposed_markdown="- [[probe]]", update_kind="reciprocal_source_link",
                    quote_indexes=[0, 1], warnings=[])
        row = dict(job_id=order["job_id"], attempt=order["attempt"], raw_sha256=doc.sha,
                   raw_path=doc.path, status="candidate_ready", source_page="Probe · test only",
                   quotes=quotes, suggestions=dict(concepts=[link], company=[], index=[], log=[]))
        cues = prepare_source(guide)
        # Check the complete transmitted block, including version, order and both answers.
        base = dict(summary=body["summary"], details="Details\nDate comparison", concept_note="Guide")
        expected = dict(claim_checks=check_claims(order, raw, base),
                        standalone_checks=source_findings(guide, body, row, cues))
        if any(bool(items) != flagged for items in
               (expected["claim_checks"]["findings"], expected["standalone_checks"])):
            raise ValueError("probe no longer covers both check formats")
        receipt, answers = _json(row), _json(body["answers"])
        wanted = ("\nHANDOFF\n" + receipt + "\nANSWERS\n" + answers + "\nLOCAL CHECKS\n" + _json(expected))
        packet = render(order, guide, body, row, cues)
        if packet != wanted:
            raise ValueError("handoff adapter changed or lost evidence")
        proofs.append(digest(packet))
    return proofs


@dataclass(frozen=True)
class Repair:
    group: str
    attempt: int
    previous: str
    dependencies: frozenset[str]


class Corrections:
    """Hold unverified repairs separately from the verified review queue.

    The caller owns the outstanding source, audit, linked-page and catalog
    dependency set. Only a verified revision can move to ReadyReviews.
    This object is for the single coordinator, never a second dispatcher.
    """
    def __init__(self):
        self.waiting = {}
        self.reviews = ReadyReviews()
        self.dependencies = {}

    def returned(self, group, attempt, report, expected_hash, dependencies, *, limit):
        if isinstance(dependencies, str):
            raise ValueError("pass the complete dependency set")
        resources = frozenset(dependencies)
        if (not group or not resources or not all(isinstance(d, str) and d for d in resources)
                or not 1 <= attempt < limit or report.get("verdict") != "changes_requested"
                or not isinstance(report.get("required_changes"), list) or not report["required_changes"]
                or not all(isinstance(q, (str, dict)) and q and str(q).strip() for q in report["required_changes"])
                or digest(_json(report) + "\n") != expected_hash):
            raise ValueError("incomplete return, invalid report or exhausted attempts")
        if (group in self.waiting or group in self.dependencies
                or (group, attempt+1) in self.reviews.consumed):
            raise ValueError("duplicate return")
        self.waiting[group] = Repair(group, attempt+1, expected_hash, resources)

    def next_ready(self, blocked, *, hold=False):
        """Oldest independent repair first. Never reserve a model slot here."""
        if hold:
            return None
        occupied = set(blocked)
        for resources in self.dependencies.values():
            occupied.update(resources)
        return next((r for r in self.waiting.values() if r.dependencies.isdisjoint(occupied)), None)

    def submit(self, repair, item, blocked, *, previous, hold=False):
        """Supply a fresh, locally verified revision and the rechecked prior report."""
        if (self.next_ready(blocked, hold=hold) != repair or repair is None
                or (item.group, item.attempt, previous) != (repair.group, repair.attempt, repair.previous)
                or not item.destinations <= repair.dependencies):
            raise ValueError("held, changed or incomplete repair")
        self.reviews.submit(item)
        self.dependencies[item.group] = self.waiting.pop(item.group).dependencies

    def invalidate(self, resources):
        """Rebuild pending work. A running call must release normally and cannot pass."""
        for group, deps in list(self.dependencies.items()):
            if not deps.isdisjoint(resources):
                self.reviews.withdraw(group)
                if group not in self.reviews.running:
                    del self.dependencies[group]
        for group, task in list(self.waiting.items()):
            if not task.dependencies.isdisjoint(resources):
                del self.waiting[group]

    def take(self, pool, current, *, urgent=False):
        try:
            return self.reviews.take(pool, current, blocked=urgent)
        finally:
            for group in list(self.dependencies):
                if group not in self.reviews.pending and group not in self.reviews.running:
                    del self.dependencies[group]

    def finish(self, item, current):
        try:
            return self.reviews.finish(item, current)
        finally:
            if item.group not in self.reviews.running:
                self.dependencies.pop(item.group, None)

