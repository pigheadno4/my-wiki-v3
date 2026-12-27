"""S49 coordinator evidence. Rebuild the comparisons from approved inputs only."""
from pathlib import Path
from hashlib import sha256
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GEN = HERE / "source-generation"
sys.path.insert(0, str(ROOT / "scripts"))
from stripe_ingest_coordinator import record_hash, routing_allowance
from stripe_ingest_checks import ReviewIndex, check_claims
from stripe_ingest_merge import require


def load(path):
    return json.loads(path.read_bytes())


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


# These are questions, not assertions. Keep the topic boundaries visible to the reviewer.
# Indices refer to the frozen S49 manifest. No navigation-only item contributes evidence.
FOCUS = [
    ('Retail and tax plugins', 'Separate Oracle Xstore, WooCommerce Tax, Shopify Tax and PrestaShop. Check roles, testing and availability per product.', [0, 1, 2, 3, 4, 22, 38, 39, 40]),
    ('Shopify', 'Keep the Tax app and subscription migration separate. Check discounts, account connections and authorization for each.', [22, 23]),
    ('Salesforce Billing', 'Which package and base app are required? Check Billing Extension, Stripe Billing Flows Extension and Salesforce Billing configuration separately.', [6, 7, 8, 9, 10, 30, 34, 35, 36]),
    ('Commerce Cloud', 'Distinguish installation and test environments, payment flow and supported operations in the component and user guides.', [11, 12, 13, 14, 15]),
    ('Order Management', 'Check status, transaction direction, test data and installation prerequisites. Distinguish Salesforce B2C Commerce and Order Management.', [11, 16, 17, 18, 19, 20]),
    ('Salesforce Platform', 'Verify the account model, event configuration and any preview access. Keep code examples specific to their versions.', [27, 28, 29, 30, 32, 33]),
    ('Shopware', 'Check merchant settings, payment lifecycles and refund direction, including version limitations.', [24, 25, 26]),
    ('Verification', 'Distinguish a business from its platform and connected accounts. Do not turn qualification for a benefit into a guarantee.', [41, 42]),
    ('Webhooks', 'Compare versioning, thin event migration, snapshot delivery, duplicate handling and rollout behavior across the guides.', [44, 45, 46, 47, 49]),
    ('Workbench', 'Keep delivery debugging, API health, event destinations and Shell behavior separate. Check history windows and scope.', [48, 49, 50, 51, 52, 53, 64]),
    ('Workflows', 'Distinguish starting a workflow from scheduling and processing a loop. Check limits, failure handling, deactivation and conditions for Slack.', [54, 55, 56, 57, 58, 59, 60, 37]),
    ('Workload identities', 'Check service access, provider-specific identity conditions and token lifetimes separately for AWS and Google Cloud.', [61, 62, 63]),
]


class Preparation:
    def __init__(self):
        rules = load(HERE / "execution-authorization.json")["rule_pins"]
        require(all(sha(ROOT / k) == d for k, d in rules.items()), "Rule drift")
        self.index = ReviewIndex(record_hash(rules))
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

    def withdraw(self, job):
        self.index.invalidate(job)
        self.reviewed.pop(job, None)
        return self.snapshot()

    def snapshot(self):
        items = {k: self.reviewed[k] for k in self.inputs if k in self.reviewed}
        review = []
        for name, question, indices in FOCUS:
            keys = [self.order[i] for i in indices if self.order[i] in items]
            if len(keys) > 1:
                version = record_hash([self.index.rules_hash, question, [items[k] for k in keys]])
                review.append(dict(subject=name, question=question, jobs=keys, dependency=version))
        return dict(rules=self.index.rules_hash, inputs=items,
                    candidates=self.index.candidates(), proposals=self.index.proposals(), scope_checks=review)


