---
title: "Stripe Billing Retention Performance"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/retention/performance"
raw_files:
  - "stripe-billing-retention-performance-2026-11-07.md"
tags: [stripe, billing, retention, churn, analytics]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] [[stripe-billing-retention|Retention]] Performance guide covers cancellations customers complete through the Customer Portal. The voluntary churn view excludes failed-payment churn and cancellations through other channels. The guide routes broader churn to Billing Overview (raw lines 9–13).

## Voluntary churn and cancellation feedback

Voluntary churn rate divides qualifying cancellations by subscriptions active at the start of the period plus those activated during it. Metric settings control active status and cancellation timing. A product or price filter counts matching subscription items individually in both numerator and denominator. Lost MRR is USD lost during each period, with item-level attribution on filtering (raw lines 15–27).

Unfiltered cancellation reasons count each completed cancellation once. Product and price breakdowns can count a multi-item subscription in more than one result and use current items, so their totals can exceed the overall count. Filtered percentages use matching cancellations as the denominator. Archived products and prices remain available for historical breakdown (raw lines 29–37).

Cancellation Comments uses AI to group free-text feedback. The chart is live-mode only and always covers the previous 90 days. **View all** offers a separate set of time ranges, and the comments view has no product or price filter (raw lines 39–43).

- [[source-stripe-api-customer-portal-configurations-object#September 2026 Endive portal cancellation feedback options]] — 2026-09-30.endive reference. Dated cancellation feedback options and separate SDK scope.

## Save rate, Saved MRR and funnel

Save rate counts each subscription's first decision once. The chart tracks attempts where an offer was configured and the customer accepted or canceled, and counts acceptance as a save if the subscription survives seven days. Visits that end without acceptance or cancellation fall outside the rate. A save appears provisionally on acceptance and can reverse within seven days. An earlier cancellation still determines the first decision after reactivation (raw lines 49–57).

Saved MRR is the USD monthly recurring revenue for qualifying saves within the selected date range. Stripe recognizes the value once a save is confirmed, without waiting for the subscription’s next invoice. **Configure metrics** controls when a subscription begins or stops contributing and how discounts affect the amount. It carries forward within that range and can decrease after downgrades, cancellations or provisional reversals. Saves before the date range contribute zero to that view (raw lines 59–68).

The retention funnel counts visits, including visits with no offer at the first step. It shows cancellation attempts, offer views, accepts and subscriptions still active after seven days. Repeated visits can diverge from the save rate's one-decision-per-subscription count (raw lines 70–78).

## Related Pages

- [[stripe-billing-retention]] — Retention rule setup and performance.
- [[source-stripe-billing-retention-rules]] — Offer eligibility and rule ordering.
- [[stripe-billing-analytics#Key metrics]] — General Billing metric definitions.
- [[source-stripe-billing-analytics]] — Billing Analytics Dashboard guide.

## Raw Sources

- [[raw/stripe-billing-retention-performance-2026-11-07|Stripe guide captured November 7, 2026]]
