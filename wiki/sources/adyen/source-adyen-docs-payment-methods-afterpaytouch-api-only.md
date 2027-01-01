---
title: "Afterpay API-only integration"
type: source
date_ingested: 2026-10-29
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/afterpaytouch/api-only"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/payment-methods/afterpaytouch/api-only/2026-12-27.md"
  - "adyen/docs/payment-methods/afterpaytouch/api-only/2026-09-15.md"
tags: [adyen, afterpay, api-only, redirect, capture, tokenization]
---

## Overview

The December 27, 2026 guide covers adding Afterpay to an existing API-only checkout with redirect handling. Add Afterpay in Customer Area. Management API users must set afterpayTouch.supportEmail to a monitored customer support address. Placeholder, no-reply, internal and personal addresses are excluded. Merchants must contact Adyen Support to change the address (lines 25–40).

## Key takeaways

For /paymentMethods, use AU/AUD, NZ/NZD or CA/CAD. Purchase requests require afterpaytouch, shopper name, email, country, billing and delivery addresses, lineItems and a unique shopperReference of at least three characters. The example uses reference for the order. RedirectShopper requires further action (lines 46–62, 366–408, 1860–1874).

Merchant account settings determine automatic or manual capture. Capture within 13 days after authorization or Afterpay cancels the payment and refunds the first installment to the shopper. Test authorizations expire in one day. Manual test capture is due within one day after authorization. Partial capture requires manual capture. By default, a partial capture automatically cancels the unclaimed balance. When multiple partial captures are enabled, the unclaimed balance after the initial capture is not automatically cancelled. The guide makes no guarantee about the balance after later partial captures. Merchants may cancel uncaptured payments. To return funds to the shopper after capture, merchants must refund the payment (lines 1876–1906).

Recurring and on-file tokenization requires shopper permission and is limited to Australia and New Zealand. Save storedPaymentMethodId with shopperReference from recurring.token.created. Later payments using that shopper’s approved token bypass the Afterpay redirect and still require capture (lines 1944–1962, 3217–3256, 4019–4041).

> [!info] Documentation changes
> On 2026-09-15, the Afterpay API-only guide required Customer Area setup without specifying a support email in its requirements table (lines 27–30). On 2026-12-27, it retains that setup and requires Management API users to set afterpayTouch.supportEmail to a real, monitored customer support address. Placeholder, no-reply, internal and personal addresses are excluded. Merchants cannot change the address themselves and must contact Adyen Support for updates (lines 29–32). December adds SDK examples for discovery and token payments and separates newer and earlier payment library examples. Both ordinary curl payment examples in December retain September’s Checkout API v68. The examples establish no mandatory upgrade (2026-09-15 lines 62–78, 109–119, 173–176, 930–953, 1042–1068 and 2026-12-27 lines 64–87, 382–394, 448–451, 1147–1157, 1211–1214, 2034–2037, 3296–3299).
>
> The historical summary’s wording about cancellation needs clarification. Both captures specify that if the payment remains uncaptured 13 days after authorization, before the second installment, Afterpay cancels the payment and refunds the first installment charged at authorization to the shopper. Test authorizations expire in one day in both captures. Merchants using manual capture must capture test payments within one day after authorization (2026-09-15 lines 840–846 and 2026-12-27 lines 1878–1884). Both guides allow merchants to cancel an uncaptured payment and require a refund if they want to return funds to the shopper after capture (2026-09-15 lines 859–868 and 2026-12-27 lines 1897–1906). Recurring and on-file tokenization remains limited to Australia and New Zealand (2026-09-15 lines 906–910 and 2026-12-27 lines 1944–1948).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen|Adyen]] guide adds Afterpay to an existing API-only online-payments integration. The merchant builds the form, collects shopper data, requests `afterpaytouch`, handles a redirect and captures payment. See [[adyen-online-payments]]. The captured API examples and sandbox instructions do not prove current merchant enablement, a completed redirect or successful settlement.

### Key takeaways · 2026-09-15

- Start with an existing API-only integration configured for `action.type: redirect`, and add Afterpay in Customer Area. The merchant form collects full name, email, billing and delivery addresses for Afterpay risk checks. The `/payments` table also marks shopper reference, country code and `lineItems` required; telephone number is optional. The AU/AUD TEST payment example uses Checkout API v68 and `paymentMethod.type: afterpaytouch`; a redirect action is shown, not final payment success.
- `/paymentMethods` discovery table pairs AU/AUD, NZ/NZD and CA/CAD. Its AU/AUD TEST example uses Checkout API v71. These captured combinations describe method discovery requests, not current account availability or all supported markets. The sandbox setup lists AU, NZ, US and Canada as test account choices; US in that list is not a discovery-table country/currency pair.
- Depending on account settings, capture follows authorisation automatically or manually. Shipping before capture calls for capture delay or manual capture; partial capture requires manual capture. Capture within 13 days, or Afterpay cancels and refunds the first installment charged at authorisation. TEST authorizations expire in one day. After one partial capture, the unclaimed amount is cancelled unless the account is enabled for multiple partial captures through Support; each capture then creates a new invoice. Cancel before capture and refund after capture.
- Recurring and on-file tokenization is explicitly limited to Australia and New Zealand. With shopper permission, the initial payment or zero-value authorization redirects the shopper to approve storage; enable tokenization webhooks and save `storedPaymentMethodId` with `shopperReference` from `recurring.token.created` (response additional data is an optional route). The guide's illustrated later on-file request uses `shopperInteraction: ContAuth` and `recurringProcessingModel: CardOnFile` (raw lines 1042–1108), and says no Afterpay redirect because prior approval was given. This example does not establish `CardOnFile` as the model for every recurring subscription, extend tokenization to Canada or prove that all future payments authorize.
- The discount section calls for a negative line-item amount, but its illustrative JSON has an empty currency and is not a complete validated payment request. Live acceptance requires a request for Afterpay in live Customer Area.

### Detail locators · 2026-09-15

- API-only/redirect prerequisites and method workflow: pinned raw lines 15–50. Discovery pairs and sample: lines 52–91. `/payments` fields, AU/AUD sample and redirect response: lines 93–171 and 822–836.
- Capture, cancellation/refund and discount example: lines 838–904. AU/NZ tokenization and initial/later payment examples: lines 906–1130. Sandbox/live setup: lines 1132–1151.

### Related · 2026-09-15

- [[adyen-online-payments]] — provider integration concept

## Raw Sources

- [[raw/adyen/docs/payment-methods/afterpaytouch/api-only/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/afterpaytouch/api-only/2026-09-15|Afterpay API-only guide, captured 2026-09-15]]
