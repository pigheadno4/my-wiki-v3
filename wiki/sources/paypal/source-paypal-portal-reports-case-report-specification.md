---
title: "PayPal developer portal · Case Report specification"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/reports/case-report-specification"
raw_files:
  - "paypal-new/reports/case-report-specification-2026-12-26.md"
  - "paypal-new/reports/case-report-specification-2026-07-15.md"
tags: [paypal, reconciliation]
---

## Overview

The daily Case Report (formerly DDR) helps high-volume merchants track new disputes, claim status changes over the preceding period (typically 24 hours) and still-open claims from the last two years. It does not provide a complete claims history. Merchants handle filtering and sorting (lines 13–31, 55).

- PayPal lists SFTP account creation as a prerequisite. Third parties need explicit read access through an account manager. Website and SFTP copies remain available for 45 days after delivery (lines 23, 66–73, 121).
- Merchants can request two concurrent versions for testing, including nonconsecutive versions (lines 125–127).
- **Conflicting file limits.** Line 155 specifies 150,000 records per file, while the version 8.1 history says 1 million (line 352). The captured sample combines several records on line 339.

## Changes since July 15, 2026

July line 121 described multiple-version support as future work. December line 125 describes it in the present tense, but both captures already describe concurrent testing of two versions (July line 123, December line 127), so the wording change establishes no launch date.

## Related

- Company [[paypal]]
- Topic [[paypal-reconciliation]]

## Raw Sources

- [[raw/paypal-new/reports/case-report-specification-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/reports/case-report-specification-2026-07-15|July 15, 2026 comparison snapshot]]
