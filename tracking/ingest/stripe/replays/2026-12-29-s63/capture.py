"""One-time custody checks for the read-only S63 export. No launcher is used."""
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CONTROL = HERE.parents[1] / "refresh-2026-12-29/S63"
RULES = ("rules/ingest.md", "rules/ingest-roles.md", "rules/psp/stripe.md")
sys.path.insert(0, str(ROOT / "scripts"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_bytes())


def encoded(data):
    return json.dumps(data, indent=2, ensure_ascii=False).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    return sha(path.read_bytes())


def pin(data):
    return sha(encoded(data) + b"\n")


def inputs():
    return {p.relative_to(CONTROL).as_posix(): digest(p)
            for p in sorted(CONTROL.rglob("*")) if p.is_file()}


def delivery(records, run=None):
    """Validate the original delivery of every correction, including reopens."""
    found = {}
    for k, r in records.items():
        for name, answer in r.items():
            downstream = name.endswith("/downstream.json")
            if not downstream and not (name.endswith("/reviewer/answer.json")
                                       and answer["verdict"] == "changes_requested"):
                continue
            phase, n = name.split("/")[:2]
            prefix = f"{phase}/{int(n)+1}/"
            role = prefix + ("reviewer/" if phase == "merge" else "worker/")
            call = r[role+"call.json"]
            if phase == "merge":
                parts = [encoded(answer), encoded(r[prefix+"correction.json"])]
            elif downstream:
                review = {f:v for f,v in answer.items() if f != "linked_current_evidence"}
                parts = [encoded(review).replace(b"\n", b"\n  ")]
            else:
                parts = [encoded(x) for x in answer["required_changes"]]
            if run:
                prompt = (run / k / role / "prompt.txt").read_bytes()
                check(sha(prompt) == call["prompt"] and all(x in prompt for x in parts), (k, name))
            found[k+"/"+name] = dict(prompt=call["prompt"], report=pin(answer), parts=[sha(x) for x in parts])
    return found


def state():
    return {s:digest(CONTROL.parent / s) for s in ("status.json", "checklist.json", "selection.csv",
                                                "authorization.json", "targeted-repair.json", "extra-review.json")}


def export(folder):
    from stripe_draft_preflight import verify_pair
    check(not (HERE/"control.json").exists(), "immutable export")
    manifest = read(CONTROL/"manifest.json")
    run = folder/"run"
    check(folder.name == "S63" and digest(folder/"stripe.json") == pin(manifest), "wrong run")
    source, queue = inputs(), state()
    check(all(digest(ROOT/f) == version for f,version in manifest["rules"].items()), "original rules")
    check(read(CONTROL.parent/"status.json")["completed"]["S63"] ==
          [j["id"] for j in manifest["jobs"]], "round status")
    plan = read(CONTROL/"close-plan.json")
    original, installed, catalogs = {}, {}, {}
    for f,d in plan.items():
        check(digest(ROOT/f) == digest(folder/"stage"/f) == d["after"], f)
        installed[f] = d["after"]
        if not f.startswith(("wiki/sources/", "wiki/concepts/")):
            catalogs[f] = (ROOT/f).read_text()
    def keep(f, version):
        path = folder/"baseline"/f
        if not version:
            check(not path.exists() and f not in original, f)
            return
        if not path.exists() and f not in plan:
            path = ROOT/f
        check(f.startswith("wiki/") and digest(path) == version, f)
        original[f] = path.read_text()
    for f,v in manifest["baselines"].items():
        keep(f,v)
    for f,d in plan.items():
        keep(f,d["before"])
    for v in read(CONTROL/"matches-all.json").values():
        for m in v["matches"]:
            for f,h in m["source_baselines"].items():
                keep(f,h)
    for v in read(CONTROL/"linked.json").values():
        for f,h in v["owners"].items():
            keep(f,h)
    for v in read(CONTROL/"disputes-prior.json").values():
        keep(v["owner"], v["owner_sha"])
    records = {p.stem:read(p) for p in sorted((CONTROL/"reviews").glob("*.json"))}
    prompts, handoffs, packets, blocks, actual = {}, {}, {}, {}, {}
    for p in sorted(run.glob("*/merge/*/packet.json")):
        k,_,n,_ = p.relative_to(run).parts
        packet = read(p)
        check(digest(p) == pin(packet) == records[k][f"merge/{n}/packet.json"]["packet_sha256"], p)
        packets[k+"/"+n] = packet
    for p in sorted(run.glob("*/*/*/*/call.json")):
        k,phase,n,role,_ = p.relative_to(run).parts
        name = f"{phase}/{n}/{role}/"
        call = records[k][name+"call.json"]
        prompt = p.with_name("prompt.txt").read_bytes()
        check(digest(p) == pin(call) and digest(p.with_name("answer.json")) == call["answer"]
              and sha(prompt) == call["prompt"], p)
        prompts[k+"/"+name] = pin(call)
        if phase != "source":
            continue
        key = k+"/"+n
        blocks[key] = (p.parents[1]/"shared.txt").read_text()
        if role == "reviewer":
            before,sep,body = prompt.rpartition(b"\nHANDOFF\n")
            check(before and sep and body, p)
            handoffs[key] = sha(sep+body)
            worker = (p.parents[1]/"worker/prompt.txt").read_text()
            paired = records[k][f"source/{n}/paired.json"][-1]
            check(verify_pair(blocks[key],blocks[key],worker,prompt.decode()) == paired["shared"]
                  and paired["worker"] == sha(worker.encode()) and paired["reviewer"] == call["prompt"], key)
        if k in ("S2980","S2718","S3009","S2730"):
            actual[key+"/"+role] = prompt.decode()
    check((len(prompts),len(handoffs),len(packets),len(blocks)) == (398,128,40,132),"export counts")
    snapshot = gzip.compress(encoded(dict(base=original, catalogs=catalogs, packets=packets,
        original_rules={f:(ROOT/f).read_text() for f in RULES}, blocks=blocks, actual=actual)), mtime=0)
    control = dict(inputs=source, queue=queue, installed=installed, snapshot=sha(snapshot),
                   prompts=prompts, handoffs=handoffs, delivery=delivery(records,run))
    check(source == inputs() and queue == state(), "unexpected control change")
    (HERE/"snapshot.json.gz").write_bytes(snapshot)
    (HERE/"control.json").write_bytes(encoded(control)+b"\n")
    print(len(source), len(prompts), len(packets), len(control["delivery"]), len(snapshot))


if __name__ == "__main__":
    export(Path(sys.argv[1]))
