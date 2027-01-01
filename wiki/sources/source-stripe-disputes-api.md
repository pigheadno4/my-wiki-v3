---
title: "Stripe — Use the API to Respond to Disputes"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/disputes/api"
raw_files:
  - "stripe-api-disputes-object-2026-12-29.md"
  - "stripe-disputes-api-2026-12-29.md"
  - "stripe-changelog-basil-2025-08-27-add-preventions-to-dispute-2026-11-07.md"
  - "stripe-api-disputes-2026-11-07.md"
  - "stripe-api-disputes-object-2026-11-07.md"
  - "stripe-api-disputes-update-2026-11-07.md"
  - "stripe-disputes-api-2026-11-07.md"
  - "stripe-disputes-api-2026.md"
tags: [stripe, disputes, chargebacks, api, evidence, file-upload, webhooks]
---

## December 29, 2026 · The Dispute object

Use the Stripe `Dispute` object to inspect the disputed charge, evidence, case status and balance transactions affecting your Stripe account. The December reference gives no maximum transaction count and explicitly includes sandbox objects in `livemode=false`.

- The disputed amount can differ from the charge because of currency fluctuations or a partial dispute. The currency must be a supported lowercase three-letter ISO code. The expandable `payment_intent` can be null.
- `intended_submission_method` records intent. `prefer_manual` falls back to Smart Disputes when you have no evidence to add. `prefer_smart_disputes` falls back to the manual packet when Smart Disputes detects no Stripe evidence. Check `evidence_details` for submission information and `status` for the case outcome.
- When `is_charge_refundable` is true, you can still refund the disputed payment. After a full refund, no further funds are withdrawn from your Stripe account because of that dispute.

On November 7, 2026, `balance_transactions` described zero, one or two entries (lines 73–74). On December 29, 2026, it still describes withdrawals and reinstatements but omits the count (lines 73–74). Avoid assuming a two-entry maximum from the current reference. The edit does not establish that Stripe now returns more than two entries. November 7 described `livemode=false` for test mode (lines 121–122). December 29 explicitly covers all non-live objects, including sandbox objects, while retaining `true` for live mode (lines 121–122). The flag alone cannot identify a particular non-live environment.

Evidence — [[raw/stripe-api-disputes-object-2026-12-29|The Dispute object, December 29]] · The Dispute object, lines 9–60 for the example. Attributes, lines 70–83 for amount, balance transactions, charge and currency, 85–116 for evidence eligibility and submission intent, 118–131 for refundability, environment and payment references, and 133–167 for reasons and statuses.

## December 29, 2026 · Use the API to respond to disputes

You can retrieve a Stripe `Dispute` and update its structured `evidence` by dispute ID. For agents with command-line access, the guide explains how to attach files and stage evidence without sending a final response.

- Filter by `payment_intent` or `charge` when a payment has multiple disputes, then use the intended dispute’s unique `id`. Text evidence has a combined limit of 150,000 characters.
- In the agent workflow, use Stripe CLI 1.55.1 or later to upload each file with `--purpose=dispute_evidence`. Use Stripe MCP `stripe_api_write` to put each returned file ID in the most specific applicable evidence field, falling back to `uncategorized_file`. Check the user’s intent. Set `submit=false` to stage without sending or `submit=true` only on explicit request. Submission is final.

On November 7, 2026, the guide described file uploads and catch-all fields without an agent procedure (lines 59–65). On December 29, 2026, it retained that guidance and added CLI upload, MCP attachment and an explicit choice between staging and final submission for agents (lines 59–75). The text example now matches the existing `customer_email_address` curl field (both dates, lines 51 and 58).

Evidence — [[raw/stripe-disputes-api-2026-12-29|Use the API to respond to disputes, December 29]] · Update a dispute, lines 44–65. Upload and attach file evidence, lines 67–75. Multiple disputes on a single payment, lines 77–99. Handle dispute events, lines 101–103.

