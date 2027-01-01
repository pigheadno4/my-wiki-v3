"""Incremental private PayPal correction preparation. No approval or writes."""
from collections import defaultdict
from copy import deepcopy

if __package__:
    from .paypal_claim_review import prepare_claims, reconcile_claims
    from .paypal_ingest_review import digest, fingerprint, require
    from .paypal_review_preparation import CorrectionQueue
else:
    from paypal_claim_review import prepare_claims, reconcile_claims
    from paypal_ingest_review import digest, fingerprint, require
    from paypal_review_preparation import CorrectionQueue


class IncrementalReview:
    """One instance per frozen pass. Discard the instance on any error or drift."""

    def __init__(self, orders):
        self.queue = CorrectionQueue(orders)
        self._targets = {}
        self._assignments = {}
        self._keys = {}
        self.work = {}
        self._waiting = defaultdict(set)
        self._ready = set()
        self.rebuilt = 0
        self.invalid = False

    def receive(self, group, pin, verdict, entries, docs, assignments):
        """Use only verified arrivals. Return revisions ready for private drafting.

        assignments contains the current reviewed matches for reports received
        so far. A new assessment may also split or combine earlier work.
        """
        require(not self.invalid, "discard the failed pass")
        self.invalid = True
        self.queue.receive(group, pin, verdict, entries)
        touched = {}
        for row in entries:
            ref, target = row["report"], row["target"]
            require(ref not in self._targets, "duplicate report")
            require(set(row["readers"]) <= self.queue.orders.keys(), "unknown reader")
            self._targets[ref] = target
            touched[target] = None
        require(assignments.keys() <= self._targets.keys(), "unseen assignment")
        for ref in self._assignments.keys() | assignments.keys():
            if assignments.get(ref) != self._assignments.get(ref):
                touched[self._targets[ref]] = None
        self._assignments = dict(assignments)

        changed, withdrawn = [], []
        for target in touched:
            items = [r["item"] for r in self.queue.work[target]]
            self.rebuilt += len(items)
            latest = prepare_claims(items, docs, assignments)
            for key in self._keys.get(target, ()):
                old = self.work[key]
                if key in latest and latest[key] == old:
                    continue
                withdrawn.append(old["revision"])
                self._ready.discard(key)
                for g in old["readers"]:
                    self._waiting[g].discard(key)
                del self.work[key]
            for key, unit in latest.items():
                if key in self.work:
                    continue
                changed.append(key)
                self.work[key] = unit
                for g in unit["readers"]:
                    if g not in self.queue.completed:
                        self._waiting[g].add(key)
            self._keys[target] = tuple(latest)

        # An approval without findings can release provisional work, too.
        available = []
        for key in sorted(self._waiting.pop(group, set()).union(changed)):
            unit = self.work[key]
            if (key not in self._ready and not unit["missing"]
                    and self.queue.completed.keys() >= set(unit["readers"])):
                self._ready.add(key)
                available.append(key)
        self.invalid = False
        return dict(changed=changed, withdrawn=withdrawn, ready=available)

    def draft(self, key, revision):
        """Give the sole writer the complete cited proposals for one ready revision."""
        require(not self.invalid and key in self._ready, "draft is not ready")
        unit = self.work[key]
        require(revision == unit["revision"] ==
                fingerprint({k:v for k,v in unit.items() if k != "revision"}), "obsolete draft")
        rows = {row["item"]["report"]:row["item"] for row in self.queue.work[unit["target"]]}
        members = [rows[ref] for ref in unit["reports"]]
        require(all(fingerprint(item) == unit["obligations"][item["report"]]["original"]
                    for item in members), "changed draft input")
        # Keep separate proposed wording, citations and any single-site previews.
        # Text from a reviewer remains data. Nothing here applies an edit.
        return deepcopy(dict(unit=unit, proposals=members))

    def reconcile(self, orders, docs, receipts, assignments):
        """Recompute the whole pass, irrespective of which units were ready early."""
        require(not self.invalid, "discard the failed pass")
        self.invalid = True
        current = {n:digest(docs[n]) for n in self.queue.work}
        board = self.queue.reconcile(orders, current, receipts)
        items = [r["item"] for rows in self.queue.work.values() for r in rows]
        latest = reconcile_claims(board, items, docs, assignments, self.work)
        require(self._ready == latest.keys(), "incomplete readership")
        return board, latest
