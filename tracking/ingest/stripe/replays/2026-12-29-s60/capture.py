"""One-time export from the retained S60 run. Replay itself needs no temporary files."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTROL = HERE.parents[1] / "refresh-2026-12-29/S60"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(file):
    return sha(file.read_bytes())


def read(file):
    return json.loads(file.read_bytes())


def check(test, message):
    if not test:
        raise ValueError(str(message))


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2).encode()


def export(run):
    check(run.name == "S60" and digest(run / "stripe.json") == digest(CONTROL / "manifest.json"), "wrong round")
    control = {str(p.relative_to(CONTROL)): digest(p) for p in sorted(CONTROL.rglob("*")) if p.is_file()}
    plan = read(CONTROL / "close-plan.json")
    base = {}
    for filename, pin in plan.items():
        before, after = run / "baseline" / filename, run / "stage" / filename
        check((digest(before) if before.exists() else None) == pin["before"] and digest(after) == pin["after"], filename)
        if filename.startswith("wiki/concepts/"):
            base[filename] = before.read_text() if before.exists() else ""
        elif not filename.startswith("wiki/sources/"):
            base[filename] = after.read_text()
    # Contributor chapters are already in the receipts. Preserve only the material
    # missing from those receipts. Later sessions have changed the shared pages.
    blob = gzip.compress(encoded(base), mtime=0)
    check(len(base) == 36, "incomplete control")
    packets, calls, handoffs = {}, {}, {}
    for file in sorted((run / "run").glob("*/merge/*/packet.json")):
        rel = file.relative_to(run / "run")
        k = rel.parts[0]
        body = read(file)
        record = read(CONTROL / "reviews" / (k + ".json"))[str(rel.relative_to(k))]
        check(digest(file) == record["packet_sha256"], rel)
        for name in ("contributors", "outputs"):
            check(body[name] == record[name], rel)
        check({j: sha(encoded(v)) for j, v in body["proof"].items()} == record["evidence"], rel)
        for page, change in record["changes"].items():
            check(sha(body["changes"][page]["context"].encode()) == change["after"], rel)
            check(all(body["changes"][page][t] == v for t, v in change.items()), rel)
        packets[str(rel)] = digest(file)
    for file in sorted((run / "run").glob("*/*/*/*/call.json")):
        rel = file.relative_to(run / "run")
        k = rel.parts[0]
        call = read(file)
        check(call == read(CONTROL / "reviews" / (k + ".json"))[str(rel.relative_to(k))], rel)
        check(digest(file.parent / "prompt.txt") == call["prompt"], rel)
        check(digest(file.parent / "answer.json") == call["answer"], rel)
        calls[str(rel)] = digest(file)
        if call["phase"] == "source" and call["role"] == "reviewer":
            key = f"{k}/{call['attempt']}"
            prompt = (file.parent / "prompt.txt").read_bytes()
            prefix, sep, body = prompt.rpartition(b"\nHANDOFF\n")
            check(prefix and sep and body, key)
            handoffs[key] = dict(prefix=sha(prefix), suffix=sha(sep+body), prompt=sha(prompt))
    check(len(handoffs) == 139, "incomplete handoff record")
    check(len(calls) == 332 and len(packets) == 51, "incomplete retained run")
    rules = read(CONTROL / "manifest.json")["rules"]
    for name, value in rules.items():
        check(digest(ROOT / name) == value, "export before updating " + name)
    # Preserve the old provider order even when future live rules change.
    original = (ROOT / "rules/psp/stripe.md").read_bytes()
    initial_scan = read(run / "initial-stage-scan.json")
    initial_approvals = {path.stem: read(path) for path in sorted((CONTROL / "reviews").glob("*.json"))}
    for page in ("wiki/stripe-index.md", "wiki/companies/stripe.md"):
        original_page = base[page]
        for k, row in initial_approvals.items():
            if "source/before-merge-approval.json" in row:
                old = row["source/before-merge-approval.json"]["body"]["caption"].strip()
                new = row["source/approved.json"]["body"]["caption"].strip()
                if new != old:
                    check(original_page.count(new)==1, k)
                    original_page = original_page.replace(new, old)
        if page.endswith("index.md"):
            check(sha(original_page.encode()) == initial_scan["index_sha256"], page)
    check(digest(run/"initial-stage-check.json") == control["stage-check.json"], "routing drift")
    info = dict(inputs=control, handoffs=handoffs, initial_scan=initial_scan, snapshot_sha256=sha(blob), verified_prompts=len(calls),
                prompt_records=sha(encoded(calls)), verified_packets=len(packets),
                original_packets=sha(encoded(packets)), original_order=sha(original))
    for name, data in (("snapshot.json.gz", blob), ("control.json", encoded(info) + b"\n"),
                       ("stripe-before.md.gz", gzip.compress(original, mtime=0))):
        path = HERE / name
        if path.exists():
            check(path.read_bytes() == data, "refuse to overwrite frozen evidence " + name)
        else:
            path.write_bytes(data)
    print(len(control), "control files,", len(calls), "model records,", len(packets), "complete packets verified")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
