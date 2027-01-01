"""S47 coordinator evidence. Rebuild the comparisons from approved inputs only."""
from pathlib import Path
from hashlib import sha256
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GEN = HERE / "source-generation"
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_coordinator import ConflictIndex, record_hash, routing_allowance
from stripe_ingest_merge import require


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


# These are questions, not assertions. Keep the topic boundaries visible to the reviewer.
# Indices refer to the frozen S47 manifest. No navigation-only item contributes evidence.
FOCUS = [
    ("Readers", "Check reader model, regional availability, setup versus reference and preview scope.",
     [2, 4, 5, 6, 7, 8, 13]),
    ("Test environments", "Separate payment simulations, sandboxes and test mode from Terminal test flows.",
     [12, 17, 18, 19]),
    ("Account eligibility", "Separate direct users, connected accounts, v1 and v2. Compare country and access limits.",
     [23, 29, 30, 31, 42, 45, 47, 50, 79, 91]),
    ("Fund ownership", "Compare own-account transfers, third-party payments and mixed-version support.",
     [65, 73, 74, 80, 81, 83, 85, 86]),
    ("Timing", "Separate estimates from guarantees. Check cutoffs, return windows, bank, rail and version.",
     [65, 67, 68, 72, 75, 83, 84, 87]),
    ("Balances", "Check currencies, balance availability, eligibility, stablecoins and direct versus platform scope.",
     [23, 24, 37, 51, 94, 98, 99]),
    ("Platform programs", "Check which version, account and bank govern responsibilities, complaints and disclosures.",
     [34, 40, 60, 62, 64, 82, 89, 90]),
]


class Preparation:
    def __init__(self):
        rules = load(HERE / "execution-authorization.json")["rule_pins"]
        require(all(sha(ROOT / k) == d for k, d in rules.items()), "Rule drift")
        self.index = ConflictIndex(record_hash(rules))
        self.inputs = {j["job_id"]: j for j in load(GEN / "manifest.json")["jobs"]}
        self.order = [j["job_id"] for j in load(HERE / "manifest.json")["jobs"]]
        self.reviewed = {}

    def add(self, job, attempt):
        order = self.inputs[job]
        raw = (ROOT / order["raw_path"]).read_bytes().decode()
        self.index.add(order, attempt, raw)
        body = attempt["worker"]["result"]
        self.reviewed[job] = dict(job=job, target=order["target"], concept=order["concept"],
                                  raw_sha256=order["raw_sha256"], url=order["canonical_url"],
                                  baseline=order["target_sha256"], concept_sha256=order["concept_sha256"],
                                  receipt_sha256=record_hash(attempt["receipt"]),
                                  review_sha256=record_hash(attempt["reviewer"]["result"]),
                                  summary=body["summary"], details=body["details"],
                                  quotes=attempt["grounding"])

    def snapshot(self):
        items = {k: self.reviewed[k] for k in self.inputs if k in self.reviewed}
        review = []
        for name, question, indices in FOCUS:
            keys = [self.order[i] for i in indices if self.order[i] in items]
            if len(keys) > 1:
                version = record_hash([self.index.rules_hash, question, [items[k] for k in keys]])
                review.append(dict(subject=name, question=question, jobs=keys, dependency=version))
        return dict(rules=self.index.rules_hash, inputs=items,
                    candidates=self.index.candidates(), scope_checks=review)


def review_groups(snapshot):
    groups = {}
    for candidate in snapshot["candidates"]:
        keys = list(dict.fromkeys(e["job"] for e in candidate["evidence"]))
        groups[candidate["dependency"]] = dict(subject=candidate["subject"],
            question="Reconcile the captured " + candidate["kind"] + " claims, preserving both if unresolved.",
            jobs=keys, evidence=candidate["evidence"])
    for extra in snapshot["scope_checks"]:
        groups[extra["dependency"]] = extra
    return groups


def verify_inputs():
    saved = load(GEN / "conflict-preparation.json")
    rebuilt = Preparation()
    times = saved["timing"]
    require(set(times) == set(rebuilt.inputs), "Missing preparation")
    for key in rebuilt.inputs:
        history = load(GEN / "attempts" / (key + ".json"))
        a = history["attempts"][str(history["accepted"])]
        rebuilt.add(key, a)
        require(times[key]["at"] >= a["reviewer"]["call"]["end"] and
                times[key]["receipt"] == record_hash(a["receipt"]), "Invalid preparation order " + key)
    require(record_hash(saved["snapshot"]) == record_hash(rebuilt.snapshot()), "Comparison drift")
    return review_groups(saved["snapshot"])


def check_dispatch(events):
    prepares = {}
    for event in events:
        op = event["op"]
        if op not in ("comparison_admit", "comparison_ready", "comparison_completed"):
            continue
        k = (event["job"], event["review"])
        detail = prepares.setdefault(k, {})
        require(op not in detail, "Repeated comparison " + str(k))
        detail[op] = event
        if op == "comparison_admit":
            params = {p: event[p] for p in ("limit", "active", "reviewing", "unfinished", "queued",
                                            "audit_slots", "hold")}
            require(event["position"] <= event["allowance"] == routing_allowance(**params) and
                    event["limit"] in (8, 10), "Slot reservation " + str(k))
    for (job, kind), record in prepares.items():
        d = load(HERE / kind / (job + ".json"))
        ready, start, end = [record["comparison_" + op] for op in ("ready", "admit", "completed")]
        first = d.get("prior_review", d)
        if first is not d:
            correction = next(e for e in events if e["op"] == "coverage_recheck_ready" and e["job"] == job)
            closed = next(e for e in events if e["op"] == "coverage_recheck_completed" and e["job"] == job)
            require(correction["prior"] == record_hash(first) and correction["receipt"] == first["triage_sha256"]
                    and end["time"] <= correction["time"] <= d["call"]["start"] <= d["call"]["end"]
                    <= closed["time"] and closed["verdict"] == d["verdict"] == "approved"
                    and closed["time"] <= min(e["time"] for e in events if e["op"] == "routing_approved"),
                    "Unverified recheck " + job)
        require(ready["approved"] <= ready["time"] <= start["time"] <= first["call"]["start"]
                <= first["call"]["end"] <= end["time"] and first["verdict"] == end["verdict"] and d["verdict"] == "approved"
                and ready["raw"] == d["raw_sha256"] and ready["receipt"] == d["triage_sha256"]
                and ready["target"] == d.get("owner", d.get("approved_target")),
                "Unbound routing decision " + job)
    expected = {(f.stem, name) for name in ("overlaps", "coverage") for f in (HERE / name).glob("*.json")}
    require(set(prepares) == expected, "Routing log incomplete")
    times = [record["comparison_ready"]["approved"] for record in sorted(prepares.values(),
             key=lambda r: r["comparison_admit"]["time"])]
    require(times == sorted(times), "Routing queue order")
    freeze = min(e["time"] for e in events if e["op"] == "routing_approved")
    require(all(item["comparison_completed"]["time"] <= freeze for item in prepares.values()),
            "Review after routing freeze")
    require(max(e["time"] for e in events if e["op"] == "triage_audit_end") <= freeze <=
            min(e["time"] for e in events if e["op"] == "sources_begin"), "Premature drafting")
    return len(prepares)
