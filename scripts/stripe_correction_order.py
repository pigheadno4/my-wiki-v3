"""Read-only Stripe coordinator checks. No model calls, dispatch or file changes.

Freeze the owner order at routing, then prepare evidence and dependency
closures as the source approvals arrive. Always compare with independently
rebuilt inputs under the coordinator lock before acting on a returned report.
"""
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
import json
import re

from stripe_draft_preflight import attached, companion, fingerprint
from stripe_ingest_merge import digest, require, section
from stripe_refresh_review import Capture
from stripe_section_review import chapter_title, collisions, normalized
from validate_wiki import parse_frontmatter, split_frontmatter


def receipt_hash(value):
    return digest(json.dumps(value, indent=2, ensure_ascii=False) + "\n")


def page_url(page):
    if not page:
        return None
    fm, _ = split_frontmatter(page)
    require(fm is not None and parse_frontmatter(fm).get("type") == "source", "source frontmatter")
    names = re.findall(r"(?m)^[ \t]*canonical_url[ \t]*:", fm)
    if not names:
        return None
    value = parse_frontmatter(fm).get("canonical_url")
    require(len(names) == 1 and isinstance(value, str)
            and re.fullmatch(r"https://docs\.stripe\.com/[^\s<>\"']+", value), "ambiguous owner URL")
    return value


def capture(url, path, sha, text):
    doc = Capture(url, path, sha, text)
    require(text.splitlines()[1:2] == [f"<!-- Fetched: {path[-13:-3]} -->"], "capture date")
    return doc


@dataclass(frozen=True)
class Owner:
    path: str
    baseline: str
    url: str
    inherited: bool
    order: tuple
    job_hashes: tuple
    version: str


def owners(manifest, routes, base, read):
    """Use the actual frozen route, never infer owner identity from a candidate."""
    entries = {j["id"]: j for j in manifest["jobs"]}
    require(len(entries) == len(manifest["jobs"]) and entries.keys() == routes.keys(), "route inventory")
    grouped = defaultdict(list)
    for k, j in entries.items():
        route = routes[k]
        if route["disposition"] == "raw_reference":
            require(route["chosen_owner"] == j["raw_path"], "unresolved raw reference")
            continue
        p = j["source_target"]
        require(route["disposition"] == "source_required" and route["chosen_owner"] == p
                and route["concept"] == j["concept"] and j["provider"] == "stripe"
                and re.fullmatch(r"wiki/sources/source-stripe-[^/]+\.md", p), "unverified owner")
        capture(j["canonical_url"], j["raw_path"], j["raw_sha256"], read(j["raw_path"]))
        grouped[p].append(k)
    result = {}
    for p, members in grouped.items():
        page = base.get(p, "")
        require(p in manifest["baselines"] and (digest(page) if page else None) == manifest["baselines"][p],
                "owner baseline drift")
        url = page_url(page)
        require(not collisions(page, {k:chapter_title(entries[k]) for k in members}), "ambiguous heading")
        require(len({entries[k]["raw_path"] for k in members}) == len(members), "duplicate attachment")
        identity = url or entries[members[0]]["canonical_url"]
        pins = tuple(fingerprint(entries[k]) for k in members)
        version = fingerprint([p, digest(page), identity, members, pins,
                               [routes[k] for k in members], manifest["rules"]])
        result[p] = Owner(p, digest(page), identity, bool(page and not url), tuple(members), pins, version)
    return result


def check_chapter(owner, job, page):
    """Keep chapter evidence distinct from the page-level canonical URL."""
    require(owner.path == job["source_target"] and
            owner.job_hashes[owner.order.index(job["id"])] == fingerprint(job), "foreign chapter")
    title = chapter_title(job)
    raw = job["raw_path"]
    headings = [normalized(line.lstrip("#")) for line in page.splitlines() if line.startswith("#")]
    require(page_url(page) == owner.url and attached(page, raw)
            and headings.count(normalized(title)) == 1
            and section(page, title).count("[["+raw[:-3]+"|") == 1,
            "owner URL, attachment or chapter citation")


