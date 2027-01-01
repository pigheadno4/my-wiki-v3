---
title: "Alipay+ Android Drop-in"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/android-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/android-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/android-drop-in/2026-09-15.md"
tags: [adyen, alipay-plus, android, drop-in, redirect, online-payments]
---

## Overview

The 2026-12-27 guide covers adding Alipay+ to existing Android Drop-in Sessions and Advanced integrations. Both require adding Alipay+ in Customer Area. Sessions requires Checkout API v68 or later. Advanced requires redirect handling for action.type equal to redirect (lines 17–36, 96–104).

## Key takeaways

Sessions needs no extra /sessions parameters and Advanced needs no extra /payments parameters. Both offer optional setSubmitButtonVisible configuration, which defaults to true. Setting it to false hides the submit button (lines 38–64, 106–132).

Adding Alipay+ in the test Customer Area enables the Adyen Payment Simulator by default for alipay_plus. Select an outcome on the Adyen-hosted redirect page, complete the payment after the shopper returns and check outcome handling and the test Payment list. Advanced requires /payments/details after return (lines 68–83, 134–149).

Direct wallet testing uses a credit or debit card and a minimal live payment. Check the live Payment list. Both flows require a live Customer Area request for “Alipay” before accepting live Alipay+ payments. The guide leaves the name discrepancy unresolved (lines 85–94, 151–160).

> [!warning] Contradiction
> For Android Drop-in Sessions and Advanced, the 2026-09-15 guide said Alipay+ had no test environment and recommended live penny tests (lines 64–76, 116–126). The 2026-12-27 guide describes the Adyen Payment Simulator after Alipay+ is added in the test Customer Area and retains direct live wallet testing (lines 68–94, 134–160). The simulator checks integration with Adyen without recreating the Alipay+ app or website journey. The change in guidance establishes neither an Alipay+ wallet sandbox nor a rollout date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured guide describes Alipay+-specific additions to an existing Android Drop-in integration, split into Sessions and Advanced server-side flows. It documents setup and configuration, not current merchant or wallet eligibility or any observed payment outcome. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions scope:** the Sessions path requires an existing Android Drop-in Sessions integration, Checkout API **v68 or later**, and Alipay+ added in Customer Area. It says no extra `/sessions` parameters are needed. The configuration table offers `setSubmitButtonVisible`: `false` hides the submit button, `true` is the default, and its Required cell is blank. This is a configuration option, not a mandatory Alipay+ setting. (raw lines 25–61)
- **Advanced scope:** the Advanced path separately requires an existing Android Drop-in Advanced integration, redirect handling for `action.type: redirect`, and Alipay+ added in Customer Area. It presents the same optional submit-button configuration and says no extra `/payments` parameters are needed. The page does not state that the Sessions v68+ floor applies to Advanced. (raw lines 78–114)
- **Environment and live-request warning:** both sections state there is **no Alipay+ test environment** and recommend live penny tests using an Alipay+ wallet app with a card, with payment details viewed in live Customer Area. That is the source's recommendation, not a test performed here or permission to transact. Both sections say to submit a live Customer Area request for **“Alipay”** before accepting live **Alipay+** payments; the label mismatch remains unresolved on this page, so it does not prove Alipay+ enablement. (raw lines 64–76, 116–126)

### Detail locators · 2026-09-15

- Sessions requirements, request/configuration scope and example: raw lines 25–61.
- Advanced redirect requirement, configuration and request scope: raw lines 78–114.
- No-test-environment statement, live penny-test recommendation and Alipay/Alipay+ request-label mismatch: raw lines 64–76, 116–126.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/android-drop-in/2026-09-15|Adyen Alipay+ Android Drop-in guide, 2026-09-15 snapshot]]
