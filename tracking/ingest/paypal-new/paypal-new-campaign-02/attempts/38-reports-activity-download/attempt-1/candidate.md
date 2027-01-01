---
title: "PayPal developer portal · Activity Download report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/activity-download"
raw_files:
  - "paypal-new/reports/activity-download-2026-12-26.md"
  - "paypal-new/reports/activity-download-2026-07-15.md"
tags: [paypal, reports]
---

## Overview

Merchants can use the reporting portal to export account-level transaction history for analysis, reconciliation or integration with external systems. Each Activity Download report covers up to 12 months within the last seven years. Reports use UTF-8. PDF has predefined fields, while CSV and TAB allow field selection. QuickBooks IIF is limited to US accounts and Quicken QIF to USD (lines 13–26 and 56).

CSV and TAB exports exceeding 50,000 records are split across multiple files in a ZIP archive (lines 35–36).

Lines 58–155 list field definitions, default selections and PDF availability. The position numbering skips 42 (lines 110–111). Lines 157–163 explain which fields users can add or remove.

## Changes since July 15, 2026

The July `Status` row lists `Removed` among general statuses and `Error` under invoice activity (July line 71). December lists `Processed` instead of `Removed` and explicitly says `Error` can occur for both invoice activity and `MassPaymentSent` (`T7201`) transactions (December line 75).

## Related

- Company [[paypal]]
- Topic [[paypal-reports]]

## Raw Sources

- [[raw/paypal-new/reports/activity-download-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/activity-download-2026-07-15|July 15, 2026 comparison snapshot]]