def check_order(owner, current, job, order, raw, predecessor, *, approved=None,
                approval_hash=None, candidate=None):
    """Check before worker, again before review and acceptance. Return the trusted page URL."""
    k = job["id"]
    i = owner.order.index(k)
    require(owner == current and fingerprint(job) == owner.job_hashes[i], "stale route")
    require(order["job_id"] == k and order["attempt"] >= 1 and order["source_target"] == owner.path
            and order["source_baseline"] == digest(predecessor)
            and all(order[key] == job[key] for key in ("canonical_url", "raw_path", "raw_sha256", "concept")),
            "order or predecessor mismatch")
    capture(job["canonical_url"], job["raw_path"], job["raw_sha256"], raw)
    if i:
        require(approved and approved["job"] == owner.order[i-1] and receipt_hash(approved) == approval_hash
                and approved["receipt"]["job_id"] == approved["job"]
                and approved["receipt"]["source_page"] == predecessor
                and approved["review"]["verdict"] == "approved" and not approved["review"]["required_changes"]
                and approved["review"]["review_scope"] == "full" and page_url(predecessor) == owner.url,
                "unapproved or changed predecessor")
    else:
        require(approved is None and digest(predecessor) == owner.baseline, "incorrect initial owner")
    require(not collisions(predecessor, {k:chapter_title(job)}), "chapter already present")
    if candidate is not None:
        check_chapter(owner, job, candidate)
        if predecessor:
            prior = parse_frontmatter(split_frontmatter(predecessor)[0]).get("raw_files", [])
            after = parse_frontmatter(split_frontmatter(candidate)[0]).get("raw_files", [])
            require([key for key in after if key in prior] == prior, "lost or reordered attachments")
    return owner.url


def _order(edges):
    """Return prerequisites first. Unknown edges and cycles require a coordinator decision."""
    order, visiting, finished = [], set(), set()

    def visit(k):
        require(k in edges and k not in visiting, "unresolved or cyclic prerequisite")
        if k in finished:
            return
        visiting.add(k)
        for other in edges[k]:
            visit(other)
        visiting.remove(k)
        finished.add(k)
        order.append(k)

    for k in edges:
        visit(k)
    return order


def dependencies(plans, additional, references, pins):
    """Prepare every potential invalidation before learning which report will return.

    Additional dependencies are reviewed, directed prerequisites, not inferred
    from bidirectional navigation. Each owner edge follows the actual approval order.
    """
    ids = [k for p in plans.values() for k in p.order]
    require(len(set(ids)) == len(ids) and set(ids) == set(additional) == set(references),
            "missing dependency review")
    require(all(re.fullmatch(r"[a-f0-9]{64}", pins.get(key, "")) for key in
                ("rules", "routes", "audits", "catalog", "topics", "approvals")), "missing scope pins")
    edges = {}
    for p in plans.values():
        for i,k in enumerate(p.order):
            extra = additional[k]
            require(isinstance(extra, (tuple, list)) and len(set(extra)) == len(extra), "unresolved dependency")
            required = [v["job"] for v in references[k] if v["kind"] == "current"]
            edges[k] = list(dict.fromkeys(list(p.order[max(0,i-1):i]) + list(extra) + required))
    order = _order(edges)
    downstream = {k:{k} for k in ids}
    for k in reversed(order):
        for parent in edges[k]:
            downstream[parent].update(downstream[k])
    data = dict(owners={p:asdict(v) for p,v in plans.items()}, pins=pins, prerequisites=edges,
                order=order, evidence=references,
                reopen={k:[v for v in order if v in downstream[k]] for k in ids})
    return dict(data=data, version=fingerprint(data))


def affected(prepared, current, report, review_hash, roots, *, topic_only=False):
    """Roots are coordinator-confirmed source changes, not guesses from reviewer prose."""
    d = prepared["data"]
    require(fingerprint(d) == prepared["version"] == current["version"] == fingerprint(current["data"]),
            "stale preparation")
    require(receipt_hash(report) == review_hash and report["verdict"] == "changes_requested"
            and report["required_changes"], "unverified return")
    require(len(set(roots)) == len(roots) and set(roots) <= d["reopen"].keys()
            and bool(roots) != topic_only, "missing or ambiguous scope")
    affected_jobs = {x for k in roots for x in d["reopen"][k]}
    chain = [x for x in d["order"] if x in affected_jobs]
    return dict(report=review_hash, plan=prepared["version"], requests=report["required_changes"],
                invalidate=chain[::-1], recheck=chain,
                refresh=[k for k in chain if set(d["prerequisites"][k]) & affected_jobs],
                evidence={k:d["evidence"][k] for k in chain})


def _lines(raw, patterns):
    rows = raw.splitlines()
    found = []
    for expression in patterns:
        hits = [i for i,line in enumerate(rows, 1) if re.search(expression, line, re.I)]
        require(len(hits) == 1, "ambiguous or missing supporting passage: "+expression)
        found.extend(hits)
    return sorted(set(found))


