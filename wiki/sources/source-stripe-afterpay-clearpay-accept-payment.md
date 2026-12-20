---
title: "Stripe: Accept an Afterpay or Clearpay Payment"
type: source
date_ingested: 2026-05-06
date_updated: 2026-11-15
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/afterpay-clearpay/accept-a-payment"
raw_files:
  - "stripe-afterpay-clearpay-accept-payment-2025.md"
tags: [stripe, bnpl, afterpay, clearpay, buy-now-pay-later, checkout, payment-intents, elements]
---

## Overview

Stripe's Afterpay/Clearpay acceptance guide. The detailed 2026-05-06 capture covers Checkout, Elements with the Checkout Sessions API, Elements with the Payment Intents API, a legacy Direct API section, and iOS, Android, and React Native sections. The 2026-11-07 capture at the canonical URL is a **variant index only**: it names Checkout, both Elements API choices, Direct API, iOS, Android, and React Native, but contains none of their current instructions. Its links are navigation, not evidence that the older requirements still apply today or that an omitted older instruction was removed. See [[stripe-bnpl]] and [[stripe]].

## Key takeaways from the 2026-05-06 detailed capture

- The method identifier is `afterpay_clearpay`. The old guide identifies Afterpay as Clearpay in the UK and lists Australia, Canada, New Zealand, the UK, and the US. It tells merchants to check account eligibility in Payment methods settings before integration. These are captured documentation claims, not a finding that any particular account is eligible.
- In the Checkout and Elements Checkout Sessions variants, the old guide limits Afterpay Checkout Sessions to `payment` mode, one-time line items, and domestic-currency Prices; it lists `aud`, `cad`, `nzd`, `gbp`, and `usd`. The hosted and embedded Checkout examples use `afterpay_clearpay` in `payment_method_types`. Passing shipping through `payment_intent_data[shipping]` is optional guidance to improve loan acceptance, not a required field.
- In the old Elements Checkout Sessions variant, the server creates a Checkout Session and returns its client secret; the client initializes Checkout and confirms with the Payment Element. That section says Checkout Sessions expire 24 hours after creation. Its Stripe.js and React package minimums are specific to that dated variant; the November index does not update them.
- In the old Elements Payment Intents variant, the server decides amount and currency, creates a PaymentIntent, and returns its client secret for client-side `stripe.confirmPayment` with a `return_url`. Accounts v2 `customer_account` and Customers v1 `customer` appear as separate examples, not interchangeable required fields. The older legacy Direct API path uses `confirmAfterpayClearpayPayment` or a server-managed redirect; for the server-managed option it requires `payment_method_data.billing_details` and `return_url`, while `payment_intent.shipping` is optional but recommended. The old mobile variants use server-created PaymentIntents and platform SDK confirmation; React Native's old section explicitly marks that integration as legacy.

- [[raw/stripe-changelog-acacia-2025-02-24-afterpay-shipping-details-optional-2026-11-07]] — 2025-02-24.acacia reference. Afterpay PaymentIntent shipping optionality and address fields when supplied.

- The old Checkout event table treats `checkout.session.completed` as customer authorization and says to wait for success or failure. `payment_intent.succeeded` marks payment success; `payment_intent.payment_failed` marks failure and return to `requires_payment_method`. The guide recommends event/webhook status checks for fulfillment instead of relying on a browser return or client callback. A return URL or initiated confirmation does not itself establish a successful payment.
- For an old-guide Afterpay PaymentIntent already in `requires_action`, the customer has three hours after redirect to act; on inactivity, the PaymentMethod detaches and the PaymentIntent returns to `requires_payment_method` (old raw lines 217-220). The separate error-code table describes `payment_intent_payment_attempt_expired` for a payment session not authorized three hours after initial checkout creation (lines 223-231). These descriptions have different clock anchors and must not be compressed into an unconditional three-hour PaymentIntent cancellation.
- The older test-mode instructions say an uncaptured manually captured PaymentIntent auto-expires ten minutes after authorization (old raw lines 203-211, 1744-1750). This is a test-mode qualification, not the live capture window. The old Elements Payment Intents manual-capture section says Stripe cancels the PaymentIntent after seven days without capture (lines 1262-1266), while its legacy Direct API and mobile sections describe up to 13 days after authorization, including first-installment refund and `payment_intent.canceled` on failure to capture (lines 1567-1571, 2022-2026, 2374-2378, 2766-2770). The same dated capture therefore conflicts across variants; the November index does not resolve which timing applies now.

- [[raw/stripe-js-payment-intents-confirm-afterpay-clearpay-payment-2026-11-07]] — November 2026 raw reference — Confirm an Afterpay Clearpay payment.

## Detail locators

- Checkout compatibility, eligibility, session creation, hosted/embedded examples, shipping and fulfillment events: [[raw/stripe-afterpay-clearpay-accept-payment-2025|2026-05-06 detailed capture]], lines 14-49, 51-110, 189-199.
- Checkout test, failed-payment state and error-code clocks: the same raw, lines 203-231. Elements Checkout Sessions server/client flow and dated SDK notes: lines 242-284, 359-386, 399-735.
- Elements Payment Intents server/client flow, account/customer examples, events, and seven-day manual capture: the same raw, lines 736-1328. Legacy Direct API billing/redirect, 13-day capture and webhooks: lines 1328-1779.
- iOS, Android and React Native old variant bodies and their dated SDK/deep-link examples: the same raw, lines 1781-2871.

## Related

- [[stripe-bnpl]] — provider BNPL concept and this source route
- [[source-stripe-afterpay-clearpay]] — method-level geography, installment, dispute and refund details

## Related raw API references

- [[raw/stripe-payments-afterpay-clearpay-accept-a-payment-2026-11-07|2026-11-07 variant index only]] — names Checkout, Elements Checkout Sessions, Elements Payment Intents, Direct API, iOS, Android and React Native; follow the indexed URLs for their current bodies before making a current behavioral or SDK claim.

## Raw Sources

- [[raw/stripe-afterpay-clearpay-accept-payment-2025|2026-05-06 detailed multi-variant webpage capture]] — historical factual authority; retained in `raw_files`.
