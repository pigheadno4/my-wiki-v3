---
title: "PayPal developer portal · Partner reports · Marketplace Case Reconciliation report"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation"
raw_files:
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-12-26.md"
  - "paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-07-15.md"
tags: [paypal, partner-reports]
---

## Overview

The Marketplace Case Reconciliation (MCR) report covers PayPal-initiated reversals, chargebacks, disputes and dispute claims opened or closed on the platform during the reporting period (line 13). Partners must be approved. PayPal documents availability for partners who onboard sellers before payment. PayPal places all cases in one CSV file on SFTP daily by 9:00 AM in the reporting window’s leading time zone. Amounts are in cents (multiplied by 100). Use column names because PayPal may add columns (lines 34–46).

The single-account filename includes a sequence number even for one file (lines 19–34). The guide lists `CH` but omits its column header section (lines 48–123). `FINAL_CASE_OUTCOME` stays blank for unresolved disputes or chargebacks (line 105).

## Changes since July 15, 2026

December lines 95, 101 and 106–107 describe both transaction IDs in terms of parent transactions and add `PROCESSOR_REASON_CODE` and `BUYER_NOTES` to the field table compared with July lines 91, 97 and 101–103. Partner approval, seller onboarding before payment, delivery timing and amount scaling remain unchanged in July lines 38–42 and December lines 42–46.

## Related

- Company [[paypal]]
- Topic [[paypal-partner-reports]]

## Raw Sources

- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/reports/partner-merchant-reconciliation/marketplace-case-reconciliation-2026-07-15|July 15, 2026 comparison snapshot]]
