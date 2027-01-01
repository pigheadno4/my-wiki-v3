"""Reproduce historical pages in memory from approved receipts and pinned baselines."""
from collections import defaultdict
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
PREVIOUS = HERE.with_name("2026-12-26-s46-coordinator")
CONTROL = HERE.parents[2] / "stripe-campaign-47"
OLD = CONTROL.with_name("stripe-campaign-46")
GEN = CONTROL / "source-generation"
PROMOTION = GEN / "promotion"
sys.path[:0] = [str(ROOT / "scripts"), str(PREVIOUS), str(CONTROL)]
from stripe_ingest_merge import NAV, digest, insert, require
from stripe_ingest_coordinator import record_hash
from rebuild import rebuild as rebuild46


def load(path):
    return json.loads(path.read_bytes())


def pin(path):
    return sha256(path.read_bytes()).hexdigest()


def snapshot(folder):
    tree = dict(sorted((p.relative_to(ROOT).as_posix(), pin(p)) for p in folder.rglob("*") if p.is_file()))
    return {"files": len(tree), "sha256": record_hash(tree)}


def verify_pins():
    spec = load(HERE / "manifest.json")
    for key, folder in (("S47", CONTROL), ("S46", OLD), ("S46_pilot", PREVIOUS)):
        require(snapshot(folder) == spec[key], key + " control drift")
    require(pin(CONTROL.parent / "remaining-ingestion/progress.json") == spec["progress_sha256"],
            "Campaign has moved from the S47 checkpoint")
    require(pin(HERE / "before-edits.json") == spec["baselines_sha256"], "Changed reverse spans")
    return spec


def checkpoint(name, expected):
    """The shared log can have newer entries. Accept only the exact hash of its S47 tail."""
    text = (ROOT / name).read_text()
    if name == "wiki/log.md" and digest(text) != expected:
        heading = "## [2026-12-26] ingest | Stripe S47 documentation\n"
        require(text.startswith("# Wiki Log\n\n") and text.count(heading) == 1, "Ambiguous shared log")
        text = "# Wiki Log\n\n" + text[text.index(heading):]
    require(digest(text) == expected, "Checkpoint drift " + name)
    return text


def historical_verifier():
    """Use the exact prior rules in a private view. Leave the campaign verifier and pins intact."""
    import coordination
    import verify

    insertions = {
        "rules/ingest.md": [("### First-pass completeness", "### Parallel source drafting"),
                            ("### Prepare provisional warnings", "Validation is layered")],
        "rules/ingest-roles.md": [("## First-pass checks for participating rounds", "## Worker")],
        "rules/psp/stripe.md": [("### Stripe completeness and provisional warnings", "## Known `url_fixups`")],
    }
    with TemporaryDirectory() as folder:
        private = Path(folder)
        for item in ("raw", "tracking", "scripts", "CLAUDE.md"):
            (private / item).symlink_to(ROOT / item)
        (private / "wiki").mkdir()
        for item in (ROOT / "wiki").iterdir():
            if item.name != "log.md":
                (private / "wiki" / item.name).symlink_to(item)
        log = "wiki/log.md"
        (private / log).write_text(checkpoint(log, load(PROMOTION / "plan.json")["changes"][log]["after_sha256"]))
        for filename, blocks in insertions.items():
            text = (ROOT / filename).read_text()
            for start, end in blocks:
                i = text.index(start)
                text = text[:i] + text[text.index(end, i):]
            (private / filename).parent.mkdir(exist_ok=True, parents=True)
            (private / filename).write_text(text)
        for name, expected in load(CONTROL / "execution-authorization.json")["rule_pins"].items():
            require(pin(private / name) == expected, "Historical hash mismatch " + name)
        original = verify.ROOT, coordination.ROOT
        try:
            verify.ROOT = coordination.ROOT = private
            with redirect_stdout(StringIO()) as check:
                verify.verify()
            return check.getvalue().strip()
        finally:
            verify.ROOT, coordination.ROOT = original


def undo(text, spans, expected):
    lines = text.splitlines(keepends=True)
    for start, stop, prior in reversed(spans):
        lines[start:stop] = [prior]
    result = "".join(lines)
    require(digest(result) == expected, "Historical baseline mismatch")
    return result


def rejections(audit):
    return {g["target"]: old for g in audit["groups"] for old in g["prior_reviews"]
            if old["verdict"] == "changes_requested"}


def previous_pages(baselines, earlier_log, attempts):
    """Five S46 paths changed subsequently. Restore those exact versions before the older rebuild."""
    merge = OLD / "source-generation/promotion"
    plan = load(merge / "plan.json")
    changes = [load(p) for p in sorted((merge / "reconciled").glob("*.json"))]
    rejected = rejections(load(merge / "independent-merge-audit.json"))
    entries = load(merge.parent / "promotion.proposed.json")["entries"]
    require(all(record_hash(attempts[r["job_id"]]["receipt"]) == r["receipt_sha256"]
                for r in entries), "S46 contribution drift")
    with TemporaryDirectory() as folder:
        view = Path(folder)
        for name, record in plan["changes"].items():
            approved = record["after_sha256"]
            page = baselines.get(name)
            if page is None:
                page = (ROOT / name).read_text()
            if name == "wiki/log.md":
                page = undo(page, earlier_log, approved)
            require(digest(page) == approved, "S46 input drift " + name)
            (view / name).parent.mkdir(exist_ok=True, parents=True)
            (view / name).write_text(page)
        return rebuild46(view, plan, load(merge / "dependencies.json"),
                         load(PREVIOUS / "before-edits.json"), load(PREVIOUS / "manifest.json")["control_headings"],
                         entries, attempts, changes, rejected)


