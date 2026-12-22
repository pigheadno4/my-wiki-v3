"""Deterministic routing and validation for the ten designated Stripe snapshots."""
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

MANIFEST_HASH = "9d47c939a7aac47376b95034d76957f66e4a3a4943eb562cc860d32adaae9149"


def scope(manifest):
    if sha256(manifest.read_bytes()).hexdigest() != MANIFEST_HASH:
        raise ValueError("Pilot manifest drift")
    groups = json.loads(manifest.read_bytes())["rounds"]
    refs = {}
    for group in groups:
        for item in group["captures"]:
            url = urlsplit(item["canonical_url"])
            if url.path.startswith("/api/"):
                if (url.scheme, url.netloc) != ("https", "docs.stripe.com"):
                    raise ValueError(item["canonical_url"])
                if group["round"] not in ("S10", "S12"):
                    raise ValueError(group["round"])
                refs[item["job_id"]] = dict(item, group=group["round"])
    if len(refs) != 10 or len({r["canonical_url"] for r in refs.values()}) != 10:
        raise ValueError("Expected ten distinct REST references")
    return refs


def entry(root, item):
    data = (root / item["raw_path"]).read_bytes()
    if sha256(data).hexdigest() != item["raw_sha256"]:
        raise ValueError("Capture hash mismatch")
    text = data.decode()
    lines = text.splitlines()
    url = item["canonical_url"]
    if lines[0] != f"<!-- Source URL: {url} -->":
        raise ValueError("Capture identity mismatch")
    date = re.fullmatch(r"<!-- Fetched: (\d{4}-\d{2}-\d{2}) -->", lines[1])
    if not date:
        raise ValueError("Missing capture date")
    headings = [{"line": n, "heading": line.lstrip("# ")}
                for n, line in enumerate(lines, 1) if re.match(r"^#{1,6} ", line)]
    path = urlsplit(url).path.split("/")
    return {
        "job_id": item["job_id"], "group": item["group"], "canonical_url": url,
        "raw_path": item["raw_path"], "raw_sha256": item["raw_sha256"],
        "date": date[1], "title": headings[0]["heading"], "headings": headings,
        "family": path[2], "operation": path[-1],
        "version_examples": sorted(set(re.findall(r"Stripe-Version: ([\w.-]+)", text))),
        "review_flag": path[-1] if path[-1] in ("delete", "capture") else None,
        "mode": "raw_only", "disposition": "raw_reference", "needs_summary": False,
    }


def audit(run, refs):
    """Fail if the exact captures, provider copies, index or no-dispatch rule drift."""
    def get(path):
        return json.loads((run / path).read_bytes())

    entries = get("api-index.json")
    if set(entries) != set(refs):
        raise ValueError("Incomplete raw index")
    for key, item in refs.items():
        actual = entry(run / item["group"], item)
        if actual != entries[key] or actual != get(f"tasks/{key}/triage.json"):
            raise ValueError(f"Invalid raw-only decision for {key}")
        if (run / "tasks" / key / "approved.json").exists():
            raise ValueError(f"Unexpected candidate for {key}")
    for group in {r["group"] for r in refs.values()}:
        base = run / group
        pins = get(f"{group}/pins.json")
        expected = {p: d for p, d in pins.items() if p.startswith("wiki/")}
        found = {str(p.relative_to(base)): sha256(p.read_bytes()).hexdigest()
                 for p in (base / "wiki").rglob("*.md")}
        if found != expected:
            raise ValueError(f"Wiki changed in the raw-only round {group}")
    for line in (run / "events.jsonl").read_text().splitlines():
        e = json.loads(line)
        if e.get("op") == "dispatch" and e.get("job") in refs:
            raise ValueError("Unexpected model dispatch")
        if e.get("op") == "source_order" and set(e["jobs"]) & refs.keys():
            raise ValueError("Unexpected source job")
    return {"references": len(refs), "model_jobs": 0, "wiki_edits": 0, "status": "PASS"}


if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    references = scope(root / "manifest.proposed.json")
    print(json.dumps({k: entry(root.parents[3], item) for k, item in references.items()},
                     ensure_ascii=False, indent=2))
