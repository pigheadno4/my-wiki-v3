---
title: "Boost Wallet Web Component"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/boost/web-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/boost/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/boost/web-component/2026-09-15.md"
tags: [adyen, boost, wallet, web, components, redirect]
---

## Overview

The 2026-12-27 guide adds Boost Wallet to existing Adyen Web Components Sessions and Advanced integrations. Both flows require redirect handling and Boost Wallet setup in Customer Area. Only Sessions specifies Checkout API v68 or later (lines 19–38, 97–105).

## Key takeaways

Sessions needs no additional /sessions parameters or Boost Wallet configuration. Advanced needs no additional /payments parameters (lines 40–44, 58–62, 131–135). Both flows import and initialize Redirect. The examples retain NoneComponent and #None-container placeholders and leave molpay_boost unquoted, so treat the snippets as unverified JavaScript (lines 46–55, 64–74, 107–129).

Adding Boost Wallet in the test Customer Area makes the Adyen Payment Simulator available by default for molpay_boost. It tests integration with Adyen during development, before go-live and after launch, without reproducing the Boost Wallet shopper journey (lines 80–84, 141–145).

Start a payment, choose an outcome on the Adyen-hosted simulator and complete the payment after the shopper returns. Advanced requires /payments/details at that point. Verify outcome handling and the payment entry under Payments > Payment list in the test Customer Area. Direct live penny tests are also an option (lines 86–95, 147–156).

> [!warning] Contradiction
> For both Sessions and Advanced, the 2026-09-15 guide said Boost Wallet had no test environment and required live penny tests (lines 74–76, 118–120). The 2026-12-27 guide offers the Adyen Payment Simulator by default after Boost Wallet is added in the test Customer Area and makes direct live penny tests optional (lines 76–95, 137–156). The simulator does not reproduce the Boost Wallet app or website journey. The change in guidance establishes neither a Boost Wallet sandbox nor the date simulator access began.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen page adds Boost Wallet to an existing Web Components integration. It provides separate Sessions and Advanced flow instructions centered on the `Redirect` Component. It is a method-specific add-on, not a standalone checkout guide or evidence of a completed payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions prerequisites:** The existing integration must use Web Components Sessions flow, Checkout API v68 or later, and redirect handling for `action.type: redirect`; Boost Wallet must be added in Customer Area. The page says no extra `/sessions` parameters or Boost-specific configuration are needed. (raw lines 25–42, 56–66)
- **Advanced prerequisites:** The existing Web Components Advanced flow must handle the redirect action and have Boost Wallet added in Customer Area. The guide says no extra `/payments` parameters are needed; it does not state a Checkout API minimum for this flow. (raw lines 78–86, 100–116)
- **Client component and example defect:** Both flows import `Redirect` from `@adyen/adyen-web` and say to initialize Boost Wallet with that class. The example `new Redirect(checkout, { type:molpay_boost })` also uses `NoneComponent` and `#None-container` placeholders, and `molpay_boost` is not quoted in the shown JavaScript. Treat this as a source snippet defect, not a verified runnable integration. (raw lines 44–72, 88–110)
- **Environment boundary:** The guide states Boost Wallet has no test environment and calls for penny tests in LIVE. This is historical documentation guidance, not authorization to run a live transaction or proof of present availability, payment success, capture or settlement. (raw lines 74–76, 118–120)
- **Scope:** This page does not provide a return `/payments/details` sequence, webhook outcome procedure, country/currency row or refund/capture/recurring capability table. Use the linked main integration and Boost overview for those separate questions; the redirect requirement alone does not establish a final result. (raw lines 19–23, 25–120)

### Detail locators · 2026-09-15

- Sessions requirements, request/configuration additions and import: raw lines 25–60.
- Sessions initialization example and environment statement: raw lines 62–76.
- Advanced requirements, import, initialization example and `/payments` statement: raw lines 78–120.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-boost]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/boost/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/boost/web-component/2026-09-15|Adyen Boost Wallet Web Component guide, 2026-09-15 snapshot]]
