---
title: "Braintree Mastercard Excessive Chargeback Program"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program"
raw_files:
  - "braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program-2026-12-26.md"
tags: [braintree, card-brand-monitoring]
---

## Overview

Mastercard’s global Excessive Chargeback Program (ECP) reviews each merchant account monthly by merchant account ID. Both chargeback count and ratio must meet or exceed the applicable threshold. The ratio divides chargebacks received this month by sales processed last month. Lines 47–52 list Excessive Chargeback Merchant (ECM) and High Excessive Chargeback Merchant (HECM) thresholds. Exit requires three consecutive months below ECM thresholds (line 92).

If Mastercard identifies a merchant as non-compliant under both ECP and the Excessive Fraud Merchant Program in the same month, only fraud program assessments apply (line 23). A granted six-month extension defers fines. At expiry, Mastercard assesses no fines if below ECM thresholds and all accrued fines if flagged over the thresholds (lines 55–74).

## Related

- Company [[braintree]]
- Topic [[braintree-card-brand-monitoring]]

## Raw Sources

- [[raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/mastercard-programs/excessive-chargeback-program-2026-12-26|December 26, 2026 website snapshot]]
