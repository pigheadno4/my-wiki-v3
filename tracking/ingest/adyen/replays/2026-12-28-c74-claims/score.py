"""Post-scan grading only. Each word maps one review item, in order, to all its fields."""
from collections import Counter

FIELDS = dict(a='answer_1', b='answer_2', c='change', d='current', h='history', o='overview', t='caption')
SOURCE = """
1113 capture_edit.b
1132 simulator_scope.d direct_test.d
1132/2 redirect_action.d
1146 token_lookup.h
1158 provider_scenario.dh
1161 gift_order_trigger.dab gift_remainder.h
1161/2 gift_cancel.d
1170 partial_handlers.dcb
1177 error_message.a test_dpan.b
1181 wallet_request.dc wallet_actor.ab
1191 redirect_action.ah later_model.d storage_scope.b
1292 announcement.ca
1400 platform_attribution.t
1444 translation.a button_submit.ab
1445 button_submit.d test_authorisation.a
1450 initial_capture.dabh
1492 risk_scope.h
1502 defence.h business_email.h
1563 mandate_minimum.da charge_channel.t
1569 reference_pair.ad amount_unit.dh
1641 mandate_timing.a
1673 voucher_cancel.db voucher_callback.a
1673/2 shopper_result.da
1675 order_outcomes.d cancel_handler.h
1712 webhook_readiness.a
1720 new_integration.b
1809 rotation.a test_fixture.da
1809/2 outside_country.ad fixture_scope.h
1810 tracking_channel.t
1825 wire_availability.c
1827 future_request.b nested_review.a booking_debit.da
1827/2 priority_retry.db
1833 save_card.d card_destination.a
1866 onboarding_intent.h
1867 commission_exclusions.d automatic_store.a
1868 dcc_example.da ratio_setting.b
1868/2 ratio_setting.b
1870 dcc_limits.dab patch_objects.b sdk_remainder.h
1882 download_exception.a prepaid_actor.b
1889 resubmission.b regional_channels.a advance_prohibition.ab advance_disclosures.ab credit_check.h
1891 reporting_threshold.h
1892 service_exclusivity.h
1893 buyback_amount.a buyback_date.b irish_consent.da terms_examples.h advance_terms.d
1893/2 general_ui.o reporting_duty.cb
1900 origin_value.b
1900/2 session_policy.b
1906 payout_instruments.d bank_limits.d payout_conflicts.da cutoff_amount.h
1908 third_party_actor.o retry_trigger.a return_codes.d check_window.h tracking_channel.t
1910 tracking_choice.h ordered_priorities.dab scheduled_beneficiary.a
1914 campaign_cause.d campaign_immediacy.d
1914/2 campaign_accounts.h
1919 split_modes.da
1923 balance_owner.da
1929 surcharge_override.dab us_debit.a
1931 response_path.d terminal_version.b payment_submitter.h credential_locator.h
1938 future_channel.d tracking_channel.t
1950 payout_capability.d level_by_channel.cb liable_holder.h
1950/2 manage_role.db deadline_route.h
1954 compensation.a reserve_funds.b
1955 data_retention.a terminal_scope.b terminal_assignment.c edit_defaults.c
1956 instrument_direction.d instrument_rotation.d
1958 applied_schedule.abc schedule_eligibility.da
1958/2 closing_clock.b
1959 capability_identifier.h blocked_object.h
1965 nested_split.h example_environment.h webhook_sequence.h
"""
LABELS = {"adyen-" + (key if "/" in key else key + "/1"): words
          for key, *words in (line.split() for line in SOURCE.strip().splitlines())}

# Each ordered item needs its own passage and evidence owner(s). One UK
# definition needs both the marketing restriction and the separate UI evidence.
MERGES = {
    "automatic-split-configuration": [[("selection_examples", "diff:7", [1867])],
                                      [("split_precedence", "diff:7", [1867])],
                                      [("fee_allocation", "diff:12", [1868, 1870])]],
    "financial-products": [[("advance_definition", "prior:10", [1889]), ("advance_interface", "prior:10", [1892])]],
    "giving": [[("round_up", "diff:7", [1914])], [("campaign_timing", "diff:9", [1913, 1914])]],
    "multi-pay-in": [[("allocation_request", "prior:14", [1964])], [("refund_actor", "diff:9", [1967])]],
    "online-payments": [[("cryptogram_subject", "diff:8", [1177])], [("platform_attribution", "diff:88", [1394])]],
    "platform-components": [[("mapping_change", "diff:8", [1902])]],
    "platform-internal-transfers": [[("tracking_channel", "diff:22", [1819])]],
    "platforms": [[("schedule_subject", "diff:7", [1958])]],
}


