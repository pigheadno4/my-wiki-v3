---
title: "PayPal developer portal · Merchant reports · Attempts and Declines report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/attempts-declines"
raw_files:
  - "paypal-new/reports/attempts-declines-2026-12-26.md"
  - "paypal-new/reports/attempts-declines-2026-07-15.md"
tags: [paypal, reports]
---

## Overview

The Attempts and Declines report shows one row per authorization attempt, including successful authorizations and decline reasons. Only merchants using the Orders v2 API or JavaScript SDK v5 or later qualify. Legacy integrations are excluded. Fraud decline details, filters and risk scores require a PayPal fraud protection subscription (lines 77–102).

PayPal generates the previous day’s UTF-8 CSV report before noon in the reporting window’s leading time zone. Retrieve it from `/ppreports/outgoing` on SFTP. Read columns by header name for backward compatibility (lines 23–37).

Files hold up to one million records each. Only the first has the report header and only the last has the footer and count, yet `Total Records` is defined per file and appears only with transaction details (lines 27–30 and 117–126).

## Changes since July 15, 2026

December line 23 adds the Orders v2 API or JavaScript SDK v5 or later eligibility restriction and explicitly excludes legacy integrations. July lines 15–27 listed report prerequisites without an integration version restriction.

## Related

- Company [[paypal]]
- Topic [[paypal-reports]]

## Raw Sources

- [[raw/paypal-new/reports/attempts-declines-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/attempts-declines-2026-07-15|July 15, 2026 comparison snapshot]]
