"""Review-derived labels used only after field inspection. Order is required_changes order."""
LABELS = """
441 minor_contact.h control_location.h
454 fund_recipient.a
478 support_trigger.d annual_judgment.d template_identity.b
480 capital_request.a advance_material.d advance_fee.a advance_acceptance.a consent_prompt.ac
487 cdn_integrity.h
540 split_account.a liable_direction.b commission_account.d transfer_remedy.h
555 originator_choice.d
616 no_action_scope.c ip_scheme.a ios_sdk_version.da flutter_channel.d route.r
616/2 action_storage.a route.r
621 test_methods.b manual_capture_duty.h route.r
624 test_methods.c
626 redirect_encoding.b redirect_legs.h route.r
626/2 route.r
627 holder_collection.da route.r
627/2 route.r
628 acquirer_match.d cryptogram_examples.d route.r
628/2 route.r
633 async_outcome.d
634 capture_setting.c partial_exception.d extension_schemes.d increase_result.d payment_switch.d
644 handler_scope.da web_redirect_owner.a ios_example_scope.b return_protocol.c
646 network_failure.a session_handoff.d
648 manual_stage.d
653 domestic_business.t
702 sender_permission.d placeholder_name.a
718 validation_retry.d refund_test.a grabpay_reference.h
719 amount_endpoint.a disable_all.a store_filter.b esd_exceptions.c
721 surcharge_exclusions.d surcharge_request.d surcharge_definition.p
722 absent_token.a
725 sample_success.a
729 no_return.h
729/2 token_requests.b
737 risk_cookie.d iframe_origin.a
758 ach_start.a
760 method_credential.d bundled_brands.a
775 support_authority.a token_region.t
775/2 cancel_or_refund.d installment_object.h
801 verification_actor.b
816 item_condition.b
845 beneficiary_identity.da sample_amounts.h
845/2 partial_webhook.b
846 cancel_actor.ab beneficiary_identity.a
858 wallet_fields.cb
864 wallet_callback.h wallet_token.a
865 shipping_accept.da
871 address_condition.d
928 redirect_type.a test_continuity.b
940 bank_processing.d
950 stored_array.a
955 blik_discovery.d example_types.b
992 issuer_agreement.d plan_count.a mexico_parties.a
994 esd_endpoint_order.c ineligible_business.db
995 field_retirement.c airline_choice.a passenger_format.d
997 capture_data_scope.b
1000 shipping_level.db optional_fields.a
1001 esd_prerequisites.c capture_data_scope.b
1005 shopper_choice.b version_variation.d
1016 submerchant_reuse.dcb mcc_transaction.b
1021 legacy_checkbox.h
1021/2 selection_inference.a
1023 effective_date.c
1029 installment_object.h address_exclusions.d support_authority.a partial_manual.a
"""
MERGED = """
adyen-3d-secure version_heading browser_scope
adyen-authorization-adjustment adjustment_confirmation issuer_extension
adyen-online-payments ach_message_type
adyen-platforms refund_default refund_pilot partner_system payout_api
adyen-reporting report_availability
adyen-surcharging surcharge_display
recurring-payments recurring_actor raw_card_storage
"""
FIELDS = dict(a="answer_1", b="answer_2", c="change", d="current", h="history",
              p="concept", t="caption", r="anchor")
SOURCES = {"adyen-" + (k if "/" in k else k + "/1"): v
           for k, *v in map(str.split, LABELS.strip().splitlines())}
MERGES = {k + "/1": v for k, *v in map(str.split, MERGED.strip().splitlines())}

# Locate the specific assertion within each reviewed diff or unchanged paragraph.
# The two passages about recurring payment actors form one requested change.
PARAGRAPHS = {
    "version_heading": ["diff:52"], "browser_scope": ["diff:50"],
    "adjustment_confirmation": ["diff:9"], "issuer_extension": ["prior:27"],
    "ach_message_type": ["diff:11"], "refund_default": ["diff:9"],
    "refund_pilot": ["diff:9"], "partner_system": ["diff:9"], "payout_api": ["diff:11"],
    "report_availability": ["diff:9"], "surcharge_display": ["diff:11"],
    "recurring_actor": ["prior:10", "prior:14"], "raw_card_storage": ["prior:17"],
}


