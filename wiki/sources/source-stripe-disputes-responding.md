---
title: "Stripe — Respond to Disputes"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/responding"
raw_files:
  - "stripe-disputes-api-mastercard-compliance-2026-12-29.md"
  - "stripe-disputes-responding-2026-12-29.md"
  - "stripe-disputes-api-mastercard-compliance-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-submit-evidence-to-appeal-dispute-decision-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-06-24-mastercard-compliance-disputes-2026-11-07.md"
  - "stripe-disputes-responding-2026-11-07.md"
  - "stripe-disputes-responding-2026.md"
tags: [stripe, disputes, chargebacks, evidence, visa-ce-30, liability-shift, inquiries, dispute-response]
---

## December 29, 2026 · Mastercard compliance disputes

The December 29 guide places the Mastercard compliance case type at `payment_method_details.card.case_type` on the Dispute object. A business can close the dispute irreversibly as lost to avoid the network fee or explicitly acknowledge the fee when submitting evidence through the API.

- An issuer’s pre-compliance filing can escalate to a full Mastercard compliance case. Within the Mastercard context, the guide lists any of `payment_method_details.card.case_type=compliance`, `enhanced_eligibility_types` containing `mastercard_compliance`, or `reason=noncompliant`. The example shows `brand=mastercard` and all three indicators. The generic case type and reason alone do not establish the network.
- To contest, set `evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged=true` when submitting evidence with `Update a dispute`. Without acknowledgement, Stripe returns an error and leaves the evidence unsubmitted. The returned `evidence_details.enhanced_eligibility.mastercard_compliance.status` value `fee_acknowledged` confirms acknowledgement only.
- Stripe withdraws 500 USD or local equivalent from the business’s balance in addition to applicable Stripe dispute fees, typically within 1–2 days after submission. Stripe refunds the network fee if the business wins.

On November 7, 2026, the visible field label was `payment_method_details.case_type`, although the link target and JSON example already placed `case_type` under `card` (lines 19–38). On December 29, 2026, the label reads `payment_method_details.card.case_type`, matching that same target and example (lines 19–38). The edit clarifies where to read the field. It establishes no API schema migration or version change. The other indicators, irreversible closure and fee acknowledgement rules remain unchanged (both captures, lines 22–23, 40–54 and 72–98).

Evidence — [[raw/stripe-disputes-api-mastercard-compliance-2026-12-29|Mastercard compliance disputes, December 29]] · December 29, 2026, lines 9–13, 15–38, 40–46, 48–54 and 72–98. Testing examples are at lines 100–112.

## December 29, 2026 · Respond to disputes

A business can accept a dispute irreversibly in the Stripe Dashboard or send one initial evidence response before the deadline. Missing the deadline means automatic loss of the disputed funds, while **Under review** confirms Stripe sent the response and the issuer still has to decide.

- Check the exact Dashboard deadline, typically 7–21 days depending on the network. Verify the AI summary against the claim and issuer documents. If the customer reports withdrawing the dispute and you still want the funds back, send evidence by the deadline. If an inquiry escalates, send a new response to challenge the dispute.
- When available, Smart Disputes requires enough evidence to meet the form’s requirement and can be selected even with auto-respond off. For manual responses, **Combined evidence**, when shown, accepts one PNG, PDF or JPG without a Stripe completeness check. Stripe doesn’t automatically respond to Visa or Mastercard compliance disputes. If a form is available, explain compliance, review the evidence, select both acknowledgments and confirm. Contesting incurs an additional network fee refundable only on a win.

On November 7, 2026, **Counter dispute** opened a category-based form allowing at most one file per evidence type, with a combined 4.5 MB limit and a combined 19-page Mastercard limit (lines 95–115, 130–134). On December 29, 2026, **Respond to dispute** or **Resume dispute response** leads to manual or available Smart Disputes options, including an optional single combined file for manual responses when offered (lines 55–59, 71–85). The guide now spells out irreversible acceptance and compliance acknowledgments. It directs readers to pricing or their contract and no longer states the earlier file limits or 500 USD or local-equivalent compliance fee amount. These omissions establish no change to applicable limits or prices (November lines 49–57, 99–103, December lines 29–31, 55–61, 87–99).

