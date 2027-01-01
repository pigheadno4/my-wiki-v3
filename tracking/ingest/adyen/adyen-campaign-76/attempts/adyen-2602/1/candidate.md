---
title: "Adyen Checkout API PATCH /sessions/{sessionId} — Update a payment session"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/patch/sessions/(sessionId)"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/patch/sessions/(sessionId)/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/patch/sessions/(sessionId)/2026-11-02.md"
tags: [adyen, checkout, sessions, api-explorer]
---

## Overview

The December 27, 2026 Checkout API reference documents PATCH /sessions/{sessionId} on the displayed v72 TEST server. The caller can change amount, lineItems, splits, returnUrl and payable on an existing session set to non-payable. Updates end when the caller sets payable to true or the shopper submits payment (lines 5–30).

## Key takeaways

The path requires sessionId. The request table requires sessionData. For the first update, use encoded data from Web Drop-in or the Component’s beforeSubmit callback. After each successful update, use the returned data for subsequent updates and pass it to Drop-in or the Component. Previous data becomes unusable for updates. Rejection preserves the session and current data (lines 27, 34–45, 75).

Omitted update fields retain their values. Supplying amount requires currency and value. For lineItems and splits, null preserves the array, an empty array clears it and other arrays replace it. Line items must then total the updated session amount. Splits undergo validation against that amount (lines 21, 43–46, 76–83).

The redirect returnUrl cannot be removed or contain personal information. Its format depends on the channel. Setting payable to false requires a later update to true before shopper submission (lines 73–74). HTTP 200 acknowledges the update. The response table marks sessionData optional despite the success prose describing its return (lines 27, 75, 85–93).

> [!warning] Contradiction
> Conflict. On 2026-11-02, the request table required amount and its currency and value (lines 22–29). On 2026-12-27, amount is optional and omission preserves the current amount. Currency and value remain required when amount is supplied (lines 40–45). The earlier wiki’s 2026-11-02 instruction to obtain request sessionData from beforeSubmit reflected the only source listed then (wiki line 18, raw line 29). Applying it to every update would be too broad. The 2026-12-27 reference limits that instruction to an unupdated session and requires the latest successful update’s data thereafter. Rejection leaves the session and current data intact (lines 27, 75). The earlier reference listed amount and payable (2026-11-02, lines 5–12). The revised reference adds lineItems, splits and returnUrl, specifies retention and replacement rules and expressly bars updates after shopper submission as well as after payable becomes true (2026-12-27, lines 5–25, 46, 73–83). Both show the v72 TEST server, require sessionId and request sessionData, and mark response sessionData optional under HTTP 200 (2026-11-02, lines 11–19, 29–39 and 2026-12-27, lines 29–37, 75, 85–93). The December success prose nevertheless says each successful update returns fresh data (lines 27, 75). Neither capture establishes when runtime behavior changed.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02 API Explorer snapshot documents Checkout API `PATCH /sessions/{sessionId}` on the displayed test server `https://checkout-test.adyen.com/v72`. It updates an existing payment session's amount and payable state before the session is payable. See [[adyen]] and [[adyen-online-payments]].

### Key takeaways · 2026-11-02

- The path requires the existing `sessionId`. The request table marks `amount` and its `currency` (three-character ISO code) and `value` (integer in minor units) required; it also marks `sessionData` required, sourced from the Web Drop-in or Component `beforeSubmit` callback. These are table-level property marks; this snapshot does not separately declare request-body requiredness.
- Optional `payable` indicates whether the shopper can submit the payment. Set it to `true` once the amount is final; the session can then no longer be updated. If set to `false`, another update setting it to `true` is needed before the shopper can submit. The page does not state a default when the field is omitted.
- HTTP `200 Success` says the request succeeded, with an optional `sessionData` response field. This update response does not document a payment result or financial finality. The captured page does not specify authentication, idempotency, error responses, or an asynchronous outcome; use the corresponding integration and payment-result references for those separate questions. Its `latest` URL is a captured label, not proof of a current version or live availability.

### Detail locators · 2026-11-02

- Operation, update gate and displayed test server: raw lines 5–12.
- Path parameter and complete request table: raw lines 14–29.
- HTTP success and complete response table: raw lines 31–39.

### Related · 2026-11-02

- [[source-adyen-api-explorer-checkout-latest-post-sessions]] — separate session creation contract.
- [[source-adyen-docs-online-payments-build-your-integration-sessions-flow]] — separate integration flow and amount-update procedure.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/patch/sessions/(sessionId)/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/patch/sessions/(sessionId)/2026-11-02|Checkout API PATCH /sessions/{sessionId} snapshot (2026-11-02)]]
