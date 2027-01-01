---
title: "Boost Wallet Web Drop-in"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/web-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/web-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/web-drop-in/2026-09-15.md"
tags: [adyen, boost, wallet, web, drop-in, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Boost Wallet to an existing Web Drop-in integration using the Sessions or Advanced server-side flow. Both require redirect handling and Boost Wallet setup in Customer Area. Sessions requires Checkout API v68 or later. The guide gives no Advanced API minimum (lines 19–38, 81–91).

## Key takeaways

Neither flow needs extra Boost Wallet parameters on its respective request, /sessions or /payments. If importing individual payment methods for tree shaking, include Redirect (lines 40–56, 93–109). The Advanced integration link contains an unresolved platform expression, although the requirement specifies Web Drop-in (lines 89–90).

For either flow, adding Boost Wallet in the test Customer Area enables the Adyen Payment Simulator by default. The payment method type is molpay_boost. Start a payment, select an outcome on the Adyen-hosted page and complete the payment after the shopper returns. Advanced requires a /payments/details request at that point. Verify that the integration handles the selected outcome and that the payment appears in the test Customer Area payment list (lines 64–75, 117–128).

> [!warning] Contradiction
> On 2026-09-15, both Sessions and Advanced Web Drop-in sections said Boost Wallet had no test environment and required live penny tests (lines 56–60, 92–96). On 2026-12-27, both sections describe Adyen simulation after test Customer Area setup and offer live penny tests as a separate option for testing directly with Boost Wallet (lines 58–79, 111–132). The simulator does not reproduce the Boost Wallet app or website journey. The December guidance does not establish a Boost Wallet sandbox or when the testing options changed.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 guide describes adding Boost Wallet to an existing Adyen Web Drop-in integration. It gives separate Sessions and Advanced server-side flow requirements, redirect handling, and an optional `Redirect` import. It does not document an observed transaction result. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions flow:** requires an existing Web Drop-in Sessions integration, Checkout API v68 or later, redirect handling (`action.type: redirect`), and Boost Wallet added in Customer Area. The page says no Boost-specific `/sessions` parameters are needed. It calls importing individual methods for tree shaking optional; if used, its example imports `Redirect` with `AdyenCheckout` and `Dropin`. (raw lines 25–54)
- **Advanced flow:** requires an existing Web Drop-in Advanced integration, redirect handling and Boost Customer Area setup. Its optional tree-shaking import likewise includes `Redirect`; it says no additional Boost `/payments` parameters are needed. The base integration link at the requirement row contains a URL-encoded template expression in the `platform` parameter rather than a resolved platform value, while the section heading and other links specify Web Drop-in. This is a source-link defect, not evidence about another platform. The page does not state an Advanced Checkout API minimum. (raw lines 62–90)
- **Environment and outcome boundary:** both sections state there is no Boost Wallet test environment and describe penny tests in LIVE. This historical guidance is not authorization to transact, proof of current merchant availability, or proof of authorization, capture or settlement. The page stops at setup, request-parameter and redirect guidance. (raw lines 56–60, 92–96)

### Detail locators · 2026-09-15

- Sessions Web Drop-in, v68+, redirect and Customer Area prerequisites: raw lines 29–36.
- Sessions no-extra-parameters and optional `Redirect` import: raw lines 38–54.
- Advanced Web Drop-in requirement and unresolved platform template URL: raw lines 66–72.
- Advanced optional import and no extra `/payments` parameters: raw lines 74–90.
- No Boost TEST environment: raw lines 56–60, 92–96.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/web-drop-in/2026-09-15|Adyen Boost Wallet Web Drop-in guide, 2026-09-15 snapshot]]
