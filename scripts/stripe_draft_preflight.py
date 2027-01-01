"""Read-only coordinator checks for authorized parallel Stripe refreshes.

Supply the original frozen catalog, matches and full orders. Never derive
eligibility from final classification or from a proposed source page.
"""
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import json
import re

from stripe_ingest_merge import digest, insert, require, section
from stripe_ingest_preflight import ENTRY
from validate_wiki import parse_frontmatter, split_frontmatter


def fingerprint(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def attached(page, path):
    files = parse_frontmatter(split_frontmatter(page)[0]).get("raw_files", [])
    target = path.removeprefix("raw/")
    link = r"\[\[(?:raw/)?" + re.escape(target.removesuffix(".md")) + r"(?:\||\]\])"
    return (isinstance(files, list) and files.count(target) == 1
            and bool(re.search(link, section(page, "Raw Sources"))))


@dataclass(frozen=True)
class Window:
    job: str
    target: str
    previous: tuple
    reasons: tuple
    version: str


def direct_windows(manifest, plan, matches, linked, index, read):
    """Freeze eligibility for *existing* factual assignments only, in manifest order.

    read returns exact UTF-8 text on the baseline side of the transaction.
    The coordinator independently verifies the manifest, preflight, shared
    slot budget and audit state. A Window alone is never a reservation.
    """
    jobs = {j["id"]: j for j in manifest["jobs"]}
    direct, outstanding = set(plan["direct"]), set(plan["review_first"])
    require(len(jobs) == len(manifest["jobs"]) and not direct & outstanding
            and len(direct) == len(plan["direct"]) and len(outstanding) == len(plan["review_first"])
            and direct | outstanding == jobs.keys() == matches.keys() == linked.keys()
            and set(manifest["audit_job_ids"]) <= jobs.keys(), "incomplete order")
    base = dict(manifest["baselines"])
    # Auxiliary files have their own pre-round pins, independent of the write set.
    for k in jobs:
        for mapping in [linked[k]["owners"], *(m["source_baselines"] for m in matches[k]["matches"])]:
            for path, version in mapping.items():
                require(version and base.setdefault(path, version) == version, "prior owner drift")
    rows = defaultdict(list)
    for line in index.splitlines():
        m = ENTRY.match(line)
        if m:
            rows[m[1].strip().casefold()].append(line)
    dependencies, held, pins = {}, {}, {}
    for k, job in jobs.items():
        topic, target = job["concept_path"], job["source_target"]
        refs = {topic, target, *job["possible_parents"], *linked[k]["owners"]}
        reasons = set()
        candidates = matches[k]["matches"]
        for match in candidates:
            refs.update(match["source_baselines"])
        dependencies[k] = refs
        if k not in direct:
            held[k] = {"classification"}
            continue
        require(job["provider"] == "stripe" and job["job_id"] == k, "wrong provider or job")
        if k in plan.get("ownership_audits", ()) or k in plan.get("manual", ()):
            reasons.add("review required")
        prior = job["prior_raw"]
        pair = [m for m in candidates if m["prior_raw"] == prior]
        if (not prior or not job["diff_path"] or not base.get(target) or not base.get(topic)
                or job["source_paths"] != target or len(pair) != 1 or matches[k]["check_concept"]
                or matches[k]["proposed_concept"] != job["concept"]
                or topic != "wiki/concepts/" + job["concept"] + ".md"
                or not pair[0]["same_url"] or pair[0]["query_variant"]
                or pair[0]["prior_url"] != job["canonical_url"] or pair[0]["canonical_url"] != job["canonical_url"]
                or pair[0]["prior_sha256"] != job["prior_sha256"]
                or pair[0]["source_baselines"] != {target: job["source_sha256"]}):
            reasons.add("unverified ownership")
        if reasons:
            held[k] = reasons
            continue
        require(job["source_sha256"] == base[target], "owner drift")
        for key, sha in (("raw_path", "raw_sha256"), ("prior_raw", "prior_sha256"),
                         ("diff_path", "diff_sha256")):
            text = read(job[key])
            require(digest(text) == job[sha], "capture or diff drift")
            if key != "diff_path":
                require(text.startswith("<!-- Source URL: " + job["canonical_url"] + " -->\n"),
                        "capture identity")
        if not attached(read(target), prior):
            reasons.add("no prior factual attachment")
        local = {}
        for path in sorted(refs):
            version = base.get(path)
            if not version:
                reasons.add("unknown dependency")
                continue
            require(digest(read(path)) == version, "dependency drift " + path)
            if path == topic:
                local[path] = version
                continue
            candidates_for_path = rows[Path(path).stem.casefold()]
            if len(candidates_for_path) != 1:
                reasons.add("missing or duplicate catalog row")
            local[path] = [version, candidates_for_path]
        held[k] = reasons
        pins[k] = fingerprint([job, matches[k], linked[k], local])
    # Propagate holds through shared topics, physical destinations and linked owners.
    blocked = set().union(*(dependencies[k] for k in jobs if held[k]))
    while True:
        conflicts = [k for k in jobs if not held[k] and dependencies[k] & blocked]
        if not conflicts:
            break
        for k in conflicts:
            held[k].add("unresolved shared dependency")
            blocked.update(dependencies[k])
    scope = fingerprint([manifest["rules"], manifest["selection_sha256"], manifest["authorization_sha256"],
                         manifest["audit_job_ids"], list(jobs), plan, digest(index),
                         {k: sorted(d) for k, d in dependencies.items()}])
    prior_jobs, result = defaultdict(list), {}
    for k, j in jobs.items():
        dst = j["source_target"]
        if k in direct:
            result[k] = Window(k, dst, tuple(prior_jobs[dst]), tuple(sorted(held[k])),
                               fingerprint([scope, pins.get(k), sorted(held[k])]))
        prior_jobs[dst].append(k)
    return result


def available(window, current, *, approved, reserved, hold, expansion, urgent, active, limit):
    """Check the prior receipts and reservations again before acquiring the shared lease."""
    return (current == window and not window.reasons and not (hold or expansion or urgent)
            and 0 < limit <= 10
            and window.target not in reserved and window.job not in approved
            and set(window.previous) <= set(approved) and 0 <= active < limit)


@dataclass(frozen=True)
class Placement:
    job: str
    target: str
    version: str
    heading: str
    action: str
    previous: str = ""


def place(route, job, topic, update):
    """Check the actual proposed edit against the coordinator's trusted, pinned placement."""
    require(route.job == job["id"] and route.target == job["concept_path"] == update["target_path"]
            and digest(topic) == route.version and update["anchor"] == "## " + route.heading
            and route.heading.strip() == route.heading and route.heading and "\n" not in route.heading,
            "unapproved section or stale target")
    anchor = "\n## " + route.heading + "\n"
    old = route.previous
    line = update["proposed_markdown"]
    require(line.strip() and "\n" not in line and line not in topic.splitlines()
            and "[[" + Path(job["source_target"]).stem + "#" in line, "wrong or duplicate reciprocal link")
    if route.action == "replace":
        require(old.strip() and "\n" not in old and topic.splitlines().count(old) == 1
                and old in section(topic, route.heading).splitlines(), "ambiguous replacement")
        staged = topic.replace("\n" + old + "\n", "\n" + line + "\n", 1)
    else:
        require(not old and route.action in ("append", "create")
                and topic.count(anchor) == int(route.action == "append"), "ambiguous section action")
        staged = insert(topic, route.heading, line)
    require(section(staged, route.heading).splitlines().count(line) == 1, "unverified placement")
    return staged


def companion(job, approved, expected, numbers, raw):
    """Build one numbered passage from an independently approved, dated chapter."""
    source, receipt = job["source_target"], approved["receipt"]
    name, page = job["raw_path"], receipt["source_page"]
    require(approved["job"] == job["id"] == receipt["job_id"] and approved["review"]["verdict"] == "approved"
            and approved["review"]["review_scope"] == "full" and not approved["review"]["required_changes"]
            and digest(json.dumps(approved, ensure_ascii=False, indent=2) + "\n") == expected,
            "unapproved companion")
    require(receipt["raw_path"] == name and receipt["raw_sha256"] == job["raw_sha256"] == digest(raw)
            and raw.startswith("<!-- Source URL: " + job["canonical_url"] + " -->\n")
            and attached(page, name), "companion identity")
    chapter = page.split("\n---\n", 1)[1].lstrip().split("\n## ", 1)[0]
    heading = chapter.splitlines()[0]
    stamp = date.fromisoformat(name[-13:-3])
    require(f"<!-- Fetched: {stamp.isoformat()} -->" in raw.splitlines()[:5]
            and heading.startswith(f"## {stamp:%B} {stamp.day}, {stamp.year} · ")
            and page.splitlines().count(heading) == 1
            and "[[" + name[:-3] + "|" in chapter, "unverified dated chapter")
    seq = list(numbers)
    rows = raw.splitlines()
    require(seq and len(set(seq)) == len(seq)
            and all(type(i) is int and 1 <= i <= len(rows) for i in seq), "invalid lines")
    return dict(job=job["id"], owner=source, heading=heading[3:], approval=expected,
                path=name, url=job["canonical_url"], sha256=digest(raw),
                lines={str(i): rows[i-1] for i in sorted(seq)})


def shared_block(route, order, companions, required):
    """Render once for both roles. Carry the full requirement set across every retry."""
    require(route.job == order["job_id"] and order["concept_baseline"] == route.version
            and order["concept"] == Path(route.target).stem, "order/placement mismatch")
    require(len({p["job"] for p in companions}) == len(companions)
            and all(p["job"] != route.job for p in companions)
            and {p["job"]: fingerprint(p) for p in companions} == required,
            "missing, stale, duplicate or self evidence")
    data = dict(order=fingerprint(order), placement=vars(route), evidence=companions)
    return "\nPINNED PLACEMENT AND EVIDENCE\n" + json.dumps(data, ensure_ascii=False, sort_keys=True) + "\n"


def verify_pair(expected, current, worker, reviewer):
    require(expected == current and expected.startswith("\nPINNED PLACEMENT AND EVIDENCE\n"),
            "stale handoff")
    companions = json.loads(expected.split("\n", 2)[2])["evidence"]
    for role in (worker, reviewer):
        require(role.count(expected) == 1 and role.count("\nPINNED PLACEMENT AND EVIDENCE\n") == 1,
                "missing, different or duplicate evidence")
        # A legacy correction object can embed a second (shorter) copy.
        extra = role.replace(expected, "")
        for evidence in companions:
            require(not (evidence["approval"] in extra and
                         re.search(r'"(?:passages|witnesses|lines)"\s*:\s*\{', extra)),
                    "embedded companion evidence")
    return digest(expected)
