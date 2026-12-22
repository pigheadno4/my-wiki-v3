---
title: "Stripe — MoMo payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/momo"
raw_files:
  - "stripe-payments-momo-2026-11-07.md"
tags: [stripe, momo]
---

## Overview

The November 7, 2026 guide described one-time and recurring MoMo wallet payments in VND for customers in Vietnam. It listed US Stripe accounts as the business scope and offered a preview waitlist subject to eligibility review.

## Key takeaways and detail locators

- Customers selected MoMo at checkout and followed a Boku-hosted redirect to authenticate and confirm the payment in the MoMo app. They then returned to the merchant’s website and received a confirmation from MoMo. (L88–92)
- The guide listed Connect, Checkout, Payment Links, Elements, Subscriptions and Invoicing as supported products. It described Dashboard enablement and linked separately to manual configuration. (L61–79, L94–109)
- For recurring payments, the guide instructed merchants to collect a customer mandate with a SetupIntent using `usage=off_session`. The saved payment method could then be used to confirm subsequent payments off-session without a redirect each time. Separate guides covered saving details during an initial payment and collecting a mandate before charging. (L111–117)
- A single payment had to be between 15,000 VND and 12,000,000 VND. Manual capture was unsupported. (L47–49, L119–121)
- Full and partial refunds were supported up to 90 days after the original payment. Stripe processed refunds asynchronously and reported the final outcome through `refund.updated` or `refund.failed`. The Refund status became `succeeded` or `failed`. On failure, Stripe returned the amount to the merchant’s Stripe balance. (L51–53, L123–125)
- The guide attributed low fraud risk to in-app authentication and described no dispute process that could cause a chargeback or withdrawal from the Stripe account. (L127–129)

## Related

- [[stripe]]
- [[stripe-momo]]

## Raw Sources

- [[raw/stripe-payments-momo-2026-11-07|payments/momo · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-payments-momo-accept-a-payment-2026-11-07|payments/momo/accept-a-payment · 2026-11-07]] — Accepting MoMo, a mobile wallet in Vietnam, through Checkout, Elements or Direct API
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)

- [[raw/stripe-payments-momo-save-during-payment-2026-11-07|payments/momo/save-during-payment · 2026-11-07]] — Saving payment details during a MoMo payment with Checkout, Elements or Direct API
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)

- [[raw/stripe-payments-momo-set-up-future-payments-2026-11-07|payments/momo/set-up-future-payments · 2026-11-07]] — Set up future MoMo payments with Checkout, Elements or Direct API.
  - Checkout `?payment-ui=checkout` (uncollected)
  - Elements `?payment-ui=elements` (uncollected)
  - Direct API `?payment-ui=direct-api` (uncollected)
