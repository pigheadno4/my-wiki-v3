---
title: "Adyen Alipay+ iOS Drop-in"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/ios-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/ios-drop-in/2026-09-15.md"
tags: [adyen, alipay-plus, ios, drop-in, wallets, redirect]
---

## Overview

The 2026-12-27 guide covers adding Alipay+ to an existing iOS Drop-in integration. Both flows require adding Alipay+ in the Customer Area. Only Sessions specifies Checkout API v68 or later. Advanced requires redirect handling for action.type equal to redirect. Neither flow needs extra Alipay+ configuration or method-specific parameters on the base /sessions or /payments request, respectively (lines 19–46 and 78–100).

## Key takeaways

Adding Alipay+ in the test Customer Area makes the Adyen Payment Simulator available by default for alipay_plus. It checks the integration with Adyen during development, before go-live or after launch. It does not reproduce the Alipay+ app or website journey (lines 52–58 and 106–112).

Choose an outcome on the Adyen-hosted redirect page. After the shopper returns, complete the payment, including a /payments/details request for Advanced. Verify outcome handling and the test Customer Area payment list (lines 60–65 and 114–119).

Direct wallet testing uses a credit or debit card in an Alipay+ wallet app and a minimal live payment. Check the live payment list. The live acceptance instructions name Alipay for the required request, while setup names Alipay+. The guide leaves that discrepancy unresolved (lines 34, 67–76, 88 and 121–130).

> [!warning] Contradiction
> For both Sessions and Advanced iOS Drop-in, the 2026-09-15 guide said Alipay+ had no test environment and recommended live penny tests (lines 50–60 and 88–98). The 2026-12-27 guide describes an Adyen-hosted simulator enabled by adding Alipay+ in the test Customer Area and retains live penny tests for direct wallet testing (lines 50–76 and 104–130). The earlier blanket warning no longer describes Adyen-side testing. The December capture establishes neither an Alipay+ wallet sandbox nor the date simulator availability began.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide adds Alipay+ to an existing iOS Drop-in integration in Sessions or Advanced flow. It specifies method-specific setup, Advanced redirect handling and a no-TEST-environment/live-testing boundary. It does not establish underlying-wallet eligibility, current merchant enablement or a completed payment. See [[adyen]], [[adyen-ios-sdk]] and [[source-adyen-docs-payment-methods-alipay-plus]] for the separately qualified network overview.

### Key takeaways · 2026-09-15

- Sessions requires an existing iOS Drop-in Sessions integration, Checkout API v68 or later, and Alipay+ added in Customer Area. The page specifies no extra method fields for the base `/sessions` request and no additional Alipay+ Drop-in configuration. Advanced requires an existing iOS Drop-in Advanced integration, redirect handling for `action.type: redirect`, and Customer Area setup; it specifies no extra method fields for the base `/payments` request or extra configuration. The v68+ prerequisite is stated in the Sessions section only.
- The guide states **no test environment for Alipay+**. It recommends live penny tests using an Alipay+ wallet app configured with a credit or debit card, then viewing payment details in the live Customer Area. This is a recommendation for actual live-value activity, not a TEST fixture or proof of authorization, capture or settlement; no such activity was performed for this source.
- **Setup-label conflict:** both requirements rows say to add **Alipay+**, while the live-enable sentence says to submit a request for **Alipay** in the live Customer Area. The page does not resolve whether that Alipay request enables Alipay+ or any specific underlying wallet. Confirm the requested method and wallet coverage with the provider before relying on the wording. The Alipay+ overview separately describes wallet-by-wallet onboarding review, so one guide's method label does not imply universal wallet approval.
- The page has no method-specific return/result or webhook procedure. Base integration and wallet-specific outcome handling remain separate authority; redirect setup and shopper return are not final payment evidence.

### Detail locators · 2026-09-15

- Sessions prerequisites, no-extra-fields `/sessions`, no extra configuration: pinned raw lines 25–46.
- Sessions no-TEST/live-penny recommendation and Alipay versus Alipay+ live-request label: pinned raw lines 48–60.
- Advanced prerequisites and redirect handling, no extra configuration/base `/payments` fields: pinned raw lines 62–84.
- Advanced repeated no-TEST/live-penny and live-request wording: pinned raw lines 86–98.

### Related · 2026-09-15

- [[adyen-ios-sdk]] — native Drop-in and merchant-server boundaries
- [[source-adyen-docs-payment-methods-alipay-plus]] — network scope and separate underlying-wallet onboarding review
- [[adyen-online-payments]] — Sessions/Advanced and redirect lifecycle context

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/ios-drop-in/2026-09-15|Alipay+ iOS Drop-in guide, 2026-09-15]]
