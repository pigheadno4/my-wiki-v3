---
title: "Adyen Checkout API v72 POST /paymentMethods"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/paymentMethods"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/paymentMethods/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/paymentMethods/2026-09-14.md"
tags: [adyen, checkout, api, payment-methods]
---

## Overview

The December 27, 2026 Checkout API v72 test-server reference describes how a merchant retrieves available payment methods for a transaction using POST /paymentMethods. Amount, country and currency can affect the list. HTTP 200 confirms successful discovery only. It establishes no payment authorization, capture, settlement or live eligibility (lines 5–10, 91–97).

## Key takeaways

Only merchantAccount is marked required at the request’s top level. The body has no separate required marker. The optional Idempotency-Key has a 64-character maximum. Optional amount requires currency and minor-unit value. Partial payments require order information, including orderData and pspReference. Store filtering supports exclusive and inclusive modes. Platform-model Adyen for Platforms integrations require store. Recurring payments require a case-sensitive shopperReference of at least three characters without personal information (lines 14–53).

For subsequent browser-based 3D Secure 2 payments, validate complete browserInfo on the server before submitting /payments. Missing or incomplete information makes the transaction ineligible for 3D Secure 2 and allows possible authorization without liability shift. Mobile apps supporting redirects need userAgent and acceptHeader. Native app authentication requires no browserInfo (line 29).

Both response arrays are optional. Treat storedPaymentMethods[].transactionLinkId as an opaque Mastercard identifier. Only the recursive inputDetails child is marked deprecated (lines 97–147). Error schemas appear at lines 150–217.

> [!info] Documentation changes
> On 2026-09-14, line 29 described complete browser information for web 3D Secure and two fields for mobile redirect support. On 2026-12-27, line 29 retains that guidance and explicitly addresses subsequent /payments requests. Browser-based 3D Secure 2 requires complete browserInfo, mobile apps that can redirect need userAgent and acceptHeader, and native app authentication requires no browserInfo. December adds server-side validation guidance and warns that incomplete or missing browser data makes a browser payment ineligible for 3D Secure 2 and may allow authorization without liability shift. The discovery request’s required markers remain unchanged (both captures, lines 20–53). December adds optional storedPaymentMethods[].transactionLinkId, an opaque Mastercard identifier (September lines 141–146, December lines 141–147). The earlier wiki’s grouping of store with optional filters needs qualification. Both captures require store for platform-model Adyen for Platforms integrations while leaving storeFiltrationMode optional (lines 51–52 in each). Both already mark only the recursive inputDetails child deprecated (lines 110–113 in each). The operation, test version, examples and error contracts remain unchanged (September lines 5–17, 55–88, 149–2053, December lines 5–17, 55–88, 150–2054). These documentation changes establish no deployment or enforcement date.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-14

The following summary and its line numbers refer to the 2026-09-14 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-14

Captured API Explorer reference for Checkout API **v72** `POST /paymentMethods` on the test server. It retrieves payment methods available for the supplied transaction context, such as amount, country and currency. This is method discovery, not a payment creation, authorization, capture or settlement result. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-14

- `merchantAccount` is the only top-level request property marked required in this captured schema. The basic request example contains just that property. The page does not separately label the entire request body as required.
- Optional context and filters include `amount` (currency and minor-unit value are required within that object), `countryCode`, `channel` (iOS, Android or Web platform filtering), `allowedPaymentMethods`, `blockedPaymentMethods`, `store` and `storeFiltrationMode`. `store` is described as required for platform-model Adyen for Platforms integrations. `shopperReference` is described as required for recurring payments and must exclude shopper PII.
- The 200 response schema has optional `paymentMethods` and `storedPaymentMethods` arrays. Entries can include method codes, localized names, input details, issuers, apps and stored-method identifiers/recurring support. Supplying `shopperReference` appears in the include-stored example; the example does not guarantee stored methods.
- The page's test-server URL is `https://checkout-test.adyen.com/v72`; the path segment `latest` in its canonical URL does not establish the current latest API version or live endpoint. Its long response examples are illustrative and do not prove a merchant's enabled methods or shopper eligibility.
- Documented failure classes are 400 (request parsing), 401 (authentication), 403 (permission), 422 (validation) and 500 (server processing). The 422 example says “Return URL is missing,” while no `returnUrl` appears in this endpoint's request table; treat that as an example, not a general `/paymentMethods` requirement.

### Detail locators · 2026-09-14

- Raw lines 9–53: server, header and complete request property table, including conditional browser/3DS, shopper contact and platform/store notes.
- Raw lines 55–88: basic, filtered and include-stored request examples.
- Raw lines 89–146: 200 response schema, nested method/input/issuer/app fields and stored-method fields.
- Raw lines 149–216 and 1992–2053: error schemas and illustrative error responses.
- Raw lines 218–1990: three illustrative success response bodies; method catalogs here are examples.

### Related · 2026-09-14

- [[adyen-online-payments]] — provider online-payments concept and source route.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/paymentMethods/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/paymentMethods/2026-09-14|Captured Checkout API v72 POST /paymentMethods reference]]
