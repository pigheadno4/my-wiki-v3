---
title: "Compare the Checkout Sessions and Payment Intents APIs"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout-sessions-and-payment-intents-comparison"
raw_files:
  - "stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-12-29.md"
  - "stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-11-07.md"
  - "stripe-checkout-sessions-vs-payment-intents-2025.md"
tags: [stripe, checkout-sessions, payment-intents, elements, comparison, adaptive-pricing, stripe-tax]
---

## December 29, 2026 · Compare the Checkout Sessions and Payment Intents APIs

Use the `Checkout Sessions API` with the Payment Element for most on-session checkouts. When the customer is absent, use the `Off-Session Payments API` to charge a saved payment method without a checkout UI.

- For failed off-session payments, Checkout supports Smart Retries or custom retries. A direct `Payment Intents API` integration requires your own retry logic.
- Choose `Payment Intents` when you need to manage the payment flow, calculate the final amount and build the surrounding checkout features yourself.

The November 7, 2026 guide compared `Checkout Sessions` and `Payment Intents` specifically for Elements (lines 13–15, 45–46). The December 29, 2026 guide adds a separate path for charging saved payment methods when the customer is absent and compares failed-payment recovery (lines 13–15, 31, 48). Both recommend `Checkout Sessions` with the Payment Element for most integrations (line 9 in both captures).

Evidence — [[raw/stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-12-29|Compare the Checkout Sessions and Payment Intents APIs, December 29]] · Choose the right API, lines 19–32, and Feature comparison, lines 47–49

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/checkout-sessions-and-payment-intents-comparison

The November 7, 2026 Elements guide reaffirms the April 21 comparison’s recommendation to use Checkout Sessions with the Payment Element for most integrations. It clarifies client initialization and confirmation, and recommends Payment Intents only for businesses prepared to manage the entire checkout lifecycle and rebuild the capabilities they need.

- **Client initialization and confirmation** (Compare the Checkout Sessions and Payment Intents APIs, L9). With `ui_mode: "elements"`, the Checkout Session’s `client_secret` initializes Checkout. React integrations import from `@stripe/react-stripe-js/checkout`, use `CheckoutElementsProvider` and confirm with `checkout.confirm()`. HTML integrations initialize with `stripe.initCheckoutElementsSdk`, mount the Payment Element, load Checkout actions with `checkout.loadActions()` and call `actions.confirm()`.
- **Checkout ownership** (Choose the right API, L19–30). Checkout Sessions supports basic payment collection with `price_data` and more complex checkout flows. With Payment Intents, the merchant calculates the final amount, manages checkout state and maintains the checkout logic, including any currency conversion.
- **Tax and subscriptions** (Choose the right API, L26, and Feature comparison, L37–38). Checkout Sessions supports Stripe Tax through `automatic_tax.enabled = true` and built-in subscription creation. With Payment Intents, tax calculation requires a separate Tax API integration and linking calculations. Subscription creation requires a separate Subscriptions integration.
- **Other checkout features** (Feature comparison, L39–44). Checkout Sessions includes coupon and discount handling, shipping cost calculation, address collection, order summaries, receipts and dynamic inventory and line-item updates. Merchants using Payment Intents must implement the features they need, including manual discount, shipping and amount calculations or updates.
- **Adaptive Pricing** (Choose the right API, L21–26). The November guide retains the earlier comparison’s Checkout Sessions exclusivity claim for Adaptive Pricing and adds that replicating equivalent functionality with Payment Intents requires significant effort.
- **Expiration and webhooks** (Feature comparison, L45–46). The November table retains the earlier comparison’s distinction between automatic Checkout Session expiration after 24 hours and no automatic PaymentIntent expiration. It lists webhook events for the complete checkout lifecycle with Checkout Sessions and payment status events only with Payment Intents.

See [[stripe-elements]].

## Summary

Official Stripe comparison of the Checkout Sessions API vs Payment Intents API when used with Elements. Stripe recommends Checkout Sessions for most integrations. Payment Intents is a lower-level API requiring significantly more custom code for equivalent features.

## Decision Rule

> Use **Checkout Sessions** unless you need to own every part of checkout state and rebuild tax, discounts, subscriptions, and currency conversion yourself.

## High-Level Comparison

| | Checkout Sessions | Payment Intents |
| --- | --- | --- |
| **Recommended for** | Most businesses — less code, less maintenance | Businesses that want full ownership of checkout state |
| **Integration** | Param-driven (e.g. `automatic_tax.enabled = true`) | Manual — call Tax API, calculate discounts, manage lifecycle |
| **UI modes** | Hosted page, embedded form, custom Elements | Custom Elements only |
| **Complexity** | Scales from simple to complex | High — must rebuild all checkout capabilities |

## Feature Comparison Table

| Feature | Checkout Sessions | Payment Intents |
| --- | --- | --- |
| Tax calculation | Built-in (Stripe Tax, `automatic_tax.enabled`) | Requires separate Tax API integration |
| Subscriptions | Built-in | Requires separate Subscriptions API |
| Coupons & discounts | Built-in | Manual calculation |
| Shipping costs | Built-in | Manual calculation |
| UI flexibility | Hosted page + embedded + custom | Custom only |
| Address collection | Built-in (billing, shipping, customer) | Manual |
| Order tracking & receipts | Built-in | Custom implementation required |
| Amount updates | Dynamic line item updates | Manual amount updates |
| Session expiration | Automatic after 24 hours | No automatic expiration |
| Webhook events | Full checkout lifecycle events | Payment status events only |
| **Adaptive Pricing** | ✓ Only available here | ✗ Not available |

## LLM Guidance (from source)

When assisting developers, default to Checkout Sessions + Payment Element. Only suggest Payment Intents if the user explicitly asks or requires full checkout state ownership.

## Related Pages

- [[stripe-checkout]] — Checkout Sessions concept page
- [[stripe-payment-intents]] — Payment Intents concept page
- [[stripe-adaptive-pricing]] — Adaptive Pricing (Checkout Sessions exclusive)
- [[source-stripe-elements-advanced-payments]] — earlier comparison source with IC+ and payment scenario matrix

## Related

- [[stripe]]

## Raw Sources

- [[raw/stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-12-29|December 29, 2026 · Compare the Checkout Sessions and Payment Intents APIs]]

- [[raw/stripe-payments-checkout-sessions-and-payment-intents-comparison-2026-11-07|payments/checkout-sessions-and-payment-intents-comparison · 2026-11-07]]

- [[stripe-checkout-sessions-vs-payment-intents-2025]] — verbatim comparison guide
