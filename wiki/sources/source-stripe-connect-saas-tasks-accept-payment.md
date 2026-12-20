---
title: "Accept Direct Payments in Connect SaaS"
type: source
date_ingested: 2026-12-05
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/saas/tasks/accept-payment"
raw_files:
  - "stripe-connect-saas-tasks-accept-payment-2026-11-07.md"
tags: [stripe, connect, saas, direct-charges, checkout]
---

## November 2026 acceptance of direct charges in Connect SaaS

The November 7, 2026 [[stripe|Stripe]] task shows accepting direct shopper payments on a Merchant-configured connected account through Stripe-hosted Checkout. A client form calls a server endpoint. The server creates the Checkout Session with the connected Account ID in `Stripe-Account`, the purchase line items and `mode=payment`, then redirects the shopper to the returned Session URL. The account header identifies the connected account as merchant of record and applies its branding. The task documents up to 100 line items, an optional `payment_intent_data[application_fee_amount]` that transfers to the platform after payment completion, and substitution of `{CHECKOUT_SESSION_ID}` into `success_url` for server lookup and customer display. [Raw lines 5–50.](../../raw/stripe-connect-saas-tasks-accept-payment-2026-11-07.md#L5-L50)

### Reporting and account context

The capture says direct charges appear on the connected account and are absent from the platform’s general Dashboard and exports. It includes them in reports and Sigma for connected accounts the platform controls and documents API retrieval. [Raw line 52.](../../raw/stripe-connect-saas-tasks-accept-payment-2026-11-07.md#L52)

### Checkout events and tests

Handle payment events on the server because a shopper can leave the client before its callback and some payment methods confirm asynchronously. The guide’s general prose describes `checkout.session.completed` as payment completion. Its event table describes Checkout submission and authorization, with instructions to wait for success or failure. The table routes `checkout.session.async_payment_succeeded` to fulfillment and `checkout.session.async_payment_failed` to requesting a new order. Use the [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|separate Checkout fulfillment guide]] for the immediate and delayed payment paths. [Raw lines 54–68.](../../raw/stripe-connect-saas-tasks-accept-payment-2026-11-07.md#L54-L68)

The test fixtures cover card authentication and declines, immediate and delayed redirect payments, BLIK failures, bank debits and vouchers. For example, the SEPA Direct Debit failure scenario moves the PaymentIntent from `processing` to `requires_payment_method`. The success fixtures give test-specific timing. They demonstrate no observed payment, live payment-method eligibility or universal confirmation interval. [Raw lines 70–111.](../../raw/stripe-connect-saas-tasks-accept-payment-2026-11-07.md#L70-L111)

## Related Pages

- [[source-stripe-connect-charges#Direct and indirect charges|Connect charge context]]
- [[source-stripe-connect-build-full-embedded-integration#Direct charges and payment status|Separate Connect integration and payment-status guidance]]
- [[source-stripe-checkout-fulfillment#Delayed vs Immediate Payment Methods|Checkout fulfillment by payment timing]]
- [[source-stripe-connect-integrate-billing-connect#November 2026 hosted Connect SaaS quickstart|Hosted SaaS storefront and platform subscription quickstart]]

## Raw Sources

- [[raw/stripe-connect-saas-tasks-accept-payment-2026-11-07|November 7, 2026 Connect SaaS direct payment acceptance task]]
