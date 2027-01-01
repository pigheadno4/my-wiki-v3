"""Retrospective key for C72 only. Loaded after both scans have finished.

One space-delimited group per recorded required_changes item, in review order.
Each field listed within an item must independently raise that specific prompt.
A match locates a problem. It does not grade the whole semantically corrected claim.
"""
from pathlib import Path
import csv
import io
from adyen_refresh import RefreshEvidence, review_draft


SOURCE = {
    "6/1": "exposure_direction.details fulfillment_base.details deposit_return.current substitute_actor.caption",
    "13/1": "support_conditions.details omission.answer_2",
    "14/1": "account_selection.answer_1 new_example.answer_2",
    "15/1": "creation_cutoff.details",
    "24/1": "settlement_actor.details,answer_2 model_exclusivity.answer_1",
    "25/1": "failure_types.details financing_model.answer_1",
    "28/1": "sso_subject.details,answer_1",
    "31/1": "descriptor_opt_in.answer_1",
    "32/1": "payout_permissions.answer_2 partner_role.answer_2",
    "47/1": "download_actor.details disclosure_duty.answer_1",
    "54/1": "regional_duty.history",
    "54/2": "disclosure_size.details regional_duty.history",
    "57/1": "preselection_scope.details cancellation_trigger.answer_1",
    "65/1": "debug_build_scope.details",
    "75/1": "deprecation_date.change",
    "84/1": "sdk_error_origin.answer_1",
    "86/1": "currency_owner.details cross_border_currency.answer_1",
    "98/1": "limit_precedence.current,answer_1 limit_replacement.answer_1 operator_view.answer_1",
    "99/1": "deferred_auth.details initial_exemption.answer_1",
    "115/1": "renewal_floor.details renewal_consent.details",
    "117/1": "parent_actor.details,answer_1",
    "125/1": "rate_dimension.details",
    "127/1": "grant_flow.answer_2 test_owner.change",
    "128/1": "grant_overlap.change,answer_2 grant_status.answer_2 revocation_effect.answer_1",
    "129/1": "advance_geography.answer_1 prior_product.answer_2 reserved_amount.answer_2",
    "129/2": "renewal_trigger.answer_1",
    "130/1": "test_owner.details,change,answer_1,answer_2 setup_direction.answer_1",
    "133/1": "event_payload.answer_1 exclusive_action.answer_2",
    "137/1": "credit_reference.answer_1 regulator_capacity.answer_2 collateral_duty.history",
    "139/1": "renewal_identifier.details",
    "139/2": "event_namespace.answer_1",
    "140/1": "declined_transfer.details sender_eligibility.details",
    "141/1": "active_financing.answer_1 payout_clock.answer_1 manual_details.answer_1",
    "143/1": "test_document.details terms_confirmation.details action_path.answer_1",
    "145/1": "sales_language.details advance_pricing.details hosted_kyc.answer_1 returned_buyback.answer_1,answer_2",
    "206/1": "refund_permission.details",
    "252/1": "zero_auth_version.details,answer_1 link_domain.answer_1",
    "264/1": "setup_type.concept",
    "264/2": "editorial_instruction.change setup_type.concept",
    "271/1": "timeout_sequence.answer_2 retry_identity.answer_2",
    "285/1": "surcharge_scope.overview surcharge_integration.details,answer_1",
    "301/1": "sequence_optional.answer_1",
    "324/1": "set_size.details",
    "336/1": "device_identity.answer_2",
    "360/1": "challenge_sequence.details usage_denominator.caption",
    "361/1": "condition_join.current,answer_1 rule_examples.details",
    "373/1": "session_shape.answer_1",
}
MERGE = {
    "customer-area-iam/1": "sso_scope.diff:12",
    "customer-area-iam/2": "sso_optional.diff:12",
    "account-structure/1": "merchant_scope.diff:10",
    "sales-day-payout/1": "batch_clock.prior:10 refund_row.prior:14",
    "issuing/1": "enrollment.combined",
    "issuing/2": "oob_per_use.diff:13",
    "business-accounts/1": "sca_region.diff:9 cutoff_promise.diff:15",
    "capital/1": "decline_amount.combined sending_account.combined",
    "tokenization/1": "complete_pair.packet",
    "payment-method-variants/1": "complete_pair.packet",
    "webhooks/1": "webhook_order.prior:13 webhook_queue.diff:14",
    "3d-secure/1": "token_scope.diff:9",
}


