---
title: "Clearpay Web Component integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/web-component"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/web-component/2026-09-15.md"
tags: [adyen, clearpay, web, components, redirect, capture]
---

## Overview

The 2026-12-27 Adyen guide adds Clearpay to existing Sessions or Advanced Web Components integrations. Both require redirect handling and Customer Area setup. Sessions requires Checkout API v68 or later (lines 17–38, 899–907).

## Key takeaways

The guide lists required shopper, address and line-item fields and adds server library examples for POST /sessions and POST /payments. Both flows use Redirect. The Advanced RedirectShopper example leaves authorization unresolved (lines 42–810, 909–1729).

Merchant settings determine automatic or manual capture. Capture after shipment requires a delay or manual capture. Partial capture requires manual capture. The shopper pays the first installment at authorization. If the payment remains uncaptured after 13 days, Clearpay cancels the payment and refunds the first installment to the shopper. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Contact Support for enablement. Each capture generates a new invoice. Contact Support to enable this option. An uncaptured payment can be cancelled. Returning funds after capture requires a refund (lines 814–844, 1733–1763).

The GBP 1 discount example deducts GBP 2 across two units and contains incomplete JSON. Testing requires a regional Clearpay sandbox and test shopper account. Request Clearpay in the live Customer Area before accepting live payments (lines 846–897, 1765–1816).

> [!warning] Contradiction
> On 2026-09-15, both Sessions and Advanced specified one day for Clearpay test authorization expiry and manual capture of test payments after authorization (lines 156 and 374). On 2026-12-27, both specify 13 days for those test conditions (lines 822 and 1741). Both captures give the same general 13-day capture deadline after authorization. If that deadline passes without capture, Clearpay cancels the payment and refunds the first installment to the shopper (2026-09-15 lines 152–154 and 370–372, 2026-12-27 lines 818–820 and 1737–1739). The revised test guidance establishes neither a production timing change nor an effective date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen|Adyen]] guide adds Clearpay to an existing Web Components integration through Sessions or Advanced flow. It covers request fields, Redirect Component setup, capture/refund behavior and test/live setup. See [[adyen-online-payments]]. Its GB/GBP TEST examples and sandbox instructions do not prove current merchant eligibility or a completed payment.

### Key takeaways · 2026-09-15

- Sessions requires an existing Web Components Sessions integration, Checkout API v68 or later, redirect handling and Clearpay added in Customer Area. Advanced requires the corresponding Advanced integration, redirect handling and Customer Area setup. The `/sessions` TEST example uses Checkout API v71 with GB/GBP; `/payments` uses v72 and `paymentMethod.type: clearpay`. These are examples, not a full country support matrix. Both curl snippets put `-X POST` and `-d` on separate lines without a shell continuation (raw lines 57–63 and 286–292), so they are not verified copy-ready commands.
- Both endpoint tables mark shopper name/email/reference, country code, billing/delivery address and `lineItems` required; telephone number is optional. Import Adyen Web with `Redirect` and initialize that class for Clearpay. The page says no extra Clearpay configuration parameters are needed. Its JS example writes `{ type:clearpay }` without quoting or defining `clearpay`; treat it as illustrative rather than verified runnable code.
- Advanced shows a `RedirectShopper` response with `action.type: redirect`, which calls for the existing redirect handler; it does not establish return processing or final authorization.
- Capture can occur automatically or manually under merchant configuration. To capture after goods are sent, configure a delay or manual capture; partial capture requires manual capture. Capture within 13 days of authorisation or Clearpay cancels and refunds the first installment charged at authorization. TEST authorization expires in one day. An unclaimed remainder after partial capture is cancelled unless multiple partial captures are enabled through Support; each capture then creates a new invoice. Cancel before capture, refund after capture.
- The discount sections call the example a GBP 1 discount, but `quantity: 2` at `amountIncludingTax: -100` minor units reduces the line-item sum and order total by 200 minor units (GBP 2), from 1000 to 800 (raw lines 182–212 and 400–430). The displayed JSON also has an ellipsis and omits a comma between line items. Treat it as inconsistent illustration, not a validated request. Testing uses a Clearpay sandbox shopper account and regional test details; live acceptance requires requesting Clearpay in live Customer Area.

### Detail locators · 2026-09-15

- Sessions prerequisites, fields and GB/GBP v71 example: pinned raw lines 25–114. Import, no-extra-config and Redirect initialization: lines 116–144. Sessions capture, refund, discount and test/live: lines 146–231.
- Advanced prerequisites, import/init, fields, GB/GBP v72 example and redirect response: lines 233–362. Repeated capture/refund/discount and test/live guidance: lines 364–449.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/web-component/2026-09-15|Clearpay Web Component guide, captured 2026-09-15]]
