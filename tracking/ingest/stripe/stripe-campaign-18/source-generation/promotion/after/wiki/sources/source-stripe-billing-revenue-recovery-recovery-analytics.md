---
title: "Stripe Billing Revenue Recovery Analytics"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/revenue-recovery/recovery-analytics"
raw_files:
  - "stripe-billing-revenue-recovery-recovery-analytics-2026-11-07.md"
tags: [stripe, billing, revenue-recovery, analytics, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-revenue-recovery|Revenue Recovery]] Analytics guide describes Dashboard reports on failure and recovery for recurring subscription payments. The Revenue Recovery overview excludes the first invoice payment after a trial (raw lines 7–11).

## Metrics and recovery lag

**Failed payments** is first-attempt failure volume. **Failure rate** is the percentage of subscription payment volume that fails on the first attempt. **Recovered payments** is the volume recovered through Stripe retries, Stripe emails or other methods. **Recovery rate** is the percentage of subscription payment volume successfully recovered by any means after a failure. The recovery breakdown separates recovered, unrecovered and in-recovery volume. In-recovery volume is still being retried by Stripe. Recovery rates for the current and previous month may temporarily look lower while retries remain outstanding (raw lines 13–29).

## Attribution and drill-down

Recovered volume is grouped under Stripe retries, Stripe emails or other recovery methods, including charge attempts through the API or Dashboard. The decline chart ranks five codes by failed payment volume. The Top customers in recovery table shows failure amount and subscriber tenure for customers whose recently failed payments Stripe is still attempting (raw lines 31–43).

## Related Pages

- [[stripe-billing-revenue-recovery]] — Recovery workflows and analytics.
- [[source-stripe-billing-revenue-recovery-smart-retries]] — Smart Retries configuration.
- [[source-stripe-billing-revenue-recovery-customer-emails]] — Customer email workflows.
- [[stripe-billing-analytics]] — General Billing metrics.

## Raw Sources

- [[raw/stripe-billing-revenue-recovery-recovery-analytics-2026-11-07|Stripe guide captured November 7, 2026]]
