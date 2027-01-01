"""Balance independent query work with no answer keys or evidence text.

Use plan({question_id: cost}, readers) with positive timings or comparable
work units. With only group measurements, pass the estimates returned by
estimate_groups({batch: seconds}, {batch: {question_id: (files, bytes)}}).
"""
import math


def _positive(value):
    return (isinstance(value, (int, float)) and not isinstance(value, bool)
            and math.isfinite(value) and value > 0)


def estimate_groups(seconds, volumes):
    """Conserve each prior batch's time, discounting very large individual files."""
    if not seconds or seconds.keys() != volumes.keys():
        raise ValueError("A duration and workload are required for every group")
    estimates = {}
    for batch, duration in seconds.items():
        if not _positive(duration) or not volumes[batch]:
            raise ValueError(f"Missing work or invalid timing for {batch}")
        weights = {}
        for key, (count, size) in volumes[batch].items():
            if key in estimates or not all(type(x) is int and x >= 0 for x in (count, size)):
                raise ValueError(f"Repeated question or invalid volume for {key}")
            # Allow for reading the question and writing an answer even on a direct lookup.
            weights[key] = 2 + count + math.log2(1 + size / 65536)
        total = sum(weights.values())
        estimates.update({key: duration * weight / total for key, weight in weights.items()})
    return estimates


def plan(costs, readers):
    """Longest processing time first, with floor/ceiling limits on group sizes."""
    if type(readers) is not int or not 1 <= readers <= len(costs):
        raise ValueError("Need one or more nonempty groups")
    if any(not isinstance(k, str) or not k.strip() or not _positive(v) for k, v in costs.items()):
        raise ValueError("Expected nonempty IDs and positive costs")
    groups = [[] for _ in range(readers)]
    loads = [0.0] * readers
    minimum, remainder = divmod(len(costs), readers)
    for key in sorted(costs, key=lambda k: (-costs[k], k)):
        # Fill every group's mandatory places before assigning any extra places.
        ceiling = minimum + int(bool(remainder) and all(len(g) >= minimum for g in groups))
        ready = (i for i, group in enumerate(groups) if len(group) < ceiling)
        index = min(ready, key=lambda i: (loads[i], i))
        groups[index].append(key)
        loads[index] += costs[key]
    return [groups[i] for i in sorted(range(readers), key=lambda i: (-loads[i], i))]
