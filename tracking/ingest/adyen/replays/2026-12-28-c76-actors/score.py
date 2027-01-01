"""C76 retrospective labels, loaded only after both full scans. No grades enter either checker."""
from collections import Counter
import hashlib
import json
from pathlib import Path


def read(path):
    return json.loads(path.read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fingerprint(text):
    return hashlib.sha256(text.encode()).hexdigest()


# Labels specify the original field on the affected version. Multiple assignments on
# the same answer remain separate. A whole report requires every item.
def labels(num, attempt, rule, *fields):
    return {("sources", f"adyen-{num}/{attempt}", rule, f) for f in fields}


CAP, REF, TIP, MAIL = "capture_actor", "refund_actor", "tip_owner", "support_actor"
REOPEN = {
    2821: labels(2821, 3, CAP, "change", "answer_1", "answer_2"),
    2822: labels(2822, 2, CAP, "details", "change", "answer_1", "answer_2")
          | labels(2822, 2, MAIL, "answer_2"),
    2823: labels(2823, 1, CAP, "answer_2"),
    2855: labels(2855, 1, REF, "details"),
    2857: labels(2857, 3, REF, "details", "answer_1", "answer_2"),
    2859: labels(2859, 1, REF, "details"),
}
ITEMS = {
    ("sources", "adyen-2820/1", 2): labels(2820, 1, CAP, "answer_2"),
    ("sources", "adyen-2851/1", 1): labels(2851, 1, REF, "details", "answer_1"),
    ("sources", "adyen-2851/1", 2): labels(2851, 1, TIP, "answer_2"),
    ("sources", "adyen-2853/1", 3): labels(2853, 1, TIP, "answer_1", "answer_2"),
    ("sources", "adyen-2853/1", 4): labels(2853, 1, REF, "details", "answer_1"),
    ("sources", "adyen-2855/2", 1): labels(2855, 2, TIP, "answer_2"),
    ("merges", "adyen-account-structure/1", 1): REOPEN[2822] - labels(2822, 2, MAIL, "answer_2"),
    ("merges", "adyen-account-structure/1", 2): labels(2822, 2, MAIL, "answer_2"),
    ("merges", "adyen-payment-method-variants/1", 1):
        {("merges", "adyen-payment-method-variants/1", CAP, "combined")},
    ("merges", "adyen-terminal-management/1", 2): REOPEN[2855] | REOPEN[2857] | REOPEN[2859],
}
# Missing same-terminal condition in the chapter. Missing correction of the historical scope.
PARTIAL = {("sources", "adyen-2853/1", 3), ("merges", "adyen-terminal-management/1", 2)}


def locate(data, scan):
    located = {}
    for phase in ["sources", "merges"]:
        for key, hits in scan[phase].items():
            for hit in hits:
                tag = phase, key, hit["rule"], hit["field"]
                if hit["rule"] in (CAP, REF, TIP, MAIL):
                    if phase == "sources":
                        owner = key.split("/")[0]
                        w = data.drafts[key][0]
                        text = w["answers"][int(tag[3][-1])-1] if tag[3].startswith("answer_") else w[tag[3]]
                    else:
                        p, text, *_ = data.merges[key]
                        owner, = [k for k in data.destinations[p] if Path(data.jobs[k]["source_target"]).stem == hit["owner"]]
                        assert owner == "adyen-2821"
                    assert hit["claim"] in text and hit["question"]
                    anchor = scan["actor_hints"][owner][tag[2]]
                    assert anchor["current"][0]["line"] == hit["current_line"]
                    for side, lines in zip(("current", "previous"), data.pairs[owner], strict=True):
                        for loc in anchor[side]:
                            assert 1 <= loc["line"] <= len(lines.splitlines())
                            assert fingerprint(lines.splitlines()[loc["line"]-1]) == loc["sha256"]
                assert tag not in located
                located[tag] = hit
    return located


def score(c, data, reviews, final, original, updated):
    hits = [locate(data, scan) for scan in (original, updated)]
    assert all(hits[1][k] == h for k,h in hits[0].items())
    def cleared(tag):
        phase, key, rule, field = tag
        return (phase, final[key.split("/")[0]], rule, field) not in hits[1]
    ledger = Counter((x["phase"], x["job"], x["attempt"], x["action"], x["decision"])
                     for x in read(c/"review-findings.json") if x["phase"] in ("source", "merge"))
    rows, result, seen = [], {}, set()
    for phase in ("sources", "merges"):
        source = phase == "sources"
        root = c / ("attempts" if source else "merge-review")
        filename = "reviewer/answer.json" if source else "answer.json"
        counts, owners = Counter(), set()
        for key, review in reviews[phase].items():
            if review["verdict"] == "approved":
                continue
            owner, seq = key.split("/")
            done = final[owner]
            assert review["verdict"] == "changes_requested" and review["required_changes"]
            successor = owner + "/" + str(int(seq) + 1)
            assert reviews[phase][done]["verdict"] == "approved" and int(done.split("/")[1]) > int(seq)
            assert successor in reviews[phase]
            if source:
                feedback = (root / key / "feedback.txt").read_text()
                assert json.JSONDecoder().raw_decode(feedback)[0] == review
                before, after = [data.drafts[s][0] for s in (key, successor)]
                changed = [f for f in before if before[f] != after[f]]
            else:
                feedback = read(root / successor / "proposal.json")["reason"]
                assert json.JSONDecoder().raw_decode(feedback)[0] == review["required_changes"]
                before, after = [read(root / s / "input.json") for s in (key, successor)]
                changed = [f for f in ("output", "sources", "evidence", "dependencies") if before[f] != after[f]]
                if before["diff"] == after["diff"]:
                    assert {"sources", "evidence"} <= set(changed)
                    counts["same_diff_new_evidence"] += 1
            assert changed
            counts["reports"] += 1
            owners.add(owner)
            grades = [[], []]
            for n, action in enumerate(review["required_changes"], 1):
                item = phase, key, n
                closing = sha(root / done / filename)
                entry = phase[:-1], owner, int(seq), action, closing
                assert ledger[entry] > 0
                ledger[entry] -= 1
                required = ITEMS.get(item, set())
                if required:
                    seen.add(item)
                    assert required <= hits[1].keys() and all(cleared(t) for t in required)
                    for t in required:
                        assert not required <= (hits[1].keys() - {t})
                        if t[0] != phase:
                            other, attempt = t[1].split("/")
                            order = read(root / key / "input.json")
                            assert order["sources"][other] == sha(c/"attempts"/other/attempt/"receipt.json")
                counts["requests"] += 1
                for i, found in enumerate(hits):
                    grade = "retained"
                    if required and required <= found.keys():
                        grade = "partial" if item in PARTIAL else "full"
                    grades[i].append(grade)
                    counts[("old_", "new_")[i] + grade] += 1
                rows.append(dict(phase=phase, report=key, item=n, request=action,
                                 reviewed=sha(root / key / filename), next_order=successor,
                                 changes=" | ".join(changed), final_order=done, approval=closing,
                                 old_early=grades[0][-1], new_early=grades[1][-1],
                                 fields=" | ".join("/".join(t[1:]) for t in sorted(required))))
            for name, group in zip(("old", "new"), grades, strict=True):
                counts[name + "_whole_reports"] += all(g == "full" for g in group)
                counts[name + "_any_signal"] += any(g != "retained" for g in group)
        result[phase] = dict(counts, affected=len(owners))
    assert not +ledger and seen == ITEMS.keys()
    assert [(result[p]["reports"],result[p]["requests"]) for p in ("sources","merges")] == [(70,143),(15,29)]
    records = []
    for num, affected in REOPEN.items():
        owner = f"adyen-{num}"
        binding = read(c / "superseded" / owner / "binding.json")
        original_key = owner + "/" + str(binding["original"]["attempt"])
        assert {t[1] for t in affected} == {original_key} and all(cleared(t) for t in affected)
        merge = Path(binding["merge"])
        assert binding["verdict"] == read(merge / "answer.json")
        assert binding["original"]["receipt_sha256"] == read(merge / "input.json")["sources"][owner]
        feedback = (c / "attempts" / original_key / "feedback.txt").read_text()
        assert json.JSONDecoder().raw_decode(feedback[feedback.index("[\n"):])[0] == binding["verdict"]["required_changes"]
        assert not affected & hits[0].keys() and affected <= hits[1].keys()
        first = {("sources", owner + "/1", rule) for _,_,rule,_ in affected}
        first_rules = {t[:3] for t in hits[1]}
        first_fields = {(phase, owner + "/1", rule, field) for phase,_,rule,field in affected}
        matched_first = len(first_fields & hits[1].keys())
        records.append(dict(approved=original_key, triggered_by="/".join(merge.parts[-2:]),
                            old_matches=len(affected & hits[0].keys()), fields=len(affected),
                            new_matches=len(affected & hits[1].keys()), all_rules_on_first=first <= first_rules,
                            same_fields_on_first=matched_first,
                            matching_fields=" | ".join(f"{t[2]}/{t[3]}" for t in sorted(affected)),
                            final=final[owner], cleared=all(cleared(t) for t in affected),
                            independent_review=sha(c/"attempts"/final[owner]/"reviewer/answer.json")))
    matched = set().union(*ITEMS.values(), *REOPEN.values())
    prompts = []
    for tag,h in hits[1].items():
        phase,key,rule,field = tag
        prompts.append(dict(phase=phase, order=key, rule=rule, field=field, existing=tag in hits[0],
                            credited=tag in matched, final=final[key.split("/")[0]] == key,
                            line=h["current_line"], claim=h.get("claim",""), question=h["question"]))
    result.update(reopened=len(records), affected_fields=sum(x["fields"] for x in records),
                  flagged_initial=sum(x["all_rules_on_first"] for x in records),
                  matched_initial_fields=sum(x["same_fields_on_first"] for x in records),
                  current_prompts=sum(x["final"] and not x["existing"] for x in prompts),
                  retained_prompts=len(hits[0]), added_prompts=len(hits[1])-len(hits[0]),
                  unmatched_new=len(hits[1].keys() - hits[0].keys() - matched))
    return result, rows, records, prompts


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
