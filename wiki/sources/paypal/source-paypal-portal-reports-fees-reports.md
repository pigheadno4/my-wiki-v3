---
title: "PayPal developer portal · Fees report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/fees-reports"
raw_files:
  - "paypal-new/reports/fees-reports-2026-12-26.md"
  - "paypal-new/reports/fees-reports-2026-07-15.md"
tags: [paypal, reports]
---

## Overview

Only merchants using IC++ card pricing can access this UTF-8 CSV through the PayPal merchant portal or SFTP. It breaks down interchange, scheme and PayPal fees by transaction. The guide specifies creation on the sixth of each month alongside daily availability by noon in the reporting window’s leading time zone (lines 13–18, 27–30).

Group records by merchant account ID. Use the monthly statement for complete scheme fee totals because the report omits some monthly charges (lines 42–51).

**Parsing warning.** The specification assigns RH to headers and RD to details, but the field tables reverse them. Date types use hyphens while descriptions use slashes (lines 57–59, 73, 76, 84, 99).

## Changes since July 15, 2026

The July detail table ends at position 34 (July lines 113–115). December documents six additional optional fields covering network plans, debit regulation, authentication, tokenization and Visa Small Business funding (December lines 118–123) and changes the sample CSV link (July line 19, December line 23).

## Related

- Company [[paypal]]
- Topic [[paypal-reports]]

## Raw Sources

- [[raw/paypal-new/reports/fees-reports-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/fees-reports-2026-07-15|July 15, 2026 comparison snapshot]]
