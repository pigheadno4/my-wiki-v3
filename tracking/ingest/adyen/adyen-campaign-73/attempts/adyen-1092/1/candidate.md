---
title: "Adyen DuitNow Web Component"
type: source
date_ingested: 2026-10-26
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/duitnow/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/duitnow/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/duitnow/web-component/2026-09-15.md"
tags: [adyen, duitnow, web, components, online-payments]
---

## Overview

The December 27 guide covers adding DuitNow to an existing Sessions or Advanced Web Components integration. Contact Adyen Support to add DuitNow in Customer Area before starting. Live acceptance requires Support to add it in the live Customer Area (lines 19–37, 109).

## Key takeaways

DuitNow requires no additional method-specific request fields. The guide identifies /sessions as the default for Components v5.0.0 or later and points to /payments for an additional use case (lines 47–52).

For v6, import AdyenCheckout and DuitNow despite the import link pointing to Drop-in. Mount new DuitNow(checkout) for v6.0.0 or later, or checkout.create('duitnow') for v5.x.x or earlier (lines 39–45, 54–84).

Adding DuitNow in the test Customer Area enables the Adyen Payment Simulator by default. It tests the integration with Adyen without reproducing the DuitNow shopper journey. Start a payment, scan the displayed QR code as the shopper and select a simulated outcome. Wait for the final outcome webhook. This simulation uses no shopper redirect or /payments/details request. Only Drop-in is described as refreshing automatically. Verify outcome handling and the payment’s appearance in the test Customer Area under Payments > Payment list (lines 88–101).

For direct DuitNow tests, use real payment details and small amounts. Check status in the test Payment list (lines 103–107).

> [!info] Documentation changes
> On 2026-09-15, lines 86–92 described testing with real payment details and small amounts, checking test payment status and arranging live setup through Support. On 2026-12-27, lines 86–109 retain those instructions under direct testing and add an alternative Adyen Payment Simulator procedure. The earlier absence of QR and outcome instructions now applies only to the September capture. December documents QR scanning, outcome selection and final webhook handling for the simulation only, with automatic refresh specified only for Drop-in (lines 92–101). Both captures retain the Sessions and Advanced prerequisites, the v6 import link pointing to Drop-in, the endpoint guidance and version-specific constructors (2026-09-15, lines 21–84 and 2026-12-27, lines 21–84). Line 49 in both captures concerns additional DuitNow request fields and leaves the underlying flow requirements intact.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of a page marked last modified in 2019 describes adding DuitNow to an existing Web Components integration. It gives Sessions and Advanced prerequisites, v6 versus older Component construction, and test/live setup. It does not describe the QR or additional-action lifecycle, webhook outcome, current merchant eligibility, or an executed payment. [[adyen]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Flow and setup:** The page requires an existing Web Components integration in the chosen Sessions or Advanced server-side flow and says to contact Adyen Support to add DuitNow in Customer Area. It does not state a Checkout API minimum. The API reference says no additional DuitNow-specific request fields; it calls `/sessions` the default for Components v5.0.0 or later and points to `/payments` for an additional use case. Those are Web Components/flow qualifications, not a Checkout API version requirement or a waiver of base-flow fields. (raw lines 21–52)
- **Versioned Component creation:** For Web Components v6, import `DuitNow` with `AdyenCheckout` and construct `new DuitNow(checkout).mount(...)`; for v5.x.x or earlier, use `checkout.create('duitnow').mount(...)`. The v6 import instruction's link contains `integration=Drop-in` despite this page's Components scope; treat the link as a navigation mismatch, not a Drop-in instruction. The page has a stray standalone `**` after the v6 snippet. (raw lines 39–45, 54–84)
- **Testing and live:** The page says to test with real payment details and small amounts, inspect status in test Customer Area, and contact Support to add DuitNow in the live Customer Area before accepting live payments. This is setup/status guidance, not evidence of completed authorization, capture or settlement. No real payment was performed for this ingestion. (raw lines 86–92)
- **Scope limit:** The page provides no method-specific QR rendering, app switch, expiry, shopper confirmation or final result procedure. Its See also webhook link is navigation rather than evidence of a particular event sequence. The 2019 last-modified metadata coexists with later Web Components v6 prose in the captured snapshot; it does not establish when each section changed. (raw lines 1–13, 39–98)

### Detail locators · 2026-09-15

- Sessions/Advanced prerequisites and Support setup: raw lines 21–37.
- v6 import and no-extra-field API reference: raw lines 39–52.
- v6 versus v5 or earlier Component construction: raw lines 54–84.
- Test/live instructions and navigation: raw lines 86–98.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/duitnow/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/duitnow/web-component/2026-09-15|Adyen DuitNow Web Component guide, 2026-09-15 snapshot]]
