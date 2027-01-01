---
title: "PayPal developer portal · Monthly and custom statements"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/monthly-custom-statements"
raw_files:
  - "paypal-new/reports/monthly-custom-statements-2026-12-26.md"
  - "paypal-new/reports/monthly-custom-statements-2026-07-15.md"
tags: [paypal, reports]
---

## Overview

Merchants with reporting portal access can reconcile PayPal balances, debits and credits against internal records. The guide excludes pending activity and says only balance-affecting transactions qualify, yet lists `Other – Non-Balance Impacting` (lines 13–15, 139).

- Monthly statements are available after the 2nd. Custom periods can span the past three years. Portal history covers up to two years of monthly statements and 12 custom statements (lines 28–48).
- PDFs omit transaction detail above 10,000 transactions except monthly statements for merchants in AU, DE, ES, FR, GB and IT (lines 150–152). CSV files split above 150,000 records into a ZIP with headers only in the first file (line 188).
- The US-only seller cryptocurrency summary gives informational dollar estimates at the displayed exchange-rate time (lines 108–121). The monthly Interchange++ specification describes `Total fees gross billed` as a net disbursed amount (lines 211–229).

## Changes since July 15, 2026

July moves directly from balance to activity summaries (July lines 85–98) and from CSV fields to related resources (July lines 182–186). December adds the US seller cryptocurrency summary (December lines 108–121) and monthly Interchange++ gross billed fee summary, specification and currency details (December lines 211–237).

## Related

- Company [[paypal]]
- Topic [[paypal-reports]]

## Raw Sources

- [[raw/paypal-new/reports/monthly-custom-statements-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/monthly-custom-statements-2026-07-15|July 15, 2026 comparison snapshot]]
