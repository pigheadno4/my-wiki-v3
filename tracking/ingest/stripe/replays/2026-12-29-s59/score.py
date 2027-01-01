"""Manual S59 crosswalk used only after the two independent scans have run.

One line per archived request, in that report's original order. The first
column selects the exact version. The other columns require a specific
diagnosis, every relevant placement and dated evidence. The live helpers
never read this file.
"""
import re
from collections import defaultdict
from evidence import HERE, CONTROL, check, pin, read
from scan import inputs
from stripe_correction_prep import binding, attach, fingerprint
from stripe_refresh_review import submitted_fields, normalize

# Submitted revision, check, fields, current raw lines, optional second capture.
SOURCE = """
S1026/1 request_scope task 16,47,48,49
S0007/1 method_events comparison 124,126,127 previous:114
S0025/1 purchase_scope task 9,11
S0031/1 wallet_choice summary 15,40,44
S0031/1 sandbox_token details 364,376
S0031/1 resolution_access task 276
S1154/1 coupon_result change 63 previous:72
S1156/1 runtime task 9,17
S1156/1 period_exclusion change 40 previous:90
S1156/1 factor_risk chapter,task 349,363
S1263/1 invalid_range change 284 previous:270
S2600/1 offline_creation comparison 239 previous:223
S2639/1 regional_access chapter 37,38,39,41
S2643/1 remediation task 32
S2646/1 ownership_fallback definition 17,18,19
S2687/1 ongoing_duties chapter 24
S2687/1 collection_choices comparison,change 47,49,83 previous:45,49
S2748/1 condition_order chapter 150,151
S2748/2 invoice_snapshot change 154
S2759/1 rare_capability task 123
S2759/1 reserve_threshold task 341
S2761/1 sdk_version change 38 previous:34
S2791/1 auth_opt_out chapter,task 57,61,67
S2797/1 callback_input task 81,87
S2973/1 claim_actor definition 9,530,536
S2983/1 evidence_transition comparison 114
S3042/1 secret_recipient task 73,129
S3042/1 holder_binding task 165,218,233
S3043/1 relink_retry task 24
S3043/1 relink_recipient caption 21,40
S3072/1 verification_channel task 13,42
S3114/1 payout_scope task 9
S3114/1 write_permission chapter 13,15
S3123/1 image_limits chapter,task 138
S3129/1 business_ban task 69
S3144/1 automation_event chapter,task,change 22 linked:55,79
S3152/1 field_lock change 138,150 previous:137,149
S3152/1 quote_scope caption_quotes,definition_quotes 9,188,260
S3164/2 negative_total chapter 164,165 previous:160,161
"""
# Reviewed version, decision, destination, affected lines, source witnesses.
MERGE = """
S0586/1 metered_quantity primary 156 S1139:587 S0586:115
S0586/1 customer_reference primary 158,176 S1139:17,616,624
S1153/1 coupon_target primary 49 S1154:63
S2745/1 override_scope primary 15 S2745:37 S2747:9 S2748:56
S2745/1 override_scope S2747 5 S2745:37 S2747:9 S2748:56
S2970/1 issuer_case linked 10,22 S2970:9,13 S2973:530,536
S2970/1 auto_response linked 183 S2984:21 S2983:17,19
S2970/1 smart_status linked 187 S2983:78,85,86,88
S2970/1 response_fees linked 102,366 S2976:99,100,101
S2970/1 unchallengeable linked 335,337,338 S2976:46,105,115,117
S2970/1 initial_decider linked 356 S2976:19,138 S2971:13
S2970/1 response_deadline linked 360 S2976:81,113,149,151
S2970/1 counter_right linked 157,368 S2976:46,88,117
S2970/1 appeal_stage linked 370 S2976:145 S2971:40,41,73,81
S2970/2 fraud_eligibility linked 101 S2973:236,259
S2970/2 appeal_actor linked 370 S2971:29,30,32
"""


def rubric(lines):
    groups = defaultdict(list)
    for row in lines.strip().splitlines():
        key, *spec = row.split()
        groups[key].append(spec)
    return dict(groups)


