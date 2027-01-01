---
title: "Adyen Checkout API v72 POST /cardDetails"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/cardDetails"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/cardDetails/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/cardDetails/2026-09-15.md"
tags: [adyen, checkout, api, cards, co-badged]
---

## Overview

The 2026-12-27 Checkout API v72 TEST reference documents POST /cardDetails. Merchants look up card or network-token information to assess routing and transaction eligibility. API-only merchants collecting card data must let the shopper choose the payment brand on a co-badged card when they support both brands (lines 5–11, 41–42).

## Key takeaways

The request table requires merchantAccount. To look up a stored card absent at charge time, use storedPaymentMethodId from /storedPaymentMethods with the owning shopper’s shopperReference. Omit both cardNumber and encryptedCardNumber in this case (lines 58–60).

For raw cardNumber, supply at least the first six digits. The full number gives the best result. Collecting raw card data requires full PCI compliance. encryptedCardNumber is an alternative (lines 55–57).

Supply supportedBrands from /paymentMethods to check merchant support for identified brands. Otherwise Adyen uses the merchant account’s configured brands and the shopper country code if supplied (lines 9, 56, 61).

HTTP 200 indicates lookup success. All response fields are optional, including brand details, funding source, commercial status and issuing country. The Visa and Cartes Bancaires examples illustrate support flags without establishing payment acceptance (lines 85–141).

> [!info] Documentation changes
> On 2026-09-15 the Checkout v72 TEST POST /cardDetails request table listed no stored-method lookup fields (lines 52–59). On 2026-12-27 it adds shopperReference and storedPaymentMethodId. Both rows are marked optional, but supplying the stored ID requires the owning shopper’s reference and prohibits both card-number fields (lines 52–61). This documents a lookup option for a stored card absent at charge time. It does not date its introduction or specify how to charge that card. The lookup purpose, co-badged choice rule, server and header remain unchanged (both captures, lines 5–11, 41–49). The request examples, HTTP 200 schema and response examples are unchanged (2026-09-15 lines 61–139, 2026-12-27 lines 63–141). The earlier wiki’s description of healthcare as eligibility was too broad. Both captures define brands[].healthcare as card support for FSA/HSA healthcare payments, without confirming eligibility for a particular transaction (2026-09-15 line 92, 2026-12-27 line 94).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] Checkout API Explorer capture documents `POST /cardDetails` on the listed TEST v72 server. It looks up brands and other card or network-token details to inform transaction-routing and eligibility decisions. It is a card-information lookup, not a payment or authorization request. The URL's `latest` segment does not establish the current API version or LIVE availability.

### Key takeaways · 2026-09-15

- The request table marks `merchantAccount` required. `cardNumber`, `encryptedCardNumber`, `countryCode`, and `supportedBrands` are marked optional; the table does not explicitly state a required either-or rule for the two card-number fields or separately state whole-body requiredness. A raw `cardNumber` can be a minimum six-digit prefix, while a full number gives the best result; collecting raw card data requires full PCI compliance. `encryptedCardNumber` is the documented alternative. The `Idempotency-Key` header is optional.
- When `supportedBrands` is supplied, the response can indicate support for each identified brand. Without it, the API uses brands configured for the merchant account and, if provided, `countryCode`. In an API-only card-data integration, the page directs the merchant to identify co-badged cards and let the shopper choose the brand if both are supported. A response is not proof of a particular card's acceptance or a completed routing choice.
- The 200 response schema lists optional `brands` (with optional `type`, `supported`, and healthcare eligibility), `fundingSource`, `isCardCommercial`, and `issuingCountryCode`. Its examples show a Visa/Cartes Bancaires card with different `supported` values depending on the request's `supportedBrands`; they are illustrations, not guaranteed account or card outcomes. This captured page has no separate error-response table, so a specific failure code or retry behavior cannot be inferred.
- The developer-resources paragraph names a “BIN Lookup API” Postman collection even though this page's title, URL and server place the documented operation in Checkout `/cardDetails`. Treat that paragraph as navigation, not a change in endpoint identity.

### Detail locators · 2026-09-15

- Raw lines 5–11: purpose, supported-brand and co-badged shopper-choice conditions. Lines 35–42: developer-resources wording and captured TEST v72 server.
- Raw lines 44–59: header and request-body schema. Lines 61–82: basic and supported-brands request examples.
- Raw lines 83–97: 200 response schema. Lines 99–139: two response examples and their support flags.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[co-badged-cards]]

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/cardDetails/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/cardDetails/2026-09-15|Adyen Checkout API Explorer POST /cardDetails (captured 2026-09-15)]]
