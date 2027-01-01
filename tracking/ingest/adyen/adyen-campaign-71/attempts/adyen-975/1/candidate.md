---
title: "Adyen Boost Wallet Android Drop-in guide"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/android-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/android-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/android-drop-in/2026-09-15.md"
tags: [adyen, boost, android, drop-in, redirect]
---

## Overview

The 2026-12-27 guide covers Boost Wallet additions to an existing Android Drop-in integration. Both Sessions and Advanced require adding Boost Wallet in the Customer Area. Sessions requires Checkout API v68 or later. Advanced requires handling the redirect action (lines 19–34 and 71–79).

## Key takeaways

Neither flow needs extra Boost Wallet configuration or additional parameters for its base request, /sessions for Sessions and /payments for Advanced (lines 38–46 and 83–91).

Adding Boost Wallet in the test Customer Area enables the Adyen Payment Simulator by default. The payment method type is molpay_boost. The simulator checks integration with Adyen during development, before go-live or after launch. It does not reproduce the shopper’s Boost Wallet app or website journey (lines 52–58 and 95–101).

For a redirect test, start a payment, select an outcome on the Adyen-hosted page and wait for the shopper to return. Complete the payment, calling /payments/details for Advanced. Verify that the integration handles the selected outcome and that the payment appears in the test Customer Area payment list. Direct live penny tests are also an option (lines 60–69 and 103–112).

> [!warning] Contradiction
> For both Android Drop-in flows, the 2026-09-15 guide said Boost Wallet had no test environment and required live penny tests (lines 48–52 and 76–78). The 2026-12-27 guide offers Adyen simulation after adding Boost Wallet in the test Customer Area and makes direct live penny tests optional (lines 50–69 and 93–112). The simulator does not reproduce the Boost Wallet shopper journey. The change in guidance establishes neither a Boost Wallet-operated sandbox nor the date simulation became available.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide describes **Boost Wallet-specific additions** to an existing **Android Drop-in** integration under separate **Sessions** and **Advanced** server-side flows. The Advanced section specifies a `redirect` action. The page expressly says **no Boost Wallet test environment is available** and refers to small-value tests in **live**; this is historical source guidance with real-money consequences, not an instruction to conduct a payment. It does not document final authorization, capture, settlement or refund results. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions base path:** The Sessions section requires an existing Android Drop-in Sessions integration, **Checkout API v68 or later**, and Boost Wallet added in Customer Area. It says no **additional Boost Wallet-specific** /sessions parameters or configuration are needed. This section has no explicit redirect-handling requirement in its table; the Advanced section supplies that instruction. See raw lines 25–46.
- **Advanced base path:** The Advanced section requires an existing Android Drop-in Advanced integration, handling `action.type: redirect`, and Boost Wallet added in Customer Area. It says no additional Boost Wallet configuration or parameters for the ordinary /payments request. It does not state an Advanced-flow Checkout API minimum. See raw lines 54–74.
- **Test/live boundary:** Both sections say there is **no test environment available for Boost Wallet** and instruct penny tests in the **live environment**. This means the page does not offer a harmless sandbox test route; it gives no test credentials, reversal procedure, merchant approval evidence or final status path. Retain the exact historical environment restriction without treating a proposed live test as completed or safe. See raw lines 48–52 and 76–78.

### Detail locators · 2026-09-15

- Sessions requirements, base request and configuration: raw lines 25–46.
- Sessions no-TEST/live-testing statement: raw lines 48–52.
- Advanced redirect, setup and base request: raw lines 54–74.
- Repeated no-TEST/live-testing statement: raw lines 76–78.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-boost]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/android-drop-in/2026-09-15|Adyen Boost Wallet Android Drop-in snapshot]]