def match(hits, rule, fields):
    found = [x for x in hits if x["rule"] == rule and x["field"] in fields]
    return found if sorted(x["field"] for x in found) == sorted(fields) else []


def score(reviews, final, closure, old, new):
    # The entire automated baseline is two source flags. Confirm their
    # topics and locations explicitly, regardless of revised rule names.
    assert [(k, h["rule"], h["field"]) for k,v in old["sources"].items() for h in v] == [
        ("adyen-480/2", "advance_pricing", "details"),
        ("adyen-775/2", "refund_intent", "answer_1")]
    assert not any(old["merges"].values())
    rows, extras, counts = [], [], {}
    for phase, labels in (("sources", SOURCES), ("merges", MERGES)):
        sources = phase == "sources"
        reports = {k: v["required_changes"] for k,v in reviews[phase].items()
                   if v["verdict"] == "changes_requested"}
        assert set(reports) == set(labels)
        used, full, old_full, old_items = set(), 0, 0, 0
        for key, specifications in labels.items():
            name = key.split("/")[0]
            approved = final[name]
            assert len(specifications) == len(reports[key])
            n, old_n = 0, 0
            for number, spec in enumerate(specifications, 1):
                rule, _, codes = spec.partition(".")
                fields = [FIELDS[c] for c in codes] if sources else PARAGRAPHS[rule]
                candidates = new[phase][key]
                hits = match(candidates, rule, fields)
                assert hits, (key, rule, fields)
                # Reject cues on the wrong surface and any partial match.
                for hit in hits:
                    assert not match([x for x in candidates if x is not hit], rule, fields)
                    assert not match([dict(x, field="other") if x is hit else x for x in candidates], rule, fields)
                    assert hit["text"] and hit["question"]
                    if rule == "route":
                        assert hit["heading"] != hit["text"] and name in closure["legacy"]
                    elif sources:
                        assert hit["current_line"] and (hit["field"] != "history" or hit["previous_line"])
                    else:
                        assert all(len(g) and all(x["current_line"] for x in g) for g in hit["evidence"])
                    identity = (key, rule, hit["field"])
                    assert identity not in used
                    used.add(identity)
                # The archived refund-intent cue concerns the same topic but
                # was attached to answer 1. The requested fix was to the chapter.
                # Normalize the old cue name before testing its location.
                equivalent = {"cancel_or_refund": "refund_intent"}.get(rule, rule)
                control = match(old[phase][key], equivalent, fields)
                old_n += bool(control)
                destination = approved
                pending = [x for x in new[phase][approved] if x["rule"] == rule
                           and (not sources or x["field"] in fields)]
                if rule == "route":
                    destination = closure["targets"][name]
                    # check_closure independently resolved the final exact row.
                elif fields == ["concept"] and pending:
                    destination = closure["targets"][name]
                    assert not any(x["rule"] == rule for x in closure["concept_flags"][name])
                else:
                    assert not pending, (key, pending)
                rows.append(dict(phase=phase, report=key, item=number, rule=rule,
                                 fields=" + ".join(fields), requested=reports[key][number-1],
                                 original_match=int(bool(control)), replay_match=1,
                                 prompt=hits[0]["question"], approved=approved, closed_by=destination,
                                 still_at_source=int(bool(pending))))
                n += 1
            full += n == len(specifications)
            old_full += old_n == len(specifications)
            old_items += old_n
        for k, hits in new[phase].items():
            for hit in hits:
                if (k, hit["rule"], hit["field"]) not in used:
                    extras.append(dict(phase=phase, key=k, approved=k in final.values(), **hit))
        counts[phase] = dict(reports=len(reports), full=full, original_full=old_full, original_items=old_items,
                             owners=len({k.split("/")[0] for k in reports}),
                             items=sum(map(len, reports.values())), matched_fields=len(used),
                             original_prompts=sum(map(len, old[phase].values())),
                             prompts=sum(map(len, new[phase].values())),
                             accepted_prompts=sum(len(v) for k,v in new[phase].items() if k in final.values()))
    assert (counts["sources"]["full"], counts["sources"]["items"]) == (61, 120)
    assert (counts["merges"]["full"], counts["merges"]["items"]) == (7, 13)
    assert len(rows) == 133
    return rows, extras, counts
