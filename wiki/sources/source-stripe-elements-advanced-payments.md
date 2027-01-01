---
title: "Stripe: Build an Advanced Payments Integration (Elements)"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/advanced"
raw_files:
  - "stripe-payments-advanced-2026-12-29.md"
  - "stripe-payments-advanced-2026-11-07.md"
  - "stripe-elements-advanced-payments-2025.md"
tags: [stripe, elements, checkout-sessions, payment-intents, advanced-payments, appearance-api, ic-plus]
---

## December 29, 2026 · Build an advanced integration with Elements and the Payment Intents API

Build a custom payment flow with `Stripe Elements` and the `Payment Intents API` when you need your own checkout components and infrastructure. Your integration manages checkout state, calculates costs and handles changes in `PaymentIntent` status.

- Stripe recommends `Checkout Sessions` with the Payment Element for most integrations. `Adaptive Pricing` is exclusive to `Checkout Sessions`, and reproducing other checkout features with `Payment Intents` requires significant work.
- Use `Setup Intents` to save details for a later charge or `Payment Intents` to save them during payment. Separate authorization and capture lets you place a hold and capture funds later.

On November 7, 2026, the guide compared both APIs in feature and payment scenario tables (L5–13, L19–53). On December 29, 2026, it focuses on building with `Payment Intents`, spells out who manages checkout state and replaces the tables with design and implementation links (L5–25). Both recommend `Checkout Sessions` for most integrations and reserve `Adaptive Pricing` for that API (both L9). The omitted tables do not establish changes in support or IC+ eligibility.

Evidence — [[raw/stripe-payments-advanced-2026-12-29|Build an advanced integration with Elements and the Payment Intents API, December 29]] · L9–15 and Build a custom payment flow, L17–20. Choose when you collect payment, L45–53.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/advanced

The November 7, 2026 Elements guide recommends Checkout Sessions with the Payment Element for most web integrations. Adaptive Pricing is exclusive to Checkout Sessions. The November comparison corrects the April 21, 2026 notes’ claim of functional parity by listing custom payment methods and multi-step payment flows only for the Payment Intents integration.

- **API choice** (Build an advanced payments integration, L9–13, and Features and availability, L25). Checkout Sessions supports basic payment collection using `price_data` and fuller checkout flows with line items and tax. Payment Intents requires significantly more code because the integrator builds checkout features.
- **Client initialization and confirmation** (Build an advanced payments integration, L9). With `ui_mode: "elements"`, the Checkout Session’s `client_secret` initializes Checkout. React integrations import from `@stripe/react-stripe-js/checkout`, use `CheckoutElementsProvider` and confirm with `checkout.confirm`. HTML integrations initialize Checkout with `stripe.initCheckoutElementsSdk`, mount the Payment Element, load actions through `checkout.loadActions()` and confirm with `actions.confirm()`.
- **Shared interface and payment methods** (Features and availability, L21–34). Both paths embed Elements on the merchant’s site and support extensive Appearance API customization, dynamic display of 40+ payment methods, Dashboard management without coding and Link. The guide directs readers to separate documentation for individual payment method support.
- **Shared payment scenarios** (Compare payment scenario support, L42–45). Both paths support setting up future payments, saving payment details during payment, placing holds and finalizing payments on the server.
- **IC+ pricing restriction** (Compare payment scenario support, L47–53). The November matrix retains the April notes’ IC+ pricing requirement for multicapture, overcapture, extended authorization and incremental authorization on both paths.

> [!warning] Contradiction
> The April 21, 2026 notes list custom payment methods and multi-step payment flows for both APIs. The November 7, 2026 Elements matrix marks both unsupported for Checkout Sessions and supported for Payment Intents (Features and availability, L32, and Compare payment scenario support, L46). The matrix alone does not establish whether a PaymentIntent or SetupIntent accepts the `custom` type. Consult the separate Custom Payment Methods guide for integration support and the Payment Methods API reference for type compatibility.

See [[stripe-elements]].

## Summary

Overview and feature comparison of Stripe's two integration paths for custom payment UIs using Elements: Checkout Sessions API (recommended) vs Payment Intents API (maximum control). Both use the same Elements UI and Appearance API.

## Key Takeaways

- **Checkout Sessions API + Elements** = recommended for most integrations; low coding; Stripe handles checkout features
- **Payment Intents API + Elements** = maximum control; most coding — you build all checkout features yourself
- Both paths use the same Elements UI and Appearance API (same visual customization capability)
- **Functional parity**: both support 40+ payment methods, Dashboard PM management, Link, same payment scenarios
- **IC+ only** (both APIs): Multicapture, Overcapture, Extended authorization, Incremental authorization

## Feature Comparison

| Feature | Checkout Sessions API | Payment Intents API |
| --- | --- | --- |
| UI | Elements | Elements |
| Integration effort | Low coding | Most coding (build checkout yourself) |
| Hosting | Embed on site | Embed on site |
| UI customization | Appearance API | Appearance API |
| 40+ payment methods | ✓ | ✓ |
| Dashboard PM management | ✓ | ✓ |
| Link | ✓ | ✓ |
| Custom payment methods | ✓ | ✓ |

## Payment Scenario Support (both APIs)

- Set up future payments
- Save payment details during payment
- Place a hold on a payment method (auth + capture)
- Finalize payments on server
- Multi-step payment flow

**IC+ only**: Multicapture, Overcapture, Extended authorization, Incremental authorization

## Checkout Customization (both APIs)

- Appearance API for look + feel
- Dashboard-managed payment methods
- One-click checkout options (express checkout buttons)
- Email receipts
- Collect additional info (shipping, taxes)
- Subscriptions, save future payments, save during payment

## When to Choose Each

| | Checkout Sessions API | Payment Intents API |
| --- | --- | --- |
| Best for | Most integrations | Highly custom flows |
| Effort | Low | High |
| Built-in features | Stripe handles many checkout concerns | You build everything |
| Equivalent to | Checkout Elements (embedded form) | Full DIY |

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page (Checkout Elements = Checkout Sessions + Elements UI)
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive

## Related

- [[stripe]]

## Raw Sources

- [[raw/stripe-payments-advanced-2026-12-29|December 29, 2026 · Build an advanced integration with Elements and the Payment Intents API]]

- [[raw/stripe-payments-advanced-2026-11-07|payments/advanced · 2026-11-07]]

- [[stripe-elements-advanced-payments-2025]] — Feature matrix: Checkout Sessions vs Payment Intents for Elements integrations, payment scenario support, IC+ features

## Related raw API references

- [[raw/stripe-payments-advanced-dynamic-updates-2026-11-07|payments/advanced/dynamic-updates · 2026-11-07]]
