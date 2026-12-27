---
title: "Braintree Mastercard Excessive Fraud Merchant Program"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-fraud-merchant-program"
raw_files:
  - "braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-fraud-merchant-program-2026-12-26.md"
tags: [braintree, card-brand-monitoring]
---

## Overview

Mastercard reviews merchant accounts monthly by merchant account ID for its global Excessive Fraud Merchant Program (EFM). All criteria must be met to flag an account. Lines 34–45 give global and Australian thresholds for sales count, fraud chargeback amount, fraud ratio and 3D Secure volume. The ratio divides this month’s fraud chargeback count by last month’s sales count.

- If both EFM and the Excessive Chargeback Program flag an account in the same month, only EFM assessments apply (line 23).
- Fines escalate by program month. A granted six-month extension defers assessment. Accrued fines are assessed in full if still flagged at expiry and waived if below thresholds (lines 48–65).
- Exit requires three consecutive months below thresholds. Subsequent flags restart at Month 1 (lines 81–85).

## Related

- Company [[braintree]]
- Topic [[braintree-card-brand-monitoring]]

## Raw Sources

- [[raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-fraud-merchant-program-2026-12-26|December 26, 2026 website snapshot]]
