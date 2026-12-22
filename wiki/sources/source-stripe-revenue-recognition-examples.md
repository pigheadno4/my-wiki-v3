---
title: "Stripe — Revenue Recognition examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples"
raw_files:
  - "stripe-revenue-recognition-examples-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide introduced common accrual accounting examples and explained the amortization granularity assumed across them.

## Key takeaways and detail locators

- Unless an example stated otherwise, it recognized revenue in whole-day increments, matching the documented default amortization setting. Users could change that setting to recognize revenue by the second or by the month. These increments describe how revenue was allocated over time, not the precision of transaction timestamps. (L11)
- The guide linked to examples covering contra, credit notes, exclusion, FX and currency, subscriptions, tax and other cases. (L13–21)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and examples overview describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-2026-11-07|revenue-recognition/examples · 2026-11-07]]
