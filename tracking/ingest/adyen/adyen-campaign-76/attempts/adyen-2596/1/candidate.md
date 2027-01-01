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

The 2026-12-27 Checkout API reference shows POST /sessions on the v72 test server for Drop-in, Components and Hosted Checkout. HTTP 201 confirms session creation. The front end uses encrypted session data for the payment flow, or the merchant redirects the shopper to the Hosted Checkout URL when supplied. Adyen reports the payment outcome asynchronously through an AUTHORISATION webhook (lines 5–14, 511–518, 745, 822, 867).

## Key takeaways

The request table requires amount with currency and minor-unit value, merchantAccount, reference and a channel-appropriate returnUrl without personally identifiable information. The optional Idempotency-Key is limited to 64 characters. Session expiry defaults to one hour after creation and cannot exceed 24 hours (lines 18–26, 52–54, 183, 295, 322–323).

Mode defaults to embedded. Hosted Checkout excludes nine request fields, including channel, authenticationData and shopperIP (line 298). Payable defaults to true, which allows shopper submission and prevents further session updates. If false, the merchant must update it to true before submission (line 312).

See lines 117–182 for enhanced scheme data, 253–257 for installments and invoice items, 355 for Brazilian Pix tax splitting and 870–881 for the HTTP 422 validation response.

> [!warning] Contradiction
> Conflict with the earlier wiki summary. Its 2026-09-14 overview presented encrypted session data or a Hosted Checkout URL as assured response alternatives. Both captures describe encrypted data in the introduction but mark sessionData and url individually optional, with no explicit requirement that one must appear. Both require the session id (2026-09-14 lines 9, 608, 683, 727 and 2026-12-27 lines 9, 745, 822, 867). The earlier wiki's unqualified channel filtering and conditional shopperIP guidance also needs narrowing for Hosted Checkout. September did not state the hosted exclusions. December explicitly excludes both fields and seven others (2026-09-14 lines 94, 230, 262 and 2026-12-27 lines 94, 298, 331). Both show the same v72 test operation, one-hour default and 24-hour maximum expiry, and asynchronous AUTHORISATION outcome (2026-09-14 lines 5–14, 117 and 2026-12-27 lines 5–14, 183). December adds payable, enhanced scheme data, Brazilian tax calculation and a 422 validation response, and narrows the documented installment plans (2026-09-14 lines 114–118, 186–189, 243–244, 284–286, 727–733 and 2026-12-27 lines 117–182, 253–256, 312, 355, 870–885). These changes establish differences in the reference without dating runtime enforcement.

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
