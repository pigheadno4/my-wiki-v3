---
title: "PayPal developer portal · Transaction event code (T-code) reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/reference/t-codes"
raw_files:
  - "paypal-new/reports/reference/t-codes-2026-12-26.md"
  - "paypal-new/reports/reference/t-codes-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

PayPal assigns each transaction event a five-character T-code to classify money movement across reports. The two-digit accounting event group after `T` suffices for reconciliation and report parsing. The final two digits identify the event type. Where both directions apply, `CR` and `DR` depend on whose payment activity the report describes (lines 15–30).

For Duty Clear, `T2124` debits the merchant balance and holds the amount pending shipment confirmation. `T2125` credits the hold back to the merchant balance (lines 248–249). The separate `T0121` fee debits the merchant balance to prepay customs after shipment confirmation (line 163).

PayPal warns that the reference may change (lines 32–34).

## Changes since July 15, 2026

The July fee and release tables end at `T0118` and `T2123` respectively (July lines 132–156 and 215–240). December adds the Duty Clear fee `T0121`, hold `T2124` and hold release `T2125` (December lines 163 and 248–249).

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/reference/t-codes-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/reference/t-codes-2026-07-15|July 15, 2026 comparison snapshot]]
