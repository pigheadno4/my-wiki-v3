"""Resolve existing reciprocal list entries on the pinned, unabridged concept.

Only the coordinator consumes these pins. This module does not edit receipts,
choose new destinations or accept a shared change.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
import hashlib
from pathlib import PurePosixPath
import re


HEADING = re.compile(r"^ {0,3}#{1,6}[ \t]+\S")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
ENTRY = re.compile(r"^ {0,3}[-+*][ \t]+\[\[([^]|#]+)(?:[|#][^]]*)?\]\]")


class RouteError(ValueError):
    """Return the affected dependency to the coordinator."""


def digest(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def slug(path):
    return PurePosixPath(path.strip()).name.removesuffix(".md")


@dataclass(frozen=True)
class Route:
    target_path: str
    baseline_sha256: str
    source_target: str
    heading_line: int
    heading: str
    row_line: int
    row: str

    def packet(self):
        return dict(asdict(self), row_sha256=digest(self.row))

    def check(self, suggestion):
        """Run before admission to review. A mismatch blocks the handoff."""
        if not isinstance(suggestion, dict) or not isinstance(suggestion.get("proposed_markdown"), str):
            raise RouteError(f"Missing reciprocal row for {self.source_target}")
        row = suggestion["proposed_markdown"]
        entry = ENTRY.match(row)
        if (suggestion.get("target_path") != self.target_path
                or suggestion.get("update_kind") != "reciprocal_source_link"
                or suggestion.get("anchor") != self.heading
                or len(row.splitlines()) != 1 or "\r" in row or "\n" in row
                or not entry or slug(entry[1]) != slug(self.source_target)
                or ("/" in entry[1] and entry[1].strip().removesuffix(".md") != self.source_target.removesuffix(".md"))
                or row.count("[[") != 1):
            raise RouteError(f"Reconcile {self.source_target} at {self.target_path}:{self.row_line}")


def resolve_routes(target_path, baseline, expected_sha256, source_targets):
    """Scan once per concept. Require a unique, explicit list row per owner."""
    if digest(baseline) != expected_sha256:
        raise RouteError(f"Changed baseline for {target_path}")
    sources = list(source_targets)
    wanted = {slug(p): p for p in sources}
    if not wanted or len(wanted) != len(sources):
        raise RouteError("Missing or conflicting source identities")
    rows = defaultdict(list)
    heading = None
    fence = None
    metadata = False
    for n, line in enumerate(baseline.splitlines(), 1):
        if n == 1 and line == "---":
            metadata = True
            continue
        if metadata:
            if line in ("---", "..."):
                metadata = False
            continue
        if fence:
            if fence.fullmatch(line):
                fence = None
            continue
        if mark := FENCE.match(line):
            fence = re.compile(r" {0,3}" + re.escape(mark[1][0]) + "{%d,}" % len(mark[1]) + r"[ \t]*")
        elif HEADING.match(line):
            heading = n, line
        elif (entry := ENTRY.match(line)) and (key := slug(entry[1])) in wanted:
            source = wanted[key]
            link = entry[1].strip().removesuffix(".md")
            if not heading or line.count("[[") != 1 or ("/" in link and link != source.removesuffix(".md")):
                raise RouteError(f"Ambiguous location for {source} at {target_path}:{n}")
            rows[source].append(Route(target_path, expected_sha256, source, *heading, n, line))
    for source in sources:
        if len(rows[source]) != 1:
            raise RouteError(f"Expected one reciprocal entry for {source} in {target_path}")
    return {source: rows[source][0] for source in sources}


def check_replacements(baseline, routes, updates):
    """Return an in-memory navigation-only reconstruction for independent comparison."""
    if not routes or routes.keys() != updates.keys():
        raise RouteError("Missing or unexpected reciprocal update")
    first = next(iter(routes.values()))
    if routes != resolve_routes(first.target_path, baseline, first.baseline_sha256, routes):
        raise RouteError("Stale or conflicting route pins")
    lines = baseline.splitlines(keepends=True)
    for source, route in routes.items():
        change = updates[source]
        route.check(change)
        old = lines[route.row_line - 1]
        lines[route.row_line - 1] = change["proposed_markdown"] + old[len(route.row):]
    return "".join(lines)
