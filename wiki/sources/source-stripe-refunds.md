---
title: "Stripe — Refund and Cancel Payments"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/refunds"
raw_files:
  - "stripe-refunds-2026-12-29.md"
  - "stripe-changelog-clover-2025-11-17-mb-way-twint-destination-details-for-refunds-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-remove-refund-from-partial-capture-and-payment-cancellation-flow-2026-11-07.md"
  - "stripe-changelog-basil-2025-05-28-paypal-refund-network-decline-code-2026-11-07.md"
  - "stripe-changelog-acacia-2024-10-28-refund-webhook-update-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-refunds-network-decline-code-2026-11-07.md"
  - "stripe-changelog-2019-05-16-renames-platform-payments-capability-card-payments-2026-11-07.md"
  - "stripe-api-refunds-create-2026-11-07.md"
  - "stripe-api-refunds-list-2026-11-07.md"
  - "stripe-api-refunds-update-2026-11-07.md"
  - "stripe-refunds-2026-11-07.md"
  - "stripe-refunds-2026.md"
tags: [stripe, refunds, cancel, paymentintent, arn, reversal, connect, webhooks, failed-refunds]
---

## December 29, 2026 · Refund and cancel payments

Cancel an eligible payment before completion at no cost or refund all or part of a successful payment up to the original charge amount. Stripe’s December guide expands the documented cancellation options for processing payments and gives differing descriptions of when underfunded card refunds expire.

- Refunds draw on the available Stripe balance. Insufficient funds cause non-card refunds to fail and card refunds to remain pending. If a pending refund fails with `failure_reason=insufficient_funds`, you must reimburse the customer another way. Pending sandbox refunds never expire and move no real money.
- Cancel eligible card refunds only in the Dashboard within 30 minutes of creation, before they reach the customer and provided they haven’t been processed as charge reversals. Refunding a payment doesn’t restore billing credit grants applied to its invoice.

> [!warning] Contradiction
> The 2026-12-29 introduction says a pending card refund fails if funds remain insufficient 45 days after creation (line 11). The failure table describes more than 45 days pending due to insufficient funds (line 103). The exact failure boundary remains unresolved.

The 2026-11-07 guide left the insufficient-funds expiry and short card refund cancellation period unquantified (lines 11, 99, 124). The 2026-12-29 guide gives differing expiry thresholds of 45 days after creation and more than 45 days pending, specifies a 30-minute cancellation window from creation for eligible card refunds, and adds the sandbox exception and billing credit warning (lines 11–15, 103, 128). API cancellation of a `processing` PaymentIntent went from US Bank Account only (2026-11-07, line 281) to ACH, ACSS, AU BECS, BACS, NZ BECS or SEPA within the method’s cancellation window (2026-12-29, line 285). Both guides cap cumulative refunds at the original charge and direct you to cancel a `requires_capture` PaymentIntent because its uncaptured charge cannot be refunded directly (2026-11-07, lines 27, 63 and 2026-12-29, lines 31, 67).

Evidence — [[raw/stripe-refunds-2026-12-29|Refund and cancel payments, December 29]] · 2026-12-29 lines 9–15, 31, 67, 103, 126–130, 255 and 279–287

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's refund and cancellation guide covers payment and Refund status, balance and destination rules, failure and tracing, and Connect. The 2026-11-07 capture adds the bank-details lifecycle for refunds that require action and a bank-debit duplicate-credit warning.

## Key Rules

- **Cancel a payment** before completion at no cost.
- **Refund** part or all of a successful payment through the Dashboard or the Refunds API. Total refunds cannot exceed the original charge. A refund might incur a fee and Stripe does not return the original processing fees.
- **Balance source** is the available Stripe balance. If it is insufficient, card refunds remain pending until funds are available and refunds for other payment method types fail.
- **Destination** remains the original payment method. The issuer handles refunds to expired or canceled cards, usually by crediting a replacement card or using an alternate method if no replacement is available. A refund can still fail.
- **Refund notifications** require the original charge to have been created on a Stripe customer with an email address stored and **Email customers for refunds** enabled. The bank-details request below is a separate workflow.

