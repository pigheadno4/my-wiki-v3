---
title: "Braintree Visa Acquirer Monitoring Program"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-dispute-monitoring-program"
raw_files:
  - "braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-dispute-monitoring-program-2026-12-26.md"
tags: [braintree, card-brand-monitoring]
---

## Overview

Visa consolidated dispute and fraud monitoring into VAMP on April 1, 2025. Despite its legacy title, the guide covers acquirer portfolios and individual merchants (lines 6–23).

- Excessive enumeration (carding) independently qualifies merchants for monitoring at over 2,000 bps and at least 300,000 transactions (lines 21–23, 32).
- For excessive VAMP figures, lines 26–29 list 1,500 and 1.50% without specifying BID status. The FAQ gives a monthly minimum of 1,500 and 2.20% for an unflagged acquirer BID. CEMEA merchants also need at least $75,000 in VAMP volume (line 69).
- With a flagged BID and a 0.50% merchant ratio, possible fines reference at least five chargebacks, while possible notification references a VAMP Count of at least five (lines 20, 61, 69).

Lines 32 and 45 contain malformed `or-` and `+ +` separators. See lines 73–81 for exclusions, fines, TC-40 access via SFTP and TC-15 unavailability at capture.

## Related

- Company [[braintree]]
- Topic [[braintree-card-brand-monitoring]]

## Raw Sources

- [[raw/braintree/articles/risk-and-security/card-brand-monitoring-programs/visa-programs/visa-dispute-monitoring-program-2026-12-26|December 26, 2026 website snapshot]]
