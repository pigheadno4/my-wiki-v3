---
title: "Adyen Checkout API POST /payments/{paymentPspReference}/captures"
type: source
date_ingested: 2026-11-02
original_format: webpage
canonical_url: "https://docs.adyen.com/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/captures"
date_updated: 2026-12-28
raw_files:
  - "adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/captures/2026-12-27.md"
  - "adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/captures/2026-11-02.md"
tags: [adyen, checkout-api, capture, online-payments]
---

## Overview

The 2026-12-27 Checkout API reference lists POST /payments/{paymentPspReference}/captures on the v72 TEST server. A merchant can request full or partial capture of an authorised payment. Adyen acknowledges the request with HTTP 201 and reports its outcome asynchronously through a CAPTURE webhook (lines 5–16, 273–281, 309–325).

## Key takeaways

The path identifies the original payment. Required body fields are merchantAccount and amount, with matching authorisation currency and an integer minor-unit value no greater than the authorised amount. Optional Idempotency-Key allows 64 characters and capture reference allows 80 (lines 20–37, 153–158).

Unclaimed funds are cancelled after partial capture by default unless the account has multiple partial captures enabled and the method supports them. Most methods default to automatic capture. Requests are unnecessary for automatically captured payments and do not double charge them (lines 9–11).

Enhanced scheme data may be required for processing. The airline object is marked optional, but passengerName is required within it. Car rental and healthcare have their own required nested fields (lines 60–125). Platform splits, chargebacks and sub-merchant details have conditional requirements (lines 154–185). The optional lineItems descriptions concern partial refunds and establish no partial-capture requirement (lines 126, 282).

The 201 status is received. Its pspReference identifies the capture request. HTTP error schemas appear at lines 347–414.

> [!warning] Contradiction
> Conflict between the documented limits on 2026-11-02 and 2026-12-27 concerns request fields under enhancedSchemeData. The following line numbers apply to both dates. Airline passengerName previously had a 20-character maximum and general truncation beyond 20. December specifies a 49-character maximum, truncation to 20 for Visa clearing and an allowed character set (line 71). The November wiki's blanket description of enhancedSchemeData as optional understated the processing qualification. Both captures mark enhancedSchemeData and airline optional but say they may be required for processing, and both require passengerName within airline (lines 60–61, 71). Neither establishes a general exemption for eligible merchants.
>
> December adds airline character and format rules, including an alphanumeric format alongside the retained two-letter description of designatorCode (lines 65–68). Car rental adds a trailing-space prohibition for the service phone, minimum lengths for the agreement number and class ID, minimum values of 1 for days and rate, and a 1–40 character renter name (lines 76, 80–85). Healthcare adds a minimum total of 1, a floor equal to the sum of positive component amounts and a ceiling at the payment amount (line 92). Level 2/3 adds postal-code restrictions (line 101). Lodging adds phone and renter-name limits, a 100-room maximum and nonnegative charge and tax constraints (lines 106–117). Temporary services reduces the hourly-rate maximum from 10,000,000,000 to 9,999,999, adds a minimum of 1, sets hours worked to 1–99,999 and adds three 40-character limits (lines 119–124).
>
> The operation, TEST version, capture defaults and exceptions, required-field markers, platform choices, response schemas and examples remain unchanged (both dates, lines 5–64, 65–125, 126–573). The November wiki's reciprocal wording could suggest that received arrives asynchronously. Both captures place received in the immediate 201 response and the outcome in the asynchronous CAPTURE webhook (lines 7, 273–281, 315–325, 416–433). The revisions establish documented constraints without establishing when enforcement changed or how live requests behave.

## Related

- [[adyen]] · [[adyen-payment-capture]]

## Historical snapshot · 2026-11-02

The following summary and its line numbers refer to the 2026-11-02 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-11-02

The 2026-11-02 snapshot of the Checkout API `latest` reference documents `POST /payments/{paymentPspReference}/captures` on the listed `https://checkout-test.adyen.com/v72` server. It submits a full or partial capture of an authorised payment and returns a distinct capture-request reference. The path `paymentPspReference` identifies the payment; response `pspReference` identifies the capture request. This TEST v72 snapshot does not establish current or live availability. [[adyen]] [[adyen-payment-capture]]

### Key takeaways · 2026-11-02

- Required inputs are the original payment's `paymentPspReference` path parameter and body `amount` (`currency` and `value`) plus `merchantAccount`. Currency must match authorisation; value is in minor units and cannot exceed the authorised amount. The optional `Idempotency-Key` header is a unique message identifier of at most 64 characters; the page recommends a UUID but does not specify retry semantics. Optional capture `reference` has an 80-character maximum. See raw lines 20–37 and 153–159.
- By default, unclaimed authorisation after a partial capture is cancelled. The exception requires both account enablement for multiple partial captures and a payment method that supports them. Automatic capture is the default for most methods, for which manual capture requests are unnecessary; the page says a request against an automatically captured payment does not double charge. See raw lines 7–13.
- The `201 Success` response has `status: received`, the captured `amount`, `merchantAccount`, original `paymentPspReference`, and capture-request `pspReference`; `reference` is optional. `received` acknowledges this request, while the outcome arrives asynchronously in a `CAPTURE` webhook. It does not prove capture or settlement finality. See raw lines 271–325 and response example at 416–433.

> [!warning] Schema wording in this capture endpoint's optional `lineItems` request and response rows describes "refunded items" and says they are required for certain partial refunds. Those rows refer to refunds despite this page's capture operation. Do not convert that wording into a capture requirement without separate endpoint-specific evidence. See raw lines 126–152 and 282–308.

### Detail locators · 2026-11-02

- Optional `enhancedSchemeData` structures, including conditional nested required fields and per-field limits: raw lines 60–125. Optional `applicationInfo`: lines 38–59.
- Optional `splits` and `platformChargebackLogic`: raw lines 154–166. Split `type` is required within an included split; `account`, `amount`, and `reference` have integration- and type-specific conditions. Balance Platform and Classic Platforms types differ. Their request examples are at lines 201–270; response fields are at 311–344.
- Optional `subMerchants` contains fields whose prose adds registered-payment-facilitator conditions, with required nested address and amount fields when those objects apply: raw lines 167–185; response lines 326–344.
- HTTP error sections: raw lines 347–414 for 400, 401, 403, 422, and 500 with optional error fields; example payloads at lines 512–573. These examples do not establish a capture-specific failure lifecycle.
- Request examples: raw lines 187–270. Response examples: lines 416–510.

### Related · 2026-11-02

- [[adyen-payment-capture]] — capture modes and asynchronous outcome boundary.
- [[source-adyen-docs-online-payments-capture]] — separate capture guide; apply its claims only from its own dated source.
- [[source-adyen-api-explorer-webhooks-latest-post-capture]] — separate `CAPTURE` notification reference.

## Raw Sources

- [[raw/adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/captures/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/api-explorer/Checkout/latest/post/payments/(paymentPspReference)/captures/2026-11-02|Checkout API capture endpoint raw snapshot (2026-11-02)]]
