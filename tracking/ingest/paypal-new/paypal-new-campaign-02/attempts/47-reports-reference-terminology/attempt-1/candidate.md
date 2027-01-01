---
title: "PayPal developer portal · Reporting terminology"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/reference/terminology"
raw_files:
  - "paypal-new/reports/reference/terminology-2026-12-26.md"
  - "paypal-new/reports/reference/terminology-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

PayPal defines accounting record types and subtypes for interpreting report transactions (lines 15–149). The payment method and payment instrument tables list different subtypes. For example, only the instrument table lists Discover credit cards under network tokens (lines 166 and 177). PayPal marks giropay and Sofort as legacy and says support ended July 1, 2024 and April 19, 2024, respectively (lines 179–183).

For individual merchant accounts, daily and custom-range report filenames use the merchant’s time zone for date cadence. File numbers and totals each range from 1 to 999. The pattern omits the optional UTC offset listed as `Window`. The total-length row gives conflicting maxima of 185 and 200 characters (lines 185–207).

## Changes since July 15, 2026

July lines 41–57 list payment instrument types and subtypes. December lines 151–179 add a separate payment method table, including PayPal Pay Later, before the retained instrument table, while the conflicting filename limits remain in July line 84 and December line 206.

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/reference/terminology-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/reference/terminology-2026-07-15|July 15, 2026 comparison snapshot]]
