---
title: "PayPal developer portal · Partner reports · Attempts and Declines reports"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/attempts-declines"
raw_files:
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-12-26.md"
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-07-15.md"
tags: [paypal, partner-reports]
---

## Overview

The partner Attempts and Declines report tracks authorization outcomes and decline reasons. Merchants must have unbranded transactions and use Orders v2 API or JavaScript SDK v5 or later. Legacy integrations and branded-only merchants are excluded (lines 33–34). Fraud decline details, filters and scores require a PayPal fraud protection subscription (lines 120–124).

Subscribe through your PayPal account manager for daily SFTP delivery. PayPal generates the T-1 report by noon in the reporting window’s leading time zone (lines 19–25).

Parse UTF-8 CSV by column name because columns may be added. Files hold up to one million records. Only the first part has the header and only the last has the footer and count (lines 29–42). Sequence numbering starts at `0` per line 56, but the example calls `01` first (line 69).

## Changes since July 15, 2026

December lines 33–34 add merchant eligibility requirements for unbranded transactions and Orders v2 API or JavaScript SDK v5 or later, explicitly excluding legacy integrations and branded-only merchants. July lines 27–36 list file requirements without those eligibility restrictions.

## Related

- Company [[paypal]]
- Topic [[paypal-partner-reports]]

## Raw Sources

- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/attempts-declines-2026-07-15|July 15, 2026 comparison snapshot]]
