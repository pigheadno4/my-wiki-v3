---
title: "Stripe: Set Up Future Klarna Payments"
type: source
date_ingested: 2026-05-06
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/klarna/set-up-future-payments"
raw_files:
  - "stripe-changelog-basil-2025-06-30-klarna-saved-payment-methods-2026-11-07.md"
  - "stripe-klarna-set-up-future-payments-2025.md"
tags: [stripe, bnpl, klarna, buy-now-pay-later, subscriptions, setup-intent, recurring, on-demand]
---

## Overview

The 2026-05-06 full [[stripe]] guide describes saving a Klarna PaymentMethod for later subscription renewals or on-demand purchases. Reuse requires attaching the PaymentMethod to a Customer and customer authorization of the billing agreement. This guide excludes Stripe Billing integrations; for those, use Stripe's Klarna for subscriptions guide. Klarna payment options vary by use case and buyer country. See [[stripe-bnpl]].

The 2026-11-07 capture at the same canonical URL is a variant index for Checkout, Direct API, iOS, Android and React Native. It supplies navigation only; the functional details below remain attributed to the 2026-05-06 full capture. The indexed variant bodies were not captured here.

## Key takeaways from the 2026-05-06 guide

- **Set up and attach:** Checkout `mode: 'setup'` saves without charging. A custom Direct API UI uses a PaymentIntent with `setup_future_usage` when taking an initial payment, or a SetupIntent when only saving, including a trial. Attach the reusable PaymentMethod to a Customer. The guide's client examples confirm the Intent and redirect the buyer to Klarna for authorization.
- **Verify authorization:** A Checkout `success_url` visit or redirect return alone is insufficient. Use webhooks or retrieve the Intent status. After `payment_intent.succeeded` or `setup_intent.succeeded` and `succeeded` status, store the resulting PaymentMethod ID for reuse. Failure events return the Intent to `requires_payment_method`. A created Intent, client secret, or `requires_action` redirect is not proof of authorization or a successful charge.
- **Subscription reference:** Pass subscription details in `payment_method_options.klarna.subscriptions` during setup and reuse the same `reference` for later charges; if a line item includes `subscription_reference`, its value must match or an error results. Details help expose applicable Klarna options, including Pay in 3/4 only for subscriptions of particular lengths, subject also to use case and buyer country; they do not guarantee a specific option.
- **Renewals:** For the guide's off-session renewal PaymentIntent, use the saved Customer and PaymentMethod IDs with `off_session: true` and `confirm: true`, specify a `return_url`, and send updated subscription details and line items with the same reference. Authentication required during an off-session attempt causes an error. This is a flow-specific instruction, not a universal API requiredness claim.
- **On-demand:** The dated guide's charge example uses `off_session: false` for a customer in checkout. Its `payment_method_options.klarna.on_demand` details, such as expected amounts and frequency, are optional information intended to help underwriting and authorization rates; neither approval nor improved rates are guaranteed.
- **Upgrade and revocation:** The optional upgrade flow reauthorizes with the same reference through a PaymentIntent with `setup_future_usage` or a new SetupIntent and requires completing Klarna's redirect. For Klarna-app deactivation, handle `mandate.updated` and detach the PaymentMethod; also detach for a customer-initiated removal in your UI when supported. Detachment emits `payment_method.detached`.

- [[source-stripe-payment-line-items#October 2025 Clover Klarna line-item references]] — 2025-10-29.clover reference. Dated Klarna line-item reference and separate API surfaces.

## June 2025 Basil Klarna saved payments API scope

The `2025-06-30.basil` changelog announces saving Klarna payment methods and charging them later on- or off-session through Stripe Billing, through Payment Intents with `setup_future_usage`, or through Setup Intents. It gives examples of subscriptions, combining a physical sale with a subscription, and later on-demand payments. The May 2026 implementation guide above covers the separate Direct API and Checkout setup flows. (June raw lines 7–17.)

- `payment_method_options.klarna.subscriptions` is added to Checkout Session Create and to PaymentIntent Create, Confirm, and Update. `payment_method_options.klarna.on_demand` is added to the same three PaymentIntent requests. (Lines 25 and 27.)
- `klarna` is added under the Mandate object’s `payment_method_details` and under `payment_method_options` on SetupIntent Create, Confirm, Update and the returned object. (Line 26.)
- The Klarna-specific PaymentIntent field `payment_method_options.klarna.setup_future_usage` expands from literal `none` to `none`, `off_session`, or `on_session` on Create, Confirm, Update and the PaymentIntent object. This row describes the nested method-specific option. (Line 31.)

The PHP SDK section lists no change. Other binding rows vary by language, and the direct REST upgrade used `Stripe-Version: 2025-06-30.basil`. The release gives no universal eligibility or authentication rule and records no authorized future payment. (June raw lines 33–107 and 109–118.)

## Detail locators

- Full guide scope, Buyer-country variation and Customer attachment: [[raw/stripe-klarna-set-up-future-payments-2025|2026-05-06 full guide]], lines 8–20 and 41–45.
- Checkout setup, subscription reference and conditional options: same raw, lines 55–134; redirect, Session retrieval and post-setup status: lines 136–224.
- Renewal, on-demand and revocation: same raw, lines 226–337; optional upgrade/removal: lines 698–792.
- Direct API initial-payment, trial and save-only paths: same raw, lines 794–1030; Stripe.js redirect example uses `dahlia`: lines 1032–1129.
- Dated native examples: iOS 13+ at lines 1742–1765, Android SDK `23.7.0` example at lines 2385–2428, and React Native iOS return URL conditions at lines 3040–3128. Sandbox country and outcome tables begin at lines 339–345 and do not establish current eligibility.

- [[raw/stripe-changelog-basil-2025-06-30-klarna-saved-payment-methods-preview-2026-11-07]] — 2025-06-30.preview reference. Klarna saving and the Order Create and Update scope distinct from the named Basil release, with subscriptions and on_demand on Order inputs and setup_future_usage on listed Order inputs and readback.

## Related

- [[stripe-bnpl]] — Klarna within Stripe's BNPL method map
- [[stripe-klarna]] — subscription integration and its separately dated source

## Raw Sources

- [[raw/stripe-changelog-basil-2025-06-30-klarna-saved-payment-methods-2026-11-07|June 30, 2025 Basil Klarna saved payments changelog]]
- [[raw/stripe-klarna-set-up-future-payments-2025|2026-05-06 full Klarna future-payments guide]] — factual workflow evidence, including Checkout, Direct API and mobile variants; retained capture has 3751 lines and repaired italic term markup.

## Related raw API references

- [[raw/stripe-payments-klarna-set-up-future-payments-2026-11-07|2026-11-07 Klarna future-payments variant index]] — navigation only to Checkout, Direct API, iOS, Android and React Native variants; no functional behavior is inferred from this index.
