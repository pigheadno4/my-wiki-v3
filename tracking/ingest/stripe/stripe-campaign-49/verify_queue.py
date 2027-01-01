"""Cross-check the approved S10–S49 manifest and current local evidence at queue close."""
from collections import Counter, defaultdict
import json

from verify import ROOT, STANDING, digest, load, parse_frontmatter, require, split_frontmatter

PINS = {
    "manifest_sha256": "manifest.json",
    "activation_sha256": "activation-validation.json",
    "routing_sha256": "routing.approved.json",
    "generation_manifest_sha256": "source-generation/manifest.json",
    "promotion_proposal_sha256": "source-generation/promotion.proposed.json",
    "promotion_results_sha256": "source-generation/promotion/results.json",
}


def identity(job):
    return tuple(job[k] for k in ("job_id", "queue_position", "canonical_url", "raw_path", "raw_sha256"))


def reconcile():
    ledger = load(STANDING / "progress.json")
    auth = load(STANDING / "authorization.json")
    manifest = load(STANDING / "manifest.proposed.json")
    require(ledger["authorization_sha256"] == digest(STANDING / "authorization.json")
            and auth["approved_manifest_sha256"] == digest(STANDING / "manifest.proposed.json")
            and auth["approved_workflow_sha256"] == digest(STANDING / "workflow.proposed.md"), "Approval")
    require(ledger["state"] == "completed" and ledger["unsettled_after_s09"] == 0
            and ledger["active_round"] is None and ledger["pause_checkpoint"]["next_round"] is None,
            "Queue status")
    rounds = ledger["rounds"]
    require([r["round_id"] for r in rounds] == auth["approved_round_ids"] ==
            [r["round_id"] for r in manifest["rounds"]] == [f"S{i}" for i in range(10, 50)], "Rounds")
    urls, positions, expected, totals = set(), [], {}, Counter()
    for checkpoint, batch in zip(rounds, manifest["rounds"]):
        name = batch["round_id"]
        folder = ROOT / checkpoint["campaign_path"]
        require(checkpoint["state"] == "round_closed" and checkpoint["open"] == 0, name)
        for field, path in PINS.items():
            require(digest(folder / path) == checkpoint[field], name + " " + path)
        routes = load(folder / PINS["routing_sha256"])["entries"]
        orders = load(folder / PINS["manifest_sha256"])["jobs"]
        entries = load(folder / PINS["promotion_proposal_sha256"])["entries"]
        result = load(folder / PINS["promotion_results_sha256"])
        require(list(map(identity, orders)) == list(map(identity, batch["jobs"])) ==
                list(map(identity, routes)), name + " identities")
        dispositions = Counter(row["approved_disposition"] for row in routes)
        approved = {entry["job_id"]: entry for entry in entries}
        require(len(routes) == batch["count"] == checkpoint["count"] == checkpoint["triaged"]
                and result["status"] == "PASS"
                and len(approved) == len(entries) == dispositions["source_required"] ==
                checkpoint["ingested"] == checkpoint["source_required"] == result["factual_attachments"]
                and dispositions["raw_reference"] == checkpoint["raw_references"] == result["raw_references"]
                and len(entries) + checkpoint["raw_references"] == len(routes), name + " counts")
        totals.update(dispositions)
        for row in routes:
            key, position, url, raw, sha = identity(row)
            filename = raw.removeprefix("raw/")
            require(raw.startswith("raw/") and filename not in expected and url not in urls
                    and digest(ROOT / raw) == sha, name + " raw " + raw)
            positions.append(position)
            urls.add(url)
            expected[filename] = []
            if row["approved_disposition"] == "source_required":
                entry = approved[key]
                require((entry["raw_sha256"], entry["raw_path"]) == (sha, raw)
                        and entry["target"] in result["paths"], name + " source " + key)
                expected[filename].append(entry["target"])
            else:
                require(key not in approved and row["approved_disposition"] == "raw_reference",
                        name + " reference " + key)
    require(positions == list(range(301, 4266)) and len(expected) == auth["approved_count"]
            == ledger["remaining_queue"] == 3965 and totals["source_required"] == ledger["ingested_after_s09"]
            and totals["raw_reference"] == ledger["raw_references_after_s09"], "Coverage")
    actual = defaultdict(list)
    for path in sorted((ROOT / "wiki/sources").rglob("*.md")):
        front = parse_frontmatter(split_frontmatter(path.read_text())[0] or "")
        if front.get("type") == "source":
            for filename in front.get("raw_files", []):
                if filename in expected:
                    actual[filename].append(str(path.relative_to(ROOT)))
    different = [key for key, owners in expected.items() if actual.get(key, []) != owners]
    require(not different, f"Unexpected live ownership for {len(different)} captures {different[:6]}")
    return dict(rounds=len(rounds), round_artifacts_verified=len(rounds)*len(PINS),
                positions=[positions[0], positions[-1]], unique_raw_files_checked=len(expected),
                unique_canonical_urls=len(urls), material_attachments=totals["source_required"],
                raw_references=totals["raw_reference"], ownership_mismatches=len(different),
                unsettled=ledger["unsettled_after_s09"], approved_manifest=auth["approved_manifest_sha256"],
                progress_sha256=digest(STANDING / "progress.json"))


if __name__ == "__main__":
    print(json.dumps(reconcile(), indent=2))
