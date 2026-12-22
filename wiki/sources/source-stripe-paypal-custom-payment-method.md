---
title: "Stripe Docs — PayPal custom payment method"
type: source
date_ingested: 2026-05-08
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/payment-methods/custom-payment-methods/paypal"
raw_files:
  - "stripe-payments-payment-methods-custom-payment-methods-paypal-2026-11-07.md"
  - "stripe-paypal-custom-payment-method-2025.md"
tags: [stripe, paypal, custom-payment-methods, cpmt, checkout, low-code]
date_updated: 2026-12-21
---

## November 2026 · payments/payment-methods/custom-payment-methods/paypal

The November 7, 2026 guide described a preview for adding PayPal as a custom payment method to existing full-page Checkout, embedded form and Elements integrations using a merchant-hosted adapter.

- Merchants needed their own PayPal account and had to host the Stripe-written adapter in their environment. Stripe routed PayPal payments from Checkout through that adapter (L9).
- Stripe charged adapter payment fees in addition to any PayPal fees. The guide directed merchants to merchant-hosted-adapter@stripe.com for pricing (L11–13).
- Merchants were directed to their dedicated account manager to request preview access (L17–19).

> [!warning] Contradiction
> The earlier global/non-EU decision rule overstated the guidance. Stripe recommended considering standard PayPal when processing PayPal transactions exclusively in supported European countries. The guide did not establish global adapter eligibility or prescribe the adapter for all other merchants (L15–19).

## Summary

Thin landing page introducing PayPal as a Stripe Custom Payment Method (CPM). Stripe provides a low-code adapter hosted in the merchant's environment that integrates PayPal natively with Checkout Sessions and hosted Checkout.

## Key Fact

Two PayPal integration paths via Stripe:

- **Standard PayPal PM** — for merchants exclusively processing PayPal in supported European countries
- **PayPal CPM adapter** (this page) — low-code solution for global/non-EU PayPal in Checkout Sessions and hosted Checkout

The adapter is hosted in the merchant's environment and integrates natively with Checkout for efficient orchestration.

## Related Pages

- [[stripe-custom-payment-methods]] — custom payment methods concept page (includes PayPal decision rule)
- [[source-stripe-paypal]] — standard PayPal PM overview (EU merchants)
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-payments-payment-methods-custom-payment-methods-paypal-2026-11-07|payments/payment-methods/custom-payment-methods/paypal · 2026-11-07]]

- [[stripe-paypal-custom-payment-method-2025]] — verbatim webpage content
