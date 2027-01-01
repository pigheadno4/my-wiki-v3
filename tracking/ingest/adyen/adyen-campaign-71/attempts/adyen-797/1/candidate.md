---
title: "Adyen Alipay+ Web Drop-in guide"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/web-drop-in"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/web-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/web-drop-in/2026-09-15.md"
tags: [adyen, alipay-plus, web, drop-in, redirect]
---

## Overview

The 2026-12-27 guide covers adding Alipay+ to an existing Web Drop-in Sessions or Advanced integration. Both flows require redirect handling and adding Alipay+ in the Customer Area. Sessions requires Checkout API v68 or later and no extra payment session parameters (lines 21–44, 88–98).

## Key takeaways

Both flows optionally import `redirect` for tree shaking (lines 46–56, 100–110). Advanced POST /payments requires channel and, for Web, browserInfo. The table says Web while the curl example sends lowercase web to the v72 test endpoint. The example establishes neither an Advanced API minimum nor accepted capitalization. RedirectShopper signals a redirect action, not payment success (lines 114–161, 624–647).

Adding Alipay+ in the test Customer Area enables the Adyen Payment Simulator by default for alipay_plus. Select an outcome, complete the payment after the shopper returns, and verify outcome handling and the test Payment list. Advanced requires /payments/details on return. Direct wallet testing uses a live minimal payment with a credit or debit card and the live Payment list. The guide requires requesting Alipay in the live Customer Area before accepting live Alipay+ payments (lines 60–86, 651–677).

> [!warning] Contradiction
> On 2026-09-15, both Web Drop-in flows stated that Alipay+ had no test environment and recommended live penny tests (lines 58–68, 170–180), despite an Advanced request example targeting checkout-test (lines 105–108). On 2026-12-27, both flows explicitly describe an Adyen-hosted simulator available by default after adding Alipay+ in the test Customer Area, alongside direct live wallet tests (lines 60–86, 651–677). The simulator checks the integration with Adyen without reproducing the Alipay+ app or website journey. Neither capture establishes an Alipay+ wallet sandbox, a simulator launch date or live approval.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen page describes Alipay+-specific additions to an existing Web Drop-in integration for Sessions or Advanced server-side flow. Both paths require redirect handling and Customer Area method addition. It is an add-on guide; its sample redirect response is an intermediate action, not successful payment or wallet-level eligibility proof. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- Sessions requires an existing Web Drop-in Sessions integration, Checkout API v68 or later, handling `action.type: redirect`, and adding Alipay+ in Customer Area. The page says no extra parameters are needed when creating the base payment session. It offers an *optional* individual-method import for tree shaking; the shown import names lowercase `redirect`.
- Advanced requires an existing Web Drop-in Advanced integration, redirect handling, and Customer Area method addition; no Advanced Checkout API minimum is stated. Its prerequisite link contains an unresolved encoded `getParameter('platform')` template despite Web Drop-in link text. The optional import again uses lowercase `redirect`.
- For Advanced `/payments`, the page marks `channel` required and says to set it to the applicable **Web**, **iOS**, or **Android** value. It says `browserInfo` is required when `channel` is **Web**. The illustrative request uses `paymentMethod.type: alipay_plus`, SGD/SG values, lowercase `"channel": "web"`, and `browserInfo`; its example response has `resultCode: RedirectShopper` and a redirect action. The lowercase sample value differs from the table's capitalized **Web** label and should not be normalized into a verified enum.
- Both testing sections state there is **no Alipay+ test environment**, recommend live penny tests with an Alipay+ wallet app/card and checking the live Customer Area, and say a request for **Alipay** must be submitted there before accepting live **Alipay+** payments. Preserve that Alipay-versus-Alipay+ wording without assuming identical methods or completed approval. The Advanced sample nevertheless targets `https://checkout-test.adyen.com/v72/payments`; it does not establish a usable Alipay+ sandbox. No live test or provider action was performed.

### Detail locators · 2026-09-15

- Sessions prerequisites, request, and optional import: pinned raw lines 25–54; first testing/live statements: lines 56–68.
- Advanced prerequisites and unresolved template link: lines 70–80; optional import: lines 82–92; Advanced request table: lines 94–103.
- Illustrative TEST-endpoint request and redirect response: lines 105–166; repeated testing/live statements: lines 168–180.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-alipay-plus]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/web-drop-in/2026-09-15|Alipay+ Web Drop-in, 2026-09-15]]
