---
title: "Adyen Checkout API v72 POST /payments"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/payments"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/payments/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/payments/2026-09-15.md"
tags: [adyen, checkout, api, online-payments, payment]
---

## Overview

The 2026-12-27 Checkout API Explorer documents TEST v72 POST /payments. The merchant submits transaction parameters and shopper payment details to start a payment. Direct flows return a payment reference and result. Redirects and additional steps return an action. The capture establishes neither live eligibility nor payment execution (lines 5–15).

## Key takeaways

The request table requires amount with currency and minor-unit value, merchantAccount, paymentMethod, reference and returnUrl. It gives no separate body-required marker. Keep personal information out of returnUrl. The optional Idempotency-Key allows 64 characters (lines 19–27, 52–54, 342, 383, 396–397).

For browser 3D Secure 2, validate complete browserInfo on the server and set or validate origin there. Missing or incomplete browser data or an incorrect or missing origin can leave a payment authorized without liability shift, even with attemptAuthentication set to always. Native app authentication has different requirements (lines 78, 96–112, 382).

See lines 161–226 for enhanced scheme data, 278–303 for recipient and method conditions, 375–397 and 414–455 for OPI, recurring, tax and platform fields. HTTP 200 can include refusal, error or further action. Submit nonempty threeDSPaymentData to /payments/details as paymentData (lines 1018–1098). HTTP errors appear at lines 1101–1168.

> [!warning] Contradiction
> Conflict in the documented airline passenger-name limit. On 2026-09-15, line 172 gave a 20-character maximum and general truncation beyond 20. On 2026-12-27, line 172 allows up to 49 characters and specifies truncation to 20 for Visa clearing. Both captures mark enhancedSchemeData and airline optional, say processing or interchange savings may require the data, and require passengerName within airline (lines 161–172 in both). December also adds airline character rules, car rental bounds, healthcare total checks, postal-code restrictions, lodging limits and temporary-services bounds (lines 166–225 in both).
>
> The 2026-09-15 wiki summary overstated the evidence by describing the PSP-reference timing as conflicting and the request table through line 520 as complete. The table says redirect or additional-action methods receive the reference in /payments/details without saying it first appears there. The initial card redirect example includes it and the iDEAL example omits it on both dates (2026-09-15 lines 1048, 1196–1203, 1267–1278 and 2026-12-27 lines 1059, 1207–1214, 1278–1289). The optional trustedShopper row ends the request table on 2026-09-15 line 521 and 2026-12-27 line 529. The earlier wiki also attributed Advanced flow membership to a reference whose opening describes direct and action flows without naming an integration architecture (lines 5–15 in both).
>
> Both captures require full web browser information for 3D Secure and origin for browser-based Web 3D Secure 2. December adds server validation, the native app exception and the risk of authorization without liability shift when browser inputs prevent 3D Secure 2, including with always (2026-09-15 lines 78, 103, 377 and 2026-12-27 lines 78, 103, 382). December adds Click to Pay enrollment, item risk categories, OPI request and response fields, verified shopper tax identification and country-specific tax calculation (2026-09-15 lines 252–286, 302–327, 372–378, 408–412, 442–445, 1028–1029 and 2026-12-27 lines 252–287, 303–329, 374–383, 413–419, 449–453, 1036–1040). TEST v72, the five required top-level properties, payment result codes, HTTP errors and example payloads remain unchanged (2026-09-15 lines 5–22, 25–521, 523–1007, 1051, 1090–1457 and 2026-12-27 lines 5–22, 25–529, 531–1015, 1062, 1101–1468). These documentation changes do not date runtime enforcement.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 capture of [[adyen]] Checkout API Explorer documents `POST /payments`, which sends a transaction amount and shopper payment details to start a payment. The captured server is `https://checkout-test.adyen.com/v72`; the URL segment `latest` is a navigation route, not evidence of a later API version or LIVE behavior. This endpoint is part of the [[adyen-online-payments]] Advanced flow.

### Key takeaways · 2026-09-15

- The request table marks `amount` (currency and minor-unit value), `merchantAccount`, `paymentMethod`, `reference`, and `returnUrl` required. The table does not separately state whether the entire HTTP request body is required. `returnUrl` is the return destination for redirects and must exclude personal information. The optional `Idempotency-Key` header has a 64-character maximum.
- Method and flow determine further inputs. For example, the page requires billing address for browser and mobile 3D Secure 2 transactions, full browser information for web 3D Secure, and `origin` for browser-based Web 3D Secure 2. `lineItems` is required for the listed buy-now-pay-later methods. `shopperReference` is required for recurring payments and `recurringProcessingModel` for storing or using stored details. Raw card details are expressly limited to fully PCI-compliant collection. Consult the exact field descriptions and method guides before constructing a method-specific request.
- In a direct flow, the response can provide `pspReference` and `resultCode`, such as `Authorised` or `Refused`. A redirect or additional-action flow returns `action`; the response table says `pspReference` for such methods arrives in `/payments/details`, but its initial `RedirectShopper` 200 example already includes `pspReference`. Treat these as conflicting timing evidence, not a universal rule that the initial response omits the reference. `IdentifyShopper`, `ChallengeShopper`, `RedirectShopper`, `PresentToShopper`, `Pending`, and `Received` have distinct non-final or further-action meanings. An authentication-only result is not a payment authorization. The response table calls `Authorised`, `Cancelled`, `Error`, and `Refused` final payment-result states; it does not establish capture, settlement, or merchant payout.
- HTTP 200 means the request succeeded, not that every payment was authorised: the 200 schema includes refusal and error result codes. Separate 400, 401, 403, 422, and 500 sections describe request, authentication, permission, validation, and server errors. The examples are illustrative TEST payloads and responses, not guarantees for a merchant or a live transaction.

### Detail locators · 2026-09-15

- Raw lines 5-22: endpoint purpose, direct/action split, captured TEST v72 server and idempotency header.
- Raw lines 25-520: complete request schema, including requiredness and conditional 3DS, recurring, platform, token, split, and method fields. Raw lines 523-1007: request examples.
- Raw lines 1008-1087: 200 response schema, result-code meanings, PSP-reference table wording and additional-details handoff. Raw lines 1196-1203: initial `RedirectShopper` example with `pspReference`, conflicting with a universal reading of the table wording. Raw lines 1090-1157: HTTP error schemas.
- Raw lines 1159-1457: response and error examples. The card and redirect examples show different outcomes; do not generalize an example to all methods.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-api-idempotency]]
- [[source-adyen-docs-online-payments-build-your-integration-advanced-flow]] — flow-level client action, webhook and live-region qualifications.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/payments/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/payments/2026-09-15|Adyen Checkout API Explorer POST /payments (captured 2026-09-15)]]
