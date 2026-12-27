"""Recover the exact historical inputs and reapply S46's approved changes in memory."""

from collections import defaultdict
import json
from pathlib import Path

from stripe_ingest_merge import NAV, digest, insert, require


def _baselines(root, plan, reverse):
    known = {p for p, v in plan["changes"].items() if v["before_sha256"]}
    require(known == reverse.keys(), "Mismatched historical file list")
    pages = {}
    for name, spans in reverse.items():
        lines = (root / name).read_text().splitlines(keepends=True)
        for start, stop, old in reversed(spans):
            lines[start:stop] = [old]
        text = "".join(lines)
        require(digest(text) == plan["changes"][name]["before_sha256"], "Baseline " + name)
        pages[name] = text
    return pages


def _catalogs(pages, plan, headings, new):
    company, index = "wiki/companies/stripe.md", "wiki/stripe-index.md"
    catalog = plan["catalog_updates"]
    require(len(new) == 51 and catalog["count"] == 2019 + len(new), "Catalog counts")

    def entry(path):
        title = pages[path].split("title: ", 1)[1].splitlines()[0].strip()
        if title.startswith('"'):
            title = json.loads(title)
        for prefix in ("Stripe — ", "Stripe: ", "Stripe Docs — "):
            title = title.removeprefix(prefix)
        return "- [[" + Path(path).stem + "]] — " + title

    rows = ["### Stripe documentation S46"]
    for path in new:
        name = Path(path).stem
        if name in headings:
            rows.extend(["", "#### " + headings[name], ""])
        rows.append(entry(path))
    pages[company] = pages[company].replace("source_count: 2019\n", "source_count: 2070\n", 1)
    for path, anchor in [(company, "## [2026-11-08] Stripe S01 documentation curation"),
                         (index, "## Concepts\n")]:
        extra = catalog["added_routes"][path]
        block = rows[:]
        if extra:
            block.extend(["", "#### Existing guides referenced in S46", ""])
            block.extend(entry(f) for f in extra)
        require(pages[path].count(anchor) == 1, "Catalog anchor")
        pages[path] = pages[path].replace(anchor, "\n".join(block) + "\n\n" + anchor, 1)
    for name, update in catalog["logs"].items():
        log = "## [2026-12-22] ingest | Stripe S46 documentation\n\n" + update
        pages[name] = pages[name].replace("\n## [", "\n" + log + "\n\n## [", 1)


def rebuild(root, plan, dependencies, reverse, headings, entries, attempts, changes, rejected):
    pages = _baselines(root, plan, reverse)
    baseline_count = len(pages)
    new, concepts = [], defaultdict(list)
    for order in entries:
        receipt = attempts[order["job_id"]]["receipt"]
        target = order["target"]
        require((target not in pages) == (order["action"] == "create"), "Owner " + target)
        if target not in pages:
            new.append(target)
        pages[target] = receipt["source_page"]
        suggestion, = receipt["suggestions"]["concepts"]
        require(suggestion["update_id"] == order["job_id"] and
                suggestion["target_path"] == order["concept"], "Shared contribution " + target)
        text = suggestion["proposed_markdown"]
        concepts[order["concept"], suggestion["anchor"]].append(text + ("\n" if "\n\n" in text else ""))

    for (name, heading), updates in concepts.items():
        pages[name] = insert(pages[name], heading, "\n".join(updates))
    for name, item in dependencies.items():
        if item.get("navigation"):
            nav = item["navigation"]
            require(not nav["updated"] and not nav["retained"], "Unexpected navigation repair")
            pages[name] = insert(pages[name], NAV, nav["block"])
        if item.get("shared_only"):
            pages[name] = insert(pages[name], item["heading"], item["warning"])
    _catalogs(pages, plan, headings, new)

    # First reconstruct the inputs of BOTH rejections. Only then apply corrections.
    for review in rejected.values():
        for name, pin in review["paths"].items():
            require(digest(pages[name]) == pin, "First merge drift " + name)
    before = {k: digest(v) for k, v in pages.items()}
    for change in changes:
        name = change["target"]
        require(digest(pages[name]) == change["before_correction"], "Correction input " + name)
        for old, new in change["replacements"]:
            require(pages[name].count(old) == 1, "Ambiguous edit " + name)
            pages[name] = pages[name].replace(old, new, 1)
    hashes = {k: digest(v) for k, v in pages.items()}
    require(hashes == {k: v["after_sha256"] for k, v in plan["changes"].items()}, "Rebuilt page drift")
    require({p for p in hashes if hashes[p] != before[p]} == {v["target"] for v in changes},
            "Unexpected correction set")
    return dict(prior_pages=baseline_count, factual=len(entries), concepts=len(concepts),
                verified_outputs=len(pages), repaired=len(changes), matched_rejected_plans=len(rejected))