Evidence — [[raw/stripe-disputes-responding-2026-12-29|Respond to disputes, December 29]] · December 29, 2026, lines 9–25, 27–39, 49–67, 69–105

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's November 7, 2026 responding guide covers the Dashboard response window, inquiries, Visa and Mastercard compliance disputes, eligible Visa CE 3.0 and possible 3D Secure liability shift, final evidence submission, fees, and issuer-decided outcomes. The Mastercard compliance section is new relative to the May capture; the other response mechanics remain substantially the same. This page does not verify account-specific fees, network policy outside the capture, or the Mastercard API procedure linked from it.

## Notification and Deadline

Stripe lists email, Dashboard, `charge.dispute.created` **when the integration receives events**, and push notification **when subscribed** as notification channels. The Disputes tab and details page show the category and case. An API route is linked for programmatic management. The usual response window is **7–21 days**, depending on card network; missing the actual deadline means automatic loss and no retrieval of the disputed funds. Review the dispute's own deadline.

Dashboard automation options listed are Stripe Workflows for custom no-code logic and Stripe Apps for fraud or chargeback management. Their listing does not mean either is configured on an account.

## Review the Category and Complaint

Review the Dashboard category or the Dispute object's `reason`, then gather evidence responsive to that category. If the bank supplied claim documents and the dispute remains open, the details page may allow **Review the claim details**. The page may also offer an email route to the account owner. Keep communication records if contacting them.

An **inquiry** can appear as a disputed payment in the Dashboard but is a pre-dispute stage. Respond to try to prevent a formal escalation. **Accepting an inquiry does not resolve it**; submit evidence to counter it. If it escalates to a chargeback, submit a **separate response** for that dispute.

## Compliance Disputes

| Network | November 2026 captured guidance |
| --- | --- |
| Visa | A contested Visa compliance dispute incurs a **500 USD or local-equivalent network fee**, in addition to applicable Stripe dispute fee or fees. Stripe returns that network fee if the business wins. Issuer-filed cases are called pre-compliance. The page links a separate Visa compliance API procedure. |
| Mastercard | A contested Mastercard compliance dispute incurs a **500 USD or local-equivalent network fee**, in addition to applicable Stripe dispute fee or fees. Stripe returns that network fee if the business wins. Issuer-filed cases are called pre-compliance; a filing can escalate to a full compliance case. The page links a separate Mastercard compliance API procedure, whose parameters are not established by this capture. |

The Mastercard section appears in the November capture, not the May capture. These network fees are distinct from Stripe's dispute received and dispute countered fees. Neither route guarantees a particular case will be won or a fee returned.

### June 2026 Dahlia Mastercard compliance dispute API

The June 24, 2026 Dahlia changelog identifies a Mastercard compliance dispute when `enhanced_eligibility_types` contains `mastercard_compliance`, or when both `payment_method_details.case_type=compliance` and `reason=noncompliant`. For automatic evidence workflows, Stripe advises checking the eligibility type before submission. The release describes two paths for that case (changelog raw lines 9–17).