def has_signal(hit, name, field, owners):
    if hit["rule"] != name or hit["field"] != field or not hit.get("question"):
        return False
    if not owners:
        return bool(hit.get("current_line")) and (field != 'history' or bool(hit.get('previous_line')))
    supported = {x["contributor"] for group in hit["evidence"] for x in group if x["current_line"]}
    return set(owners) <= supported


def score(jobs, reviews, final, old, new):
    from pathlib import Path
    slugs = {int(key[6:]): Path(j["source_target"]).stem for key, j in jobs.items()}
    grading = {"sources": {}, "merges": {}}
    for key, labels in LABELS.items():
        grading["sources"][key] = [[(rule, FIELDS[ch], []) for ch in fields]
                                    for label in labels for rule, fields in [label.split(".")]]
    for topic, issues in MERGES.items():
        grading["merges"]["adyen-" + topic + "/1"] = [
            [(rule, field, [slugs[k] for k in labels]) for rule, field, labels in issue] for issue in issues]
    rows, extras, result = [], [], {}
    used = set()
    for phase, tests in grading.items():
        verdicts = reviews[phase]
        returned = {key: v["required_changes"] for key,v in verdicts.items() if v["verdict"] == "changes_requested"}
        assert set(tests) == set(returned)
        stats = Counter()
        for key, issues in tests.items():
            owner = key.split("/")[0]
            approved = final[owner]
            stats["reports"] += 1
            coverage = {"before": [], "after": []}
            for n, (action, targets) in enumerate(zip(returned[key], issues, strict=True), 1):
                assert targets and action
                stats["items"] += 1
                present = {}
                for label, findings in (("before", old[phase][key]), ("after", new[phase][key])):
                    present[label] = []
                    for rule, field, owners in targets:
                        # The original redirect-type rule covered the answer, not
                        # the retained statement. Topic overlap alone earns no credit.
                        alias = "redirect_type" if label == "before" and rule == "redirect_action" else rule
                        matches = [i for i, f in enumerate(findings) if has_signal(f, alias, field, owners)]
                        present[label].append(bool(matches))
                        if label == "after":
                            used.update((phase, key, i) for i in matches)
                            # Negative controls. Suppressing an expected hit, giving
                            # it the wrong field or losing its owner must lose credit.
                            if matches:
                                assert len(matches) == 1
                                i, = matches
                                hit = findings[i]
                                assert not any(has_signal(f, rule, field, owners) for f in findings[:i] + findings[i+1:])
                                assert not has_signal(dict(hit, field="wrong"), rule, field, owners)
                                if owners:
                                    assert not has_signal(dict(hit, evidence=[]), rule, field, owners)
                    coverage[label].append(all(present[label]))
                    stats[label + "_items"] += all(present[label])
                    stats[label + "_signals"] += sum(present[label])
                stats["targets"] += len(targets)
                # A moved line on the approved page cannot clear a shared finding.
                left = [f["rule"] for f in new[phase][approved]
                        if any(f["rule"] == r and (phase == "merges" or f["field"] == field)
                               for r,field,_ in targets)]
                stats["remaining_items"] += bool(left)
                rows.append(dict(phase=phase, report=key, item=n, requested=action,
                                 required=" | ".join(rule+"@"+f for rule,f,_ in targets),
                                 owners=" | ".join(",".join(o) for _,_,o in targets),
                                 before=all(present["before"]), after=all(present["after"]),
                                 missed=" | ".join(t[0]+"@"+t[1] for t, ok in zip(targets,present["after"]) if not ok),
                                 approved=approved, remaining=",".join(left)))
            for label, items in coverage.items():
                stats[label + "_complete"] += all(items)
                stats[label + "_partial"] += any(items) and not all(items)
        reopen = {}
        for key, hits in new[phase].items():
            owner = key.split("/")[0]
            v = verdicts[key]["verdict"]
            if v == "approved" and final[owner] != key:
                assert phase == "sources" and key in ("adyen-1394/1","adyen-1819/1")
                signal = "platform_attribution" if key == "adyen-1394/1" else "tracking_channel"
                found = [i for i,f in enumerate(hits) if has_signal(f, signal, "caption", [])]
                assert len(found) == 1
                assert not any(f["rule"] == signal for f in new[phase][final[owner]])
                reopen[key] = signal
                used.add((phase,key,found[0]))
            for i, hit in enumerate(hits):
                if (phase,key,i) not in used:
                    extras.append(dict(phase=phase, order=key, decision=v, final=final[owner] == key,
                                       existing=hit in old[phase][key], finding=hit))
        result[phase] = dict(stats, affected=len({k.split("/")[0] for k in returned}), reopens=reopen)
    return rows, extras, result
