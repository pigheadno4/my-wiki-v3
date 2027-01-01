---
title: "Boost Wallet iOS Component"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/ios-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/ios-component/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/ios-component/2026-09-15.md"
tags: [adyen, boost, wallet, ios, components, online-payments]
---

## Overview

The 2026-12-27 guide describes adding Boost Wallet to an existing Adyen iOS Components integration using Sessions or Advanced flow. Both require redirect handling and Customer Area setup. Sessions requires Checkout API v68 or later (lines 17–38, 95–105).

## Key takeaways

Both flows use InstantPaymentComponent without additional Boost Wallet configuration or extra parameters for the respective /sessions or /payments request. The Swift examples check for molpay_boost and assign the session as delegate for Sessions and self for Advanced. The Advanced prerequisite names Components but links to Drop-in, while its redirect and payment links specify Components (lines 40–72, 103–138).

Adding Boost Wallet in the test Customer Area enables the Adyen Payment Simulator by default. Select an outcome on the hosted redirect page, complete the payment after return and check outcome handling and the test Payment list. Advanced flow requires /payments/details after return. The simulator does not reproduce the Boost Wallet shopper journey. Direct live penny tests remain an option (lines 74–93, 140–159).

> [!warning] Contradiction
> For both Sessions and Advanced iOS Components, the 2026-09-15 guide said Boost Wallet had no test environment and required live penny tests (lines 72–74, 121–123). The 2026-12-27 guide describes default Adyen simulator access after adding Boost Wallet in the test Customer Area and makes direct live penny testing optional (lines 74–93, 140–159). The simulator checks integration with Adyen without recreating the Boost Wallet app or website journey. The captures do not establish when this guidance took effect or whether a merchant is enabled for live payments.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 guide describes adding Boost Wallet to an existing Adyen iOS Components integration, with separate Sessions and Advanced server-side flows. Its method-specific steps concern redirect handling and `InstantPaymentComponent` initialization, not an observed payment outcome. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions flow:** requires an existing iOS Components Sessions integration, Checkout API v68 or later, redirect action handling, and Boost Wallet added in Customer Area. The guide says no additional `/sessions` parameters or Boost-specific Component configuration are needed. Its Swift example looks up `molpay_boost` in the session payment methods, assigns the session as delegate and initiates payment. This is example setup, not evidence that the method is available to a particular merchant or that payment completed. (raw lines 25–69)
- **Advanced flow:** requires an existing iOS Components Advanced integration according to the requirement label, redirect action handling, and Customer Area setup. It says no extra Boost configuration or `/payments` parameters. Its example again uses `InstantPaymentComponent` and `molpay_boost`, with `self` as delegate. The requirement's base-guide link points to `integration=Drop-in` even though this page and its redirect/payment links specify Components; the inconsistency is not resolved here. The page states no SDK minimum for this flow. (raw lines 76–119)
- **Environment limit:** for both flows, the page explicitly says no Boost Wallet test environment is available and describes penny tests in LIVE. This historical statement is not permission or evidence to run a financial test, nor proof of current production enablement. (raw lines 72–74, 121–123)
- **Outcome limit:** selecting the method, calling `initiatePayment()`, or handling a redirect does not prove authorization, capture or settlement. This method-specific page does not spell out a final status or webhook sequence. (raw lines 25–123)

### Detail locators · 2026-09-15

- Sessions prerequisites, parameters and configuration: raw lines 29–48.
- Sessions `InstantPaymentComponent`, `molpay_boost` and session delegate example: raw lines 50–69.
- Advanced prerequisites and mismatched Drop-in base-guide link: raw lines 80–86.
- Advanced Component initialization, delegate and payment parameters: raw lines 88–119.
- No-test-environment statement: raw lines 72–74, 121–123.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/ios-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/ios-component/2026-09-15|Adyen Boost Wallet iOS Component guide, 2026-09-15 snapshot]]