Related — [[stripe]] · [[stripe-disputes]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

Stripe's May 9 and November 7, 2026 guides describe API-based dispute retrieval, evidence updates, listing by a PaymentIntent or Charge, and webhook events. The November capture adds `charge.dispute.created` and says a Dispute exposes a Charge reference and a **nullable** PaymentIntent reference, but no direct invoice or subscription reference. For an associated subscription, the guide routes to a separate [subscription webhook procedure](https://docs.stripe.com/billing/subscriptions/webhooks.md#refund-events); it does not define that full procedure or prove that every dispute concerns a subscription. See [[disputes]]. See [[source-stripe-api-issuing-disputes]] for the separate Issuing API for disputes initiated by the card issuer.

## Core API operations

- **Retrieve a Dispute:** `GET /v1/disputes/{id}`; the May Node example uses `stripe.disputes.retrieve(id)`. The illustrative response includes evidence and `evidence_details.due_by` and `submission_count`. Its ellipsis means the displayed object is not a complete parseable response or a guarantee of a particular dispute state.
- **Update with evidence:** The guide updates a Dispute by ID with structured `evidence` fields. The May Node example uses `stripe.disputes.update(id, { evidence: {...} })`; the November curl example sends text and a file ID to `POST /v1/disputes/{id}`. Supplying fields through this operation does not itself prove evidence acceptance, final submission state, a won dispute, or returned funds.
- **List and select:** `GET /v1/disputes` can filter by `payment_intent` or `charge`; May shows corresponding Node `stripe.disputes.list(...)` examples and November shows curl. One payment can have multiple disputes, each with a unique Dispute ID. Use the returned Dispute ID to retrieve or update the intended case. A payment filter is not a subscription lookup.

The move from Node to curl illustrations changes the displayed example language, not an established SDK availability or REST-contract boundary. This guide does not document dispute acceptance, cancellation, issuer adjudication, or the final payment/subscription outcome.

- [[raw/stripe-changelog-clover-2025-09-30-dispute-submission-method-2026-11-07]] — 2025-09-30.preview reference. Dated Smart Disputes submission intent input and output fields.

### Stage or submit dispute evidence

The separate [2026-11-07 Update Dispute API reference](https://docs.stripe.com/api/disputes/update) documents `POST /v1/disputes/:id` with a required Dispute ID. In an evidence update, `submit=false` stages evidence on the dispute, visible in the API and Dashboard. Send another request with `submit=true` to submit it to the bank. The documented default is `true`. The reference says an updated evidence hash includes all of its fields for review and gives a combined 150,000-character limit (Update API lines 18–25, 84–91, 110–115).

The optional `intended_submission_method` distinguishes `manual`, `prefer_manual`, `prefer_smart_disputes`, and `smart_disputes`. With `prefer_manual`, Smart Disputes is used if the merchant has no evidence to add. With `prefer_smart_disputes`, the manual packet is used if Stripe evidence is not detected. See Update API lines 92–105 and [[source-stripe-smart-disputes-setup#Key API Fields]] for the scoped setup and evidence selection context.

The inquiry setup and `2026-10-28.endive` request fixture only illustrate a metadata change on a test-mode Dispute. The response has no evidence and a submission count of zero. It does not illustrate submitting evidence or resolving the dispute (Update API lines 11–25, 67–82).

- [[raw/stripe-changelog-endive-2026-09-30-page-limit-validation-dispute-evidence-2026-11-07]] — 2026-09-30.endive reference. Dated API dispute evidence page-limit handling.

## Dispute object API reference

The separate [2026-11-07 Dispute object reference](https://docs.stripe.com/api/disputes/object) distinguishes the expandable Charge from the nullable, expandable PaymentIntent. The disputed amount can differ from the Charge. The `balance_transactions` list can contain zero, one, or two entries for withdrawals and reinstatements (Object API lines 70–83, 127–131).

- **Statuses:** `warning_*` values describe inquiry states, including closure without formal dispute. The separate appeal states describe response required or under review after appeal evidence. `prevented` means the dispute did not advance to a formal chargeback. `won` and `lost` record whose favor the case resolved in. See lines 136–167 for the complete definitions and lines 9–60 for a test-mode `warning_needs_response` example.
- **Refundability:** A true `is_charge_refundable` means the disputed payment can still be refunded. The Object API also says that after a full refund, no further funds are withdrawn because of that dispute (lines 118–119). Keep that object-field scope separate from the [2026-11-07 withdrawal guide](https://docs.stripe.com/disputes/withdrawing), which describes financial chargebacks and says refunding waits for a favorable issuer decision despite the customer's withdrawal request (withdrawal guide lines 23, 33–37). See [[source-stripe-disputes-withdrawals]].
- **Evidence:** The Object API says updating any field in the `evidence` hash submits all its fields for review. The separate [Update API reference](https://docs.stripe.com/api/disputes/update) documents staging with `submit=false` and later submission with `true` (the default). Keep the hash scope separate from submission timing (Object API lines 97–101, Update API lines 89–90, 110–111).
- **Intended submission:** `intended_submission_method` distinguishes `manual`, `prefer_manual`, `prefer_smart_disputes`, and `smart_disputes`. `prefer_manual` falls back to Smart Disputes when you have no evidence to add. `prefer_smart_disputes` falls back to the manual packet when Stripe evidence is not detected. `smart_disputes` uses detected Stripe evidence without a manual packet. This nullable field is an intent, separate from evidence eligibility and actual submission. See Object API lines 85–116 and [[source-stripe-smart-disputes-setup]].

- [[raw/stripe-changelog-2014-08-20-disputes-include-multiple-balance-transactions-2026-11-07]] — 2014-08-20 historical Stripe API change. Disputes now include multiple balance transactions.

- [[raw/stripe-changelog-2014-08-20-disputes-provide-several-new-statuses-2026-11-07]] — 2014-08-20 historical Stripe API change. Disputes now provide several new statuses.

- [[raw/stripe-changelog-2014-11-20-disputes-reported-won-refunded-charge-2026-11-07]] — November 2014 archived rule that a dispute already won retains `won` when the charge is refunded.

- [[raw/stripe-changelog-2014-12-08-2026-11-07]] — Historical 2014-12-08 release navigator.

- [[raw/stripe-changelog-2014-12-08-disputes-include-evidence-details-object-2026-11-07]] — 2014-12-08 historical Stripe API note. Disputes now include an evidence_details object for evidence documentation.

- [[raw/stripe-changelog-2015-02-10-dispute-statuses-include-warning-closed-2026-11-07]] — 2015-02-10 historical Stripe API note. Dispute statuses now include the warning_closed value.

- [[raw/stripe-changelog-2017-02-14-charges-specify-dispute-associated-transaction-2026-11-07]] — 2017-02-14 historical Stripe API note. Charges now specify the ID for the dispute associated with a transaction, which can be expanded.

- [[raw/stripe-changelog-acacia-2024-09-30-disputes-case-type-card-2026-11-07]] — Acacia card dispute case type.

- [[raw/stripe-changelog-basil-2025-07-30-adds-smart-disputes-2026-11-07]] — 2025-07-30.preview reference. Preview Dispute smart_disputes response availability field with a mismatched nested href.

- [[raw/stripe-changelog-clover-2025-09-30-dispute-submission-method-2026-11-07]] — 2025-09-30.preview reference. Dated Smart Disputes submission intent input and output fields.

- [[source-stripe-smart-disputes-setup#September 2025 preview Smart Disputes recommended evidence restructuring]] — 2025-09-30.preview reference. Dated Smart Disputes evidence response structure.

- [[raw/stripe-changelog-dahlia-2026-07-29-dispute-payment-method-details-card-network-2026-11-07]] — 2026-07-29.dahlia reference. Dated Dispute card network readback reference.

### August 2025 Basil Dispute Preventions

The August 27, 2025 Basil changelog announces a `prevented` status and says that, after enrollment, Stripe can block or resolve disputes before a formal chargeback. The REST change table maps `block` and `resolution` to `Dispute.payment_method_details.card.case_type`. The `prevented` status is announced in the prose and has no separate row in that table. The direct header is `Stripe-Version: 2025-08-27.basil`. The note gives no enrollment mechanics, webhook mapping or evidence of a prevented chargeback. See [[source-stripe-disputes-prevention|Dispute prevention]] for its separate guide. (Changelog raw lines 9–21 and 59–66.)

The Python, Node.js and Go tables list card case-type binding changes. Ruby, PHP, Java and .NET list no binding change, separately from the release's package upgrade instructions. (Changelog raw lines 23–55.)

## Evidence types and limits

- Text evidence fields take strings; the **combined character count** across text-based evidence submissions is limited to **150,000**. File-based fields take a `file_upload` object ID. The May update example includes `customer_email_address`, `shipping_date`, and `shipping_documentation`; the November curl sample uses the same fields.
- For documents or images, upload with purpose `dispute_evidence` through the File Upload API, then use the resulting File_upload ID in a dispute evidence field. The guide points to separate file recommendations; it does not guarantee an upload will be accepted as sufficient evidence.
- For a single file or large plaintext evidence, both API captures name `uncategorized_file` and `uncategorized_text` as catch-all fields, while advising use of as many relevant specific fields as possible. This `uncategorized_file` fact comes from this API guide's May and November captures, as recorded in the scoped context resolution; it must not be attributed to a separate setup guide that lacks it.

- [[source-stripe-api-file-links-create]] — Separate FileLink creation and public URL eligibility. Dispute evidence fields use the File ID.

- [[source-stripe-connect-disputes#November 2026 Connect payment disputes]] — Dated direct and indirect dispute, fee and reversal responsibilities.

- [[source-stripe-connect-marketplace-tasks-refunds-disputes#November 2026 Marketplace refunds and disputes]] — Dated Marketplace refund, transfer reversal and dispute handling.

## Dispute-created event and subscription boundary

The November guide says Stripe sends `charge.dispute.created` when a dispute is created. The Dispute object has a `charge` reference and may have a `payment_intent` reference; `payment_intent` is nullable. It has no direct invoice or subscription reference. Follow the linked subscription webhook guide for any associated-subscription resolution, checking that guide's own version and null-ID conditions before implementing. Neither a Charge nor a PaymentIntent filter proves subscription association.

### Disputes REST event map

The separate [2026-11-07 Disputes REST family reference](https://docs.stripe.com/api/disputes) lists Update, Retrieve, List, and Close. The family routes Close to `POST /v1/disputes/:id/close`; use the operation reference for its own prerequisites and result (REST family lines 7–23).

| Event | Documented trigger |
| --- | --- |
| `charge.dispute.created` | The customer disputes a charge with their bank. |
| `charge.dispute.updated` | The dispute is updated, usually with evidence. |
| `charge.dispute.closed` | The dispute closes and the status changes to `lost`, `warning_closed`, or `won`. |
| `charge.dispute.funds_withdrawn` | Funds are removed from the account due to a dispute. |
| `charge.dispute.funds_reinstated` | Funds are restored after closure. The reference includes partially refunded payments. |

See REST family lines 25–40 for the exact triggers. Closure can have several outcomes, so a closure event alone does not establish funds reinstatement. See [[source-stripe-disputes-how-disputes-work]] for lifecycle context and [[source-stripe-disputes-responding]] for response options.

## Detail locators

- [[raw/stripe-disputes-api-2026-11-07|November 7, 2026 capture]]: retrieve/update and illustrative response lines 13–54; evidence types, 150,000-character limit and catch-all fields lines 56–65; multiple disputes and list filters lines 67–89; dispute-created event and nullable reference boundary lines 91–93.
- [[raw/stripe-disputes-api-2026|May 9, 2026 capture]]: Node retrieve/update examples lines 12–62; evidence fields and limits, including `uncategorized_file`, lines 64–73; multiple-dispute filtering and unique-ID guidance lines 75–105.

## Related

- [[stripe]]; [[disputes]]; [[source-stripe-disputes-responding]]; [[source-stripe-disputes-best-practices]]

- [[source-stripe-api-disputes-close]] — Dated Dispute Close endpoint.

- [[source-stripe-api-issuing-disputes-object]] — Issuer-side dispute object for Issuing transactions.

## Raw Sources

- [[raw/stripe-api-disputes-object-2026-12-29|December 29, 2026 · The Dispute object]]

- [[raw/stripe-disputes-api-2026-12-29|December 29, 2026 · Use the API to respond to disputes]]

- [[raw/stripe-changelog-basil-2025-08-27-add-preventions-to-dispute-2026-11-07|August 27, 2025 Basil Dispute Preventions changelog]]
- [[raw/stripe-api-disputes-2026-11-07|2026-11-07 Disputes REST family and events]]
- [[raw/stripe-api-disputes-object-2026-11-07|2026-11-07 Dispute object API reference]]
- [[raw/stripe-api-disputes-update-2026-11-07|2026-11-07 Update a dispute API reference]]
- [[raw/stripe-disputes-api-2026-11-07|November 7, 2026 dispute API guide]]
- [[raw/stripe-disputes-api-2026|May 9, 2026 dispute API guide]]
