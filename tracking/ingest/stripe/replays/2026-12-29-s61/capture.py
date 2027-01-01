"""One-time export from S61. No private run directory is needed for replay."""
import gzip
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTROL = HERE.parents[1] / "refresh-2026-12-29/S61"
RULE = "rules/psp/stripe.md"
sys.path.insert(0, str(ROOT / "scripts"))
import stripe_routing_evidence as routing  # noqa: E402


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
                parts = [encoded(report)]
            else:
                parts = [encoded(t) for t in report["required_changes"]]
            if run:
                text = (run / k / role / "prompt.txt").read_bytes()
                check(sha(text) == prompt and all(p in text for p in parts), (k, name))
            result[k + "/" + name] = dict(report=pin(report), prompt=prompt, parts=[sha(p) for p in parts])
    return result


def export(folder):
    manifest = read(CONTROL / "manifest.json")
    check(folder.name == "S61" and pin(manifest) == digest(folder / "stripe.json"), "wrong run")
    original = (ROOT / RULE).read_bytes()
    for path, stamp in manifest["rules"].items():
        check(digest(ROOT / path) == stamp, "export before changing " + path)
    control = inputs()
    plan = read(CONTROL / "close-plan.json")
    base, installed = {}, {}
    for path, stamps in plan.items():
        old, staged = folder / "baseline" / path, folder / "stage" / path
        check((digest(old) if old.is_file() else None) == stamps["before"], path)
        check(digest(staged) == digest(ROOT / path) == stamps["after"], path)
        installed[path] = stamps["after"]
        if path.startswith(("wiki/concepts/", "wiki/sources/")) and old.is_file():
            base[path] = old.read_text()
    # Only allow pre-installation pages. New targets are absent even though now on disk.
    before = (folder / "baseline/wiki/stripe-index.md").read_text()
    check(sha(before.encode()) == plan["wiki/stripe-index.md"]["before"], "catalog baseline")

    def lookup(path):
        if path in plan:
            return base.get(path)
        if path.startswith("wiki/sources/"):
            check("[[" + Path(path).stem in before, "unknown prior owner " + path)
            base[path] = (ROOT / path).read_text()
            return base[path]
        check(path.startswith("raw/stripe-"), path)
        return (ROOT / path).read_text()

    eligible = read(CONTROL / "classification-plan.json")["review_first"]
    prepared = {}
    for j in manifest["jobs"]:
        cp = j["concept_path"]
        pkt = routing.prepare(j, j["id"] in eligible, lookup(cp) or "", manifest["baselines"][cp], lookup)
        if pkt:
            prepared[j["id"]] = pin(pkt)
    # No labels, decisions or saved corrections were used above.
    reviews = {p.stem: read(p) for p in sorted((CONTROL / "reviews").glob("*.json"))}
    packets, handoffs, prompts = {}, {}, {}
    run = folder / "run"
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
    check(len(prompts) == 405 and len(handoffs) == 129 and len(packets) == 68, "retained run")
    snapshot = gzip.compress(encoded(dict(base=base, packets=packets)), mtime=0)
    info = dict(inputs=control, installed=installed, snapshot=sha(snapshot), prompts=prompts,
                handoffs=handoffs, delivery=delivery(reviews, run), routing=prepared)
    check(inputs() == control, "changed inputs")
    for name, data in (("snapshot.json.gz", snapshot), ("stripe-before.md.gz", gzip.compress(original, mtime=0)),
                       ("control.json", encoded(info) + b"\n")):
        path = HERE / name
        if path.exists():
            check(path.read_bytes() == data, "refuse to change frozen evidence " + name)
        else:
            path.write_bytes(data)
    print(len(control), "control files,", len(prompts), "prompts,", len(installed), "installed files verified")


if __name__ == "__main__":
    export(Path(sys.argv[1]))
