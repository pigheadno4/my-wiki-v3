---
title: "Adyen Korean Card Payments via redirect Web Component"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/cards/korean-cards/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/cards/korean-cards/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/cards/korean-cards/web-component/2026-09-15.md"
tags: [adyen, korean-cards, web-component, redirect, cards]
---

## Overview

Adyen’s December 27 guide covers adding Korean Card Payments via redirect to an existing Web Components integration. The additions depend on whether the server uses Sessions or Advanced. The guide covers only method-specific steps (lines 19–27, 82–90).

## Key takeaways

For either flow, add the method in Customer Area before beginning and make sure the integration handles redirects when action.type is redirect. Sessions requires Checkout API v68 or later. The Advanced requirements specify no API minimum (lines 35–38, 88–90).

Neither flow needs extra method-specific configuration parameters. Sessions needs no additional /sessions parameters and Advanced needs no additional /payments parameters. The underlying request requirements still apply (lines 21–25, 42–44, 60–62, 106–108, 124–126).

Import Redirect from Adyen Web and use it to initialize the Component. Both examples use the unquoted identifier kcp_creditcard without defining it, so neither snippet is self-contained (lines 48–55, 66–74, 94–101, 112–120).

Contact Adyen Support to set up testing. Before accepting live card payments, assess PCI DSS compliance and submit the required Self-Assessment Questionnaire A (lines 76–80, 128–132).

> [!info] Documentation changes
> On 2026-09-15, Sessions explicitly needed no extra configuration parameters (lines 58–60). Advanced went directly from import to initialization and separately said no extra /payments parameters were needed (lines 92–118). On 2026-12-27, Advanced explicitly says no extra configuration parameters are needed too (lines 104–108), while retaining the /payments guidance (lines 124–126). This clarifies the documentation without establishing that an earlier configuration requirement was removed. Sessions retains its v68 minimum, /sessions guidance and configuration guidance (2026-09-15 lines 33–42, 58–60 and 2026-12-27 lines 35–44, 60–62). Both flows retain Customer Area setup, redirect handling, the undefined kcp_creditcard identifier in the examples and the same test and live prerequisites (2026-09-15 lines 33–36, 71–78, 86–88, 111–124 and 2026-12-27 lines 35–38, 73–80, 88–90, 119–132).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide describes **Korean Card Payments via redirect** as an addition to an **existing Web Components integration**, with separate Sessions and Advanced server-side flows. It gives method-specific changes and points back to the main integration guide for common payment and redirect behavior. It does not itself establish a merchant's method enablement, geographic availability, authorization, capture, or settlement. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Sessions flow:** The page requires an existing Sessions Web Components integration, Checkout API **v68 or later**, handling `action.type: redirect`, and adding the method in Customer Area. It says no additional `/sessions` parameters or method-specific configuration are needed; import `Redirect` and initialize the method-specific component. See raw lines 23–71.
- **Advanced flow:** The page separately requires an existing Advanced Web Components integration, redirect handling, and adding the method in Customer Area. It likewise imports and initializes `Redirect`, and says no additional `/payments` parameters are needed. The Advanced section does **not** state the Sessions section's v68+ requirement as its own version prerequisite. See raw lines 80–118.
- Both initialization snippets use `new Redirect(checkout, { type:kcp_creditcard })` with **unquoted `kcp_creditcard`**. The guide does not define that JavaScript identifier; do not treat the fragment as self-contained, copy-ready code without checking the applicable Web integration and method type. This example issue does not change the separate method-setup and redirect requirements. See raw lines 64–72 and 102–112.
- For both flows, the guide says to contact Support to set up the test environment. Before accepting live card payments, it says to assess PCI DSS compliance and submit the required SAQ A. These steps are stated prerequisites, not evidence of successful setup or compliance. See raw lines 74–78 and 120–124.
- The page gives no `countryCode`, currency, Web SDK version, payment-result, webhook, or capture procedure specific to this Web Component. Its “no additional parameters” statements are **relative to the existing integration**, not a complete session or payment request. Follow the appropriate main-flow documentation for those shared operations. See raw lines 19–23, 40–42, 58–66, and 114–118.

### Detail locators · 2026-09-15

- Sessions prerequisites, imports and initialization: raw lines 25–72.
- Advanced prerequisites, imports and initialization: raw lines 80–112.
- Advanced `/payments` statement and both test/live checklists: raw lines 74–78 and 114–124.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/cards/korean-cards/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/cards/korean-cards/web-component/2026-09-15|Adyen Korean cards Web Component snapshot]]