def grade(inputs, scans, reviews, final):
    jobs, pairs, drafts, merges, _ = inputs
    ledger, counts, extra = [], {}, {}
    for stage, mapping in (("sources", SOURCE), ("merges", MERGE)):
        rejected = {k for k, r in reviews[stage].items() if r["verdict"] == "changes_requested"}
        assert rejected == {"adyen-" + k for k in mapping}
        items = 0
        approved_flags, other_flags = {}, {}
        for key, decision in reviews[stage].items():
            before = scans[stage][key]
            if key not in rejected:
                if before:
                    approved_flags[key] = before
                continue
            name = key.split("/")[0]
            cleared = final[name]
            after = scans[stage][cleared]
            expected = mapping[key.removeprefix("adyen-")].split()
            used = set()
            for n, (label, action) in enumerate(zip(expected, decision["required_changes"], strict=True), 1):
                rule, fields = label.split(".")
                targets = set(fields.split(","))
                found = [f for f in before if f["rule"] == rule and f["field"] in targets]
                assert {f["field"] for f in found} == targets, (key, n, label, before)
                used.update((rule, field) for field in targets)
                closure, check = cleared, after
                if rule == "setup_type":
                    # This is an old definition in the pinned concept. A later
                    # source draft alone never corrected it. Recheck the actual
                    # installed, independently reviewed dependency.
                    concept = Path(jobs[name]["concept"])
                    closure = final[concept.stem]
                    assert name in merges[closure][0].values()
                    assert any(f["rule"] == rule for f in after)
                    check = review_draft(RefreshEvidence(*pairs[name]), drafts[cleared][0],
                                         Path(jobs[name]["source_target"]).read_text(), concept.read_text())
                if rule == "complete_pair":
                    assert merges[key][1] == merges[cleared][1]
                    assert "supplement_sha256" not in merges[key][2]["related"]
                    assert "supplement_sha256" in merges[cleared][2]["related"]
                assert not any(h["rule"] == rule and (stage == "merges" or h["field"] in targets)
                               for h in check), (key, label, closure)
                items += 1
                refs = []
                for hit in found:
                    if stage == "sources":
                        docs = [(name, hit)]
                    else:
                        docs = [(merges[key][0][d["contributor"]], d) for g in hit.get("evidence", []) for d in g]
                    for job_id, locator in docs:
                        for prefix, index in (("raw", "current_line"), ("previous", "previous_line")):
                            if locator[index]:
                                refs.append(jobs[job_id][prefix + "_path"] + "#L" + str(locator[index]))
                if rule == "complete_pair":
                    refs = [str(Path("merge-review") / k / "context.json") for k in (key, cleared)]
                assert refs
                ledger.append(dict(stage=stage, attempt=key, item=n, recorded_change=action,
                                   cue=label, question=found[0]["question"], cleared_on=closure,
                                   evidence=" | ".join(dict.fromkeys(refs))))
            remaining = [f for f in before if (f["rule"], f["field"]) not in used]
            if remaining:
                other_flags[key] = remaining
        counts[stage] = dict(attempts=len(reviews[stage]), matched_reports=len(rejected), matched_items=items,
                             affected=len({k.split("/")[0] for k in rejected}),
                             first_returns=sum(k.endswith("/1") for k in rejected),
                             approved=len(reviews[stage])-len(rejected),
                             accepted_prompts=sum(map(len, approved_flags.values())),
                             other_returned_prompts=sum(map(len, other_flags.values())))
        extra[stage] = dict(accepted=approved_flags, additional_returned=other_flags)
    assert (counts["sources"]["matched_reports"], counts["sources"]["matched_items"]) == (47, 86)
    assert (counts["merges"]["matched_reports"], counts["merges"]["matched_items"]) == (12, 16)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(ledger[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(ledger)
    return counts, extra, buffer.getvalue()