def earlier_document(key, owner, owner_hash, page, heading, url, path, raw_hash, raw):
    """Verify a prior factual attachment, including object references predating daily chapters."""
    capture(url, path, raw_hash, raw)
    old = section(page, heading)
    require(digest(page) == owner_hash and attached(page, path) and old
            and ("[["+path[:-3]+"|" in old or "("+url+")" in old)
            and path.startswith("raw/stripe-"), "unverified historical evidence")
    return dict(job=key, owner=owner, approval=owner_hash, heading=heading,
                url=url, path=path, sha256=raw_hash)


def prepare_links(jobs, read, approved, approval_pins, historical):
    """Advisory cross-checks on approved inputs only. No downstream reports.

    The coordinator supplies the historical records from earlier_document.
    Missing support holds the affected preparation. Additional decisions still
    need inspection across the complete topic, including unrecognized variants.
    """
    by_url = defaultdict(list)
    for k,j in jobs.items():
        by_url[j["canonical_url"]].append(k)
    refs = {k:[] for k in jobs}
    host = "https://docs.stripe.com"

    def add(k, url, patterns, *, prior=False):
        if prior:
            matches = [v for v in historical if v["url"] == url]
            require(len(matches) == 1, "missing or ambiguous prior authority")
            data = matches[0]
            raw = read(data["path"])
            capture(url, data["path"], data["sha256"], raw)
            lines = raw.splitlines()
            numbers = _lines(raw, patterns)
            proof = dict(data, lines={str(i):lines[i-1] for i in numbers})
        else:
            require(len(by_url[url]) == 1, "missing or ambiguous same-round evidence")
            other = by_url[url][0]
            j = jobs[other]
            require(other != k and other in approved and other in approval_pins
                    and j["raw_path"][-13:] == jobs[k]["raw_path"][-13:], "unready companion")
            raw = read(j["raw_path"])
            proof = companion(j, approved[other], approval_pins[other], _lines(raw, patterns), raw)
        require(all(x["job"] != proof["job"] for x in refs[k]), "duplicate evidence")
        refs[k].append(dict(kind="historical" if prior else "current", **proof))

    for k, j in jobs.items():
        url = j["canonical_url"]
        if url not in (host+"/products-prices/manage-prices", host+"/radar/fraudulent-merchant",
                       host+"/terminal/quickstart"):
            continue
        raw = read(j["raw_path"])
        capture(url, j["raw_path"], j["raw_sha256"], raw)
        if url == host+"/products-prices/manage-prices" and "creating variable prices" in raw:
            require("/products-prices/how-products-and-prices-work.md#variable-pricing" in raw,
                    "check pricing operation")
            add(k, host+"/products-prices/how-products-and-prices-work",
                [r"two types of variable pricing", r"^- \*\*Inline pricing", r"Pay-what-you-want pricing",
                 r"^#### Inline pricing", r"only create inline prices through the API"])
        if url == host+"/radar/fraudulent-merchant" and "most recent signal per requested type" in raw:
            versions = set(re.findall(r"Stripe-Version: (\d{4}-\d\d-\d\d)\.preview\b", raw))
            require(len(versions) == 1, "verify list example version")
            stamp = versions.pop()
            prefix = host+"/changelog/endive/"+stamp+"/"
            add(k, prefix+"account-signals-api",
                [r"^# Makes the Signals API generally available", r"^Adds .*fraudulent merchant",
                 r"Required .account_details. parameter",
                 r"Additional list filters.*"+re.escape(stamp)+r"\.endive.*latest_per_type.*180 days"])
            add(k, prefix+"makes-the-signals-api-generally-available",
                [r"^<!-- Source URL:", r"^<!-- Fetched:", r"^# Updates the Signals API preview",
                 r"Updates the preview version.*"+re.escape(stamp)+r"\.endive",
                 r"List Account Signals endpoint.*"+re.escape(stamp)+r"\.preview.*latest_per_type.*180 days",
                 r"^- List Account Signals requests", r"Always include a v2 Account ID or a Customer ID",
                 r"If you rely on results.*historical signals.*latest_per_type.*false"], prior=True)
        if url == host+"/terminal/quickstart" and "pass a location ID" in raw:
            add(k, host+"/api/terminal/connection_tokens/object",
                [r"^<!-- Source URL:", r"^<!-- Fetched:", r"^- .location. \(string, nullable\)",
                 r"location scoping only applies to internet-connected readers"], prior=True)
            lines = refs[k][-1]["lines"]
            start = int(next(i for i,t in lines.items() if "(string, nullable)" in t))
            # Preserve the line immediately preceding the field for the original context.
            require(start > 1, "location context")
            lines[str(start-1)] = read(refs[k][-1]["path"]).splitlines()[start-2]
    return refs
