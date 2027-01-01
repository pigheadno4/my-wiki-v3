---
title: "Adyen co-badged Bancontact card processing issues"
type: source
date_ingested: 2026-10-27
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/bancontact/bancontact-card/co-branded-cards"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/bancontact/bancontact-card/co-branded-cards/2026-12-27.md"
  - "adyen/docs/payment-methods/bancontact/bancontact-card/co-branded-cards/2026-09-15.md"
tags: [adyen, bancontact, card, co-badged, routing, web, version]
---

## Overview

Adyen describes problems with Bancontact/Visa Debit co-badged cards in some older integrations using the Bancontact card flow with 3D Secure. It reports no such issues with generic credit or debit card processing or Payconiq by Bancontact. A front-end “invalid card” error can prevent payment initiation without either the merchant or Adyen knowing. Alternatively, shoppers may lose scheme choice and receive a default scheme (December 27, lines 19–50).

## Key takeaways

When Bancontact and Maestro have equal priority, Adyen can route a Bancontact test transaction through Maestro. Merchants can either set paymentMethod.brand to bcmc in the /payments request or give bcmc higher priority than Maestro on the Customer Area Payment Methods page (lines 52–55).

API-only and Classic API integrations may be affected and should test with the specified card. Web Drop-in and Components below 4.2.0 may also be affected. Adyen recommends upgrading to the latest Web version, which also requires updating to the latest Checkout API. It reports no observed issues with newer Web versions, iOS or Android Drop-in and Components, Pay by Link or in-person payments (lines 61–95).

Use the card only in TEST. A successful test indicates no impact from the described issue. If it fails, contact Adyen (lines 97–107).

> [!info] Documentation changes
> On 2026-09-15, lines 48–50 described missing shopper scheme choice and default routing. On 2026-12-27, lines 48–55 retain that warning and add two alternatives when equal Bancontact and Maestro priority can send a Bancontact test transaction through Maestro. Merchants can set paymentMethod.brand to bcmc in /payments or give bcmc higher priority than Maestro in Customer Area. This guidance concerns test routing only. The September observation of no issues with Classic HPP (lines 68–70) is absent from December’s integration list (lines 67–75). Its omission establishes neither a new problem nor withdrawal of support. The affected payment flow, API-only and Classic API testing advice, Web threshold below 4.2.0, upgrade prerequisites and TEST-only diagnostic remain unchanged (2026-09-15, lines 25–46, 56–66 and 72–106, and 2026-12-27, lines 25–46, 61–71 and 73–107).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's page, last modified in December 2022 and captured on 2026-09-15, diagnoses issues reported with new Bancontact/Visa Debit co-badged cards in some older integrations. Its historical 2021 circulation counts and 2022 forecast are period-specific, not current card-volume evidence. The affected path is **Bancontact card** with 3D Secure, not generic credit/debit processing or Payconiq by Bancontact (Bancontact mobile). See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-15

- The page says some shoppers using older Classic SDK, Drop-in or Components integrations may be unable to enter co-badged card details, seeing an “invalid card” front-end error before a payment starts; merchant and Adyen would not see that attempted payment. Another issue is missing shopper scheme choice, with a default scheme selected. These are distinct failure modes, not a general payment refusal diagnosis (raw lines 25-50).
- API-only and Classic API integrations *may* have the issue and should check with the special TEST card. Classic HPP, Pay by Link and in-person routes had no issues observed by the page's authors. These are source-period observations, not a current blanket guarantee (raw lines 52-70, 88-94).
- Web Drop-in and Web Components **below 4.2.0** *may* be affected. The page recommends upgrading to the then-latest Web version and corresponding Checkout API version. It reports no observed issue with newer Web versions or iOS/Android Drop-in and Components; this is not proof that all modern versions or merchant configurations work (raw lines 72-86).
- Use the provided Bancontact/Visa Debit co-badged card only in **TEST**, never LIVE. Its fixture lists no Bancontact CVC but Visa CVC 737. The page says a successful test indicates the integration is not impacted and a failed test merits contacting Adyen; interpret that diagnostic within the described issue and captured period rather than treating one test as broad production assurance (raw lines 96-106).

### Detail locators · 2026-09-15

- Historical context and affected Bancontact-card choice: raw lines 19-38.
- Front-end card-entry and routing symptoms: raw lines 40-50.
- Integration-specific possible/observed impact and pre-4.2.0 Web threshold: raw lines 52-94.
- TEST-only co-badged fixture and diagnostic action: raw lines 96-106.

## Raw Sources

- [[raw/adyen/docs/payment-methods/bancontact/bancontact-card/co-branded-cards/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/bancontact/bancontact-card/co-branded-cards/2026-09-15|Co-badged Bancontact card issues (2022-modified, 2026-09-15 capture)]]
