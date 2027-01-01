---
title: "Wero (Stripe)"
type: concept
category: technology
tags: [stripe, wero, germany, eur, bank-redirect, authenticated]
---

## Definition

Wero (`wero`) is a single-use, real-time B2C payment from a bank account. Customers authorize in the Wero app or a Wero-enabled banking app. Activation is immediate subject to review. Confirmation is immediate and the standard payout schedule applies. The May 5, 2026 overview listed German customers. November 7 and [[source-stripe-wero#December 29, 2026 · Wero payments|December 29]] list Belgium, France, Germany, Luxembourg and the Netherlands. December marks 30 Stripe account countries as preview and excludes B2B. The separate [[stripe-ideal|iDEAL/Wero]] route uses `ideal` and has its own migration guidance.

**Amount and currency.** EUR only. The [[source-stripe-wero#December 29, 2026 · Wero payments|December 29 overview]] gives a 0.50 EUR minimum and 100,000.00 EUR maximum. November described a bank-dependent maximum.

## Payment Flow

1. Customer selects Wero at checkout
2. Stripe redirects to Wero authentication page
3. On desktop, the customer scans the QR code using the Wero app or a Wero-enabled banking app while the browser waits. On mobile, the customer selects one of those apps and is redirected to it.
4. The customer authorizes the payment in the selected app.
5. Wero confirms the payment immediately after authorization. The customer returns to the site to see the result.

## Key Properties

- **Recurring**: No
- **Disputes.** November described no support. As of December 29, full and partial disputes depend on the customer’s bank. A payment can be disputed more than once. Handle each dispute separately.
- **Manual capture.** The May method overview says No and November says Yes. The November overview gives no capture procedure or authorization window.
- **Refunds.** Full and partial refunds are documented, with multiple partial refunds up to the original amount. May states up to two years and November specifies 730 days from payment.
- **Connect.** Both method overviews list support. November also lists prohibited or restricted categories, including payment facilitators processing for sub-merchants.
- **Checkout**: Payment mode only (not subscription or setup mode)
- **Payment Links**: Yes
- **Elements**: Yes (ECE not supported)
- **Onboarding.** Both guides describe Dashboard enablement. May invites contact via an interest form and November omits the invitation. The separate November cross-method overview lists public preview.

## Integration

**Checkout** — The [[source-stripe-wero-accept-payment|May 5 guide]] uses `payment_method_types: ['wero']`, `currency: 'eur'` and `mode: 'payment'` only. Listen for `checkout.session.completed`. The [[source-stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method#December 29, 2026 · Adds support for Wero, a pan-European payment method|`2026-12-16.endive` release notes]] specify `allowed_payment_method_types` for Checkout Session creation and `payment_method_types` for Payment Link creation.

**Elements**: `stripe.confirmPayment()` with Payment Element + `return_url`.

**Direct API**: `stripe.confirmWeroPayment(clientSecret, { payment_method: { billing_details: { name, email } }, return_url })` → redirect to Wero auth page.

**Server-side manual**: create PaymentMethod (`type=wero`) + confirm PI → `requires_action` + `next_action.redirect_to_url`.

**Auth session** — The May 2026 acceptance guide gives one hour for authentication. A failed or expired PaymentIntent returns to `requires_payment_method`. Offer another payment method for retry, with card given as an example. See [[source-stripe-wero-accept-payment]].

**Key error codes**: `payment_intent_invalid_currency`, `payment_method_customer_decline`, `payment_intent_redirect_confirmation_without_return_url`.

## Sources

- [[source-stripe-wero]] — primary source: payment flow, properties, business countries, refunds, limits, product support
- [[source-stripe-wero-accept-payment]] — May 2026 Checkout, web Elements and Direct API guide with return-path and retry details. The November 2026 selector links six implementation routes.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method#December 29, 2026 · Adds support for Wero, a pan-European payment method|Adds support for Wero, a pan-European payment method]] — Stripe `2026-12-16.endive` release note on Wero bank-redirect integration, manual capture, five customer countries and API upgrades

- [[source-stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support#December 29, 2026 · Adds support for the Wero bank redirect payment method|Adds support for the Wero bank redirect payment method]] — Stripe `2026-10-28.preview` release note on accepting Wero bank redirects, the three-country customer limit and API upgrade steps

- [[source-stripe-wero#December 29, 2026 · Wero payments|Wero payments]] — December 2026 standalone Wero guide for B2C payments in preview account markets, EUR limits, app authorization, refunds and bank-dependent disputes
