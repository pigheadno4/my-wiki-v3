---
title: "Boost Wallet for API only"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/api-only"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/api-only/2026-09-15.md"
tags: [adyen, boost, wallet, malaysia, api-only, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Boost Wallet to an existing Advanced Web API-only integration. The merchant must support redirects and add Boost Wallet in Customer Area. The merchant-built payment form needs no additional fields (lines 19–42).

## Key takeaways

For POST /paymentMethods, specify countryCode MY and amount.currency MYR. The example identifies Boost as molpay_boost (lines 44–74, 441–452). The guide separates latest and earlier library examples for discovery and payment requests (lines 55–439, 460–858).

The flow calls for purchase item information, but the /payments section says no additional parameters are needed. The illustrated POST /v72/payments request omits both item information and paymentMethod. The example RedirectShopper response requires a GET redirect and establishes no final payment outcome (lines 37, 454–479, 860–874).

The Adyen Payment Simulator tests integration handling during development, before launch and after launch. Direct Boost Wallet testing uses live penny tests (lines 876–895).

> [!warning] Contradiction
> On 2026-09-15, the Boost Wallet API-only guide said no test environment was available and required live penny tests despite TEST request and redirect examples (lines 56, 349, 630, 636–638). On 2026-12-27, the guide describes an Adyen-hosted simulator enabled by default when the merchant adds Boost Wallet in the test Customer Area. It retains live penny tests as an option for testing directly with Boost Wallet (lines 876–895). The simulator does not reproduce the Boost Wallet app or website journey. The captures establish neither a Boost-operated sandbox nor the effective date of the change.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture describes Boost Wallet as an add-on to an existing Adyen Advanced Web API-only integration. The page covers MY/MYR payment-method discovery and redirect handling, rather than a complete standalone checkout or evidence of a successful payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Prerequisites and roles:** the merchant must already have the linked API-only Web integration, handle a redirect action, and add Boost Wallet in Customer Area. The merchant builds the payment form; the guide says no extra form fields. These are documented setup steps, not proof of merchant eligibility or an enabled account. (raw lines 17–40)
- **Method discovery:** the guide says to send `countryCode: MY` and `amount.currency: MYR` to `/paymentMethods`; its example response identifies Boost as `molpay_boost`. The `/v72` endpoint and MYR 1000 amount are example values, not a universal minimum or proof of current availability. (raw lines 42–49, 52–338)
- **Payment request and redirect:** the illustrated `/v72/payments` request carries amount, reference, return URL and merchant account. The illustrated response has `resultCode: RedirectShopper` and a GET redirect action for `molpay_boost`. This is an example of an intermediate redirect response, not observed authorization, capture or settlement. The example request omits a `paymentMethod` field; do not treat it as independently verified executable payload. (raw lines 340–634)
- **Source inconsistencies:** the “How it works” sequence tells the merchant to include additional item information in the payment request, yet the linked additional-parameters section says none are needed and its payment examples show no item information. The guide also uses checkout TEST URLs in examples while stating there is no Boost Wallet test environment and describing penny tests in LIVE. These statements remain unresolved in this snapshot; the examples cannot establish a usable Boost TEST path. (raw lines 31–36, 340–618, 624–638)
- **Limits:** the page does not establish a current live setup, final asynchronous outcome, tokenization, recurring payments, capture or refund behavior. It documents a historical integration route only. (raw lines 17–21, 620–642)

### Detail locators · 2026-09-15

- Existing API-only Web integration, redirect support and Customer Area setup: raw lines 23–29.
- Merchant-built form, item-information statement and no extra form fields: raw lines 31–40.
- MY/MYR discovery and `molpay_boost` example: raw lines 42–49, 327–338.
- Additional-parameter contradiction and payment request examples: raw lines 340–618.
- Redirect response example and TEST/LIVE contradiction: raw lines 620–638.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/api-only/2026-09-15|Adyen Boost Wallet API-only guide, 2026-09-15 snapshot]]
