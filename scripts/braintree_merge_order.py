"""Coordinator selection for ready Braintree merge reviews in the existing call pool."""

from dataclasses import dataclass
from hashlib import sha256


@dataclass(frozen=True)
class ReviewOrder:
    target: str
    first_position: int
    byte_count: int
    prompt_sha256: str

    def __post_init__(self):
        if not self.target or self.first_position < 1 or self.byte_count < 1:
            raise ValueError("Missing target, contributor position or review size")
        if len(self.prompt_sha256) != 64 or any(c not in "0123456789abcdef" for c in self.prompt_sha256):
            raise ValueError("Invalid review digest")

    @classmethod
    def from_prompt(cls, target, positions, prompt):
        data = prompt.encode("utf-8")
        return cls(target, min(positions), len(data), sha256(data).hexdigest())


def next_review(ready):
    """Only independent, fully prepared orders of equal precedence belong here."""
    return min(ready, key=lambda r: (-r.byte_count, r.first_position, r.target), default=None)


def try_admit(ready, pool, is_current):
    """Single coordinator. A successful caller owns the lease until child cleanup."""
    if not ready:
        return None
    lease = pool.try_acquire()
    if lease is None:
        return None
    try:
        order = next_review(ready.values())
        if order is None or ready.get(order.target) != order or not is_current(order):
            raise ValueError("Stale or invalid merge order. Rebuild affected inputs before admission.")
        del ready[order.target]
        return order, lease
    except BaseException:
        lease.close()
        raise
