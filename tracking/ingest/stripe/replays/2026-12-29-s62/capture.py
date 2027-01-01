"""One-time export from S62. No private run directory is needed for replay."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTROL = HERE.parents[1] / "refresh-2026-12-29/S62"
RULES = ("rules/ingest.md", "rules/psp/stripe.md", "rules/ingest-roles.md")
sys.path.insert(0, str(ROOT / "scripts"))



def check(value, message):
    if not value:
        raise ValueError(str(message))


def read(path):
    return json.loads(path.read_bytes())


def encoded(value):
    return json.dumps(value, ensure_ascii=False, indent=2).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    return sha(path.read_bytes())


def pin(value):
    return sha(encoded(value) + b"\n")


def inputs():
    return {str(p.relative_to(CONTROL)): digest(p) for p in sorted(CONTROL.rglob("*")) if p.is_file()}


def delivery(reviews, run=None):
    result = {}
    for k, rec in reviews.items():
        for name, report in rec.items():
            downstream = name.endswith("/downstream.json")
            if not (downstream or name.endswith("/reviewer/answer.json")
                    and report["verdict"] == "changes_requested"):
                continue
            phase, attempt = name.split("/")[:2]
            target = f"{phase}/{int(attempt)+1}/"
            role = target + ("reviewer/" if phase == "merge" else "worker/")
            prompt = rec[role + "call.json"]["prompt"]
            if phase == "merge":
                parts = [encoded(report), encoded(rec[target + "correction.json"])]
            elif phase == "triage":
                parts = [encoded(report).replace(b"\n", b"\n  ")]
            elif downstream:
                parts = [encoded(report).replace(b"\n", b"\n  ")]
            else:
                parts = [encoded(t) for t in report["required_changes"]]
            if run:
                text = (run / k / role / "prompt.txt").read_bytes()
                check(sha(text) == prompt and all(p in text for p in parts), (k, name))
            result[k + "/" + name] = dict(report=pin(report), prompt=prompt, parts=[sha(p) for p in parts])
    return result


def export(folder):
    """One-time immutable capture. Validate the private artifacts before exporting."""
    manifest = read(CONTROL / "manifest.json")
    check(folder.name == "S62" and pin(manifest) == digest(folder / "stripe.json"), "wrong run")
    control = inputs()
    plan = read(CONTROL / "close-plan.json")
    base, installed = {}, {}
    for name, stamp in manifest["rules"].items():
        check(digest(ROOT / name) == stamp, "export before changing " + name)
    originals = {name: (ROOT / name).read_text() for name in RULES}
    for path, stamps in plan.items():
        old, staged = folder / "baseline" / path, folder / "stage" / path
        check((digest(old) if old.is_file() else None) == stamps["before"], path)
        check(digest(staged) == digest(ROOT / path) == stamps["after"], path)
        installed[path] = stamps["after"]

    def keep(path, version):
        f = folder / "baseline" / path
        if version is None:
            check(not f.exists() and path not in base, path)
            return
        # Only resolve unchanged comparison pages from the checkout by exact digest.
        if not f.exists() and path not in plan:
            f = ROOT / path
        check(digest(f) == version and path.startswith("wiki/"), path)
        base[path] = f.read_text()

    for path, value in manifest["baselines"].items():
        keep(path, value)
    for group in read(CONTROL / "matches-all.json").values():
        for x in group["matches"]:
            for path, version in x["source_baselines"].items():
                keep(path, version)
    index = "wiki/stripe-index.md"
    keep(index, plan[index]["before"])
    reviews = {p.stem: read(p) for p in sorted((CONTROL / "reviews").glob("*.json"))}
    run = folder / "run"
    packets, handoffs, prompts, supplements = {}, {}, {}, {}
    for f in sorted(run.glob("*/merge/*/packet.json")):
        k, _, n, _ = f.relative_to(run).parts
        packet = read(f)
        check(digest(f) == pin(packet) == reviews[k][f"merge/{n}/packet.json"]["packet_sha256"], f)
        packets[k+"/"+n] = packet
    for f in sorted(run.glob("*/*/*/*/call.json")):
        k, phase, n, role, _ = f.relative_to(run).parts
        rel = f"{phase}/{n}/{role}/"
        call = reviews[k][rel + "call.json"]
        prompt = f.with_name("prompt.txt").read_bytes()
        check(pin(call) == digest(f) and digest(f.with_name("answer.json")) == call["answer"]
              and sha(prompt) == call["prompt"], f)
        prompts[k + "/" + rel] = pin(call)
        if phase == "source" and role == "reviewer":
            prefix, sep, block = prompt.rpartition(b"\nHANDOFF\n")
            check(prefix and sep and block, f)
            handoffs[k+"/"+n] = sha(sep + block)
        if phase == "source" and any(reviews[k].get(f"source/{i}/downstream.json", {}).get(
                "linked_current_evidence") for i in range(1, int(n))):
            supplements[k+"/"+n+"/"+role] = prompt.decode()
    check((len(prompts), len(handoffs), len(packets), len(supplements)) == (400, 95, 28, 8), "archive counts")
    snapshot = gzip.compress(encoded(dict(base=base, original_rules=originals,
                                         packets=packets, supplements=supplements)), mtime=0)
    other = {}
    for side in read(CONTROL / "linked.json").values():
        for name, stamp in side["owners"].items():
            f = folder / "baseline" / name
            check(digest(f) == stamp, name)
            if name not in base:
                other[name] = f.read_text()
    extra = gzip.compress(encoded(other), mtime=0)
    info = dict(inputs=control, installed=installed, snapshot=sha(snapshot), prompts=prompts,
                handoffs=handoffs, delivery=delivery(reviews, run))
    check(inputs() == control, "changed inputs")
    for name, data in (("linked-before.json.gz", extra), ("snapshot.json.gz", snapshot), ("control.json", encoded(info) + b"\n")):
        target = HERE / name
        if target.exists():
            check(target.read_bytes() == data, "frozen " + name)
        else:
            target.write_bytes(data)
    print(len(control), "control files,", len(prompts), "prompts,", len(installed), "installed files verified")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
