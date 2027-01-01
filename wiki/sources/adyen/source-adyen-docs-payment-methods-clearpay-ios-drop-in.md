---
title: "Clearpay iOS Drop-in | Adyen Docs"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/clearpay/ios-drop-in"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/clearpay/ios-drop-in/2026-12-27.md"
  - "adyen/docs/payment-methods/clearpay/ios-drop-in/2026-09-15.md"
tags: [adyen, clearpay, ios, drop-in, redirect, capture]
---

## Overview

Adyen’s 2026-12-27 guide adds Clearpay to existing iOS Drop-in integrations. Sessions requires Checkout API v68 or later. Advanced requires redirect handling. Both require adding Clearpay in Customer Area and need no extra Clearpay configuration parameters (lines 21–36, 780–784, 879–895).

## Key takeaways

POST /sessions and POST /payments require shopper name, email, a unique shopper reference of at least three characters, country, billing and delivery addresses and line items. December adds server-library examples. The Advanced RedirectShopper response indicates a redirect step without confirming authorization or capture (lines 40–778, 899–1693).

Merchant account settings determine automatic or manual capture. If uncaptured within 13 days after authorization, Clearpay cancels the payment and refunds the first installment charged at authorization. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Contact Support for enablement. Each capture generates a new invoice. An uncaptured payment can be cancelled. Returning funds after capture requires a refund (lines 788–820, 1697–1729).

Both curl examples lack a continuation after -X POST. The incomplete discount JSON subtracts GBP 2 across two units despite describing a GBP 1 discount (lines 60–65, 826–858, 919–924, 1735–1767).

Testing requires the Clearpay sandbox and a test shopper account. Live acceptance requires a request in live Customer Area (lines 862–877, 1771–1786).

> [!warning] Contradiction
> For both Sessions and Advanced iOS Drop-in, the 2026-09-15 guide said Clearpay test authorizations expired in one day and merchants using manual capture had to capture test payments within one day after authorization (lines 124–130 and 332–338). The 2026-12-27 guide says test authorizations expire in 13 days and merchants using manual capture must capture test payments within 13 days after authorization (lines 790–796 and 1699–1705). Both captures give the same general 13-day capture deadline. The revised test guidance establishes neither a change to live timing nor an operational effective date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15-captured [[adyen]] guide adds **Clearpay** to an existing **iOS Drop-in** integration, with distinct Sessions and Advanced server-flow sections. It describes method-specific additions, not a complete base integration or proof of merchant enablement. The linked [[source-adyen-docs-payment-methods-clearpay]] overview scopes Clearpay to GB/GBP and distinguishes regional Afterpay products; the guide's GB/GBP TEST examples do not establish a particular merchant's current eligibility. See [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- **Sessions prerequisites and fields:** The Sessions section requires an existing iOS Drop-in Sessions flow, Checkout API **v68 or later**, and Clearpay added in Customer Area (raw lines 25–34). Its `/sessions` table marks `shopperName`, `shopperEmail`, `shopperReference` (minimum three characters), `countryCode`, `billingAddress`, `deliveryAddress` and `lineItems` required; `telephoneNumber` is optional if provided (raw lines 36–51). The GB/GBP TEST `/v71/sessions` example has `-X POST` and `-d` on separate shell lines without continuation, so it is not a copyable verified command (raw lines 53–112).
- **Advanced prerequisites and fields:** The Advanced section requires an existing iOS Drop-in Advanced flow, **redirect handling** for `action.type: redirect`, and Clearpay added in Customer Area (raw lines 213–223). Its `/payments` table repeats the required shopper, country, address and item fields with optional telephone; the TEST example supplies `paymentMethod.type: clearpay` and GB/GBP (raw lines 231–310). Its curl command has the same missing continuation between `-X POST` and `-d` (raw lines 250–256). The example response is `RedirectShopper` with `action.type: redirect`, which is a redirect step rather than final authorisation or capture (raw lines 312–326).
- **Drop-in configuration:** Both flow sections say no additional Clearpay-specific configuration parameters are needed (raw lines 114–118, 225–229). This does not replace the base integration or Advanced redirect handling.
- **Capture and first installment:** Depending on merchant-account configuration, capture is automatic after authorisation or manual. Capture delay or manual capture is needed to capture after goods are sent, and **manual capture is required for partial capture**. The page states capture within **13 days** after authorisation; the first installment is charged during authorisation, and if uncaptured by that deadline Clearpay cancels and refunds it. TEST authorisations expire in **one day**, so manual test capture must occur in that day (raw lines 120–130, 328–338).
- **Partial capture and refund:** Manual `/payments/{paymentPspReference}/captures` specifies full or partial `amount.value` and optional `lineItems`. An initial partial capture normally cancels unclaimed balance; an account enabled for **multiple partial captures** retains it. The latter requires contacting Support and makes a new invoice per capture (raw lines 132–141, 340–349). An uncaptured payment may be cancelled; a captured payment needs refund to return funds. Full/partial `/payments/{paymentPspReference}/refunds` specifies `amount.value` and optionally `lineItems` (raw lines 143–154, 351–362).
- **Discount example warning:** The prose calls this a GBP 1 discount on Item #2, but the illustrated discount item has quantity 2 at -100 minor units each: it subtracts GBP 2, changing the original GBP 10 example amount (1000 minor units) to GBP 8 (800 minor units). The displayed JSON also lacks a comma between the second item and discount item (and uses an ellipsis). It is neither runnable JSON nor a validated GBP 1 discount recipe (raw lines 62–64, 156–192, 260–262, 364–400).
- **Test and live gate:** Testing calls for Clearpay sandbox and a test shopper account, with country/region-specific sandbox details; the page says the sandbox shows Adyen as merchant name (raw lines 194–209, 402–417). Before live acceptance it says to submit a Clearpay request in live Customer Area (raw lines 211, 419). Submission, sandbox status lookup and examples do not prove live approval or a completed payment.

### Detail locators · 2026-09-15

- Sessions requirements, field table, TEST example and no-extra-config statement: pinned raw lines 25–118.
- Sessions capture, partial-capture Support gate, refund, discount and test/live sections: pinned raw lines 120–211.
- Advanced requirements, no-extra-config statement, field table and redirect example: pinned raw lines 213–326.
- Advanced capture, partial-capture Support gate, refund, discount and test/live sections: pinned raw lines 328–419.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider online checkout context.
- [[source-adyen-docs-payment-methods-clearpay]] — GB/GBP product and regional-brand scope.

## Raw Sources

- [[raw/adyen/docs/payment-methods/clearpay/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/clearpay/ios-drop-in/2026-09-15|Clearpay iOS Drop-in guide, captured 2026-09-15]]