def review_groups(snapshot):
    groups = {}
    hints = {p["dependency"]: p for p in snapshot["proposals"]}
    for candidate in snapshot["candidates"]:
        keys = list(dict.fromkeys(e["job"] for e in candidate["evidence"]))
        groups[candidate["dependency"]] = dict(subject=candidate["subject"],
            question="Reconcile the captured " + candidate["kind"] + " claims, preserving both if unresolved.",
            jobs=keys, evidence=candidate["evidence"], private_proposal=hints.get(candidate["dependency"]))
    require(set(hints) <= set(groups), "Stale proposal")
    for extra in snapshot["scope_checks"]:
        groups[extra["dependency"]] = extra
    return groups


def verify_inputs():
    saved = load(GEN / "conflict-preparation.json")
    rebuilt = Preparation()
    times = saved["timing"]
    current = None
    require(set(times) == set(rebuilt.inputs), "Missing preparation")
    for key in rebuilt.inputs:
        history = load(GEN / "attempts" / (key + ".json"))
        a = history["attempts"][str(history["accepted"])]
        rebuilt.add(key, a)
        current = rebuilt.snapshot()
        require(times[key]["at"] >= a["reviewer"]["call"]["end"] and
                times[key]["receipt"] == record_hash(a["receipt"]), "Invalid preparation order " + key)
    require(record_hash(saved["snapshot"]) == record_hash(current), "Comparison drift")
    supplemental = supplementary_review(current)
    require(load(GEN / "supplementary-comparisons.json") == supplemental, "Supplement drift")
    return review_groups(saved["snapshot"]) | supplemental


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

def verify_handoffs(events):
    orders = {j["job_id"]: j for j in load(HERE / "manifest.json")["jobs"]}
    checks = [e for e in events if e["op"] == "claim_check"]
    index = {(e["kind"], e["job"], str(e["attempt"])): e for e in checks}
    require(len(index) == len(checks), "Repeated handoff")
    tally = {}
    for phase, store in (("triage", HERE), ("source", GEN)):
        count = leads = 0
        for f in (store / "attempts").glob("*.json"):
            job = f.stem
            raw = (ROOT / orders[job]["raw_path"]).read_bytes().decode()
            for n, a in load(f)["attempts"].items():
                if "worker" not in a:
                    require("reviewer" not in a, "Missing worker")
                    continue
                w = a["worker"]
                x = load(HERE / "claim-checks" / phase / job / (n + ".json"))
                expected = check_claims(orders[job], raw, w["result"])
                require(all(x[k] == v for k, v in expected.items()) and x["attempt"] == int(n)
                        and x["rule_sha256"] == sha(ROOT / "scripts/stripe_ingest_checks.py"),
                        "Unbound claim check " + job)
                event = index.pop((phase, job, n))
                require(w["call"]["end"] <= x["at"] == event["time"] and
                        event["findings"] == len(x["findings"]), "Handoff timing " + job)
                if "reviewer" in a:
                    r = a["reviewer"]
                    require(x["at"] <= r["call"]["start"] and r["result"]["review_scope"] == "full",
                            "Premature review " + job)
                    if x["findings"]:
                        require(r["result"].get("reason") or r["result"]["required_changes"],
                                "No disposition " + job)
                count += 1
                leads += len(x["findings"])
        tally[phase] = dict(checks=count, findings=leads)
    require(not index and len(checks) == len(list((HERE / "claim-checks").glob("*/*/*.json"))),
            "Unmatched handoff")
    return tally

