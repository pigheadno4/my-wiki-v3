"""Freeze the first classification pass using only the original worker answers and raw."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
CONTROL = HERE.parents[2] / "stripe-campaign-49"
GEN = CONTROL / "source-generation"
PROMOTION = GEN / "promotion"
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_checks import check_claims
from stripe_ingest_coordinator import record_hash
from stripe_ingest_merge import require


def load(path):
    return json.loads(path.read_bytes())


def pin(path):
    return sha256(path.read_bytes()).hexdigest()


def worker_result(worker):
    value = worker["result"]
    require(record_hash(value) == worker["call"]["answer_sha256"], "Worker answer drift")
    return value


def first_inputs():
    # S49 archives each order's history in one file. Project only submission 1,
    # with no reviewer, accepted-attempt index, correction or audit data.
    for order in load(CONTROL / "manifest.json")["jobs"]:
        path = CONTROL / "attempts" / (order["job_id"] + ".json")
        worker = load(path)["attempts"]["1"]["worker"]
        yield order, (ROOT / order["raw_path"]).read_bytes().decode(), worker_result(worker)


def detect():
    rows = [check_claims(*row) for row in first_inputs()]
    require(len(rows) == len({r["job"] for r in rows}) == 65 and
            all(r["stage"] == "classification" for r in rows), "Incomplete original submissions")
    return dict(attempt=1, examined=len(rows), checks_sha256=record_hash(rows),
                checker_sha256=pin(ROOT / "scripts/stripe_ingest_checks.py"),
                counts=dict(Counter(f["kind"] for row in rows for f in row["findings"])),
                signals=[r for r in rows if r["findings"]])


if __name__ == "__main__":
    print(json.dumps(detect(), indent=2, ensure_ascii=False))
