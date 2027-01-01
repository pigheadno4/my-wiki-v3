"""Order eligible, unopened Adyen owners. Slot admission stays with the coordinator."""
from collections import defaultdict
from math import ceil


class ContributorQueue:
    """Single coordinator, called under the existing admission lock.

    A grant advances queue position, never review status. Rebuild with the
    current pins and already opened owners on invalidation or recovery.
    """

    def __init__(self, sizes, destinations, *, limit, opened=()):
        if limit < 1 or not sizes or any(n < 0 for n in sizes.values()):
            raise ValueError("Expected positive slot limit and valid source sizes")
        self.rank = {k: i for i, k in enumerate(sorted(sizes, key=lambda k: -sizes[k]))}
        self.pending = set(sizes)
        self.fan_in = {}
        self.remaining = {}
        self.parents = defaultdict(list)
        for target, owners in destinations.items():
            if not owners or len(set(owners)) != len(owners) or not set(owners) <= self.pending:
                raise ValueError(f"Invalid contributor list for {target}")
            self.remaining[target] = set(owners)
            self.fan_in[target] = len(owners)
            for k in owners:
                self.parents[k].append(target)
        self.wave = limit
        self.large = max(2, ceil(limit / 2))
        self.burst = 0
        self.served = dict.fromkeys(self.remaining, 0)
        for k in opened:
            self._open(k)
        # Resume on an ordinary turn even after an interrupted priority burst.
        if opened:
            self.burst = 2

    def _open(self, k):
        self.pending.remove(k)
        for t in self.parents.get(k, ()):
            self.remaining[t].remove(k)

    def take(self, eligible):
        """Return (owner, expedited destinations). No eligible source means no change."""
        choices = self.pending.intersection(eligible)
        if not choices:
            return None
        original = min(choices, key=self.rank.get)
        selected, expedited = original, ()
        # Protect the first wave and at least one ordinary turn in three.
        if self.burst < 2 and len(self.rank) - len(self.pending) >= self.wave:
            candidates = {}
            for t, waiting in self.remaining.items():
                count = self.fan_in[t]
                if count >= self.large and 0 < len(waiting) <= count // 2:
                    # Releasing just the eligible subset cannot finish a blocked group.
                    if waiting <= choices:
                        for k in waiting:
                            candidates.setdefault(k, []).append(t)
            if candidates:
                def score(k):
                    targets = candidates[k]
                    group = min((self.served[t], -self.fan_in[t]) for t in targets)
                    return group, -len(targets), self.rank[k]

                selected = min(candidates, key=score)
                if original != selected:
                    expedited = tuple(sorted(candidates[selected]))
                    for t in expedited:
                        self.served[t] = len(self.rank) - len(self.pending) + 1
        self.burst = self.burst + 1 if expedited else 0
        self._open(selected)
        return selected, expedited
