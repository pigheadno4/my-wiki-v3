---
title: "Adyen Touch 'n Go Web Component guide"
type: source
date_ingested: 2026-10-25
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/touchngo/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/touchngo/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/touchngo/web-component/2026-09-15.md"
tags: [adyen, touchngo, web, component, redirect]
---

## Overview

The 2026-12-27 guide covers adding Touch'n Go to an existing Sessions or Advanced Web Components integration. For either flow, contact Adyen Support before starting to add the method in your Customer Area (lines 19–37). Live acceptance requires contacting Support to add it in your live Customer Area (line 99).

## Key takeaways

Touch'n Go requires no additional method-specific fields. Check the integrated endpoint for optional fields. The guide identifies /sessions as the default for Components v5.0.0 or later and points to /payments for additional use cases (2026-12-27, lines 39–44).

Create a checkout page container. The mounting examples use new Redirect with type touchngo for v6.0.0 or later and checkout.create('touchngo') for v5.x.x or earlier (lines 46–75).

Adding Touch'n Go in the test Customer Area makes the Adyen Payment Simulator available by default. It tests integration with Adyen without reproducing the Touch'n Go app or website journey (lines 82–86). Start a payment, select an outcome on Adyen’s simulator and wait for the shopper’s return. Complete the payment as usual, calling /payments/details for Advanced flow. Verify outcome handling and the payment’s appearance in the test Customer Area payment list (lines 88–93). For direct Touch'n Go tests, check status in that list (lines 95–97).

> [!info] Documentation changes
> On 2026-09-15, the testing section directed merchants to check Touch'n Go test payment status in the test Customer Area payment list (lines 78–80). On 2026-12-27, the guide retains that check for direct Touch'n Go tests (lines 95–97) and adds a separate Adyen simulator procedure, including an Advanced flow /payments/details request after the shopper returns and checks for both outcome handling and payment listing (lines 80–93). The simulator does not reproduce the Touch'n Go shopper journey (line 84). Both captures retain the same flow prerequisites, method-specific field guidance and versioned mounting examples (lines 21–75 in each), as well as the live Customer Area Support requirement (2026-09-15, line 82 and 2026-12-27, line 99).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] **Touch 'n Go Web Components** add-on guide starts from an existing Web Components integration, offers separate **Sessions** and **Advanced** server-side prerequisites, and gives different Component construction snippets for **v6.0.0 or later** and **v5.x.x or earlier**. It was recorded as last modified in 2019 and captured in 2026. The page does not document shopper redirect/return processing or a final webhook condition; linked Webhooks and integration guides are navigation, while Customer Area lookup and Support contact do not prove payment outcome or current enablement. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Flow-specific setup:** The Sessions tab requires an existing Sessions Web Components integration; the Advanced tab requires an existing Advanced Web Components integration. Both direct the merchant to contact Adyen Support to add Touch 'n Go in Customer Area. The page separately says Support must add it in **live** Customer Area before live acceptance. A contact request is not evidence of approval. See raw lines 21–37 and 78–82.
- **Server request scope:** It says no **additional Touch 'n Go-specific fields** are needed, while general optional fields depend on endpoint. It calls `/sessions` the default with **Components v5.0.0 or later**, and `/payments` an additional-use-case path. These are Web Components and endpoint descriptions, not a Checkout API minimum or proof that base request fields can be omitted. See raw lines 39–44.
- **Versioned client snippets:** The v6.0.0-or-later example mounts `new Redirect(checkout, { type: 'touchngo' })` into a `touchngo-container` DOM element; the v5.x.x-or-earlier example uses `checkout.create('touchngo')`. The page does not show an import for `Redirect` and leaves a stray `**` after the v6 snippet, so snippets are source examples rather than verified runnable code. See raw lines 46–76.
- **Status boundary:** It points to a TEST Customer Area payment list and separately requires Support for live Customer Area addition. It links a Webhooks guide but gives no event, result-code or settlement rule here. See raw lines 78–88.

### Detail locators · 2026-09-15

- Sessions/Advanced requirements and Support setup: raw lines 21–37.
- API-reference endpoint distinctions: raw lines 39–44.
- DOM element and v6/v5 Component snippets: raw lines 46–76.
- TEST status, live setup and See also links: raw lines 78–88.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-touchngo]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/touchngo/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/touchngo/web-component/2026-09-15|Adyen Touch 'n Go Web Component snapshot]]
