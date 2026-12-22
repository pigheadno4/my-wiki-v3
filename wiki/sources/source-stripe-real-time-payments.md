---
title: "Stripe: Real-Time Payments Overview"
type: source
date_ingested: 2026-05-06
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/real-time"
raw_files:
  - "stripe-payments-real-time-2026-11-07.md"
  - "stripe-real-time-payments-2025.md"
tags: [stripe, real-time-payments, paynow, payto, promptpay, swish, pay-by-bank]
date_updated: 2026-12-21
---

## November 2026 · payments/real-time

The November 7, 2026 overview described how customers transfer funds through an intermediary and compared product and API support for six real-time payment methods. Both matrices included UPI, which Stripe still described as a beta in India and directed interested users to contact Stripe to join.

- Stripe sent the customer an identifier showing the amount due. The customer paid through an app or third-party service, which contacted the customer’s bank to secure the funds. The statement listed the app or service as the payment type (L11–21).
- The country list included Brazil without assigning it to Pay by Bank. The November matrix listed Mobile Payment Element support for Pay by Bank, a change from May (L11, L25–27).
- Checkout subscription mode was excluded for Pay by Bank, PayNow, PromptPay and Swish. The latter three also excluded setup mode (L25–34).
- The `send_invoice` restriction applied to Subscriptions and Invoicing for Pay by Bank, PayNow and PromptPay, and to Subscriptions for Swish. Swish Invoicing was unsupported. PayTo and UPI listed both products without specifying a collection method (L25–34).
- All six methods supported PaymentIntents and excluded manual capture. Only PayTo and UPI listed SetupIntents and `setup_future_usage` support. The future-use footnote limited supported methods outside cards and bank debits to `off_session` (L38–47).
- The API matrix marked Pay by Bank, Swish and UPI as requiring redirects. Confirmation might require a `return_url` indicating where to send the customer after payment (L38–47).

> [!warning] Contradiction
> The earlier summary credited PayTo with Express Checkout Element support, but both the May and November product matrices marked it unsupported. The earlier blanket `send_invoice` restriction also exceeded the marked cells in both tables. November listed no Express Checkout Element support for any of the six methods (L25–34).

See [[stripe-real-time-payments]].

- [[stripe]]

## Summary

Overview and support matrices for Stripe's 5 real-time payment methods (Pay by Bank, PayNow, PayTo, PromptPay, Swish). UPI (India) in beta. PayTo is the standout with SetupIntents, setup_future_usage, and Express Checkout Element support.

## Key Details

**5 real-time methods**: Pay by Bank (Brazil), PayNow (Singapore), PayTo (Australia), PromptPay (Thailand), Swish (Sweden). UPI (India) in beta.

**No manual capture** for any method.

**Redirect required**: Pay by Bank and Swish only.

**PayTo standout**: only real-time method with SetupIntents, `setup_future_usage`, and Express Checkout Element.

**PayNow**: also supports Terminal.

**Subscriptions/Invoicing**: only via `send_invoice` collection method.

## Raw Sources

- [[raw/stripe-payments-real-time-2026-11-07|payments/real-time · 2026-11-07]]

- [[stripe-real-time-payments-2025]] — verbatim webpage content (44 lines)
