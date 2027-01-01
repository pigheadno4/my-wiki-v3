"""Coordinator-only chapter reservations and retry checks for Stripe refreshes.

These checks never dispatch, approve content, edit files or change retry limits.
The caller owns the round lock, dependency decisions and shared CallPool.
"""
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import json
import re
import unicodedata

from stripe_draft_preflight import attached, companion, fingerprint
from stripe_ingest_merge import digest, insert, require
from validate_wiki import PLACEHOLDER_RE


def normalized(title):
    return " ".join(unicodedata.normalize("NFKC", title).casefold().split())


def chapter_title(job):
    title = job["title"]
    require(title.strip() == title and title and not re.search(r"[\n\r\[\]|#]", title),
            "resolve the display title first")
    stamp = date.fromisoformat(job["raw_path"][-13:-3])
    return f"{stamp:%B} {stamp.day}, {stamp.year} · {title}"


def collisions(page, planned):
    """Find existing or co-planned anchors with the same visible heading."""
    heads = defaultdict(list)
    for i, line in enumerate(page.splitlines(), 1):
        match = re.match(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$", line)
        if match:
            heads[normalized(match[1])].append(i)
    for k, title in planned.items():
        heads[normalized(title)].append(k)
    return {k: [x for x in heads[normalized(title)] if x != k]
            for k, title in planned.items() if len(heads[normalized(title)]) > 1}


@dataclass(frozen=True)
class Plan:
    owner: str
    baseline: str
    order: tuple
    waits: tuple
    job_pins: tuple
    version: str

    def requires(self, job):
        return self.waits[self.order.index(job)]


def reserve(manifest, routes, direct, matches, linked, base, topic, read, dependencies):
    """Use only frozen, post-routing evidence. Missing explicit decisions mean serial.

    dependencies is the coordinator's per-chapter list of earlier or external
    prerequisites. Add edges for raw cross-references on either date. Related
    chapters on this page always keep manifest order, even with reciprocal URLs.
    """
    owner = "wiki/sources/source-stripe-api-account-sessions-object.md"
    entries = {j["id"]: j for j in manifest["jobs"]}
    order = tuple(k for k, j in entries.items() if j["source_target"] == owner)
    require(len(entries) == len(manifest["jobs"]) and len(order) > 1
            and routes.keys() == entries.keys()
            and set(order) == {k for k, route in routes.items() if route["chosen_owner"] == owner}
            and set(order) == set(dependencies) and set(order) <= set(direct)
            and set(order).isdisjoint(manifest["audit_job_ids"]), "serial owner or incomplete clearance")
    baseline = digest(base)
    cp = "wiki/concepts/stripe-connect-embedded-components.md"
    require(baseline == manifest["baselines"][owner] and digest(topic) == manifest["baselines"][cp]
            and base.count("\n## Raw Sources\n") == 1
            and base.split("\n---\n", 1)[-1].lstrip().startswith("## ")
            and "\ndate_updated: " in base.split("\n---\n", 1)[0], "stale or unsupported owner")
    heads = {k:chapter_title(entries[k]) for k in order}
    require(not collisions(base, heads), "ambiguous chapter")
    deps = {}
    for i, k in enumerate(order):
        require(isinstance(dependencies[k], (tuple, list))
                and set(dependencies[k]) <= (set(entries)-set(order[i:])),
                "unknown or cyclic dependency")
        deps[k] = set(dependencies[k])
    pins = []
    for k in order:
        j, r = entries[k], routes[k]
        url, current, prior = j["canonical_url"], j["raw_path"], j["prior_raw"]
        require(j["provider"] == "stripe" and j["concept_path"] == cp
                and r["concept"] == j["concept"] == Path(cp).stem
                and r["disposition"] == "source_required"
                and r["chosen_owner"] == r["previous_owner"] == j["source_paths"] == owner
                and r["prior_attachment"] == prior and j["source_sha256"] == baseline
                and re.fullmatch(r"https://docs\.stripe\.com/connect/supported-embedded-components/[\w-]+", url)
                and not j["possible_parents"] and not linked[k]["owners"] and not linked[k]["packet"]
                and not matches[k]["check_concept"], "unverified section route")
        exact = [m for m in matches[k]["matches"] if m["same_url"]]
        require(len(exact) == 1 and exact[0]["prior_raw"] == prior
                and exact[0]["prior_sha256"] == j["prior_sha256"]
                and exact[0]["prior_url"] == exact[0]["canonical_url"] == url
                and exact[0]["source_baselines"] == {owner:baseline}
                and attached(base, prior) and current[4:] not in base, "ambiguous factual owner")
        require(digest(read(j["diff_path"])) == j["diff_sha256"], "diff changed")
        captures = []
        for f, expected in [(current,j["raw_sha256"]), (prior,j["prior_sha256"])]:
            raw = read(f)
            day = date.fromisoformat(f[-13:-3])
            require(f.startswith("raw/stripe-") and digest(raw) == expected and
                    raw.startswith(f"<!-- Source URL: {url} -->\n<!-- Fetched: {day} -->\n"), "capture drift")
            captures.append(day)
            for sibling, other in entries.items():
                if sibling == k or other["canonical_url"] not in raw:
                    continue
                if sibling in deps:
                    first, last = sorted((k, sibling), key=order.index)
                    deps[last].add(first)
                else:
                    deps[k].add(sibling)
        require(captures[0] > captures[1] and f"date_updated: {captures[0]}\n" in base,
                "requires another kind of page edit")
        pins.append([j, r, matches[k], linked[k]])
    for field in ("raw_path","canonical_url","prior_raw"):
        require(len({entries[k][field] for k in order}) == len(order), "duplicate contribution")
    waits = tuple(tuple(sorted(deps[k])) for k in order)
    return Plan(owner, baseline, order, waits, tuple(fingerprint(entries[k]) for k in order),
                fingerprint([manifest, pins, waits]))


def ready(plan, current, job, *, completed, reserved, hold, expanded, urgent, active, limit):
    """Call after routing, under one exclusive coordinator reservation for this owner."""
    return (current == plan and job in plan.order and job not in completed and job not in reserved
            and not (hold or expanded or urgent) and set(plan.requires(job)) <= set(completed)
            and 0 <= active < limit <= 10)


def render(page, job, chapter):
    """Only a new dated chapter, matching attachment and Raw Sources row may change."""
    title, raw = chapter_title(job), job["raw_path"]
    require(chapter.startswith("## " + title + "\n\n") and chapter == chapter.strip()
            and not re.search(r"(?m)^ {0,3}#{1,2}\s", chapter.split("\n", 1)[1])
            and chapter.count("[["+raw[:-3]+"|") == 1
            and not collisions(page, {job["id"]:title}), "chapter identity or collision")
    head, body = page.split("\n---\n", 1)
    require(head.count("\nraw_files:\n") == 1 and raw[4:] not in page and
            attached(page, job["prior_raw"]) and page.count("\n## Raw Sources\n") == 1,
            "unverified attachment")
    head = head.replace("\nraw_files:\n", '\nraw_files:\n  - "' + raw[4:] + '"\n')
    new = head + "\n---\n\n" + chapter + "\n\n" + body.lstrip("\n")
    result = insert(new, "Raw Sources", "- [["+raw[:-3]+"|"+title+"]]")
    require(attached(result, raw), "missing new evidence")
    return result


def assemble(plan, current, base, jobs, chapters, pins):
    """Require one verified section digest per contributor, then recheck the complete page."""
    require(plan == current and digest(base) == plan.baseline and
            set(chapters) == set(pins) == set(plan.order), "stale or incomplete assembly")
    page = base
    for k, expected in zip(plan.order, plan.job_pins, strict=True):
        job, chapter = jobs[k], chapters[k]
        require(job["id"] == k and fingerprint(job) == expected and job["source_target"] == plan.owner
                and pins[k] == fingerprint([plan.version, job, chapter]), "reopened chapter")
        page = render(page, job, chapter)
    return page


def prior_companion(job, approved, witness, baseline, raw):
    """Bind a prior round's review and exact requested rows to the frozen owner."""
    review = approved["review"]
    version = digest(json.dumps(review, ensure_ascii=False, indent=2) + "\n")
    require(version == witness["review"] == approved["review_sha256"]
            and witness["owner_sha"] == digest(baseline) and attached(baseline, witness["raw"])
            and baseline.splitlines().count(witness["heading"]) == 1, "stale prior owner or review")
    approved_pin = digest(json.dumps(approved, ensure_ascii=False, indent=2) + "\n")
    proof = companion(job, approved, approved_pin, list(map(int, witness["lines"])), raw)
    require(proof["lines"] == witness["lines"] and proof["path"] == witness["raw"]
            and proof["sha256"] == witness["sha"] and proof["owner"] == witness["owner"]
            and "## " + proof["heading"] == witness["heading"], "prior passage mismatch")
    return proof


def placeholder_hits(text):
    """Return literal and context for the existing validator, preserving its decision."""
    hits = []
    for n, line in enumerate(text.splitlines(), 1):
        for m in PLACEHOLDER_RE.finditer(line):
            prefix, suffix = line[:m.start()], line[m.end():]
            fragment = bool(re.search(r"\w$", prefix) or re.match(r"\w", suffix))
            hits.append(dict(line=n, column=m.start()+1, match=m[0],
                             context=prefix[-36:] + m[0] + suffix[:36],
                             inside_word=fragment))
    return hits


def retry_holds(report):
    """Flag newly requested evidence and route decisions, before reading the next attempt."""
    findings = set()
    decisions = [d["reason"] for d in report.get("shared_update_decisions", [])
                 if isinstance(d, dict) and d.get("verdict") == "rejected"]
    for item in [*report["required_changes"], *decisions]:
        text = item if isinstance(item, str) else json.dumps(item, ensure_ascii=False)
        if re.search(r"\b(?:supply|provide|attach|include|add|request)\b.{0,180}"
                     r"\b(?:passages?|evidence packet|raw extracts?|dated captures?|supporting sources?)\b"
                     r"|\b(?:missing|unavailable|absent|omitted)\s+(?:evidence|passages?|capture|source)\b",
                     text, re.I | re.S):
            findings.add("evidence")
        if re.search(r"\b(?:distinct|duplicate|ambiguous|wrong|colliding|different|conflicting|new)\s+"
                     r"(?:heading|anchor|destination|owner|section)\b|"
                     r"\b(?:change|move|rename|replace|correct)\b.{0,40}\b(?:heading|anchor|destination)\b",
                     text, re.I):
            findings.add("placement")
    return sorted(findings)


def retry_check(reports, resolved, *, prior_hits=(), guide=None):
    """Bind coordinator decisions to the original reports and exact prior validation hits.

    Callers supply only verified resolution fingerprints, then revalidate the actual
    revised placement, shared evidence and full review. No semantic approval here.
    """
    needed = {(fingerprint(r), flag) for r in reports for flag in retry_holds(r)}
    require(needed == set(resolved) and all(re.fullmatch("[0-9a-f]{64}", v)
                                            for v in resolved.values()), "pending coordinator decision")
    if prior_hits:
        require(guide and guide.get("findings") == prior_hits and guide.get("instruction", "").strip(),
                "send exact validator context and correction instruction")
    return fingerprint([sorted(resolved.items()), guide, [fingerprint(r) for r in reports]])
