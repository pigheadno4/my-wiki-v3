---
title: "Stripe — Refund and Cancel Payments"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/refunds"
raw_files:
  - "stripe-api-refunds-list-2026-11-07.md"
  - "stripe-refunds-2026-11-07.md"
  - "stripe-refunds-2026.md"
tags: [stripe, refunds, cancel, paymentintent, arn, reversal, connect, webhooks, failed-refunds]
---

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

### November 2026 List Refunds API

The [2026-11-07 Refund List reference](https://docs.stripe.com/api/refunds/list) documents `GET /v1/refunds`, newest first, with optional `charge`, `payment_intent`, and creation interval filters. Use `starting_after` and `ending_before` to page through `data`. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no refunds remain. A nonexistent Charge ID raises an error (List lines 5–7 and 55–77).

> [!warning] Contradiction
> [Refund List line 7](../../raw/stripe-api-refunds-list-2026-11-07.md#L7) says the 10 most recent refunds are always available by default on the Charge object. The separate [2026-11-07 Charge object reference, lines 202–203](../../raw/stripe-api-charges-object-2026-11-07.md#L202-L203), describes the nullable `refunds` field as omitted by default and requested with `expand`. The captures leave default Charge behavior unresolved. Use the dedicated paginated Refund List endpoint to enumerate results.

The `2026-10-28.endive` example requests `limit=3` and illustrates a single succeeded Refund. See [[source-stripe-api-charges-object#Authorization, capture, refunds and balance|Charge refund fields]] for the separate Charge fields (List lines 11–53).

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

## Cancel a Refund

- The Dashboard is the only supported channel for card-refund cancellation. Only some card refunds qualify, during a short window before the refund reaches the customer. Processed charge reversals are ineligible.
- Where Stripe needs banking information, the API or Dashboard can cancel the refund while details remain uncollected and the refund requires action.

Canceled refunds transition to `canceled` and include `failure_reason` and `failure_balance_transaction`. Funds for a canceled destination-charge refund go to the platform's Stripe balance.

## Cancel a PaymentIntent

For an uncaptured `requires_capture` charge, cancel the PaymentIntent. The guide lists `requires_payment_method`, `requires_capture`, `requires_confirmation`, `requires_action` and `processing` (US Bank Account only) as eligible API statuses. A succeeded PaymentIntent is ineligible. Dashboard payment cancellation applies to uncaptured payments or debit payments that have yet to be posted to the bank.

## Connect Behavior

| Charge type | Debited from |
| --- | --- |
| Direct charges | Connected account |
| Destination or separate charges and transfers | Platform. Reverse the associated transfers to recover the refund amount from connected accounts. |

- [[source-stripe-api-fee-refunds-create]] — Separate application fee refund endpoint.

## Key Webhooks

`refund.created`, `refund.updated` (may include a tracing reference such as ARN), `refund.failed`, `charge.refunded`, `charge.dispute.funds_reinstated` and `review.closed`. See **Refund events** in either raw capture for specifics and deprecated events.

## Related Pages

- [[stripe-refunds]] — Stripe Refunds concept
- [[stripe]]
- [[disputes]] — dispute handling
- [[source-stripe-receipts]] — separate refund receipt guide
- [Bank transfer refunds](https://docs.stripe.com/payments/bank-transfers.md#refunds)

- [[source-stripe-api-credit-notes-create]] — Credit Notes for finalized invoices and separate refund caps.

## Raw Sources

- [[raw/stripe-api-refunds-list-2026-11-07|November List all refunds API, 2026-11-07]]
- [[raw/stripe-refunds-2026-11-07|2026-11-07 refund and cancellation guide]]
- [[stripe-refunds-2026]] — 2026-05-11 refund and cancellation guide (295 lines)
