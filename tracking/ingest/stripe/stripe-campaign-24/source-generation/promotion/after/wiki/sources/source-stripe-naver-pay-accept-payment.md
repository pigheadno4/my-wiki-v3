---
title: "Stripe Docs — Accept a payment using Naver Pay in South Korea"
type: source
date_ingested: 2026-05-08
date_updated: 2026-11-22
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/naver-pay/accept-a-payment"
raw_files:
  - "stripe-naver-pay-accept-payment-2025.md"
tags: [stripe, south-korea, krw, naver-pay, local-payment-methods, nicepay, payment-intents, checkout]
---

## Summary

The 2026-05-08 guide describes accepting `naver_pay` from customers in South Korea via Checkout and Direct API. The buyer authenticates and authorizes through Stripe's local processor partner and returns to the merchant. The 2026-11-07 capture indexes the same two variants. The implementation below comes from May.

## May Checkout

- The compatibility table lists KRW presentment and 28 business locations including Singapore. All Session line items must use KRW. The May minimum is 100 KRW. The 2,000,000 KRW limit applies to Naver Pay stored-value top-up. The guide states no maximum for card passthrough.
- The table lists Checkout payment, setup and subscription modes. The shown Sessions use payment mode. The separate [[source-stripe-naver-pay-set-up-future-payments|future payments guide]] gives setup and reuse prerequisites, including customer consent and `confirmNaverPaySetup` for a SetupIntent. Its two historical `ngn` charge-and-save examples conflict with the KRW instructions here. That guide requires automatic capture for recurring payments. The currency anomaly and recurring constraint are separate from the one-time route.
- The guide describes dynamic methods and a May manual route that adds `naver_pay` to `payment_method_types`. The Stripe-hosted example uses `success_url`. The full embedded example sets `return_url` and `ui_mode: embedded_page`. See the Endive request warning below before using a manual example.

## May Direct API

- The merchant creates a KRW PaymentIntent server-side. The dated example lists `naver_pay` and shows `payment_method_data.naver_pay.funding` at method creation. The documented default is `card` for a linked Naver Pay card, with `points` available for a Naver Pay Points balance. Funding selection is separate from saving for later.
- The Direct API client section requires the merchant to put the NICEPAY disclosure and [terms link](https://start.nicepay.co.kr/homepage/terms/bill.do) on its checkout page. The exact May text is at raw lines 229–233. If using Naver Pay branding, follow the [overseas brand guidelines](https://developers.pay.naver.com/design/brand/overseas).
- The browser uses the PaymentIntent client secret and `stripe.confirmPayment` with `payment_method_data.type: 'naver_pay'` and `return_url`. The buyer chooses an issuer and authorizes on the local processor page. The May snippet loads Stripe.js Dahlia and destructures `error`, then refers to the undefined `result.error.message` in its display block. The browser request supplies only the method type, leaving propagation of the server example's funding choice unverified.
- The May Naver Pay server and confirm request examples omit buyer email. This does not establish a general email rule. The separate [[source-stripe-kakao-pay-accept-payment|May Kakao Pay Direct API]] section explicitly requires it and its Checkout compatibility list excludes Singapore.
- Stripe appends `payment_intent` and `payment_intent_client_secret` to `return_url`. Use the actual PaymentIntent status to display the result. The guide describes optional post-payment handling using Dashboard, a webhook or a partner solution, and says to use `payment_intent.succeeded` for actions instead of relying on the client callback. Authorization and browser return do not verify payment success or settlement. The May Checkout and Direct API sandbox examples transition from `requires_action` to `succeeded` on simulated authorization or `requires_payment_method` on failure.

## Versioned request qualifications

- **Endive manual selection.** The May manual Checkout and Direct API creation examples use writable `payment_method_types`. The separate Endive changelogs say Checkout Session and PaymentIntent create reject that request field with HTTP 400 on `2026-09-30.endive`. The PaymentIntent error code is `payment_method_types_no_longer_supported`. The alternatives are dynamic payment methods or a request-level `allowed_payment_method_types` list with compatibility filtering. The computed `payment_method_types` remains in the response. The Intent changelog's Impact paragraph names `2026-08-26.preview`, while its versioned endpoint links and REST table identify the Endive endpoints. Generic filtering gives no account-specific Naver Pay eligibility.
- **Basil funding.** The separate `2025-03-31.basil` changelog says Naver Pay parameters are set only at PaymentMethod creation. `PaymentMethod#update` cannot modify them on an existing instrument.

- [[source-stripe-payment-methods#March 2025 Basil Naver Pay PaymentMethod update restriction]] — 2025-03-31.basil reference. Naver Pay-specific PaymentMethod creation fields removed from Update.

## Detail locators

- May raw lines 12–50 cover dynamic/manual selection and Checkout eligibility. Lines 52–107 cover hosted and embedded requests and sandbox outcomes.
- May raw lines 134–160 cover server creation and funding. Lines 229–290 cover NICEPAY, the browser sample and status retrieval. Lines 291–313 cover sandbox outcomes, optional event handling and branding.
- The [Endive Checkout Session changelog](https://docs.stripe.com/changelog/endive/2026-09-30/remove-payment-method-types-checkout-sessions) lines 5–23 and [Endive Intent changelog](https://docs.stripe.com/changelog/endive/2026-09-30/removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents) lines 5–36 describe writable field removal and the computed response. The [Basil Naver Pay PaymentMethod changelog](https://docs.stripe.com/changelog/basil/2025-03-31/naver-pay-payment-method) lines 5–25 covers creation-time parameters.

## Related Pages

- [[stripe-korea-payment-methods]] — South Korea payment methods concept page
- [[source-stripe-korea-payment-methods]] — South Korea overview
- [[source-stripe-kakao-pay-accept-payment]] — Kakao Pay integration for comparison
- [[source-stripe-naver-pay-set-up-future-payments]] — Naver Pay setup and reuse
- [[stripe]] — Stripe company page

## Raw Sources

- [[raw/stripe-naver-pay-accept-payment-2025|Naver Pay acceptance guide captured 2026-05-08]] — verbatim webpage content

## Related raw API references

- [[raw/stripe-payments-naver-pay-accept-a-payment-2026-11-07|Naver Pay acceptance variant index]] — 2026-11-07 navigation for Checkout and Direct API.
