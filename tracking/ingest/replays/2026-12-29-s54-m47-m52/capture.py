"""Freeze the otherwise temporary portion of the paused replay. Run once, offline."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROUNDS = ("S54", "M47", "M48", "M49", "M50", "M51", "M52")


def folder(rid):
    provider = "stripe" if rid.startswith("S") else "metronome"
    return Path("tracking/ingest", provider, "refresh-2026-12-29", rid)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return json.loads(path.read_bytes())


def check(ok, context):
    if not ok:
        raise ValueError(context)


def freeze(src):
    check((src / "HOLD").read_text().startswith("User requested pause."), "pause")
    old, pinned, pending = {}, {}, {}
    for rid in ROUNDS:
        d = folder(rid)
        order = read(d / "manifest.json")
        work = src if rid == "M47" else src / ("next" if rid == "M48" else rid)
        for rel, sha in order["baselines"].items():
            if sha and rel.startswith(("wiki/sources/", "wiki/concepts/")):
                data = (work / "baseline" / rel).read_bytes()
                check(digest(data) == sha, rel)
                old[sha] = data.decode()
        for path in [d / "manifest.json", d / "dispatch-contract.md",
                     d.parent / "selection.csv", d.parent / "authorization.json"]:
            pinned[str(path)] = digest(path.read_bytes())
        if rid != "M48":
            for path in [d / name for name in ("approvals.json", "validation.json",
                                                "provenance.json", "events.jsonl",
                                                "answers.md", "timing.json")] + list(
                    (d / "reviews").glob("*.json")) + list((d / "held").glob("*.*")):
                pinned[str(path)] = digest(path.read_bytes())
            if rid == "M50":
                scope = d / "installation-scope.json"
                pinned[str(scope)] = digest(scope.read_bytes())
            continue
        for job in order["jobs"]:
            root = work / "run" / job["id"]
            records = {}
            for f in sorted(root.rglob("*.json")):
                data = read(f)
                if f.name == "call.json":
                    check(data["prompt"] == digest((f.parent / "prompt.txt").read_bytes())
                          and data["answer"] == digest((f.parent / "answer.json").read_bytes()), f)
                records[f.relative_to(root).as_posix()] = data
            pending[job["id"]] = records
        events = [e for e in map(json.loads, (work / "events.jsonl").read_text().splitlines())
                  if e["job"] in pending]
    check(len(pending) == 8 and sum(e["op"] == "result" for e in events) == 74, "M48 checkpoint")
    body = dict(baselines=old, M48=pending, events=events)
    # Preserve object order to replay the original UTF-8 JSON digests.
    compressed = gzip.compress(json.dumps(body, ensure_ascii=False).encode(), mtime=0)
    lock = dict(archive=digest(compressed), metadata=pinned,
                contents="Pre-round sources and topics by digest, eight paused M48 handoffs and events")
    with (HERE / "paused.json.gz").open("xb") as stream:
        stream.write(compressed)
    with (HERE / "inputs.json").open("x") as stream:
        json.dump(lock, stream, indent=2, sort_keys=True)
        stream.write("\n")


if __name__ == "__main__":
    freeze(Path(sys.argv[1]))
