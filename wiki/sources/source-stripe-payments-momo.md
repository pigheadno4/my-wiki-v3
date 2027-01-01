---
title: "Stripe — MoMo payments"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/momo"
raw_files:
  - "stripe-payments-momo-2026-12-29.md"
  - "stripe-payments-momo-2026-11-07.md"
tags: [stripe, momo]
---

## December 29, 2026 · MoMo payments

Stripe’s December 29, 2026 guide documents one-time and recurring MoMo payments in VND for customers in Vietnam through US Stripe accounts in preview. It specifies a 365-day refund submission limit and identifies off-session payments as a private preview.

- Check the merchant category before applying. Prohibited categories cannot use MoMo, and restricted categories require additional information at account creation. Payments range from 15,000 to 12,000,000 VND. Customers have 10 minutes to authenticate in the MoMo app. Manual capture and standard disputes are unsupported. (L15–17, L29–113, L146–150, L216–224)
- Collect a multi-use mandate with a `PaymentIntent` using `setup_future_usage=off_session` or a `SetupIntent`. Server-side confirmation requires `mandate_data` with online acceptance details. Detaching the saved `PaymentMethod` deactivates the mandate, but customer revocation in MoMo leaves it `active` in Stripe. If a subsequent payment fails with `invalid_billing_agreement`, ask the customer to set up MoMo again. (L152–170, L182–187)
- Submit full or partial refunds through the Dashboard or Refunds API within 365 days of payment, subject to your return policy. Refunds are asynchronous, take up to 5 minutes and cannot be canceled. Check `Refund.status` after `refund.updated` or `refund.failed`. If it is `failed`, Stripe returns the amount to your balance and you must refund the customer another way. (L105–109, L125–144)

The November 7, 2026 guide allowed refunds up to 90 days after payment and described recurring setup with a `SetupIntent` using `usage=off_session` (L111–117, L123–125). The December 29, 2026 guide specifies a 365-day maximum, requires another refund method after failure, and documents a `PaymentIntent` option alongside `SetupIntent`, server-side acceptance details and in-app revocation handling. It labels off-session payments private preview (L125–142, L152–170, L182–187). The US business scope, Vietnamese customer market and VND transaction limits remain unchanged (November 7 L15–21, L55–59, L119–121 and December 29 L74–88).

Evidence — [[raw/stripe-payments-momo-2026-12-29|MoMo payments, December 29]] · December 29, 2026 — Account eligibility and Payment support L29–88, Capabilities and Decline codes L89–123, Refunds L125–144, Mandates L152–170, Stripe product support L172–198, Charge details and fingerprint warning L199–206, Customer experience and statement descriptors L208–234, Enable MoMo L236–240.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-momo-2026-12-29|December 29, 2026 · MoMo payments]]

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
