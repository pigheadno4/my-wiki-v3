"""Match scanners to C75 only after both scans. A retained decision is not an early flag."""
from collections import Counter
import hashlib
import json
from pathlib import Path


# Strict labels for this change, including multiple fields and all secondary routes.
# Other items still require their original review, return and correction trail.
EXPECTED = {
    ("sources", "adyen-2028/1", 2): [("batch_availability", "caption", "platforms", 2028)],
    ("sources", "adyen-2098/1", 1): [
        ("destination_product", "caption", target, 2098)
        for target in ("netsuite", "salesforce-commerce-cloud", "cegid-retail-y2")],
    ("sources", "adyen-2192/1", 3): [
        ("close_object", f, "pos-store-management", 2192) for f in ("current", "caption")],
    ("sources", "adyen-2192/3", 1): [("data_retention", "answer_1", None, 2192)],
    ("merges", "adyen-cegid-retail-y2/1", 3): [("release_locator", "caption", "cegid-retail-y2", 2098)],
    ("merges", "adyen-magento2/1", 1): [("request_object", "caption", "magento2", 2076)],
    ("merges", "adyen-terminal-api/1", 4): [("start_actor", "caption", "terminal-api", 2267)],
    ("merges", "adyen-terminal-api/1", 5): [("tip_sequence", "caption", "terminal-api", 2325)],
}
# Existing checks raise a relevant question on a subset of these items. Each also
# needs another field or another operation. They receive no full-item credit.
PARTIAL = {
    ("sources", "adyen-1996/1", 1): ("method_credential", "current"),
    ("sources", "adyen-1997/1", 1): ("method_credential", "current"),
    ("sources", "adyen-2191/1", 1): ("data_retention", "answer_1"),
}


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()


def match(hit, label, data):
    rule, field, topic, owner = label
    k = f"adyen-{owner}"
    if (hit["field"], hit["rule"]) != (field, rule) or not hit["question"]:
        return False
    if topic and (hit.get("target") != f"wiki/concepts/adyen-{topic}.md"
                  or hit.get("owner") != data.jobs[k]["source_target"]):
        return False
    return 0 < hit["current_line"] <= len(data.pairs[k][0].splitlines())


def credits(hits, labels, data):
    return bool(labels) and all(any(match(hit, label, data) for hit in hits) for label in labels)


