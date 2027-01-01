"""Verify prompt bytes once in the retained run. Keep only the correspondence digests."""
from pathlib import Path
import sys
from capture import check, read, encoded, digest, sha, CONTROL, HERE


def delivery(run=None):
    out = {}
    for f in sorted((CONTROL/"reviews").glob("*.json")):
        k, rec = f.stem, read(f)
        for name, v in rec.items():
            rerouted = name.endswith("/downstream.json")
            if not (rerouted or name.endswith("/reviewer/answer.json") and v["verdict"] == "changes_requested"):
                continue
            phase, old = name.split("/")[:2]
            role = "worker" if phase == "source" else "reviewer"
            target = f"{phase}/{int(old)+1}/{role}/"
            prompt = rec[target + "call.json"]["prompt"]
            stamp = v["review_sha"] if rerouted else rec[name.replace("answer.json","call.json")]["answer"]
            parts = [encoded(v)] if rerouted or phase == "merge" else [encoded(t) for t in v["required_changes"]]
            if phase == "merge":
                parts.append(encoded(rec[f"{phase}/{int(old)+1}/correction.json"]))
            if run:
                actual = run/"run"/k/target/"prompt.txt"
                check(digest(actual) == prompt and all(p in actual.read_bytes() for p in parts), (k,name))
            out[k+"/"+name] = dict(report=stamp, next_prompt=prompt, verified_parts=[sha(p) for p in parts])
    check(len(out)==58, "52 returns and six source reopenings")
    return out


if __name__ == "__main__":
    result = delivery(Path(sys.argv[1]))
    f = HERE/"delivery.json"
    if f.exists():
        check(read(f)==result, "historical correspondence drift")
    else:
        f.write_bytes(encoded(result)+b"\n")
    print(len(result), "verified prompt handoffs")

