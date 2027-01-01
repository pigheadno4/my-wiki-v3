---
title: "Capture | Adyen Docs"
type: source
date_ingested: 2026-10-10
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/capture"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/capture/2026-12-27.md"
  - "adyen/docs/online-payments/capture/2026-09-15.md"
tags: [adyen, online-payments, capture, authorization, webhooks]
---

## Overview

Adyen’s online payments guide distinguishes payment-method capture flow from capture timing. Direct capture (SALE) happens immediately at authorization regardless of timing settings. Separate capture (AUTH) defaults to immediate automatic capture and permits delayed or manual capture. Timing changes cannot switch flows. The exceptions to the restriction on switching flows are PayPal, which defaults to direct capture, and SEPA payments in Adobe Commerce (2026-12-27, lines 21–23, 39–50, 59–77).

## Key takeaways

For AUTH, merchants can override account timing per payment in /sessions or /payments using captureDelayHours or the string "true" in additionalData.manualCapture. Customer Area offers immediate capture, a delay of 1–7 days or Manual. Automatic capture normally produces no separate CAPTURE webhook. Delayed automatic capture notifications require additional webhook settings (lines 81–115, 137–143, 173–209).

When manual capture is enabled for an AUTH payment, the merchant sends a capture request after authorization using the authorization’s PSP reference, merchant account and matching-currency amount. Where supported, a single partial capture cancels the remainder. Multiple partial captures retain it and require Support enablement (lines 52–57, 177–182, 996–1011).

A received response acknowledges asynchronous processing. CAPTURE reports request validity. Even after successful submission, CAPTURE_FAILED can report rejection days later. Never disclose refusal details to shoppers (lines 1306–1351, 1428–1453).

> [!info] Documentation changes
> On 2026-09-15, lines 19–21, 37–48, 59 and 164 limited separate capture to supported methods and described per-payment timing overrides. The sale-transaction failure example already identified a method without separate capture (line 898). On 2026-12-27, lines 21–23 retain the opening explanation, while lines 39 and 59–77 explicitly distinguish SALE from AUTH. The earlier summary’s override rule applies only to AUTH. SALE remains immediate even with manual or delayed timing. PayPal and SEPA payments in Adobe Commerce are exceptions to the restriction on switching flows. Changing timing itself never switches flows. December also groups manual capture enablement examples by SDK version and expands capture request construction (2026-09-15, lines 191–559, 598–786 versus 2026-12-27, lines 213–992, 1031–1304). Both guides require merchants using manual capture to send the capture request after authorization. Partial-capture rules, asynchronous acknowledgment and the possibility of later rejection remain unchanged (2026-09-15, lines 54–55, 155–160, 563–577, 788–833, 912–935 versus 2026-12-27, lines 56–57, 177–182, 996–1010, 1306–1351, 1430–1453). The captures establish clearer guidance without establishing when payment-method behavior changed.

## Related

- [[adyen]] · [[adyen-payment-capture]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen documentation page explains how an authorized online payment is captured. Immediate automatic capture is the default; for payment methods that support separate capture, merchants can configure delayed automatic capture or send a manual capture request after authorization.

### Key takeaways · 2026-09-15

- Separate capture is payment-method dependent. An individual payment's API capture setting overrides the merchant-account setting in Customer Area.
- A manual capture uses the authorization's `pspReference` as `paymentPspReference` in `POST /payments/{paymentPspReference}/captures`. The request identifies the merchant account and capture amount; the currency must match the authorized payment, and a partial amount must not exceed it.
- A single partial capture automatically cancels the unclaimed amount. Multiple partial captures retain the remaining balance but are disabled by default and require Adyen Support to enable them.
- A manual capture response with `status: received` acknowledges asynchronous processing rather than a completed transfer. The `CAPTURE` webhook reports whether the request was valid and submitted onward; a later `CAPTURE_FAILED` webhook can still report a rare scheme or issuer rejection.
- Capture refusal details can vary by payment method and region. Adyen warns merchants not to expose those refusal details to shoppers.

### Detail locators · 2026-09-15

- `Requirements` — roles, webhook event codes, payment-method limits, and multiple-partial-capture enablement.
- `Types of capture` — immediate, delayed automatic, manual, single partial, and multiple partial behavior.
- `Delayed automatic capture` — Customer Area and per-payment configuration, including precedence and webhook settings.
- `Manual capture` > `Capture a payment` — authorization reference, endpoint, required amount and merchant fields, response identifiers, and asynchronous status.
- `Webhooks for captures` — `CAPTURE` validity result, unsuccessful-request reasons, later `CAPTURE_FAILED` events, refusal fields, and test-environment guidance.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-payment-capture]]

## Raw Sources

- [[raw/adyen/docs/online-payments/capture/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/capture/2026-09-15|2026-09-15 snapshot — Adyen Capture documentation]]
