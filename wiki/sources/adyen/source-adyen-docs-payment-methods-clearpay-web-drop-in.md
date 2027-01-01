---
title: "Clearpay Web Drop-in | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/web-drop-in"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/web-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/web-drop-in/2026-09-15.md"
tags: [adyen, clearpay, web, drop-in, redirect, capture]
---

## Overview

The 2026-12-27 guide adds Clearpay to existing Web Drop-in Sessions and Advanced integrations. Both require redirect handling and Customer Area setup. Sessions requires Checkout API v68 or later (lines 27–38, 887–897).

## Key takeaways

POST /sessions and POST /payments require shopper name, email, a unique shopperReference of at least three characters, country, billing and delivery addresses and line items. Telephone is optional. December adds server library examples. Advanced RedirectShopper indicates a redirect, without confirming authorization or capture (lines 42–780, 913–1707).

Merchant account configuration determines automatic or manual capture. Capture after shipment requires a delay or manual capture. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Clearpay charges the first installment at authorization. If uncaptured within 13 days, Clearpay cancels the payment and refunds the first installment. Merchants may cancel uncaptured payments. Returning funds after capture requires a refund (lines 796–828, 1711–1743).

Both curl examples lack continuation after -X POST. The Advanced prerequisite URL contains an unresolved template. The discount example lacks a comma and subtracts GBP 2 overall despite describing GBP 1 (lines 62–67, 832–866, 895, 933–938, 1747–1781).

Testing requires the Clearpay sandbox and a test shopper account. Live acceptance requires a live Customer Area request (lines 870–885, 1785–1800).

> [!warning] Contradiction
> On 2026-09-15, both Web Drop-in Sessions and Advanced specified that Clearpay test authorizations expired in one day. Merchants using manual capture had to capture test payments within one day after authorization (lines 132–138, 346–352). On 2026-12-27, both flows specify that test authorizations expire in 13 days. Merchants using manual capture must capture test payments within 13 days after authorization (lines 798–804, 1713–1719). Both captures allow automatic or manual capture according to merchant account configuration. The general 13-day capture deadline was unchanged. The revised test instruction establishes neither an effective date nor a change in production behavior.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] guide adds **Clearpay** to an existing **Web Drop-in** integration, with separate Sessions and Advanced server flows. It contains method-specific request, capture, refund and test instructions, not a full base integration or evidence of current enablement. The linked [[source-adyen-docs-payment-methods-clearpay]] overview scopes this product to GB/GBP, distinguishes regional Afterpay names and marks recurring unavailable. This guide's GB/GBP TEST examples do not prove merchant or shopper eligibility. See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Sessions prerequisites and request:** The guide requires existing Web Drop-in Sessions flow, Checkout API **v68 or later**, redirect handling for `action.type: redirect`, and Clearpay added in Customer Area (raw lines 25–36). Its `/sessions` table marks `shopperName`, `shopperEmail`, `shopperReference` (minimum three characters), `countryCode`, `billingAddress`, `deliveryAddress` and `lineItems` required; `telephoneNumber` is optional if provided (raw lines 38–53). The example uses TEST `/v71/sessions`, GB/GBP and placeholder credentials. Its curl command puts `-X POST` and `-d` on separate lines without continuation, so it should not be copied as a verified working command (raw lines 55–114).
- **Advanced prerequisites and request:** Advanced requires existing Web Drop-in Advanced flow, redirect handling and Customer Area method setup. Its integration prerequisite URL contains an unresolved encoded `{{getParameter('platform')}}` template rather than `platform=Web`; the surrounding Advanced redirect/payment links name Web (raw lines 221–249). The `/payments` table lists the same required shopper, country, address and item fields with optional telephone; the example adds `paymentMethod.type: clearpay` and uses TEST `/v72/payments` with GB/GBP (raw lines 251–324). This curl example also splits `-X POST` from `-d` without continuation (raw lines 264–270). Its `RedirectShopper`/`action.type: redirect` response is a redirect step, not final authorisation or capture (raw lines 326–340).
- **Optional Web import:** If importing payment methods individually for tree shaking, the page says include `Redirect`; this is optional performance-oriented import guidance, not a payment prerequisite (raw lines 116–126, 233–243).
- **Capture deadline and first installment:** Capture is automatic after authorisation or manual depending on merchant-account configuration. Capture delay or manual capture is needed to capture after shipment; partial capture requires **manual** capture. The page says capture within **13 days** after authorisation; the first installment is charged at authorisation, and if uncaptured by that deadline Clearpay cancels and refunds it. In TEST, authorisations expire in **one day**, requiring manual test capture within that day (raw lines 128–138, 342–352).
- **Partial capture and refunds:** Manual `/payments/{paymentPspReference}/captures` specifies full or partial `amount.value` and optional `lineItems`. An initial partial capture normally cancels unclaimed balance; for an account enabled for **multiple partial captures**, it remains. Setup requires Support and each such capture creates a new invoice (raw lines 140–149, 354–363). An uncaptured payment may be cancelled; a captured payment needs refund to return funds. Full/partial refund uses `/payments/{paymentPspReference}/refunds` with `amount.value` and optional `lineItems` (raw lines 151–162, 365–376).
- **Discount example warning:** The prose calls this a GBP 1 discount on Item #2, but the illustrated discount line has quantity 2 at -100 minor units each: it subtracts GBP 2, changing the original GBP 10 example amount (1000 minor units) to GBP 8 (800 minor units). The displayed JSON also lacks a comma between the second item and discount item. It is neither a valid JSON payload nor a validated GBP 1 discount recipe (raw lines 64–66, 164–200, 274–276, 378–414).
- **Testing and live gate:** Clearpay sandbox and a test shopper account are described; the page points to separate sandbox details by country/region and says Adyen appears as merchant name in sandbox (raw lines 202–217, 416–431). Before live acceptance, it says to submit a Clearpay request in live Customer Area (raw lines 219, 433). The captured page does not demonstrate that such a request was approved or a live payment completed.

### Detail locators · 2026-09-15

- Sessions requirements, fields and example: pinned raw lines 25–114.
- Optional Redirect import, capture, refund, discount and test/live sections: pinned raw lines 116–219.
- Advanced requirements, unresolved template URL, fields, example and redirect action: pinned raw lines 221–340.
- Advanced capture, refund, discount and test/live sections: pinned raw lines 342–433.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider checkout architecture.
- [[source-adyen-docs-payment-methods-clearpay]] — GB/GBP product scope, feature matrix and regional naming.

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/web-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/web-drop-in/2026-09-15|Clearpay Web Drop-in guide, captured 2026-09-15]]
