---
title: "Adyen Online Payment Refunds"
type: concept
category: technology
tags: [adyen, online-payments, refunds, webhooks]
---

## Definition

Adyen online-payment refunds return funds to a shopper after the payment has been captured. A merchant can use the Customer Area or submit a referenced Checkout API refund; unreferenced refunds require Adyen approval. Before capture, use cancellation, or use reversal when capture status is unknown.

## Lifecycle boundary

Refund validation is asynchronous. The September 15 guide described `REFUND`. December 27 distinguishes `REFUND` for referenced refunds from `REFUND_WITH_DATA` for unreferenced refunds. For either, `success: true` confirms validation and onward submission. Later rejection or reversal remains possible. For failed validation, review the reason and correct the problem if possible before resubmitting. [[source-adyen-docs-online-payments-refund]]

> [!warning] Contradiction
> The September unreferenced refund tables left `reference` unmarked. All five December variants require the merchant’s refund reference. This is distinct from the original payment reference. On `REFUND_WITH_DATA`, `originalReference` identifies the unreferenced refund request and `pspReference` identifies its capture. [[source-adyen-docs-online-payments-refund]]

> [!warning] Contradiction
> The captured [[source-adyen-api-explorer-webhooks-latest-post-refunded-reversed|REFUNDED_REVERSED API Explorer reference]] says the refunded amount was returned to “your bank account” (its raw line 7). The captured [[source-adyen-docs-online-payments-refund|online refund guide]] instead says funds have been returned to Adyen and are back in “your account” (September 15 line 659 and December 27 line 799). The destination wording remains source-qualified and unresolved; the event or receiver acknowledgement alone is not independent bank-credit proof.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> The November 2 wiki summary treated two limits on referenced refunds as conflicting. Both Checkout v72 TEST captures cap the requested amount at the authorized amount and cumulative partial refunds at the captured amount. Both limits can apply. Some methods disallow partial refunds. The `lineItems` row is marked optional but describes a broader partial-refund requirement alongside nine named methods. Neither capture establishes an exemption for unlisted methods. The errors here concern refunds. Use the separate reversal operation when capture status is unknown. [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-refunds]]
>
> For `enhancedSchemeData.airline.passengerName` on this refund request, November 2 gave a 20-character maximum with general truncation above 20. December 27 gives a 49-character maximum with truncation to 20 specifically for Visa clearing. The name is required within the airline object. The change in documentation does not date enforcement. [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-refunds]]

## Sources

- [[source-adyen-api-explorer-checkout-latest-post-payments-paymentpspreference-refunds]] — 2026-12-27 · The 2026-12-27 Checkout API v72 test-server reference covers merchant requests to refund a captured payment through POST /payments/{paymentPspReference}/refunds and the asynchronous REFUND webhook outcome.


- [[source-adyen-api-explorer-webhooks-latest-post-refund-failed]] — 2026-09-15-captured refund-failure event; API Explorer's scheme-rejection heading coexists with a BLIK example. See [[source-adyen-docs-online-payments-refund]] for original-payment versus refund-request PSP reference mapping.


- [[source-adyen-api-explorer-webhooks-latest-post-refunded-reversed]] — 2026-09-15-captured reversed-refund notification contract; its “your bank account” destination wording conflicts with the refund guide's Adyen/“your account” wording, and HTTP receipt is separate from event outcome.


- [[source-adyen-api-explorer-webhooks-latest-post-refund]] — 2026-09-15-captured REFUND webhook reference for refund-request result, item fields and an uncaptured-transaction failure example; HTTP acceptance is distinct from refund completion.


- [[source-adyen-api-explorer-webhooks-latest-post-postponed-refund]] — 2026-09-15-captured `Webhooks/latest` POSTPONED_REFUND event reference: refund postponed until after capture, Support enablement for the notification, and HTTP receiver acceptance separate from refund completion.


- [[source-adyen-api-explorer-payment-latest-post-refund]] — 2026-09-15 inactive Classic Payment API v68 POST /refund reference for captured-payment eligibility, partial-refund qualification, original PSP identity and received-for-processing response.


- [[source-adyen-docs-industries-peak-season-refunds]] — 2026-09-15 seasonal guide to reserve advice, asynchronous ecommerce/POS and always-referenced omnichannel refunds, offline constraints, and direct-merchant versus platform payout timing; request or schedule is not bank-credit proof.


- [[source-adyen-docs-online-payments-classic-integrations-modify-payments-cancel-or-refund]] — inactive Classic `/cancelOrRefund` guide for uncertain capture state, split and multiple-partial-capture exclusions, original payment reference, and webhook outcome boundary (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-modify-payments-refund]] — 2026-09-15 Classic Payment API refund guide for referenced and restricted unreferenced requests, asynchronous refund and failure events, and inactive endpoint scope.


- [[source-adyen-docs-online-payments-reversal]] — 2026-09-15 Adyen webpage guide to cancel-or-refund choice when capture state is uncertain, exclusions for multiple partial captures and split data, and request receipt versus asynchronous webhook and later refund exceptions.


- [[source-adyen-docs-online-payments-refund]] — 2026-12-27 · Adyen Online Payments guide to referenced and approved unreferenced refunds of captured payments and their Standard webhook outcomes.