def supplementary_review(snapshot):
    """Preserve specific version and example conflicts outside the broad pattern set."""
    order = load(HERE / "manifest.json")["jobs"]
    inputs = snapshot["inputs"]
    groups = {}

    def passages(path, pin, indices):
        raw = ROOT / path
        require(sha(raw) == pin, "Stale passage " + path)
        lines = raw.read_text().splitlines()
        return dict(raw=path, sha256=pin, capture=lines[1],
                    lines=[dict(line=i, text=lines[i - 1]) for i in indices])

    def add(subject, question, parts, earlier=()):
        jobs = [order[i]["job_id"] for i, _ in parts]
        evidence = list(earlier)
        for i, indices in parts:
            j = order[i]
            item = inputs[j["job_id"]]
            require(item["raw_sha256"] == j["raw_sha256"], "Evidence drift")
            excerpt = passages(j["raw_path"], item["raw_sha256"], indices)
            evidence.append(dict(**excerpt, job=j["job_id"], target=item["target"], concept=item["concept"],
                                 receipt=item["receipt_sha256"], review=item["review_sha256"]))
        data = dict(subject=subject, question=question, jobs=jobs, evidence=evidence)
        groups[record_hash([snapshot["rules"], data])] = data

    if all(order[i]["job_id"] in inputs for i in (44, 45, 46, 47)):
        add("Delivery and API version",
            "Differentiate endpoint version, fetching current state and retrieving an event. "
            "Keep old and new endpoint responses separate during cutover.",
            [(44, [166, 241]), (45, [19, 41, 77, 85]), (46, [257]), (47, [9, 11, 17, 43])])
    if all(order[i]["job_id"] in inputs for i in (6, 27, 34)):
        add("Package prerequisites",
            "Keep the Salesforce Billing Extension and Billing Flows Extension distinct. "
            "Do not transfer an Accounts v2 access condition to the entire app.",
            [(6, [5, 7]), (27, [9, 11]), (34, [5, 7])])
    return groups


def verify_transport(events):
    """Require a single pinned retry after each failed call, with no leaked or overlapping orders."""
    require(not any(e["op"] == "cleanup_hold" for e in events), "Unresolved cleanup")
    attempts, stopped, pending, released = {}, {}, {}, {}
    live, limit, peak = {}, 10, 0
    recovery, retries, backoff = [], [], []
    for e in sorted(events, key=lambda t: t["time"]):
        op = e["op"]
        if op == "backoff":
            require(e["slots"] == 8, "Unexpected fallback")
            limit = 8
            backoff.append(e["time"])
        if op == "restored":
            require(not live and not stopped and not pending and limit == 8, "Restore with work active")
            limit = 10
        if op == "transport_retry":
            k = e["order_sha256"]
            first = stopped.pop(k)
            require(limit == 8 and first["order"] in released and
                    first["prompt_sha256"] == e["prompt_sha256"] and
                    first["time"] <= backoff[-1] <= e["time"] and
                    released[first["order"]] <= e["time"], "Retry before release")
            pending[k] = first
        if op == "dispatch":
            k = e["order_sha256"]
            pair = e["kind"], e["job"]
            order = e["order"]
            require(order not in attempts and pair not in live and len(live) < limit, "Overlapping admission")
            if k in pending:
                first = pending.pop(k)
                require(e["deadline"] == 390 and order == first["order"] + "-connection-2"
                        and all(e[key] == first[key] for key in ("kind", "job", "effort", "model", "prompt_sha256")),
                        "Retry changed")
                retries.append(k)
            else:
                require(e["deadline"] in (100, 180) and not order.endswith("-connection-2"), "Unpinned retry")
            attempts[order] = live[pair] = e
            peak = max(peak, len(live))
        if op in ("returned", "timeout", "call_error"):
            start = live.pop((e["kind"], e["job"]))
            if op != "returned":
                k = start["order_sha256"]
                require(k not in stopped and k not in retries, "Transport retries exhausted")
                stopped[k] = start
            if op == "timeout":
                r = e["recovery"]
                require(r["reaped"] and r["group_gone"] and r["deadline"] == start["deadline"]
                        and r["elapsed"] >= r["stopped"] and
                        start["order_sha256"] == e["order_sha256"] and start["prompt_sha256"] == e["prompt_sha256"],
                        "Incomplete timeout recovery")
                recovery.append(dict(order=start["order"], deadline=r["deadline"], reason=r["reason"],
                                     elapsed=r["elapsed"], cleanup=r["cleanup"], reap_verified=True))
        if op == "lease_release":
            require(e["order"] in attempts and e["order"] not in released, "Lease record")
            released[e["order"]] = e["time"]
    require(not stopped and not live and not pending and len(set(retries)) == len(retries)
            and released.keys() == attempts.keys(), "Unsettled dispatch")
    return dict(attempts=len(attempts), releases=len(released), peak=peak, retries=len(retries),
                timeouts=recovery, backoff_transitions=len(backoff), active_at_close=0)
