"""One-time export from the retained S58 run. Replay itself needs no temporary files."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTROL = HERE.parents[1] / "refresh-2026-12-29/S58"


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
    check(run.name == "S58" and digest(run / "stripe.json") == digest(CONTROL / "manifest.json"), "wrong round")
    control = {str(p.relative_to(CONTROL)): digest(p) for p in sorted(CONTROL.rglob("*")) if p.is_file()}
    plan = read(CONTROL / "close-plan.json")
    base = {}
    for filename, pin in plan.items():
        before, after = run / "baseline" / filename, run / "stage" / filename
        check(digest(before) == pin["before"] and digest(after) == pin["after"], filename)
        if filename.startswith("wiki/concepts/"):
            base[filename] = before.read_text()
        elif not filename.startswith("wiki/sources/"):
            base[filename] = after.read_text()
    # Contributor chapters are already in the receipts. Preserve only the material
    # missing from those receipts. Later sessions have changed the shared pages.
    blob = gzip.compress(encoded(base), mtime=0)
    check(len(base) == 38, "incomplete control")
    packets, calls = {}, {}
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
    check(len(calls) == 276 and len(packets) == 42, "incomplete retained run")
    # Keep times for each batch even for text later superseded.
    # Retain the edit times for each batch, including overwritten values.
    times = {}
    for n in (1, 2):
        changes = read(run / f"merge-{n}-topics.json")
        for f in sorted((run / "run").glob(f"*/merge/{n}/follow-up.json")):
            key = f.parents[2].name
            record = read(CONTROL / "reviews" / (key + ".json"))[f"merge/{n}/follow-up.json"]
            check(record == read(f), f)
            values = {}
            for name in record["updated"]:
                entry = changes[name]
                context = read(f.parents[1] / str(n + 1) / "packet.json")["changes"][entry["topic"]]["context"]
                check(entry["new"] in context and entry["old"] in base[entry["topic"]], name)
                values[name] = entry["prepared"]
            times[f"{key}/{n}"] = values
    check(len(times) == 9, "missing edit times")
    info = dict(inputs=control, snapshot_sha256=sha(blob), prepared=times,
                verified_prompts=len(calls), prompt_records=sha(encoded(calls)),
                verified_packets=len(packets), original_packets=sha(encoded(packets)))
    validations = {}
    for n, name in [(1, "validate-3.log"), (2, "before-3.log")]:
        log = run / name
        check(log.read_text().splitlines()[-1] == "pre-merge checks passed", log)
        validations[str(n)] = dict(log=name, sha256=digest(log), mtime=log.stat().st_mtime)
    for name, data in (("snapshot.json.gz", blob), ("control.json", encoded(info) + b"\n"),
                       ("validation-times.json", encoded(validations) + b"\n")):
        path = HERE / name
        if path.exists():
            check(path.read_bytes() == data, "refuse to overwrite frozen evidence " + name)
        else:
            path.write_bytes(data)
    print(len(control), "control files,", len(calls), "model records,", len(packets), "complete packets verified")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
