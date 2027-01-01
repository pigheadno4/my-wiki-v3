"""Rebuild the reviewed S49 checkpoint with its historical rules, without editing it."""
from collections import defaultdict
from importlib.util import spec_from_file_location, module_from_spec
import json
from pathlib import Path
import runpy
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

from detect import CONTROL, GEN, HERE, PROMOTION, ROOT, load, pin, record_hash, require
from stripe_ingest_merge import NAV, digest, insert

PRIOR = HERE.with_name("2026-12-26-s48-recovery")


def verify_controls(spec):
    for folder in (CONTROL, CONTROL.parent / "remaining-ingestion", ROOT / "wiki",
                   *(CONTROL.with_name(f"stripe-campaign-{i}") for i in (46, 47, 48)),
                   PRIOR, PRIOR.with_name("2026-12-26-s47-completeness"),
                   PRIOR.with_name("2026-12-26-s46-coordinator")):
        files = {str(p.relative_to(folder)): pin(p) for p in sorted(folder.rglob("*")) if p.is_file()}
        require(dict(files=len(files), sha256=record_hash(files)) == spec[folder.name],
                "Changed control " + folder.name)
    require(spec["original_rules"] == load(CONTROL / "execution-authorization.json")["rule_pins"]
            and set(spec["original_rules"]) == set(spec["updated_rules"])
            and all(pin(ROOT / f) == v for f, v in spec["updated_rules"].items()), "Rule drift")
    for name, key in (("before-edits.json", "edits"), ("detection.json", "detection"),
                      ("detect.py", "detector"), ("validation.json", "validation")):
        require(pin(HERE / name) == spec[key + "_sha256"], "Modified " + name)
    checks = load(HERE / "validation.json")
    require(checks["registry_failures"] == load(PROMOTION / "results.json")["tests"]["unchanged_registry_failures"]
            and all(pin(ROOT / f) == expected for f, expected in checks["test_files"].items()), "Test drift")
    ledger = CONTROL.parent / "remaining-ingestion/progress.json"
    require(pin(ledger) == spec["progress_sha256"] == load(CONTROL / "queue-closure.json")["progress_sha256"]
            and load(ledger)["state"] == "completed", "Campaign checkpoint changed")


def prior_text(name, spans, expected):
    lines = (ROOT / name).read_text().splitlines(keepends=True)
    for start, end, old in reversed(spans):
        lines[start:end] = [old]
    result = "".join(lines)
    require(digest(result) == expected, "Baseline mismatch " + name)
    return result


def historical_checks(spec):
    """Run the unmodified verifier against a private view of its exact rule versions."""
    edits = load(HERE / "before-edits.json")["rules"]
    with TemporaryDirectory() as folder:
        view = Path(folder)
        for name, expected in spec["original_rules"].items():
            path = view / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(prior_text(name, edits.get(name, []), expected))
            require(pin(path) == expected, name)
        # Mirror the verifier's relative paths. The campaign files themselves stay read-only.
        for parent, child in ((ROOT, "tracking"), (ROOT / "tracking", "ingest"),
                              (ROOT / "tracking/ingest", "stripe"), (CONTROL.parent, CONTROL.name)):
            target = view / parent.relative_to(ROOT)
            (target / child).mkdir()
            for path in parent.iterdir():
                if parent == ROOT and path.name not in ("raw", "wiki"):
                    continue
                if path.name != child:
                    (target / path.name).symlink_to(path)
        campaign = view / CONTROL.relative_to(ROOT)
        for path in CONTROL.iterdir():
            if path.suffix == ".py":
                (campaign / path.name).write_bytes(path.read_bytes())
            else:
                (campaign / path.name).symlink_to(path)
        verified = subprocess.run([sys.executable, "-B", str(campaign / "verify.py")],
                                  cwd=view, check=True, stdout=subprocess.PIPE, text=True)
        module = spec_from_file_location("original49", view / "scripts/stripe_ingest_checks.py")
        original = module_from_spec(module)
        module.loader.exec_module(original)
        return verified.stdout.strip(), original.check_claims


