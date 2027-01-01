---
title: "Stripe — Accept Stripe payments in your own UCP checkout"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/ucp"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-12-29.md"
  - "stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-11-07.md"
tags: [stripe, agentic-commerce, retail, ucp, checkout, shared-payment-tokens]
---

## December 29, 2026 · Use your own checkout

Sellers running their own UCP checkout can accept agent payments through `com.stripe.payments`. For cards, the agent supplies a Shared Payment Token (SPT) at checkout completion and the seller charges it through Stripe.

- Set `config.business_profile` to your Stripe profile ID and `config.environment` to `testmode` or `livemode`. Card tokenization requires a confirmed commerce relationship with each agent in the same environment.
- Advertise `apple_pay` in the Stripe handler and use `com.google.pay` for Google Pay completion. Wallet credentials are separate from SPTs.

On 2026-11-07, line 28 specified `sandbox` or `production` for `config.environment`. On 2026-12-29, line 28 specified `testmode` or `livemode`. The payment section was renamed from “Accept programmatic payments” to “Accept agentic payments” at line 32. The card payment and testing instructions remained unchanged on both dates (lines 34–96).

Evidence — [[raw/stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-12-29|Use your own checkout, December 29]] · Lines 18–30 cover prerequisites and handler configuration, lines 34–78 cover card completion and payment processing, and lines 80–96 cover sandbox and live testing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Stripe's November 7, 2026 seller guide describes accepting Stripe payments in a seller-run Universal Commerce Protocol (UCP) checkout. The seller owns its checkout and profile according to the UCP specification. This guide covers the Stripe payment portion and mentions REST and MCP as UCP transports (raw lines 7–16).

## Seller prerequisites and discovery

Use a Stripe account with a Stripe profile, a UCP checkout that accepts a payment instrument on completion, and a confirmed commerce relationship with each agent in the same environment. The handler requires that relationship for card tokenization. Advertise `com.stripe.payments` in the UCP profile with `config.business_profile` set to the Stripe profile ID and `config.environment` set to `sandbox` or `production` (raw lines 18–28).

Advertise `apple_pay` as an instrument in this handler. Use the separate `com.google.pay` handler for Google Pay completion. Wallet tokens have separate credential formats from Shared Payment Tokens (SPTs). See [[source-stripe-agentic-commerce-protocols-ucp-stripe-payments-handler]] for those formats (raw lines 26–30).

## Complete a card payment

The agent exchanges the card details with Stripe for an SPT scoped to the seller's checkout, Stripe profile, and checkout total. The seller receives the token in `credential.token` under a `card` payment instrument, with credential type `stripe_payment_token`. The instrument's `handler_id` matches the declared handler's ID in the seller profile (raw lines 32–62).

Create and confirm a PaymentIntent server-side with the checkout's `total` entry as the amount and the SPT in `payment_method_data[shared_payment_granted_token]`. Use a restricted key with PaymentIntents write permission and keep it outside the code. The example uses `Stripe-Version: 2026-09-30.preview`. On success complete the checkout. On failure return `payment_failed` with `recoverable` severity so the agent can request another method (raw lines 64–78).

## Test modes

The sandbox helper grants an SPT without an agent. Set usage limits for currency, maximum amount and expiration, then test for PaymentIntent success and receipt of a verified `shared_payment.granted_token.deactivated` webhook. The separate live procedure uses a one-time SPT from the seller's Link account through `link-cli` and charges the selected payment method (raw lines 80–96).

## Related Pages

- [[stripe]]
- [[stripe-agentic-commerce]]
- [[ucp]]
- [[stripe-shared-payment-tokens]]
- [[source-stripe-shared-payment-tokens]]
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works]] — ownership of retail stages

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-12-29|December 29, 2026 · Use your own checkout]]

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-ucp-2026-11-07|Seller-run UCP checkout guide, captured 2026-11-07]]
