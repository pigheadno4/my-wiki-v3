---
title: "Adyen Boost Wallet iOS Drop-in guide"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/ios-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/ios-drop-in/2026-09-15.md"
tags: [adyen, boost-wallet, ios, drop-in, redirect, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Boost Wallet to an existing iOS Drop-in integration. Both flows require adding Boost Wallet in Customer Area. Sessions requires Checkout API v68 or later. Advanced requires redirect handling for `action.type` equal to `redirect` (lines 19–34, 71–81).

## Key takeaways

Neither flow needs extra Boost Wallet configuration or additional request parameters for `/sessions` in Sessions or `/payments` in Advanced (lines 36–46, 83–93).

Adding Boost Wallet in the test Customer Area makes the Adyen Payment Simulator available by default. The payment method type is `molpay_boost`. The simulator checks the integration with Adyen during development, before go-live or after launch. It does not reproduce the shopper’s Boost Wallet app or website journey (lines 54–58, 101–105).

Start a payment, select an outcome on the Adyen-hosted simulator page and wait for the shopper to return to your website. Complete the payment as usual, calling `/payments/details` for Advanced. Verify that the integration handles the selected outcome and that the payment appears under Payments > Payment list in the test Customer Area (lines 60–65, 107–112).

> [!warning] Contradiction
> For both Sessions and Advanced iOS Drop-in, the 2026-09-15 guide said Boost Wallet had no test environment and required live penny tests (lines 48–52, 78–82). The 2026-12-27 guide offers Adyen simulation after adding Boost Wallet in the test Customer Area and makes direct live penny testing optional (lines 48–69, 95–116). The simulator does not reproduce the Boost Wallet shopper journey. The change does not establish a Boost Wallet sandbox or when simulation became available.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen page describes **Boost Wallet-specific additions** to an existing iOS Drop-in integration, split into Sessions and Advanced flows. It supplies prerequisites and method-addition statements, not a full shopper redirect/return procedure or evidence of an authorized payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions route:** The page requires an existing iOS Sessions-flow Drop-in integration using **Checkout API v68 or later** and Boost Wallet added in Customer Area. It says no Boost-specific `/sessions` parameters or Drop-in configuration are needed. These are additions to the base integration, not a waiver of ordinary session creation or merchant setup. (raw lines 25–46)
- **Advanced route:** The Advanced section requires an existing iOS Drop-in integration, Boost Wallet in Customer Area and redirect handling for **`action.type: redirect`**. It says no additional Boost Wallet configuration or `/payments` parameters are needed. It does not separately state the Sessions-row API-version minimum. A redirect action is not a final result, and this page does not document the returned status or webhook lifecycle. (raw lines 54–76)
- **Environment warning:** Both sections say **no Boost Wallet test environment is available** and direct penny testing in the **live environment**. This is a consequential financial-operation warning from the source; it is not an instruction to run a real-money test, evidence of merchant eligibility or proof of a payment outcome. (raw lines 48–52, 78–82)

### Detail locators · 2026-09-15

- Sessions v68+ and Customer Area prerequisites: raw lines 25–34.
- Sessions no-extra fields/configuration: raw lines 36–46.
- Advanced redirect and Customer Area prerequisites: raw lines 54–64.
- Advanced no-extra configuration/request fields: raw lines 66–76.
- No TEST environment and live penny-test statement: raw lines 48–52, 78–82.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-boost]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/ios-drop-in/2026-09-15|Adyen Boost Wallet iOS Drop-in, 2026-09-15 snapshot]]