> [!note] 2026-05-11 and 2026-11-07 refund guides
> The May capture says fully refunded credit-card charges cannot be disputed or charged back. The November refund guide omits that sentence. The 2026-11-07 fraud-types guide separately preserves the fully versus partially refunded distinction and says a partially refunded card payment can still be disputed for its full amount. See [[source-stripe-disputes-fraud-types]] and [[disputes]].
>
> The May refund guide also describes issuing a refund from a payment details page and automatic or manual refund receipts. The November guide retains payment-details **cancellation** and conditional refund notifications. The two captures do not establish a policy or feature change from those omissions.

> [!warning] 2026-11-07 bank-debit refunds
> A merchant's proactive refund and a dispute initiated concurrently by the customer's bank can both credit the customer for the same transaction. Stripe directs merchants to the method-specific refund guidance for [SEPA Direct Debit](https://docs.stripe.com/payments/sepa-debit.md#refunds), [Bacs Direct Debit](https://docs.stripe.com/payments/bacs-debit.md#refunds), [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit.md#refunds), [ACSS (Canadian PADs)](https://docs.stripe.com/payments/acss-debit.md#refunds), [AU BECS Direct Debit](https://docs.stripe.com/payments/au-becs-debit.md#refunds), and [NZ bank account debits](https://docs.stripe.com/payments/nz-bank-account.md#refunds).

- [[source-stripe-api-refunds-object]] — Dated Refund object statuses, reference numbers and Connect fields.

### November 2026 Create Refund API

The [2026-11-07 Refund Create reference](https://docs.stripe.com/api/refunds/create) documents `POST /v1/refunds`. Its opening for payment refunds requires a Charge or PaymentIntent, and the parameter list marks each identifier individually optional. It separately lists `origin=customer_balance`, `customer` for the balance to refund from, and `currency`; the capture does not specify every allowed combination for customer-balance requests (lines 5–13 and 63–89).

- A partial `amount` is a positive integer in the smallest currency unit and is capped by the remaining unrefunded Charge amount. Multiple partial refunds can reach the full amount. The call errors for a fully refunded Charge, an amount above the remaining balance, or an invalid identifier. For card payments, the create prose describes returning funds to the original credit or debit card (lines 7–13, 63–64 and 109–111).
- `instructions_email` is for refund instructions to the customer on methods without native refund support, such as Konbini or PromptPay. `reason=fraudulent` adds the associated card and email to the Radar block lists (lines 75–78 and 91–96). See [[source-stripe-radar-lists]] and the separate method-specific guides above.
- `refund_application_fee` refunds the full application fee for a full Charge refund and a proportional amount for a partial refund. `reverse_transfer` reverses the transfer proportionally. Both are limited to the application that created the Charge (lines 98–104). See [[raw/stripe-changelog-2013-12-03-application-fee-refunds-proportional-charged-amount-2026-11-07]] for the historical December 2013 proportional application-fee adjustment on a Charge refund with `refund_application_fee=true`.

The `2026-10-28.endive` example creates a Charge for 1099 and requests a refund by Charge ID without supplying `amount`. Its illustrative response shows 1000 and `succeeded`. The mismatch leaves the amount calculation in this fixture unresolved (lines 19–29 and 33–57).

### November 2026 List Refunds API

The [2026-11-07 Refund List reference](https://docs.stripe.com/api/refunds/list) documents `GET /v1/refunds`, newest first, with optional `charge`, `payment_intent`, and creation interval filters. Use `starting_after` and `ending_before` to page through `data`. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no refunds remain. A nonexistent Charge ID raises an error (List lines 5–7 and 55–77).

> [!warning] Contradiction
> [Refund List line 7](../../raw/stripe-api-refunds-list-2026-11-07.md#L7) says the 10 most recent refunds are always available by default on the Charge object. The separate [2026-11-07 Charge object reference, lines 202–203](../../raw/stripe-api-charges-object-2026-11-07.md#L202-L203), describes the nullable `refunds` field as omitted by default and requested with `expand`. The captures leave default Charge behavior unresolved. Use the dedicated paginated Refund List endpoint to enumerate results.

The `2026-10-28.endive` example requests `limit=3` and illustrates a single succeeded Refund. See [[source-stripe-api-charges-object#Authorization, capture, refunds and balance|Charge refund fields]] for the separate Charge fields (List lines 11–53).

- [[source-stripe-refunds#May 2019 internal refunds on failed bank-pull payments]] — 2019-05-16 archived Stripe API reference. Bank-pull refund visibility under a mismatched capability URL.

### May 2019 internal refunds on failed bank-pull payments

The [May 16, 2019 changelog capture](https://docs.stripe.com/changelog/2019-05-16/renames-platform-payments-capability-card-payments) uses a capability-rename URL. Its November 7, 2026 snapshot contains a bank-pull refund note. It records that failed bank-pull payments stopped exposing internal system refunds in the main payment data and that List Refunds remained the lookup for those refunds (raw lines 1–13).

The note links to the Charge-filter anchor on the `2024-06-20` List Refunds reference. Its historical REST upgrade header uses `Stripe-Version: 2019-05-16` (raw lines 9 and 17–24). This is the dated lookup for internal refunds on bank-pull failure. For the distinct November Charge default visibility issue, see the contradiction above. For the mismatched path, see the [[source-stripe-api-changelog#Historical release references|Stripe API Changelog archive warning]].

### November 2026 Update Refund API

The [2026-11-07 Refund Update reference](https://docs.stripe.com/api/refunds/update) documents `POST /v1/refunds/{id}` with a required Refund ID. The only update argument is optional `metadata`. Omitted values stay unchanged. Post an empty value to clear one metadata key, or an empty value for `metadata` to clear all keys. Success returns the Refund. Invalid update parameters raise an error (lines 5–9 and 61–71).

The `2026-10-28.endive` example sets `metadata[order_id]`. The illustrated `succeeded` status and amount of 1000 are response values. The prerequisite Charge amount is 1099, but the update request supplies no monetary or status change (lines 15–26 and 31–59).

## Refunds That Require Action

For some methods without native refunds, including Konbini, PromptPay, Boleto and bank transfers, Stripe emails the customer for bank details before processing. The Refund object's `next_action` exposes the action type, the recipient and send time of the email, and the expiry.

| Event | Refund status |
| --- | --- |
| Refund created and customer emailed | `requires_action` |
| Customer submits bank details and Stripe starts processing | `pending` |
| Refund expected to reach the bank | `succeeded` |
| Bank returns funds to Stripe | `requires_action`; Stripe emails again for corrected details |
| No response by expiry | `failed` |
| Refund canceled while still awaiting details | `canceled` |

## Reversal vs Refund

Some refunds issued shortly after the charge appear as **reversals**. The original charge disappears from the statement without a separate credit. Reversals usually incur lower network fees, so IC+ users might see a cost difference. Check `destination_details[card][type] = 'reversal'` in the API or the refund's Timeline entry in the Dashboard.

## Refund Reference Numbers

Statement timing depends on the card network and issuer. The tracing section estimates approximately 5–10 business days for a credit, depending on the bank. Card refund references depend on financial partner support. An ARN (Acquirer Reference Number) can take up to seven business days from initiation and is unavailable for reversals. If the card network does not support ARN, Stripe attempts a STAN (System Trace Audit Number) or RRN (Retrieval Reference Number). Stripe or its partners can provide references for selected local methods.

Check the refund Timeline in the Dashboard, or retrieve the Refund or consume `refund.updated` for `destination_details`. Card references appear as `destination_details[card][reference]` together with type and availability when supplied.

- [[raw/stripe-api-refunds-retrieve-2026-11-07]] — Retrieve a Refund by Refund ID.

### November 2025 Clover MB WAY and TWINT refund destination details

The November 17, 2025 Clover changelog adds the `destination_details.mb_way` and `destination_details.twint` branches to the [[source-stripe-api-refunds-object#Tracing and Connect|Refund object]]. MB WAY destination details contain `reference` and `reference_status`. When the reference is available, Stripe says it can be shared with the customer to help trace the refund at their bank. The note says TWINT passed no specific reference at that release. It gives no exact reference-status values, reference availability guarantee or observed refund outcome. (November changelog lines 9–17 and 21–25.)

REST and the seven SDK change tables describe Refund object fields. They give no Create request change. The direct REST upgrade uses `Stripe-Version: 2025-11-17.clover`. For separate method guides see [[source-stripe-mb-way|MB WAY]] and [[source-stripe-twint|TWINT]]. This changelog gives dated object and tracing scope without establishing the first historical availability of refunds on either method. (Lines 21–78.)

## Failed Refunds

| Reason | Description |
| --- | --- |
| `charge_for_pending_refund_disputed` | Customer disputed the charge while the refund was pending. Stripe recommends accepting or challenging the dispute instead of refunding to avoid duplicate reimbursement. |
| `declined` | Declined by a financial partner. |
| `expired_or_canceled_card` | The payment method was canceled or expired. |
| `insufficient_funds` | A refund pending for insufficient funds expired. |
| `lost_or_stolen_card` | Original card was lost or stolen. |
| `merchant_request` | Business requested failure. |
| `unknown` | Unknown reason. |

A failed Refund has state `failed`, `failure_reason` and `failure_balance_transaction`. Stripe sends `refund.failed`. Stripe credits funds the bank returns back to the Stripe balance, or the platform's Stripe balance for Connect destination charges. Both captures give up to 30 days from the post date in failure handling and up to 30 days from requesting the refund in tracing.

### November 2024 Acacia refund network decline codes

The `2024-11-20.acacia` changelog adds a financial partner's `network_decline_code` for failed BLIK and Swish refunds. The REST table places it at `destination_details.blik.network_decline_code` and `destination_details.swish.network_decline_code` on the [[source-stripe-api-refunds-object|Refund object]]. Use it as a failure diagnostic alongside the general Refund fields discussed above. This release gives no code dictionary, retry rule or broader method coverage (changelog raw lines 5–21, 63–70).

### May 2025 Basil PayPal refund network decline code

The `2025-05-28.basil` release adds `destination_details.paypal.network_decline_code` on the Refund object to help diagnose why PayPal declined a refund. This is a PayPal-specific response field within the general failed-refund flow. The release defines no code dictionary or retry behavior. Its direct REST upgrade used `Stripe-Version: 2025-05-28.basil`. See [[source-stripe-paypal#Refunds, disputes and reporting|PayPal refunds, disputes and reporting]] for the product guide and the separate Acacia subsection above for BLIK and Swish. (May raw lines 7–21 and 63–72.)

## Cancel a Refund

- The Dashboard is the only supported channel for card-refund cancellation. Only some card refunds qualify, during a short window before the refund reaches the customer. Processed charge reversals are ineligible.
- Where Stripe needs banking information, the API or Dashboard can cancel the refund while details remain uncollected and the refund requires action.

Canceled refunds transition to `canceled` and include `failure_reason` and `failure_balance_transaction`. Funds for a canceled destination-charge refund go to the platform's Stripe balance.

- [[raw/stripe-api-refunds-cancel-2026-11-07]] — Cancel a Refund by ID, subject to the documented API scope.

## Cancel a PaymentIntent

For an uncaptured `requires_capture` charge, cancel the PaymentIntent. The guide lists `requires_payment_method`, `requires_capture`, `requires_confirmation`, `requires_action` and `processing` (US Bank Account only) as eligible API statuses. A succeeded PaymentIntent is ineligible. Dashboard payment cancellation applies to uncaptured payments or debit payments that have yet to be posted to the bank.

### March 2025 Basil partial capture and cancellation refund changes

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. Partial capture and manual or automated payment cancellation no longer create a linked `Refund` object for the reversal. The reversal object therefore no longer appears in the payment’s refund list, Charge responses, webhook payloads or Dashboard. This scope concerns partial capture and cancellation. The separate [[#November 2026 Create Refund API|explicit Refund operation]] has its own contract (changelog raw lines 9–33, 110–117).

- For an expired authorization, PaymentIntent `cancellation_reason` changes from `automatic` to `expired`. Payment cancellation now reports Charge `amount_captured=0` instead of `nil` and no longer reports `refunded=true` due to the cancellation. Neither partial capture nor cancellation updates `amount_refunded` under this change (changelog raw lines 35–43, 61–66).
- Partial capture produces one balance transaction showing the amount captured in place of the authorized amount. The release removes the separate transaction for the reversed amount and fees (changelog raw lines 45–48).
- These flows stop sending `charge.refunded` and `charge.refund.updated`; Stripe retains `charge.expired`, `charge.captured` and `payment_intent.canceled` for their respective flows. An applicable Radar payment review closes with reason `canceled` in place of `refunded` on payment cancellation (changelog raw lines 50–66).

The separate November 7, 2026 [[source-stripe-api-payment-intents-cancel|PaymentIntent Cancel reference]] says remaining `amount_capturable` is automatically refunded for a canceled `requires_capture` PaymentIntent. This describes the money effect. It does not establish that a linked Refund object is created. Its request enum lists only `duplicate`, `fraudulent`, `requested_by_customer` and `abandoned`. The March `expired` reason describes an authorization-expiration outcome (Cancel raw lines 5–11, 90–105).

See the [[source-stripe-api-charges-object#Authorization, capture, refunds and balance|Charge object]], [[source-stripe-api-payment-intents-capture|Capture API]], [[source-stripe-api-balance-transactions-object|Balance Transaction object]], [[source-stripe-api-events-types#Trigger distinctions|Event taxonomy]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Connect Behavior

| Charge type | Debited from |
| --- | --- |
| Direct charges | Connected account |
| Destination or separate charges and transfers | Platform. Reverse the associated transfers to recover the refund amount from connected accounts. |

- [[source-stripe-api-fee-refunds-create]] — Separate application fee refund endpoint.

- [[raw/stripe-changelog-2013-12-03-application-fee-refunds-proportional-charged-amount-2026-11-07]] — The historical December 2013 proportional application-fee adjustment on a Charge refund with `refund_application_fee=true`.

- [[source-stripe-connect-marketplace-tasks-refunds-disputes#November 2026 Marketplace refunds and disputes]] — Dated Marketplace refund, transfer reversal and dispute handling.

## Key Webhooks

`refund.created`, `refund.updated` (may include a tracing reference such as ARN), `refund.failed`, `charge.refunded`, `charge.dispute.funds_reinstated` and `review.closed`. See **Refund events** in either raw capture for specifics and deprecated events.

### October 2024 Acacia refund webhook coverage

The `2024-10-28.acacia` changelog extends `refund.created`, `refund.updated` and `refund.failed` to all refund types. The note says these events were previously sent only for refunds without a corresponding charge. It directs integrations to `refund.created` for refund details and the refund ID without an additional API call. It describes `charge.refunded` separately as the earlier charge-level signal (changelog raw lines 5–21, 71–78).

The REST table adds the three values to `Event.type` and to `enabled_events[]` on Webhook Endpoint Create and Update. SDK change tables cover different lists of these surfaces. See the [[source-stripe-api-events-types#Trigger distinctions|v1 event taxonomy]] for event descriptions. The release note gives no delivery order or duplicate-handling rules (changelog raw lines 25–67).

## Related Pages

- [[stripe-refunds]] — Stripe Refunds concept
- [[stripe]]
- [[disputes]] — dispute handling
- [[source-stripe-receipts]] — separate refund receipt guide
- [Bank transfer refunds](https://docs.stripe.com/payments/bank-transfers.md#refunds)

- [[source-stripe-api-credit-notes-create]] — Credit Notes for finalized invoices and separate refund caps.

## Raw Sources

- [[raw/stripe-refunds-2026-12-29|December 29, 2026 · Refund and cancel payments]]

- [[raw/stripe-changelog-clover-2025-11-17-mb-way-twint-destination-details-for-refunds-2026-11-07|November 17, 2025 Clover MB WAY and TWINT refund destination details changelog]]
- [[raw/stripe-changelog-basil-2025-03-31-remove-refund-from-partial-capture-and-payment-cancellation-flow-2026-11-07|March 31, 2025 Basil partial capture and cancellation changelog]]
- [[raw/stripe-changelog-basil-2025-05-28-paypal-refund-network-decline-code-2026-11-07|May 28, 2025 Basil PayPal refund network decline code changelog]]
- [[raw/stripe-changelog-acacia-2024-10-28-refund-webhook-update-2026-11-07|Refund event coverage, 2024-10-28.acacia]]
- [[raw/stripe-changelog-acacia-2024-11-20-refunds-network-decline-code-2026-11-07|Swish and BLIK Refund network decline codes, 2024-11-20.acacia]]
- [[raw/stripe-changelog-2019-05-16-renames-platform-payments-capability-card-payments-2026-11-07|May 16, 2019 failed bank-pull refund visibility change, captured November 7, 2026]]
- [[raw/stripe-api-refunds-create-2026-11-07|November Create a refund API, 2026-11-07]]
- [[raw/stripe-api-refunds-list-2026-11-07|November List all refunds API, 2026-11-07]]
- [[raw/stripe-api-refunds-update-2026-11-07|November Update a refund API, 2026-11-07]]
- [[raw/stripe-refunds-2026-11-07|2026-11-07 refund and cancellation guide]]
- [[stripe-refunds-2026]] — 2026-05-11 refund and cancellation guide (295 lines)
