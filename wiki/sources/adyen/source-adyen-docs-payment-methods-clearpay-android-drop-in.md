---
title: "Adyen Clearpay Android Drop-in"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/android-drop-in"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/android-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/android-drop-in/2026-09-15.md"
tags: [adyen, clearpay, android, drop-in, buy-now-pay-later, online-payments]
---

## Overview

Adyen’s December 27 guide adds Clearpay to existing Android Drop-in integrations. Both flows require adding Clearpay in Customer Area. Sessions requires Checkout API v68 or later. Advanced requires redirect handling. Neither needs extra Clearpay configuration (lines 17–36, 780–784, 879–893).

## Key takeaways

POST /sessions and POST /payments require shopper name, email, a unique shopper reference of at least three characters, country, billing and delivery addresses, and line items. December adds server library examples. Advanced examples set paymentMethod.type to clearpay, absent from the additional fields table. RedirectShopper indicates an intermediate action (lines 40–778, 897–1691).

Merchant account configuration determines automatic or manual capture. The shopper pays the first installment at authorization. If capture does not occur within 13 days, before the second installment, Clearpay cancels the payment and refunds the first installment. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Contact Support for enablement. Each capture generates a new invoice. An uncaptured payment can be cancelled. Returning funds after capture requires a refund (lines 788–820, 1695–1725).

Discounts require a negative amount. The example contains incomplete JSON. Testing requires the regional Clearpay sandbox and a test shopper account. Live acceptance requires a request in the live Customer Area (lines 824–877, 1727–1778).

> [!warning] Contradiction
> On 2026-09-15, both Android Drop-in Sessions and Advanced specified one-day Clearpay test authorization expiry and required merchants using manual capture to capture test payments within one day after authorization (lines 130 and 336). On 2026-12-27, both specify 13 days for test authorization expiry and manual test capture after authorization (lines 796 and 1703). The general 13-day capture deadline appears in both captures (2026-09-15 lines 126–128 and 332–334, 2026-12-27 lines 792–794 and 1699–1701). The revised test guidance establishes neither a change to the live deadline nor an operational effective date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This captured [[adyen]] guide adds Clearpay to an **existing Android Drop-in** integration, with separate Sessions and Advanced server-side flow instructions. It describes shopper and order request fields, a redirect action, capture/partial-capture behavior, cancellation versus refund, discounts, and test/live setup. The GB/GBP payloads illustrate requests and do not prove merchant enablement or a completed payment. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- **Flow prerequisites:** Sessions requires an existing Android Drop-in Sessions integration with Checkout API v68 or later and Clearpay added in Customer Area. Advanced requires an existing Android Drop-in Advanced integration, handling `action.type: redirect`, and Clearpay added in Customer Area. Its requirements table does not restate the Sessions API minimum (raw lines 25–34, 213–221).
- **Fields and configuration:** Both flow tables mark `shopperName`, `shopperEmail`, `shopperReference` (minimum three characters), `countryCode`, `billingAddress`, `deliveryAddress` and `lineItems` required; `telephoneNumber` appears if provided. Both sections say no additional Clearpay Drop-in configuration is needed. The Advanced table omits `paymentMethod`, but its `/payments` example includes `paymentMethod.type: clearpay`; preserve this table/example distinction (raw lines 38–51, 114–118, 225–256).
- **Redirect boundary:** The Advanced response example has `resultCode: RedirectShopper` and `action.type: redirect`. That is an intermediate shopper action, not proof of authorization, capture or settlement (raw lines 310–324).
- **Capture and partial capture:** Capture can be automatic or manual depending on account configuration, and partial capture requires manual capture. Clearpay must be captured within 13 days after authorization; the guide says the first installment is charged during authorization, and an uncaptured payment past that window is cancelled with the first installment refunded. Test authorizations expire in one day. An unclaimed remainder after partial capture is normally cancelled unless the account has multiple partial captures enabled through Support; this mode creates a new invoice per capture (raw lines 122–141; repeated at 328–347).
- **Cancellation, refund and discounts:** An uncaptured payment can be cancelled; returning funds after capture uses refund. Full or partial refund requests specify `amount.value` and can include `lineItems`. The discount prose instructs a negative amount added to original price, and its “1 GBP on Item #2” illustration uses a negative line item. The shown payload contains `...` and lacks a comma between item objects, so it is illustrative and not copy-ready JSON (raw lines 143–192; repeated at 349–394).
- **Sandbox/live gates:** Testing requires Clearpay's sandbox and a test shopper account; the page says sandbox environments/details vary by country or region and Adyen appears as sandbox merchant name. It says a request for Clearpay in live Customer Area is needed before live acceptance (raw lines 194–211; repeated at 396–411).

### Detail locators · 2026-09-15

- Identity, Sessions prerequisites and request field table: pinned raw lines 15–51.
- Sessions example, no-extra-configuration and lifecycle/test sections: pinned raw lines 53–211.
- Advanced prerequisites, field table/example and redirect response: pinned raw lines 213–324.
- Advanced capture, refund/cancel, discount and test/live sections: pinned raw lines 326–411.

### Related · 2026-09-15

- [[adyen-online-payments]] — online payment architecture and method routes.
- [[source-adyen-docs-payment-methods-clearpay]] — Clearpay regional/method overview.

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/android-drop-in/2026-09-15|Clearpay Android Drop-in, captured 2026-09-15]]
