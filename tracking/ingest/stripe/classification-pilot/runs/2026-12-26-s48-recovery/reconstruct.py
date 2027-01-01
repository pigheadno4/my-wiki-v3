"""Restore only the required S48 baselines. All page assembly happens in memory."""
from collections import defaultdict
from contextlib import redirect_stdout
from importlib.util import module_from_spec, spec_from_file_location
from io import StringIO
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

from restore import digest, pin, undo, require, record_hash, insert, NAV, ROOT, load

HERE = Path(__file__).resolve().parent
CONTROL = HERE.parents[2] / "stripe-campaign-48"
GEN = CONTROL / "source-generation"
PROMOTION = GEN / "promotion"


def checkpoint(name, expected):
    """The shared log can have newer entries. Accept only the exact hash of its S48 tail."""
    text = (ROOT / name).read_text()
    if name == "wiki/log.md" and digest(text) != expected:
        heading = "## [2026-12-26] ingest | Stripe S48 documentation\n"
        require(text.startswith("# Wiki Log\n\n") and text.count(heading) == 1, "Ambiguous shared log")
        text = "# Wiki Log\n\n" + text[text.index(heading):]
    require(digest(text) == expected, "Checkpoint drift " + name)
    return text


def historical_verifier(spec):
    """Execute the unchanged S48 verifier with its original rules and comparison engine."""
    reverse = load(HERE / "before-edits.json")["rules"]
    require(load(CONTROL / "execution-authorization.json")["rule_pins"] == spec["original_rules"],
            "Unrecognized historical inputs")
    with TemporaryDirectory() as root:
        view = Path(root)
        for item in ("raw", "tracking"):
            (view / item).symlink_to(ROOT / item)
        (view / "wiki").mkdir()
        for item in (ROOT / "wiki").iterdir():
            if item.name != "log.md":
                (view / "wiki" / item.name).symlink_to(item)
        log = "wiki/log.md"
        (view / log).write_text(checkpoint(log, load(PROMOTION / "plan.json")["changes"][log]["after_sha256"]))
        for name, expected in spec["original_rules"].items():
            text = undo((ROOT / name).read_text(), reverse.get(name, []), expected)
            (view / name).parent.mkdir(parents=True, exist_ok=True)
            (view / name).write_text(text)
            require(pin(view / name) == expected, "Historical pin " + name)
        module = spec_from_file_location("checks48", view / "scripts/stripe_ingest_checks.py")
        original = module_from_spec(module)
        module.loader.exec_module(original)
        sys.path.insert(0, str(CONTROL))
        import coordination
        import verify

        require(Path(verify.__file__).parent == Path(coordination.__file__).parent == CONTROL, "Verifier path")
        saved = coordination.ReviewIndex, coordination.check_claims, coordination.ROOT, verify.ROOT
        try:
            coordination.ROOT = verify.ROOT = view
            coordination.ReviewIndex, coordination.check_claims = original.ReviewIndex, original.check_claims
            with redirect_stdout(StringIO()) as capture:
                verify.verify()
            return capture.getvalue().strip(), original.ReviewIndex
        finally:
            coordination.ReviewIndex, coordination.check_claims, coordination.ROOT, verify.ROOT = saved


def catalogs(pages, plan, spec):
    index, company = "wiki/stripe-index.md", "wiki/companies/stripe.md"
    data = plan["catalog_updates"]
    pages[company] = pages[company].replace("source_count: 2161\n", f"source_count: {data['count']}\n", 1)

    def entry(name):
        value = pages[name].split("title: ", 1)[1].splitlines()[0].strip()
        if value.startswith('"'):
            value = json.loads(value)
        for prefix in ("Stripe — ", "Stripe: ", "Stripe Docs — "):
            value = value.removeprefix(prefix)
        return f"- [[{Path(name).stem}]] — {value}"

    section = ["### Stripe documentation S48"]
    created = {e["job_id"]: e["target"] for e in load(GEN / "promotion.proposed.json")["entries"]
               if e["action"] == "create"}
    require(list(created) == data["sources"] and len(created) == 90, "Catalog order")
    grouped = defaultdict(list)
    heading = None
    for job, name in created.items():
        heading = spec["catalog_starts"].get(Path(name).stem, heading)
        grouped[heading].append(entry(name))
    for title, rows in grouped.items():
        section.extend(["", "#### " + title, "", *rows])
    for name, marker in [(index, "## Concepts\n"), (company, "## [2026-11-08] Stripe S01 documentation curation")]:
        block = section[:]
        if data["added_routes"][name]:
            block += ["", "#### Existing guides referenced in S48", ""]
            block.extend(entry(path) for path in data["added_routes"][name])
        addition = "\n".join(block) + "\n\n" + marker
        if name == index:
            addition += "\n" + "\n".join(spec["topics"]) + "\n"
        pages[name] = pages[name].replace(marker, addition, 1)
    for path, text in data["logs"].items():
        addition = "## [2026-12-26] ingest | Stripe S48 documentation\n\n" + text
        pages[path] = pages[path].replace("\n## [", "\n" + addition + "\n\n## [", 1)


def rebuild(spec, final, proposed_paths):
    started = perf_counter()
    reverse = load(HERE / "before-edits.json")
    plan = load(PROMOTION / "plan.json")
    first = load(PROMOTION / "first-plan.json")
    require(set(reverse["wiki"]) == {p for p, v in plan["changes"].items() if v["before_sha256"]},
            "Missing prior page")
    baselines = {p: undo(checkpoint(p, plan["changes"][p]["after_sha256"]), diff, plan["changes"][p]["before_sha256"])
                 for p, diff in reverse["wiki"].items()}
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
    return dict(first_plan=len(pages), final=len(approved), corrections=len(edits),
                page_hashes_sha256=record_hash(approved), rebuild_ms=round(elapsed*1000, 3))
