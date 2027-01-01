---
title: "Stripe — Sell prepaid usage credits with Checkout"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/metronome-credit-purchases"
raw_files:
  - "stripe-payments-checkout-metronome-credit-purchases-2026-12-29.md"
  - "stripe-payments-checkout-metronome-credit-purchases-2026-11-07.md"
tags: [stripe, checkout]
---

## December 29, 2026 · Sell prepaid usage credits with Checkout

Stripe Checkout can sell prepaid usage credits against an existing Metronome contract. Product mappings are optional and let you reuse existing Stripe products. Grant access only after Metronome signals commit creation.

- The private preview uses API version `2026-09-30.preview`. Create one immutable `metronome_commit` item for a single contract. Choose `commit_options` or `access_schedule` for each commit. (L34–53, L67–69)
- For fiat credits, omit `credit_type_id` and use the currency’s smallest unit. For custom units, supply the Metronome credit type ID and use native credit counts. Scheduled `price_amount` remains in the currency’s smallest unit. (L108–113, L168)
- The preview excludes Metronome customer and contract creation, recurring commit schedules and other listed features. Passing unsupported `payment_method_options` filters out both the method and its options. (L181–223)

> [!warning] Contradiction
> General Checkout guidance on fulfillment after payment success is insufficient for Metronome credits. Wait for Metronome’s `commit.create` even for synchronous payments. An asynchronous `checkout.session.completed` can precede payment success and commit creation. (L136–140)

November 7, 2026 instructed readers to verify product mappings and described the fallback without a mapping (L40). December 29, 2026 explicitly makes mappings optional and explains that they enable product reuse. The default remains a new Stripe product per transaction with the account’s default tax code (L40). Both captures retain the same entitlement rule (L136–140).

Evidence — [[raw/stripe-payments-checkout-metronome-credit-purchases-2026-12-29|Sell prepaid usage credits with Checkout, December 29]] · Before you begin, L34–40. Configure usage credits and Choose your UI, L42–53. Create a Checkout Session, L67–69. Grant access after commit creation, L136–140. Test your integration, L170–179.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 private-preview guide covers selling prepaid usage credits against an existing Metronome contract through Checkout. Stripe collects payment and coordinates prepaid commit creation after payment succeeds. Metronome’s `commit.create` webhook signals when to grant access.

## Key takeaways and detail locators

- **Access and setup.** Request early access by email. Use API version `2026-09-30.preview`, including the `Stripe-Version` header for direct HTTP requests. Create a Stripe Customer, configure the Metronome workspace and verify product mappings. Without a mapping, Stripe creates a product for each transaction and uses the account’s default tax code. (L11–20, L34–40)
- **Session creation.** The preview supports `ui_mode=hosted_page` by default or `ui_mode=form` for the embedded form. Create one immutable `metronome_commit` item containing one or more commits on the same contract. Checkout displays each commit separately. The hosted example creates the Session server-side using a protected secret key and redirects with HTTP 303 to `session.url`. (L51–53, L67–69, L106, L119–134)
- **Credit configuration.** Choose exactly one configuration per commit. `commit_options` offers predefined amounts, optional custom amounts and volume discounts. The matching tier discounts the entire selected access amount, and exactly one tier must have `up_to` set to `inf`. `access_schedule` fixes the payment amount and releases credits across one or more predefined periods. Timestamps must use RFC 3339 UTC strings aligned to hour boundaries. (L42–49, L104–106, L142–168)
- **Amount units.** For either configuration, omit `credit_type_id` for fiat credits and express access amounts in the smallest unit of `price_configuration.currency`. For custom units, supply the Metronome credit type ID and use native credit counts. The schedule’s `price_amount` always represents the payment in the currency’s smallest unit. (L108–113, L168)
- **Tax.** Automatic collection requires Stripe Tax setup and inclusive or exclusive tax behavior, either explicitly or through an account default. Supply separate tax codes when commits differ. The hosted request illustrates Adaptive Pricing and automatic tax. (L71–85, L115–117)
- **Entitlements.** An asynchronous `checkout.session.completed` event can precede payment success and commit creation. Wait for Metronome’s `commit.create` for both synchronous and asynchronous payments. Retrieve the current balance through the Metronome API. (L25–32, L136–140)

> [!warning] Contradiction
> The general Checkout fulfillment guidance allows paid digital credits to be granted after verified payment success. For this Metronome preview, payment success alone is insufficient. Wait for Metronome’s `commit.create` before granting credits. (L136–140)

- **Sandbox testing.** A Stripe sandbox Session routes the commit request to the Metronome sandbox. The guide calls for checking successful payment, tax and commit values, pending payments without early access, failed payments without commit creation, and custom amount boundaries. These are test cases, not reported results. (L170–179)
- **Feature limits.** The preview excludes Metronome customer and contract creation, contract and seat changes, recurring commit schedules, card installments and brand filtering, cross-sells, optional items, surcharging, Managed Payments, manual and dynamic tax rates, and customer-applied promotion codes and coupons. (L181–196)
- **Payment method filtering.** Checkout filters out ACSS Debit, Konbini, Swish and Vipps when supplied. Separately, passing unsupported `payment_method_options` removes both the corresponding method and its options. The latter list includes 13 methods, including PayPal, Klarna and US Bank Account. Inclusion on the options list alone does not establish that the method itself is unsupported. (L198–223)

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-metronome-credit-purchases-2026-12-29|December 29, 2026 · Sell prepaid usage credits with Checkout]]

- [[raw/stripe-payments-checkout-metronome-credit-purchases-2026-11-07|payments/checkout/metronome-credit-purchases · 2026-11-07]]
