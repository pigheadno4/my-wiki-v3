---
title: "Adyen Checkout API POST /sessions (captured v72)"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/sessions"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/sessions/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/sessions/2026-09-14.md"
tags: [adyen, checkout, sessions, api-explorer]
---

## Overview

The 2026-12-27 Checkout API reference documents POST /sessions on the v72 test server for Drop-in, Components and Hosted Checkout. HTTP 201 confirms session creation. The response table requires id but marks front-end sessionData and the Hosted Checkout redirect url optional. Adyen reports the payment outcome asynchronously through an AUTHORISATION webhook (lines 5–14, 511–518, 745, 822, 867).

## Key takeaways

The request requires amount with currency and minor-unit value, merchantAccount, reference and a channel-appropriate returnUrl without personal information. The optional Idempotency-Key has a 64-character maximum. Expiry defaults to one hour after creation and cannot exceed 24 hours (lines 18–26, 52–54, 183, 295, 322–323).

The default mode is embedded. Hosted Checkout excludes nine fields, including authenticationData, channel, fundRecipient and shopperIP (line 298). For embedded browser payments with authenticationData.attemptAuthentication set to always, the payment request needs complete browserInfo and origin. Without them, 3DS2 cannot start and authorization may occur without liability shift. Neither has a separate session request row (lines 24–373, especially 77–79).

The payable flag defaults to true, allowing shopper submission and preventing further session updates. If false, the merchant must update it to true before submission (line 312).

Outside hosted mode, setting fundRecipient.paymentMethod.storeClickToPayProfile to true when enrolling a new user requires shopperEmail, shopperName and telephoneNumber in the request (lines 198, 207, 229–235, 298, 725).

See lines 117–182 for enhanced scheme data, 253–257 for installments and invoice items, 274 and 767 for lineItems[].riskCategory in Protect rules, 355 for Brazilian Pix tax splitting and 870–881 for HTTP 422 validation errors.

> [!warning] Contradiction
> Conflict with the earlier wiki summary. Its account of the 2026-09-14 capture overstated the guarantee that the response would contain encrypted session data or a Hosted Checkout URL. Both introductions describe encrypted data, but both 201 tables require id and mark sessionData and url individually optional without requiring that either appear (2026-09-14 lines 9, 608, 683, 727 and 2026-12-27 lines 9, 745, 822, 867).
>
> The earlier wiki's channel filtering and conditional shopperIP guidance needs narrowing for Hosted Checkout. September listed no hosted exclusions. December explicitly excludes both fields and seven others. For non-hosted browser payments using authenticationData.attemptAuthentication set to always, December adds a warning that without complete browserInfo and origin in the payment request, 3DS2 cannot start and authorization may occur without liability shift. These are payment-request instructions, without separate session property rows (2026-09-14 lines 77–79, 94, 230, 262, 499–501 and 2026-12-27 lines 24–373, especially 77–79, 94, 298, 331, and lines 569–571).
>
> Both captures retain the v72 test operation, asynchronous AUTHORISATION outcome, one-hour default expiry and 24-hour maximum (2026-09-14 lines 5–14, 117 and 2026-12-27 lines 5–14, 183). December adds payable, enhancedSchemeData with required children in certain optional categories, Brazilian taxCalculation and HTTP 422 validation errors. It narrows the listed installment plans and drops the values/maxValue warning (2026-09-14 lines 116–118, 186–189, 243–244, 285–286, 727–733 and 2026-12-27 lines 117–182, 253–256, 312, 355, 870–885).
>
> December also adds fundRecipient.paymentMethod.storeClickToPayProfile outside hosted mode. Setting it to true for new-user enrollment requires shopperEmail, shopperName and telephoneNumber in the request. The new optional lineItems[].riskCategory supports Protect custom rules (2026-09-14 lines 132, 141, 163–168, 204–207, 585–590, 627–630 and 2026-12-27 lines 198, 207, 229–235, 274, 298, 725, 767). These changes document differences in the reference without establishing when runtime enforcement changed.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-14

The following summary and its line numbers refer to the 2026-09-14 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-14

This 2026-09-14 API Explorer snapshot documents Checkout API `POST /sessions` against the displayed test server `https://checkout-test.adyen.com/v72`. It creates a payment session for Drop-in, Components or Hosted Checkout. The response carries a session identifier and encrypted session data for the front end, or a Hosted Checkout URL where applicable. The payment outcome arrives asynchronously through an `AUTHORISATION` webhook. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-09-14

- The request table marks `amount` (with `currency` and minor-unit `value`), `merchantAccount`, `reference`, and `returnUrl` required. The latter is the redirect return URL and has channel-specific formats; it must exclude personally identifiable information. The optional `Idempotency-Key` header is limited to 64 characters. The table lists no separate request-body requiredness declaration, so these are property-level marks.
- `mode` defaults to `embedded` for Drop-in or Components; `hosted` selects Hosted Checkout. The optional `channel` can filter platform-specific methods. `expiresAt` is optional in the request table: the default is one hour after creation, and the maximum is 24 hours after creation. The response table marks `expiresAt` required while repeating the request-side “when not specified” explanation; read those columns in their separate request/response contexts.
- Conditional inputs include `lineItems` for the listed buy-now-pay-later methods, `shopperName` for some methods or PayPal Seller Protection, `shopperIP` and phone data in specified 3DS cases, `store` for a platform-model Adyen for Platforms integration, and `recurringProcessingModel` when creating a payment-details token. Address and nested-object `Yes` marks apply when those optional parent objects are supplied; see the full request table for each condition.
- The response documents HTTP `201 Success` as creation of a resource. Its `id` identifies the session, `sessionData` is for the front end, and `url` is the Hosted Checkout redirect destination. Creation and the example payloads do not prove authorization, capture, settlement, merchant enablement, or live availability. The snapshot's `latest` URL does not establish today's latest API version.

### Detail locators · 2026-09-14

- Purpose, asynchronous outcome and displayed test `v72` server: raw lines 5–14.
- Header and request schema: lines 18–303; core amount lines 52–54, merchant/payment references 227 and 253, return URL 254; expiry 117, mode 230, and conditional fields 190, 250, 262–286.
- Request examples: lines 305–440. Response status/schema: lines 441–727; session `id` 608, `sessionData` 683, Hosted Checkout `url` 727; response examples 729–880.

### Related · 2026-09-14

- [[source-adyen-docs-online-payments-build-your-integration-sessions-flow]] — separate integration guide for client flow and webhook handling.
- [[adyen-online-payments]] — provider concept and source route.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/sessions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/sessions/2026-09-14|Checkout API POST /sessions snapshot (2026-09-14)]]