def score(campaign, data, reviews, final, control, updated):
    records = read(campaign / "review-findings.json")
    ledger = Counter((x["phase"], x["job"], x["attempt"], x["action"], x["decision"])
                     for x in records if x["phase"] in ("source", "merge"))
    rows, extras, result, used = [], [], {}, set()
    for phase in ("sources", "merges"):
        source = phase == "sources"
        root = campaign / ("attempts" if source else "merge-review")
        filename = "reviewer/answer.json" if source else "answer.json"
        counts = Counter()
        owners = set()
        for key, review in reviews[phase].items():
            owner, seq = key.split("/")
            done = final[owner]
            if review["verdict"] == "approved":
                continue
            assert review["verdict"] == "changes_requested" and review["required_changes"]
            successor = owner + "/" + str(int(seq)+1)
            assert reviews[phase][done]["verdict"] == "approved" and int(done.split("/")[1]) > int(seq)
            assert successor in reviews[phase]
            # Verify the entire return arrived in the next correction, in original order.
            if source:
                feedback = (root / key / "feedback.txt").read_text()
                assert json.JSONDecoder().raw_decode(feedback)[0] == review
                before, after = [data.drafts[s][0] for s in (key, successor)]
                changed = [f for f in before if before[f] != after[f]]
            else:
                feedback = read(root / successor / "proposal.json")["reason"]
                assert json.JSONDecoder().raw_decode(feedback)[0] == review["required_changes"]
                before, after = [data.merges[s][4] for s in (key, successor)]
                changed = ["combined page"] if before != after else []
            assert changed
            counts["reports"] += 1
            owners.add(owner)
            flags = {"before": [], "after": []}
            for number, action in enumerate(review["required_changes"], 1):
                tag = phase, key, number
                labels = EXPECTED.get(tag, [])
                partial = PARTIAL.get(tag)
                counts["items"] += 1
                closing = sha(root / done / filename)
                entry = phase[:-1], owner, int(seq), action, closing
                assert ledger[entry] > 0
                ledger[entry] -= 1
                for name, scan in (("before", control), ("after", updated)):
                    hits = scan[phase][key]
                    ok = credits(hits, labels, data)
                    flags[name].append(ok)
                    counts[name + "_items"] += ok
                    if partial:
                        assert any((h["rule"], h["field"]) == partial for h in hits)
                        counts[name + "_incomplete_items"] += 1
                for label in labels:
                    hits = updated[phase][key]
                    found, = [h for h in hits if match(h, label, data)]
                    assert not match(dict(found, field="other"), label, data)
                    assert not match(dict(found, current_line=0), label, data)
                    if label[2]:
                        assert not match(dict(found, owner="unrelated"), label, data)
                        assert not match(dict(found, target="unrelated"), label, data)
                        counts["new_caption_checks"] += 1
                    assert not credits([h for h in hits if h != found], labels, data)
                    assert not any(match(h, label, data) for h in updated[phase][done])
                if labels or partial:
                    used.add(tag)
                rows.append(dict(phase=phase, report=key, item=number, request=action,
                                 live_review=sha(root / key / filename), next_order=successor,
                                 changed_fields=" | ".join(changed), final_order=done, approval=closing,
                                 original_early=flags["before"][-1], updated_early=flags["after"][-1],
                                 partial_only=bool(partial), evidence=" | ".join(
                                     f"{r}@{f}/{t or ''}/{k}" for r,f,t,k in labels)))
            for name, items in flags.items():
                counts[name + "_reports_complete"] += all(items)
                counts[name + "_reports_with_item"] += any(items)
        for key, hits in updated[phase].items():
            approved = key == final[key.split("/")[0]]
            for finding in hits:
                if approved:
                    extras.append(dict(phase=phase, key=key, existing=finding in control[phase][key],
                                       finding=finding))
        result[phase] = dict(counts, affected=len(owners))
    assert used == set(EXPECTED) | set(PARTIAL) and not any(ledger.values())
    assert len(rows) == 222
    for phase, reports, items in (("sources", 75, 175), ("merges", 16, 47)):
        assert (result[phase]["reports"], result[phase]["items"]) == (reports, items)
    # Do not double count a source warning and the same finding at shared review.
    reopenings = {}
    for folder in sorted((campaign/"superseded").iterdir()):
        k = folder.name
        prior = read(folder/"decision.json")
        key = f"{k}/{prior['attempt']}"
        changed = read(folder/"replacement.json")["changed"]
        reopening = dict(previous=key, replacement=final[k], changed=changed, caption_hit=False)
        if "caption" in changed:
            label, = [label for (phase, _, _), labels in EXPECTED.items() if phase == "merges"
                      for label in labels if f"adyen-{label[3]}" == k]
            assert credits(updated["sources"][key], [label], data)
            assert credits(updated["sources"][k+"/1"], [label], data)
            assert not credits(control["sources"][key], [label], data)
            assert not credits(updated["sources"][final[k]], [label], data)
            reopening.update(caption_hit=True, rule=label[0])
        reopenings[k] = reopening
    assert len(reopenings) == 4 and sum(v["caption_hit"] for v in reopenings.values()) == 3
    result["reopened"] = reopenings
    return rows, extras, result


def answer_checks(campaign, data, final):
    """Create a per-answer digest ledger after exact comparisons with orders and reviews."""
    import csv
    with (campaign / "queries.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    checks = []
    for row in rows:
        k, pos = row["job_id"], int(row["question_no"])-1
        key = final[k]
        approved = campaign/"attempts"/key
        owner = data.jobs[k]
        assert row["question"] == owner["questions"][pos]
        assert row["answer"].strip() and row["answer"] == data.drafts[key][0]["answers"][pos]
        assert row["review"] == sha(approved/"reviewer/answer.json")
        assert read(approved/"reviewer/answer.json")["verdict"] == "approved"
        assert row["current"] == owner["raw_path"] and row["prior"] == owner["previous_path"]
        checks.append(dict(order=key, question_no=pos+1, question=fingerprint(row["question"]),
                           answer=fingerprint(row["answer"]), review=row["review"],
                           current=owner["raw_sha256"], previous=owner["previous_sha256"]))
    assert len(checks) == len({(r["order"], r["question_no"]) for r in checks}) == 200
    return checks
