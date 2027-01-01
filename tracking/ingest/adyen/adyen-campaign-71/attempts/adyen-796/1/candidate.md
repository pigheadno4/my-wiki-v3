---
title: "Adyen Alipay+ Web Component"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/alipay-plus/web-component"
date_updated: 2026-12-27
raw_files:
  - "adyen/docs/payment-methods/alipay-plus/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/alipay-plus/web-component/2026-09-15.md"
tags: [adyen, alipay-plus, web-components, redirect, online-payments]
---

## Overview

The 2026-12-27 Adyen guide adds Alipay+ to existing Sessions and Advanced Web Components integrations. Both require Customer Area setup and redirect handling. Import and initialize the redirect Component for either flow (lines 21–38, 48–77, 108–144).

## Key takeaways

Sessions requires Checkout API v68 or later. No extra /sessions parameters or Alipay+ configuration are needed (lines 35–44, 60–62).

Advanced requires channel on POST /payments and browserInfo when the channel is Web. The table says Web while the curl example sends lowercase web. The guide leaves accepted casing unresolved. The v72 test request and language-specific SDK examples illustrate the request. RedirectShopper signals a redirect and does not establish authorization or settlement (lines 148–195, 197–656, 658–681).

Both flows describe Adyen simulator testing and direct live wallet penny tests. Before accepting live Alipay+ payments, the merchant must submit a request for Alipay in the live Customer Area (lines 80–106, 683–709).

> [!warning] Contradiction
> On 2026-09-15, both Web Component flows said Alipay+ had no test environment and recommended live penny tests, although the Advanced example used a test endpoint (lines 78–88, 142, 202–212). On 2026-12-27, both flows explicitly describe the Adyen Payment Simulator after test Customer Area setup and retain direct live penny tests (lines 80–106, 683–709). The Advanced example still uses the test endpoint (line 162). The simulator checks integration with Adyen without reproducing the Alipay+ shopper journey. Neither capture establishes when simulator access began or that Alipay+ provides a wallet sandbox.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 Adyen guide adds Alipay+ to an existing Web Components integration. It has separate Sessions and Advanced server-side paths; both use the Web `redirect` Component and require redirect handling. It is method-specific guidance, with the base integration guides retaining the full payment lifecycle. See [[adyen]], [[adyen-online-payments]], and [[source-adyen-docs-payment-methods-alipay-plus]] for the network overview and wallet-specific eligibility boundary.

### Key takeaways · 2026-09-15

- Sessions requires an existing Web Components Sessions flow, Checkout API v68 or later, redirect handling, and adding Alipay+ in Customer Area. The page says no extra `/sessions` parameters or Alipay+ configuration are needed; import `redirect` and initialize the redirect Component.
- Advanced requires an existing Web Components Advanced flow, redirect handling, and Customer Area setup. Import and initialize `redirect`; for `/payments`, the guide lists `channel` and requires `browserInfo` when the channel is Web. Its table labels channel values **Web**, **iOS**, and **Android**, while the request example sends lowercase `"web"`; this page does not resolve the exact accepted Web value, which requires the authoritative API schema or base integration guide. The request example uses `paymentMethod.type: alipay_plus` and the response example includes a redirect action and `RedirectShopper`, which is an intermediate shopper handoff rather than a final authorization or settlement result.
- Both flow sections state that Alipay+ has no test environment, recommend live penny tests, and say a live Customer Area request for **Alipay** is needed before accepting live Alipay+ payments. Those are documentation statements, not proof of merchant approval, wallet eligibility, or successful payment. The Advanced example nonetheless targets `checkout-test.adyen.com/v72/payments`; the page does not reconcile that example with its no-test-environment statement.

### Detail locators · 2026-09-15

- Sessions prerequisites and redirect action: pinned raw lines 23–36; no extra session parameters, import, configuration, and initialization: lines 40–75.
- Advanced prerequisites, import, and initialization: lines 90–125; `/payments` `channel` and conditional `browserInfo`: lines 128–137.
- Advanced example request, including example-only SGD/SG values and test endpoint: lines 139–175; redirect response example: lines 177–200.
- No-test-environment, recommended live penny tests, and live request wording appear in both sections: lines 78–88 and 202–212.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-alipay-plus]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/alipay-plus/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/alipay-plus/web-component/2026-09-15|Alipay+ Web Component, 2026-09-15]]
