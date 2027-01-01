---
title: "Braintree Visa fraud monitoring programs"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-fraud-monitoring-programs"
raw_files:
  - "braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-fraud-monitoring-programs-2026-12-26.md"
tags: [braintree, card-brand-monitoring]
---

## Overview

Visa’s Secure Excessive Fraud Program measures monthly reported 3D Secure (3DS) fraud in USD against same-month 3DS sales. Visa may flag a merchant account only if it meets both the fraud amount and ratio thresholds (lines 20–34).

- Early Warning ($50,000 and 0.65%) carries no violation or fine.
- Standard ($75,000 and 0.90%) marks a violation. Months 1–12 carry no fines, but the merchant loses liability shift protections until exit (lines 36–45).

Visa may request a remediation plan (lines 48–58). Exit requires three consecutive months below Standard. After full exit, a new flag starts at Month 1 (line 63).

## Related

- Company [[braintree]]
- Topic [[braintree-card-brand-monitoring]]

## Raw Sources

- [[raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-fraud-monitoring-programs-2026-12-26|December 26, 2026 website snapshot]]
