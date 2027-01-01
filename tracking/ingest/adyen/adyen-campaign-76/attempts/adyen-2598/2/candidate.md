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

The 2026-12-27 Adyen Checkout API Explorer documents TEST v72 POST /payments. The merchant submits transaction parameters and shopper payment details to start a transaction. Payment methods have specific input requirements. The payment flow determines whether Adyen returns a direct result or an action for further processing (lines 5–15).

## Key takeaways

The request table requires amount with currency and minor-unit value, merchantAccount, paymentMethod, reference and returnUrl. It gives no separate body-required marker. Exclude personal information from returnUrl. The optional Idempotency-Key permits up to 64 characters (lines 19–27, 52–54, 342, 383, 396–397).

For browser-based Web 3D Secure 2, validate complete browserInfo on the server. Set origin on the server after first validating any client-supplied value. Missing or incomplete browserInfo or missing or incorrect origin prevents browser 3D Secure 2 and can allow authorization without liability shift even with attemptAuthentication set to always. Native app 3D Secure 2 authentication does not require browserInfo. Mobile redirect support uses userAgent and acceptHeader (lines 78, 96–112, 382).

See lines 161–226 for enhanced scheme data and 375–455 for OPI, recurring, tax and platform conditions. HTTP 200 can include refusal, error or further action. Whenever threeDSPaymentData is nonempty, submit it to /payments/details as paymentData. Authorization alone does not establish capture or settlement (lines 1018–1098). HTTP errors appear at lines 1101–1168.

> [!warning] Contradiction
> Conflict in two documented enhanced scheme data limits. On 2026-09-15, enhancedSchemeData.airline.passengerName had a 20-character maximum with general truncation beyond 20. On 2026-12-27, the maximum is 49 characters with truncation to 20 for Visa clearing. Both captures mark enhancedSchemeData and airline optional at the general schema level, explain that processing or interchange savings may require the data and require passengerName within airline (both lines 161–172). The maximum enhancedSchemeData.temporaryServices.hourRate fell from 10,000,000,000 minor units on 2026-09-15 to 9,999,999 on 2026-12-27, which also specifies a minimum of 1 (both line 222). A rate of 10,000,000 minor units exceeds the December limit.
>
> December adds airline character restrictions, car rental bounds, healthcare total checks, postal-code restrictions, lodging limits and further temporary-services constraints (2026-09-15 and 2026-12-27 lines 166–225). The four lodging amounts expressly required to be nonnegative are foodBeverageCharges, prepaidExpenses, totalRoomTax and totalTax (both lines 210, 213, 217–218).
>
> The earlier wiki summary of the 2026-09-15 capture overstated the PSP-reference timing conflict. Both tables say that redirect or additional-action methods receive the reference in /payments/details. Neither says it first appears there. The initial card redirect example includes it and the iDEAL example omits it on both dates (2026-09-15 lines 1048, 1196–1203, 1267–1278 and 2026-12-27 lines 1059, 1207–1214, 1278–1289). The wiki also called the September request table complete through line 520, overlooking trustedShopper at line 521, now at December line 529. Its attribution of Advanced flow membership went beyond the operation introduction, which describes payment flows without naming an integration architecture (both lines 5–15).
>
> Both captures require full browserInfo for web 3D Secure and origin for browser-based Web 3D Secure 2. December adds the risk of authorization without liability shift when missing or incomplete browserInfo or missing or incorrect origin prevents browser 3D Secure 2, even with always. It directs merchants to validate browserInfo on the server and set origin on the server after first validating any client-supplied origin. It expressly excludes native app 3D Secure 2 authentication from the browserInfo requirement while retaining mobile redirect guidance (2026-09-15 lines 78, 103, 377 and 2026-12-27 lines 78, 103, 382).
>
> December adds Click to Pay enrollment under fundRecipient.paymentMethod, an item risk category, OPI request and response fields, verified shopper tax identification and country-specific tax calculation (2026-09-15 lines 252–286, 302–327, 372–378, 408–412, 442–445, 1028–1029 and 2026-12-27 lines 252–287, 303–329, 374–383, 413–419, 449–453, 1036–1040). TEST v72, the five required top-level properties, payment result codes, HTTP errors and example payloads remain unchanged (2026-09-15 lines 5–22, 25–521, 523–1007, 1051, 1090–1457 and 2026-12-27 lines 5–22, 25–529, 531–1015, 1062, 1101–1468). The captures do not establish when runtime enforcement changed, live eligibility or successful payment execution.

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