def numbers(value):
    return list(map(int, value.split(",")))


def witness(data, doc, expected):
    raw = doc.text.splitlines()
    check(data["path"] == doc.path and data["sha256"] == doc.sha
          and set(expected) <= set(data["lines"])
          and all(1 <= n <= len(raw) and raw[n-1].strip() for n in data["lines"]),
          [doc.path, expected, data])
    return dict(path=doc.path, lines=expected, sha256=doc.sha,
                excerpts=pin([raw[n-1] for n in expected]))


def reports(c, phase, scans):
    out = {}
    index = {}
    for rec in read(CONTROL / "returns.json"):
        if rec["phase"] == phase:
            key = f'{rec["owner"]}/{rec["attempt"]}'
            check(key not in index, key)
            index[key] = rec
    for key in scans:
        k, attempt = key.split("/")
        name = f"{phase}/{attempt}/reviewer/answer.json"
        item = c.archive[k][name]
        call = c.archive[k][name.replace("answer.json", "call.json")]
        check(call["answer"] == pin(item) and call["attempt"] == int(attempt)
              and call["job"] == k and call["phase"] == phase, key)
        check((phase == "merge" or item["review_scope"] == "full"), key)
        if item["verdict"] == "approved":
            check(not item["required_changes"] and key not in index, key)
            continue
        check(item["verdict"] == "changes_requested" and item["required_changes"]
              and index[key]["record"] == name and item["required_changes"] == index[key]["changes"], key)
        out[key] = item
    check(out.keys() == index.keys(), "missing or extra return")
    return out


def bind_reports(c, docs, versions, prepared, returned):
    tasks = {}
    for key, report in returned.items():
        k, n = key.split("/")
        check(pin(report) == c.archive[k][f"merge/{n}/reviewer/call.json"]["answer"], key)
        fresh = binding(*inputs(c, docs, key, versions[key]))
        tasks[key] = attach(prepared[key], fresh, report, fingerprint(report))
    return tasks


def fields(c, key):
    owner, number = key.split("/")
    prefix = f"source/{number}/"
    doc = c.archive[owner]
    return submitted_fields(doc[prefix+"worker/answer.json"], doc[prefix+"receipt.json"])


def verify_scans(source, topics):
    # The first pass was preserved before the explicit request-level scoring.
    first = read(HERE / "first-source-scan.json")
    check(first.keys() == source.keys() and all(
        (v["input"], v["findings"]) == (source[k]["input"], source[k]["findings"])
        for k, v in first.items()), "submitted scope or source findings changed")
    from scan import compact
    check(compact(topics) == read(HERE / "first-topic-scan.json"), "topic findings changed")


