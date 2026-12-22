---
title: "Stripe — QRIS payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/qris"
raw_files:
  - "stripe-payments-qris-2026-11-07.md"
tags: [stripe, qris]
---

## Overview

The November 7, 2026 guide described QRIS as a single-use, real-time bank transfer method developed by Bank Indonesia. The approval-required preview covered merchants in Indonesia and the United States accepting IDR payments from customers in Indonesia through a digital wallet or banking app.

## Key takeaways and detail locators

- The guide listed B2B and B2C merchants as eligible and excluded Connect platforms and marketplaces. Accounts could undergo review after activation. Stripe’s website requirements for account activation still applied. Merchants could appeal QRIS restrictions through Stripe support. (L17–31)
- Domestic and cross-border payments supported IDR presentment. The minimum was USD 0.50 or its IDR equivalent, and the maximum was IDR 10,000,000.00. Prices had to end in `.00`. The guide listed immediate confirmation and settlement within four business days without naming the supported settlement currencies. (L13–14, L23–27, L33–40)
- Stripe recommended full-page Checkout and the Checkout Sessions API. The guide also listed Payment Links, embedded checkout, the Payment Element, in-app payments and Payment Intents. It excluded the Express Checkout Element, Payment Method Messaging Element, Managed Payments, Billing, Invoicing, Customer Portal, Radar, Terminal and Connect. (L87–108)
- Recurring and off-session payments, Setup Intents and Payment Intents with `setup_future_usage` were unsupported. The guide also excluded extended, flexible extended, incremental and decremental authorizations, reauthorization, manual capture, partial capture, multiple captures and overcapture. (L42–56, L109–111)
- On desktop and mobile, Stripe redirected the customer to a QR code page. The PaymentIntent remained in `requires_action` while the customer scanned the code and approved payment within 15 minutes. The guide did not specify the timeout outcome. After approval, the PaymentIntent changed to `succeeded` and the customer returned to the merchant’s configured URL. The merchant verified the status before displaying confirmation. (L112–128)
- Merchants could request full or partial refunds within 45 days of payment. Multiple partial refunds could total up to the original amount. Refunds usually took minutes and could take up to 24 hours. Merchants could check the Dashboard or Refund `status`. Stripe sent `refund.updated` or `refund.failed` events and instructed merchants to verify webhook signatures. A failed refund returned the amount to the merchant’s Stripe balance, and the merchant had to refund the customer another way. (L67–79)
- Customers could not file chargebacks, and disputes did not trigger withdrawals from the merchant’s Stripe balance. Customers had to contact the merchant directly, who could issue a full or partial refund. (L81–85)
- Statements used the Stripe account’s public business name. QRIS ignored custom `statement_descriptor` values. (L130–134)
- Merchants using Stripe front-end products could enable QRIS in payment method settings. The guide linked to separate instructions for integrations that listed payment methods manually. (L136–140)

## Related

- [[stripe]]
- [[stripe-qris]]

## Raw Sources

- [[raw/stripe-payments-qris-2026-11-07|payments/qris · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-qris-accept-a-payment-2026-11-07|payments/qris/accept-a-payment · 2026-11-07]] — Accepting QRIS payments in Indonesia with Checkout, Elements or Direct API
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)