def regressions():
    """Re-evaluate earlier issue sets from saved submissions using the current checks."""
    replay = runpy.run_path(str(PRIOR / "replay.py"))
    assess = runpy.run_path(str(PRIOR / "assess.py"))
    frozen, index, arrivals, handoffs = replay["detect"]()
    graded, _ = assess["grade"](frozen, index, arrivals, handoffs)
    require(len(graded["matched"]) == 2, "NetSuite regression")
    return dict(s48_merge=len(graded["matched"]), s48_handoffs=len(handoffs),
                **assess["historical"](replay["previous"]))


def catalogs(pages, spec, plan):
    data = plan["catalog_updates"]
    company, index = "wiki/companies/stripe.md", "wiki/stripe-index.md"
    pages[company] = pages[company].replace("source_count: 2251\n", f"source_count: {data['count']}\n", 1)
    require(not data["directory"] and not any(data["added_routes"].values()), "Extra catalog routes")
    sections = ["### Stripe documentation S49"]
    entries = load(GEN / "promotion.proposed.json")["entries"]
    require([e["job_id"] for e in entries] == data["sources"], "Source order")
    for entry in entries:
        path = entry["target"]
        slug = Path(path).stem
        if slug in spec["catalog_starts"]:
            sections.extend(["", "#### " + spec["catalog_starts"][slug], ""])
        title = pages[path].split("title: ", 1)[1].splitlines()[0].strip()
        if title.startswith('"'):
            title = json.loads(title)
        title = title.removeprefix("Stripe — ").removeprefix("Stripe: ").removeprefix("Stripe Docs — ")
        sections.append(f"- [[{slug}]] — {title}")
    for name, marker in [(index, "## Concepts\n"), (company, "## [2026-11-08] Stripe S01 documentation curation")]:
        text = "\n".join(sections) + "\n\n" + marker
        if name == index:
            text += "\n" + "\n".join(spec["topics"]) + "\n"
        pages[name] = pages[name].replace(marker, text, 1)
    for name, body in data["logs"].items():
        stamp = "## [2026-12-26] ingest | Stripe S49 documentation\n\n" + body
        pages[name] = pages[name].replace("\n## [", "\n" + stamp + "\n\n## [", 1)


def reconstruct(spec):
    started = perf_counter()
    plan = load(PROMOTION / "plan.json")
    edits = load(HERE / "before-edits.json")["wiki"]
    require(set(edits) == {p for p, v in plan["changes"].items() if v["before_sha256"]}, "Baselines")
    pages = {p: prior_text(p, spans, plan["changes"][p]["before_sha256"]) for p, spans in edits.items()}
    pages.update(load(GEN / "concept-seeds.json"))
    concepts = defaultdict(list)
    for entry in load(GEN / "promotion.proposed.json")["entries"]:
        saved = load(GEN / "attempts" / (entry["job_id"] + ".json"))
        accepted = saved["attempts"][str(saved["accepted"])]
        receipt = accepted["receipt"]
        require(accepted["reviewer"]["result"]["verdict"] == "approved" and
                record_hash(receipt) == entry["receipt_sha256"] and entry["action"] == "create",
                "Changed approved source")
        pages[entry["target"]] = receipt["source_page"]
        change, = receipt["suggestions"]["concepts"]
        line = change["proposed_markdown"]
        concepts[change["target_path"], change["anchor"]].append(line + ("\n" if "\n\n" in line else ""))
    for (name, anchor), lines in concepts.items():
        pages[name] = insert(pages[name], anchor, "\n".join(lines))
    for name, row in load(PROMOTION / "dependencies.json").items():
        if row.get("navigation"):
            pages[name] = insert(pages[name], NAV, row["navigation"]["block"])
    catalogs(pages, spec, plan)
    hashes = {p: info["after_sha256"] for p, info in plan["changes"].items()}
    require(len(hashes) == len(pages) == 78 and all(name in hashes and digest(body) == hashes[name]
            == pin(ROOT / name) for name, body in pages.items()), "Final page drift " +
            str([p for p, body in pages.items() if digest(body) != hashes.get(p)]))
    return dict(pages=len(hashes), prior_pages=len(edits), hash_set=record_hash(hashes),
                elapsed_ms=round(1000 * (perf_counter()-started), 3))
