---
title: "Stripe — Payment methods analytics"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/analytics/payment-methods"
raw_files:
  - "stripe-payments-analytics-payment-methods-2026-11-07.md"
tags: [stripe, payments-analytics]
---

## Overview

The November 7, 2026 Dashboard guide explains how to compare customer use of alternative payment methods with cards. It covers reporting filters, Connect account visibility, CSV exports, accepted payment counts and volume, average order value, and payment method share.

## Key takeaways and detail locators

- **Configure your data set → Specify payment method** — Filters apply to all metrics, charts, and tables. The page displays one method at a time and defaults to the method with the highest payment volume over the last four weeks. Only methods with previous payment activity appear in the selector. Settings lists configured methods.
- **Specify the currency** — Without a currency filter, the Dashboard converts payments to the default settlement currency. Selecting a currency restricts the data to payments made in that currency.
- **Specify Connect** — Connect platforms can include or exclude direct charge activity aggregated across connected accounts. Platforms must enable Platform controls to see Standard account data.
- **Download data** — Each chart offers a CSV download that reflects the selected filters and defaults to the settlement currency. Users can select a different currency.
- **Key metrics** — For the selected method and period, the Dashboard reports accepted payment count and volume. The November 2026 guide excludes failed, pending, and blocked payments from these metrics.
- **Average order value** — Divide total revenue for a period by the number of accepted payments in that period. The guide describes potential spending patterns, without establishing that a payment method causes higher spending.
- **Payment method share** — Share of payments divides the selected method’s accepted payment count by the total accepted payment count for the same period. Share of volume divides the method’s accepted payment volume by total accepted payment volume for that period.
- **Payment methods analytics** — The guide directs readers to Acceptance analytics for card-specific analysis.

## Related

- [[stripe]]
- [[stripe-payments-analytics]]

## Raw Sources

- [[raw/stripe-payments-analytics-payment-methods-2026-11-07|payments/analytics/payment-methods · 2026-11-07]]
