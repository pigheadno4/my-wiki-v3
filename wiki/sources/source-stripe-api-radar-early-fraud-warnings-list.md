---
title: "Stripe — List Radar Early Fraud Warnings"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/radar/early_fraud_warnings/list"
raw_files:
  - "stripe-api-radar-early-fraud-warnings-list-2026-11-07.md"
tags: [stripe, api-v1, radar, early-fraud-warnings, disputes]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/radar/early_fraud_warnings` lists Early Fraud Warnings. Use `charge` to select warnings for one Charge or `payment_intent` to select warnings for Charges created by that PaymentIntent. The `created` filter selects the date interval (lines 11–16 and 39–54).

## Pagination and example

Use `starting_after` and `ending_before` to page through the `data` array. `limit` ranges from 1 to 100 and defaults to 10. The array is empty when no warnings remain. The `2026-10-28.endive` example shows a non-live `radar.early_fraud_warning` with a Charge ID and `actionable: true`. See the object reference for the meaning of that flag (lines 11–37 and 47–61).

## Related Pages

- [[disputes#Pre-Dispute Phase|Early Fraud Warnings in Stripe’s dispute lifecycle]].
- [[source-stripe-disputes-how-disputes-work#Early Fraud Warning object API|Early Fraud Warning object]].
- [[source-stripe-disputes-api]] — separate formal Disputes API.

## Raw Sources

- [[raw/stripe-api-radar-early-fraud-warnings-list-2026-11-07|List all early fraud warnings, captured 2026-11-07]]