def score(c, docs, versions, source, topics):
    rows = {}
    counts = {}
    for phase, scans, expected, size, total in (
            ("source", source, rubric(SOURCE), 131, 39), ("merge", topics, rubric(MERGE), 37, 16)):
        returned = reports(c, phase, scans)
        check(len(scans) == size and expected.keys() == returned.keys(), phase)
        items = scans if phase == "source" else {k: v["data"] for k, v in scans.items()}
        check({k for k,v in items.items() if v["findings"]} == set(returned), phase + " flagged versions")
        check(not any(v.get("unresolved") for v in items.values()), "unresolved evidence")
        tasks = bind_reports(c, docs, versions, topics, returned) if phase == "merge" else {}
        matched, extra = 0, []
        for key, required in expected.items():
            k, n = key.split("/")
            after = f"{k}/{int(n)+1}"
            record = returned[key]
            claims = items[key]["findings"]
            refs = record["required_changes"]
            check(len(required) == len(refs), key + " incomplete report")
            used, results = set(), []
            if phase == "source":
                check(items[key]["input"] == pin(c.archive[k][f"source/{n}/receipt.json"]) !=
                      items[after]["input"], key)
                before_fields, after_fields = fields(c, key), fields(c, after)
            else:
                check(tasks[key]["verified"] is False and len(tasks[key]["tasks"]) == len(refs), key)
                before_pages = {**versions[key], **inputs(c, docs, key, versions[key])[2]}
                after_pages = {**versions[after], **inputs(c, docs, after, versions[after])[2]}
            for i, (rule, target, lines, *other) in enumerate(required):
                locations, proof = [], {}
                check(not any(v["rule"] == rule for v in items[after]["findings"]), key+" persists "+rule)
                if phase == "source":
                    sides = dict(p.split(":", 1) for p in ["current:"+lines, *other])
                    for field in target.split(","):
                        hits = [j for j,v in enumerate(claims) if v["rule"] == rule and v["field"] == field]
                        check(len(hits) == 1, [key, field, rule])
                        j, = hits
                        for side, nums in sides.items():
                            proof[side] = witness(claims[j]["evidence"][side], docs[k].docs[side], numbers(nums))
                        before, revised = normalize(before_fields[field]), normalize(after_fields[field])
                        check(claims[j]["claim"] == before != revised and revised, [key, field])
                        locations.append(dict(field=field, claim=pin(before), revised=pin(revised)))
                        used.add(j)
                else:
                    task = tasks[key]["tasks"][i]
                    check(task["needs_review"] and task["request"] == refs[i]
                          and task["possible_decisions"][:1] == [rule], [key, i, task])
                    page = (c.jobs[k]["concept_path"] if target == "primary" else "wiki/concepts/disputes.md"
                            if target == "linked" else c.jobs[target]["source_target"])
                    for num in numbers(lines):
                        hits = [j for j,v in enumerate(claims) if v["rule"] == rule and
                                v["path"] == page and v["line"] == num and j in task["possible_locations"]]
                        check(len(hits) == 1, [key, rule, page, num])
                        j, = hits
                        claim = claims[j]["claim"]
                        check(claim == before_pages[page].splitlines()[num-1] and
                              claim not in after_pages[page].splitlines(), [page, num, claim])
                        locations.append(dict(page=page, line=num, claim=pin(claim)))
                        used.add(j)
                    for pair in other:
                        owner, nums = pair.split(":")
                        ev = items[key]["evidence"][rule]["witnesses"][owner]
                        proof[owner] = witness(ev, docs[owner].docs["current"], numbers(nums))
                results.append(dict(request=i+1, request_sha256=pin(refs[i]), rule=rule,
                                    locations=locations, evidence=proof, cleared=after))
                matched += 1
            for j, v in enumerate(claims):
                if j not in used:
                    # S2748 rewrote other sentences while retaining the disputed one.
                    text = ("Invoice metadata is evaluated at finalization" if phase == "source"
                            else v["claim"])
                    check(text in v["claim"] and any(x["rule"] == v["rule"] and text in x["claim"]
                              for x in items[after]["findings"]), key+" unexpected alert")
                    extra.append([key, v["rule"], after])
            rows[phase+"/"+key] = dict(report=pin(record), requests=results)
        check(matched == total, phase)
        first = ([["S2748/1", "invoice_snapshot", "S2748/2"]] if phase == "source"
                 else [["S2970/1", "fraud_eligibility", "S2970/2"]])
        check(extra == first, extra)
        counts[phase] = dict(versions=size, reports=len(returned), requests=matched,
                             affected=len({k.split("/")[0] for k in returned}),
                             approved_clear=size-len(returned), earlier=extra)
    invalid = c.archive["S3164"]
    bad = invalid["source/1/worker/answer.json"]
    raw = docs["S3164"].docs["current"].text
    check("source/1/receipt.json" not in invalid and "quote is absent from the raw file" in
          invalid["source/1/validation.json"] and any(x["text"] not in raw for x in bad["quotes"]),
          "separate failed local validation")
    counts["prior_local_quote_failures"] = 1
    counts["returns_with_answer_word"] = sum(
        any(re.search(r"\banswers?\b", str(q), re.I) for q in rec["changes"])
        for rec in read(CONTROL / "returns.json") if rec["phase"] == "source")
    verify_scans(source, topics)
    return counts, rows