- [[source-stripe-api-disputes-close#Overview|Close the dispute]] to avoid the Mastercard compliance network fee. The separate November Close reference says this accepts the dispute as lost and is irreversible ([Close raw lines 7–9](../../raw/stripe-api-disputes-close-2026-11-07.md#L7)).
- To contest, submit evidence with `evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged=true`. The response field `evidence_details.enhanced_eligibility.mastercard_compliance.status` has the documented values `requires_fee_acknowledgement` and `fee_acknowledged`. Stripe says the status changes to `fee_acknowledged` after acknowledgement and evidence submission. Stripe collects the network fee asynchronously and returns it if the merchant wins.

The REST table adds the Update evidence branch, returned evidence and eligibility branches, and the `mastercard_compliance` eligibility enum on the Dispute object. Direct REST upgrade uses `Stripe-Version: 2026-06-24.dahlia`. Acknowledgement is distinct from fee collection and outcome. The release supplies no fee amount, exact collection timing, error for missing acknowledgement or event contract (changelog raw lines 11–29 and 91–98). The November guide above separately describes fee amounts and Dashboard context. See [[source-stripe-disputes-api#Dispute object API reference|Dispute object]] for the versioned API reference route.

### November 2026 Mastercard compliance disputes API

The November 7 Mastercard API guide describes issuer-filed pre-compliance and possible escalation to a full compliance case. Its [[source-stripe-disputes-api#Dispute object API reference|Dispute object]] identification prose lists any of `payment_method_details.case_type=compliance`, `enhanced_eligibility_types` containing `mastercard_compliance`, or `reason=noncompliant`. The sample has all three, with `case_type` nested under `card` and `brand=mastercard` (November raw lines 9–38).

> [!warning] Identification wording differs by capture
> The [[#June 2026 Dahlia Mastercard compliance dispute API|June 24 Dahlia release]] lists `mastercard_compliance` eligibility or both compliance case type and noncompliant reason. It advises automatic evidence submitters to check the network-specific eligibility type. Keep the generic indicators in the guide's Mastercard scope. The sample does not establish that a generic field by itself identifies the card network (June raw lines 9–17; November raw lines 15–38).

- [[source-stripe-api-disputes-close#Overview|Close the dispute]] to acknowledge the loss and avoid this Mastercard network fee. Closing is irreversible (November raw lines 40–46).
- To contest, use [[source-stripe-disputes-api#Stage or submit dispute evidence|Dispute Update]] and set `evidence.enhanced_evidence.mastercard_compliance.fee_acknowledged=true` when submitting evidence. Without acknowledgement, Stripe returns an error and does not submit the evidence. The response status at `evidence_details.enhanced_eligibility.mastercard_compliance.status` changes to `fee_acknowledged`. This records acknowledgement (November raw lines 48–98).
- The network fee is 500 USD or local equivalent in addition to applicable Stripe dispute fees. Stripe says it withdraws the fee from the balance asynchronously after submission, typically within 1–2 days, and refunds it if the business wins. The guide gives no refund schedule. The [test card, PaymentMethod and token](../../raw/stripe-disputes-api-mastercard-compliance-2026-11-07.md#L100-L112) illustrate creation of a test dispute, the missing-acknowledgement error and simulated win/loss results (November raw lines 9–13, 48–54 and 100–112).

## Fraudulent Disputes: CE 3.0 and Liability Shift

For a **Visa 10.4 card-absent fraud** dispute, Stripe evaluates transaction history for Visa CE 3.0 eligibility. **If eligible**, it notifies the business in the Dashboard and dispute email and encourages evidence submission because eligibility **typically improves** win likelihood. It is not an automatic win.

For a fraudulent dispute that **might** be covered by 3D Secure liability shift, Stripe provides most available evidence, such as ECI. The existence of 3DS data alone does not establish that liability has shifted in a particular case; consider adding relevant evidence.

For an eligible Visa CE 3.0 response, look for **Required for CE 3.0** badges. In **most cases**, Stripe pre-populates required fields from transaction history. Do not edit fields already populated, since this might affect eligibility; fill empty required fields with the requested information. For a dispute that might have liability shift, Stripe populates 3DS/ECI information.

## Accept or Counter

**Accept dispute** tells the issuing bank that the business is not contesting the refunded amount. It is distinct from accepting an inquiry, which does not close the inquiry. **Counter dispute** opens the Dashboard evidence response form. The business can also use the separately linked API for programmatic handling. A cardholder may be asked to withdraw a dispute after an amicable resolution, but a withdrawal request is not itself a bank decision or a substitute for responding to a formal dispute.

If a business counters, a **dispute countered fee** applies **in addition to** the dispute received fee, except that the countered fee does not apply to businesses in **Mexico and Japan**. Stripe returns the countered fee if the business wins. The **dispute received fee** is generally not returned unless the Stripe contract says otherwise. These are separate from the conditional 500 USD or local-equivalent compliance network fees above. The issuing bank decides the outcome; review can take up to three months, and Stripe emails the decision when received.

## Submit Evidence in the Dashboard

There is **one final submission opportunity**. Stripe says it forwards the response and supporting files to the issuing bank immediately; after submission, the business cannot edit or add evidence. Prepare before submitting:

1. Open **Counter dispute** and explain why the claim is wrong and what product type was purchased. The response category and type help Stripe recommend evidence; product type may be captured automatically when the integration supports it.
2. Add evidence relevant to the category and argument. The form's sections vary by case; available background shipping, refund-policy, customer, and product data can pre-populate when the integration supports it. Fill missing relevant fields.
3. Assign each uploaded file an evidence type. Only **one file per type** can be submitted, so combine same-type items. Keep the combined files within **4.5 MB**. This responding capture says Mastercard evidence files have a combined **19-page maximum**; consult the actual case's applicable limit because the separate November best-practices capture describes dispute-specific page-limit checks.
4. Do not rely on external audio/video, requests to call or email for more information, or links to downloads/tracking; banks will not review that external content.
5. Acknowledge that the response is final and submit. Stripe formats the evidence for issuer consideration. If one payment has multiple disputes, consider each separately.

Submitting evidence is not the same as winning or receiving funds. See [[source-stripe-disputes-best-practices]] for the separate API compiled-PDF page-limit error on evidence updates.

See [[#September 2026 preview dispute appeals|the dated appeal evidence API]] for eligible disputes already in the appeal stage.

- [[raw/stripe-changelog-2014-12-08-disputes-include-evidence-details-object-2026-11-07]] — 2014-12-08 historical Stripe API note. Disputes now include an evidence_details object for evidence documentation.

- [[source-stripe-disputes-responding#September 2026 preview dispute appeals]] — 2026-09-30.preview reference. Dated dispute appeal evidence, response and outcome scope.

## Outcome and Status

After submission, Stripe describes the dispute as **under review**. This prose alone does not establish an exact API enum such as `under_review`. When the issuer decides, Stripe says it emails the outcome, emits `charge.dispute.closed`, and updates the Dashboard and Dispute object:

| Outcome | Meaning |
| --- | --- |
| `won` | Issuer overturned the dispute; the debited chargeback amount is returned through Stripe. The countered fee is returned where it applied. The received fee is generally retained unless the contract states otherwise; the page also says a dispute fee might be returned for Mexico businesses. |
| `lost` | Issuer upheld the dispute; the refund is permanent, and the dispute fee is not returned. |

The bank may provide additional decision documents under **View issuing bank response**. Neither a submitted packet nor the under-review stage proves bank acceptance, finality, or a win.

### September 2026 preview dispute appeals

The September 30, 2026 preview adds `evidence.appeal` on Dispute Update and the returned object for eligible disputes in `appeal_needs_response`. The card appeal branch accepts `reason_for_filing` and `supporting_files`. Regular dispute evidence cannot be updated during an appeal (preview raw lines 9–15 and 23–31).

Set `submit=false` to stage the reason and files separately or together. Set `submit=true` or omit the flag to submit. Submission requires a nonempty `reason_for_filing` and allows up to five optional file IDs uploaded with purpose `dispute_evidence`. After submission, the status changes to `appeal_under_review` and appeal evidence can no longer be updated. Stripe directs integrations to use `charge.dispute.updated` to detect appeal status changes and the evidence deadline (preview raw lines 17–19).

Direct REST uses `Stripe-Version: 2026-09-30.preview`. The release gives no full eligibility criteria, exact deadline field, validation error, fee treatment, or appeal outcome. See [[#Submit Evidence in the Dashboard|the separately documented initial evidence process]] for its own scope (preview raw lines 9–31 and 103–112).

- [[source-stripe-disputes-arbitration#November 2026 Stripe dispute arbitration]] — Dated arbitration eligibility, escalation and outcome scope.

## Related Pages

- [[disputes]] — dispute concept and response context
- [[stripe]] — provider overview
- [[source-stripe-disputes-how-disputes-work]] — lifecycle and inquiry context
- [[source-stripe-disputes-best-practices]] — evidence formatting and page-limit guidance
- [[stripe-3d-secure]] — authentication and possible liability shift

## Raw Sources

- [[raw/stripe-disputes-api-mastercard-compliance-2026-12-29|December 29, 2026 · Mastercard compliance disputes]]

- [[raw/stripe-disputes-responding-2026-12-29|December 29, 2026 · Respond to disputes]]

- [[raw/stripe-disputes-api-mastercard-compliance-2026-11-07|November 2026 capture]]

- [[raw/stripe-changelog-endive-2026-09-30-submit-evidence-to-appeal-dispute-decision-2026-11-07|September 30, 2026 preview dispute appeal evidence changelog]]
- [[raw/stripe-changelog-dahlia-2026-06-24-mastercard-compliance-disputes-2026-11-07|June 2026 Dahlia Mastercard compliance dispute API changelog]]
- [[raw/stripe-disputes-responding-2026-11-07|Stripe respond to disputes, 2026-11-07 capture]] — includes Mastercard compliance section
- [[raw/stripe-disputes-responding-2026|Stripe respond to disputes, 2026-05-09 capture]] — earlier Visa and response guidance
