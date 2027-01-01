---
title: "Adyen Checkout API v72 refund a captured payment"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/refunds"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/refunds/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/refunds/2026-11-02.md"
tags: [adyen, checkout-api, refunds, online-payments, webhooks]
---

## Overview

The 2026-12-27 Checkout API v72 test-server reference documents POST /payments/{paymentPspReference}/refunds. A merchant uses the original payment PSP reference to request a full or supported partial refund after capture. If capture is uncertain, use /payments/{paymentPspReference}/reversals instead. Adyen returns a separate refund request reference and reports the outcome asynchronously through the REFUND webhook (lines 5–25, 223–234).

## Key takeaways

The request table requires merchantAccount and amount, including the authorization currency and an integer minor-unit value no greater than the authorized amount. Cumulative partial refunds cannot exceed the captured amount. Some methods disallow partial refunds. The lineItems row marks the field optional but describes a general partial-refund requirement and explicitly names nine methods (2026-12-27 lines 9–11, 37–39, 129, 156).

Optional capturePspReference is PayPal-only. The table marks enhancedSchemeData and airline optional, although airline data may be needed for processing or interchange savings. Within airline, passengerName is required, with a 49-character maximum and truncation to 20 for Visa clearing. Platform splits have integration-specific requirements. A supplied store must match the Customer Area name or the refund fails (lines 62–74, 159–167).

HTTP 201 with status received acknowledges the request without establishing repayment. The refund reference lists 400, 401, 403, 422 and 500 errors (lines 7, 184–235, 238–305).

> [!warning] Contradiction
> Conflict identified by the wiki when comparing the documented request limits in the 2026-11-02 and 2026-12-27 captures. At line 74 in both captures, enhancedSchemeData.airline.passengerName changed from a 20-character maximum with general truncation above 20 to a 49-character maximum with truncation to 20 specifically for Visa clearing. At line 124 in both captures, enhancedSchemeData.temporaryServices.hourRate changed from a maximum of 10,000,000,000 to a range of 1–9,999,999 minor units. December also adds airline character rules, car rental constraints, healthcare total checks, postal-code restrictions, lodging limits and temporary-services bounds (2026-11-02 lines 68–74, 79–95, 104, 109–127 and 2026-12-27 lines 68–74, 79–95, 104, 109–127). Neither capture establishes whether or when runtime enforcement changed.
>
> The 2026-11-02 wiki overstated the conflict between the amount limits. Both captures cap cumulative partial refunds at the captured amount and separately cap the requested value at the authorized amount. Both limits can apply (2026-11-02 lines 9, 37 and 2026-12-27 lines 9, 37). The November wiki also omitted the broader partial-refund wording alongside the named methods in the lineItems description. Neither capture establishes that unlisted methods are exempt (both dates, lines 129, 194). The November wiki's wording could attribute the listed errors to reversals. Both captures document those errors for refunds and direct callers with uncertain capture status to the separate reversal endpoint (both dates, lines 5, 13, 238–305). The operation, required markers, response schemas and examples remain unchanged (both dates, lines 5–39, 40–167, 169–387).

## Related

- [[adyen]] · [[adyen-refunds]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

This 2026-11-02 API Explorer snapshot documents Checkout API v72 `POST /payments/{paymentPspReference}/refunds` at the listed test server. It requests a full or partial refund of a captured payment and returns a separate reference for the refund request. The `REFUND` webhook provides the asynchronous request outcome; the captured reference alone does not demonstrate current availability, live processing, or completed repayment.

### Key takeaways · 2026-11-02

- The path `paymentPspReference` identifies the original payment, while response `pspReference` identifies the refund request. The response also returns `paymentPspReference`, `merchantAccount`, and `amount` (currency and minor-unit value). A 201 response sets `status` to lowercase `received`; it is request receipt, not final financial success.
- The table marks `amount` and `merchantAccount` required in the request body, with `amount.currency` and `amount.value` required inside the amount object. Currency must match the authorization currency. The amount field says value is at most the authorized amount, while the overview says the sum of multiple partial refunds cannot exceed the captured amount. Some payment methods do not support partial refunds.
- Optional `Idempotency-Key` is a unique message identifier of at most 64 characters; the page recommends a UUID. Optional request `reference` has an 80-character maximum. `capturePspReference` is available only for PayPal refunds and identifies the particular capture.
- `lineItems` is table-optional but required for partial refunds with 3x 4x Oney, Affirm, Afterpay, Atome, Clearpay, Klarna, Ratepay, Walley, and Zip. Optional `splits` has integration- and type-dependent required child fields; `store` must match the configured Customer Area store name or the refund fails.
- If capture status is uncertain, the page directs the caller to the separate reversal endpoint. Its 400, 401, 403, 422, and 500 cases represent request, authentication, permission, validation, or server errors; the error body fields are optional in the schema.

> [!warning] Contradiction
> In this snapshot, the overview caps cumulative partial refunds at the captured amount (raw line 9), while the `amount` field says its value must be at most the authorized amount (raw line 37). These are differently stated limits; this entry does not treat authorization amount as permission to refund more than was captured.

### Detail locators · 2026-11-02

- `## Servers` and `## Parameters` — test endpoint `https://checkout-test.adyen.com/v72`, original-payment path reference, optional idempotency header, and refund request schema (raw lines 17–167). The body table includes optional application information, enhanced scheme data, reason values, line items, and platform split rules; nested “Yes” markings apply within their objects.
- `## Request examples` — one illustrative EUR 25.00 request with reference and merchant account; it does not expand the field rules (raw lines 169–181).
- `## Responses` — 201 success schema, separate refund and payment references, `received` status, optional response fields, and 400/401/403/422/500 error schemas (raw lines 182–305).
- `## Response examples` — illustrative 201 and generic error JSON, including example error codes and types rather than a complete error taxonomy (raw lines 307–386).

### Related · 2026-11-02

- Company: [[adyen]]
- Concept: [[adyen-refunds]]
- Background refund guide: [[source-adyen-docs-online-payments-refund]]

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/refunds/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/refunds/2026-11-02|2026-11-02 Checkout API v72 refund endpoint snapshot]]