def catalogs(pages, plan, spec):
    index, company = "wiki/stripe-index.md", "wiki/companies/stripe.md"
    data = plan["catalog_updates"]
    anchor = load(CONTROL / "preflight/index-anchor.json")
    require(pages[index].count(anchor["old"]) == 1, "Index repair")
    pages[index] = pages[index].replace(anchor["old"], anchor["new"])
    require(digest(pages[index]) == anchor["preview_scan_index_sha256"], "Repaired index drift")
    pages[company] = pages[company].replace("source_count: 2070\n", f"source_count: {data['count']}\n", 1)

    def entry(name):
        value = pages[name].split("title: ", 1)[1].splitlines()[0].strip()
        if value.startswith('"'):
            value = json.loads(value)
        for prefix in ("Stripe — ", "Stripe: ", "Stripe Docs — "):
            value = value.removeprefix(prefix)
        return f"- [[{Path(name).stem}]] — {value}"

    section = ["### Stripe documentation S47"]
    created = {e["job_id"]: e["target"] for e in load(GEN / "promotion.proposed.json")["entries"]
               if e["action"] == "create"}
    require(list(created) == data["sources"] and len(created) == 91, "Catalog order")
    grouped = defaultdict(list)
    heading = None
    for job, name in created.items():
        heading = spec["headings"].get(Path(name).stem, spec["catalog_groups"].get(job, heading))
        grouped[heading].append(entry(name))
    for title, rows in grouped.items():
        section.extend(["", "#### " + title, "", *rows])
    for name, marker in [(index, "## Concepts\n"), (company, "## [2026-11-08] Stripe S01 documentation curation")]:
        block = section[:]
        if data["added_routes"][name]:
            block += ["", "#### Existing guides referenced in S47", ""]
            block.extend(entry(path) for path in data["added_routes"][name])
        addition = "\n".join(block) + "\n\n" + marker
        if name == index:
            addition += "\n" + "\n".join(spec["topics"]) + "\n"
        pages[name] = pages[name].replace(marker, addition, 1)
    for path, text in data["logs"].items():
        addition = "## [2026-12-26] ingest | Stripe S47 documentation\n\n" + text
        pages[path] = pages[path].replace("\n## [", "\n" + addition + "\n\n## [", 1)


def rebuild(spec, final, old, proposed_paths):
    started = perf_counter()
    reverse = load(HERE / "before-edits.json")
    plan = load(PROMOTION / "plan.json")
    first = load(PROMOTION / "first-plan.json")
    require(set(reverse["before_s47"]) == {p for p, v in plan["changes"].items() if v["before_sha256"]},
            "Missing prior page")
    baselines = {p: undo(checkpoint(p, plan["changes"][p]["after_sha256"]), diff, plan["changes"][p]["before_sha256"])
                 for p, diff in reverse["before_s47"].items()}
    pages = baselines | load(GEN / "concept-seeds.json")
    concepts = defaultdict(list)
    for order in load(GEN / "promotion.proposed.json")["entries"]:
        receipt = final[order["job_id"]]["receipt"]
        require(record_hash(receipt) == order["receipt_sha256"], "Changed approval")
        pages[order["target"]] = receipt["source_page"]
        update, = receipt["suggestions"]["concepts"]
        text = update["proposed_markdown"]
        concepts[update["target_path"], update["anchor"]].append(text + ("\n" if "\n\n" in text else ""))
    for (path, heading), rows in concepts.items():
        pages[path] = insert(pages[path], heading, "\n".join(rows))
    for path, row in load(PROMOTION / "first-dependencies.json").items():
        if row.get("navigation"):
            pages[path] = insert(pages[path], NAV, row["navigation"]["block"])
        if row.get("shared_only"):
            pages[path] = insert(pages[path], row["heading"], row["warning"])
    catalogs(pages, plan, spec)
    require(set(first["changes"]) == set(pages), "First plan scope")
    for p, text in pages.items():
        require(digest(text) == first["changes"][p]["after_sha256"], "Pre-warning mismatch " + p)
    # Only previously approved edits can be used for the reconstruction.
    edits = [load(p) for p in sorted((PROMOTION / "reconciled").glob("*.json"))]
    require({e["target"] for e in edits} == proposed_paths, "Wrong warning targets")
    for edit in edits:
        name = edit["target"]
        require(digest(pages[name]) == edit["before_correction"], "Correction input")
        for row in edit["contributors"]:
            receipt = final[row["job_id"]]["receipt"]
            require(record_hash(receipt) == row["receipt_sha256"] and
                    receipt["raw_sha256"] == row["raw_sha256"], "Wrong contributor")
        replacements = edit.get("replacements")
        if not replacements:
            replacements = [("\n## Related\n", "\n" + edit["warning"] + "\n\n## Related\n")]
        for before, after in replacements:
            require(pages[name].count(before) == 1, "Ambiguous placement")
            pages[name] = pages[name].replace(before, after, 1)
    approved = {p: r["after_sha256"] for p, r in plan["changes"].items()}
    require({p: digest(t) for p, t in pages.items()} == approved == {
        p: digest(checkpoint(p, approved[p])) for p in pages}, "Final page drift")
    elapsed = perf_counter() - started
    older = previous_pages(baselines, reverse["earlier_log"], old)
    return dict(S47=dict(first_plan=len(pages), final=len(approved), corrections=len(edits)),
                S46=older, S47_rebuild_ms=round(elapsed*1000, 3))
