"""Coordinator-owned queue for ready corrected topics. No role or wiki I/O."""
from __future__ import annotations

from dataclasses import dataclass
from hashlib import sha256
import json
import re


def fingerprint(payload):
    return sha256(json.dumps(payload, ensure_ascii=False, separators=(",", ":"),
                             sort_keys=True).encode()).hexdigest()


@dataclass(frozen=True)
class Revision:
    group: str
    attempt: int
    key: str
    destinations: frozenset[str]


def revision(group, attempt, *, expected, approved, outputs, previous, rules, baselines,
             evidence, audits, routes, dispositions, verified, limit):
    """Bind an eligible correction to an ordered frozen group and checked pins.

    The coordinator verifies the evidence first. Only pass complete successful
    checks. The attempt limit includes attempts consumed before a resume.
    """
    if not verified or not 2 <= attempt <= limit or not group:
        raise ValueError("unverified revision or exhausted budget")
    if not expected or list(approved) != list(expected) or len(set(expected)) != len(expected):
        raise ValueError("missing, extra or reordered contributor")
    if not outputs or not set(outputs) <= set(baselines) or not set(expected) <= set(evidence):
        raise ValueError("missing baseline or evidence")
    pins = dict(previous=previous, rules=rules, audits=audits, routes=routes,
                dispositions=dispositions)
    for mapping in (approved, outputs, baselines, evidence, pins):
        if not mapping or not all(isinstance(v, str) and re.fullmatch("[0-9a-f]{64}", v)
                                  for v in mapping.values()):
            raise ValueError("empty or invalid pin")
    key = fingerprint([group, attempt, list(approved.items()), outputs, baselines, evidence, pins])
    return Revision(group, attempt, key, frozenset(outputs))


class ReadyReviews:
    """A single coordinator calls take on readiness and each shared lease release.

    The caller holds the returned lease through child exit and cleanup. Retry,
    quota, pool fallback, deadlines and semantic replacement policy stay with
    the existing scheduler. Never acquire a second slot for this ticket.
    """
    def __init__(self):
        self.pending = {}
        self.running = {}
        self.consumed = set()
        self.invalid = set()

    def submit(self, item):
        if item.group in self.running or item.group in self.pending:
            raise ValueError("one outstanding attempt per group")
        if (item.group, item.attempt) in self.consumed or item.key in self.invalid:
            raise ValueError("attempt already used or withdrawn")
        self.pending[item.group] = item

    def withdraw(self, group):
        item = self.pending.pop(group, None) or self.running.get(group)
        if item:
            self.invalid.add(item.key)

    def take(self, pool, current, *, blocked=False):
        """For each admissible item recompute its pins inside the shared lease."""
        if blocked:
            return None
        for group, item in list(self.pending.items()):
            if any(other.destinations & item.destinations for other in self.running.values()):
                continue
            lease = pool.try_acquire()
            if lease is None:
                return None
            try:
                if current(group) != item:
                    self.withdraw(group)
                    lease.close()
                    continue
            except BaseException:
                lease.close()
                raise
            self.running[group] = self.pending.pop(group)
            self.consumed.add((group, item.attempt))
            return item, lease
        return None

    def finish(self, item, current):
        """After cleanup, return eligibility only. A semantic verdict is still required."""
        if self.running.get(item.group) != item:
            raise ValueError("unassigned review")
        del self.running[item.group]
        return item.key not in self.invalid and current(item.group) == item
