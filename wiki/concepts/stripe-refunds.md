---
title: "Stripe Refunds"
type: concept
category: technology
tags: [stripe, refunds, cancel, arn, reversal, failed-refund, connect, paymentintent]
---

## Overview

Refunds return funds to the original payment method. Processing fees are not returned. Refunds use the available Stripe balance (not pending); insufficient balance causes card refunds to go pending and other PM refunds to fail.

## Cancel vs Refund

| | Cancel | Refund |
| --- | --- | --- |
| When | Before completion | After success |
| Cost | Free | Processing fees not returned |
| How | Cancel PaymentIntent | Create Refund object |

The 2026-05-11 refund guide says a fully refunded credit-card charge cannot be disputed or charged back. The 2026-11-07 refund guide omits that sentence. The separately captured fraud-types guidance distinguishes fully refunded from partially refunded card payments, which can still be disputed for their full amount. See [[source-stripe-disputes-fraud-types]].

The November refund guide warns that a merchant's proactive bank-debit refund and an overlapping dispute initiated by the customer's bank can yield two credits. See the payment-method routes in [[source-stripe-refunds]].

## Reversal vs Refund

A refund issued shortly after the charge may appear as a **reversal**. The original charge disappears from the statement without a separate credit. Reversals usually incur lower network fees, so IC+ users might see a cost difference. Check `destination_details[card][type] = 'reversal'` in the API.

## Refund Reference Numbers (ARN/STAN/RRN)

Where supported, customers can give their bank a refund reference. The card ARN can take up to seven business days and is unavailable for reversals. Stripe attempts STAN/RRN when networks lack ARN support. Selected local payment methods have separate references. Check `destination_details[card][reference]` for card refunds.

- [[source-stripe-refunds#November 2025 Clover MB WAY and TWINT refund destination details|November 2025 Clover MB WAY and TWINT refund destination details]] — MB WAY has method-specific reference fields and tracing when available. The same dated release gives no specific TWINT reference.

## Failed Refunds

7 failure reasons: `charge_for_pending_refund_disputed`, `declined`, `expired_or_canceled_card`, `insufficient_funds`, `lost_or_stolen_card`, `merchant_request`, `unknown`. When a bank or issuer returns failed refund funds, Stripe credits them to the Stripe balance. The guides give an up-to-30-day estimate from the post date in failure handling and from the request in tracing. Webhook: `refund.failed`.

For `charge_for_pending_refund_disputed`, Stripe recommends accepting or challenging the dispute instead of refunding to avoid duplicate reimbursement.

- [[source-stripe-api-refunds-object|2026-11-07 Refund object reference]] — nullable statuses, pending and failure reasons, `next_action`, and Connect reversal fields.

- [[source-stripe-refunds#November 2024 Acacia refund network decline codes|November 2024 Acacia refund network decline codes]] — 2024-11-20.acacia changelog for failed BLIK and Swish refund network diagnostics.

- [[raw/stripe-changelog-basil-2025-04-30-refund-pending-reason-2026-11-07]] — 2025-04-30.basil reference. Refund pending_reason and three documented returned reasons.

## Cancel a Refund

- **Card refunds**: the Dashboard is the only supported channel. Only some card refunds qualify, during a short window before the refund reaches the customer. Processed charge reversals are ineligible.
- **Refunds awaiting bank details**: the API or Dashboard can cancel eligible refunds while `requires_action` and details remain uncollected. The November guide gives examples including Konbini, PromptPay, Boleto and bank transfers. See the state and retry workflow in [[source-stripe-refunds]].

## Cancel a PaymentIntent

Valid statuses: `requires_payment_method`, `requires_capture`, `requires_confirmation`, `requires_action`, `processing` (only for ACH, ACSS, AU BECS, BACS, NZ BECS or SEPA within the payment method’s cancellation window, per the [[source-stripe-refunds#December 29, 2026 · Refund and cancel payments|December 29 guide]]). Cannot cancel after success.

## Connect

- Direct charges → connected account debited
- Destination / separate charges → platform debited (reverse transfers to recover from connected accounts)

Stripe's November 7, 2026 [[source-stripe-api-application-fees|Application Fees overview]] says `application_fee.refunded` covers partial and full refunds of a platform application fee, whether the fee is refunded as part of a charge refund or directly.

- [[source-stripe-api-fee-refunds-create]] — November 2026 direct refund API for platform application fees, including partial refunds and the remaining-amount limit.

- [[source-stripe-api-transfer-reversals-create#Create a reversal]] — Connect Transfer Reversal creation and its separate linked refund and platform-balance behavior.

- The [[source-stripe-refunds#November 2026 Create Refund API|Refund Create API]] limits application-fee refunds and transfer reversals to the application that created the Charge.

- [[source-stripe-api-transfer-reversals|November 2026 Transfer Reversals API]] — separate Connect transfer reversal and its balance constraints.

- [[source-stripe-api-transfer-reversals-object]] — Connect Transfer Reversal object and related Charge refund references.

## Key Events

`refund.created`, `refund.updated` (ARN added here), `refund.failed`, `charge.refunded`, `review.closed`.

- [[raw/stripe-api-refunds-2026-11-07]] — Refunds v1 endpoint map and Refund resource event locators.

- [[source-stripe-refunds#October 2024 Acacia refund webhook coverage|October 2024 Acacia refund webhook coverage]] — 2024-10-28.acacia changelog for the expansion of refund-object events to refunds with a corresponding charge.

## Sources

- [[source-stripe-refunds]] — full refund and cancel guide: mechanics, failed reasons, reversal, ARN, Connect, events

- [[source-stripe-api-credit-notes-create#Credit allocation and existing refunds]] — 2026-11-07 Credit Note Create REST reference for invoices with independent Refund API amounts.

- [[source-stripe-refunds#May 2019 internal refunds on failed bank-pull payments|May 2019 bank-pull refund visibility]] — historical List Refunds lookup for internal refunds on failed bank-pull payments.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview#December 29, 2026 · Adds PaymentRecord support to Refunds|Adds PaymentRecord support to Refunds]] — Stripe `2026-12-16.preview` changelog for creating and filtering Refunds by Payment Record ID with Off-Session Payments API or Orchestration access.

- [[source-stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay#December 29, 2026 · Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay|Adds refund reference tracking for Klarna, PayPal, and Afterpay Clearpay]] — Stripe `2026-10-28.endive` changelog for Klarna, PayPal, and Afterpay Clearpay refund reference tracking in API responses and events.
- [[source-stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi#December 29, 2026 · Adds refund reference tracking for Bizum and UPI|Adds refund reference tracking for Bizum and UPI]] — Stripe `2026-11-18.endive` changelog for tracking Bizum and UPI refund references through Refund API responses and webhook events.

- [[source-stripe-api-refunds-object#December 29, 2026 · The Refund object|The Refund object]] — Refund object reference for Connect application attribution, expansion and null handling
- [[source-stripe-api-fee-refunds-create#December 29, 2026 · Create an application fee refund|Create an application fee refund]] — December 2026 Stripe REST reference for refunding a collected Connect application fee up to its remaining unrefunded amount.

- [[source-stripe-refunds#December 29, 2026 · Refund and cancel payments|Refund and cancel payments]] — Stripe’s December 2026 refund and cancellation guide covers conflicting insufficient-funds expiry thresholds, card refund cancellation deadlines and API cancellation of processing PaymentIntents.
