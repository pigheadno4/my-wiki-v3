"""Historical labels, kept separate from the scan. One row per requested change.

A requested change may require several DIFFERENT locations to be flagged.
Grade by version, rule, exact original lines, raw owner and numbered support.
These labels are a retrospective regression set, not unseen examples.
"""
from evidence import check, pin


def cue(rule, lines, job, proof, *peers):
    return rule, lines if isinstance(lines, list) else [lines], {job: proof}, list(peers)


DELAYED = "delayed_fulfillment"
ADDRESS = cue("checkout_precedence", 20, "S4582", [131, 133], 52)
LABELS = {
    "S1183/1": [
        [cue("initial_collection", 283, "S0767", [280], 19, 23)],
        [cue(DELAYED, [189, 193, 194], "S1183", [906], 23)]],
    "S1183/2": [[cue(DELAYED, 346, "S1183", [906], 23)]],
    "S3820/1": [[cue("template_locator", 40, "S3820", [100]),
                 cue("currency_locator", 44, "S3820", [144])]],
    "S4112/1": [[cue("redirect_policy", 18, "S4112", [90, 118])],
                 [cue("update_scope", 18, "S4112", [92])]],
    "S3762/1": [[cue("capture_limit", 58, "S3762", [213])],
                 [cue("receipt_type", 43, "S3762", [13, 201])]],
    "S4262/1": [[cue("screening_scope", 26, "S4262", [13])]],
    "S4206/1": [[cue("maximum", 12, "S4206", [52])],
                 [cue("authorization_channel", 18, "S4206", [161]),
                  cue("confirmation", 20, "S4206", [165])],
                 [cue("dispute_scope", 25, "S4206", [76, 77, 98])]],
    "S4646/1": [
        [cue("catalog_scope", 29, "S4619", [148, 546]),
         ("calculation_customer", [20], {"S0777": [216], "S4619": [165]}, [])],
        [cue("address_overwrite", 52, "S4583", [45, 46])],
        [cue("intent_recording", [14, 149], "S4605", [17, 79, 110, 134])],
        [cue("prior_enablement", [247, 289, 369, 374], "S4605", [79], 14),
         cue("prior_rates", [284, 356], "S4644", [60], 28),
         cue("prior_location", 228, "S4576", [55], 19)],
        [("origin_preview", [151], {"S4604": [176], "S4619": [247]}, [257])]],
    "S4646/2": [[ADDRESS]],
}


def evaluate(c, versions, findings):
    check(set(findings) == set(c.packets), "missing scan")
    reports, unmatched, accepted, passed = {}, [], [], 0
    sites, matched = 0, 0
    for key, pkt in c.packets.items():
        k, n = key.split("/")
        prefix = f"merge/{n}/"
        verdict = c.archive[k][prefix + "reviewer/answer.json"]
        check(set(findings[key]) == set(versions[key]), key + " missing topic")
        path = c.jobs[k]["concept_path"]
        page = versions[key][path].splitlines()
        lookup = {}
        for name, issues in findings[key].items():
            for issue in issues:
                point = (name, issue["rule"], issue["line"])
                check(point not in lookup, key + " duplicate")
                check(versions[key][name].splitlines()[issue["line"] - 1] == issue["claim"], key + " claim")
                check(set(issue["evidence"]) <= set(pkt["contributors"]), key + " contributor")
                lookup[point] = issue
        if verdict["verdict"] == "approved":
            check(not verdict["required_changes"] and key not in LABELS, key + " extra approval")
            accepted.append(key)
        else:
            expected = LABELS[key]
            follow = c.archive[k][prefix + "follow-up.json"]
            check(verdict["verdict"] == "changes_requested" and len(verdict["required_changes"]) == len(expected)
                  and pin(verdict) == follow["earlier_review"], key + " report mismatch")
            next_key = f"{k}/{int(n) + 1}"
            check(next_key in c.packets and pkt["contributors"] == c.packets[next_key]["contributors"],
                  key + " incomplete correction chain")
            grades = []
            for text, clauses in zip(verdict["required_changes"], expected):
                checks = []
                for rule, lines, support, peers in clauses:
                    for loc in lines:
                        sites += 1
                        item = lookup.pop((path, rule, loc), None)
                        hit = bool(item and item["claim"] == page[loc-1] and item["evidence"] == support
                                   and item["related_lines"] == peers)
                        matched += int(hit)
                        checks.append(dict(rule=rule, topic_line=loc, evidence=support, peer_lines=peers, hit=hit))
                ok = all(s["hit"] for s in checks)
                passed += int(ok)
                grades.append(dict(request=text, checks=checks, hit=ok))
            reports[key] = dict(topic=path, pre_correction_sha256=pkt["outputs"][path],
                                report=pin(verdict), changes=grades, complete=all(g["hit"] for g in grades))
        unmatched.extend([dict(key=key, rule=i["rule"], line=i["line"]) for i in lookup.values()])
    check(set(reports) == set(LABELS) and len(accepted) == 33, "control coverage")
    # Check whether the later defects were visible in the first assembled version.
    early = {}
    for key in LABELS:
        k, n = key.split("/")
        if n == "1":
            continue
        first = findings[k + "/1"][c.jobs[k]["concept_path"]]
        early[key] = all(any(v["line"] == loc and v["rule"] == rule and v["evidence"] == support
                             and v["related_lines"] == peers for v in first)
                         for change in LABELS[key] for rule, lines, support, peers in change for loc in lines)
    return dict(complete_returns=sum(r["complete"] for r in reports.values()), change_requests=passed,
                expected_requests=sum(len(v) for v in LABELS.values()), locations_matched=matched,
                expected_locations=sites, later_findings_visible_in_first_version=early,
                alerts_on_approved_versions=sum(x["key"] in accepted for x in unmatched),
                additional_cues=unmatched, reports=reports)
