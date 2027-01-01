---
title: "Stripe — Getting started with Revenue Recognition"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/get-started"
raw_files:
  - "stripe-revenue-recognition-get-started-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described automatic revenue recognition for simple Stripe Billing subscriptions and metered usage, additional setup for third-party recurring billing and product bundles, and Dashboard tools for reporting, testing and accounting rules.

## Key takeaways and detail locators

- Simple Stripe Billing subscriptions required no further setup. Stripe recognized revenue over each invoice line item's service period, by the second by default. Monthly recognition required a support request to join a beta. For a 365 USD annual subscription starting September 1, the illustrative September–December 2026 report showed revenue of +30, +31, +30 and +31 USD and deferred revenue of +335, −31, −30 and −31 USD respectively (L21–34).
- Stripe Billing metered events also required no further recognition setup. At 1 USD per unit, the example debited `UnbilledAccountsReceivable` and credited `Revenue` for 45 USD in March and 55 USD in April. Invoicing depended on configuration. An April 1 invoice finalized for 60 units produced an April reversal debiting `Revenue` and crediting `UnbilledAccountsReceivable` for 60 USD (L36–65).
- Businesses using third-party recurring billing could automate recognition with rules if Stripe remained the payment gateway. The example amortized 10 USD over one month and 120 USD over one year, both starting at payment (L67–80).
- Bundles used separate invoice items with distinct amounts and service periods. Businesses could import alternative recognition dates. The example recognized a 50 USD setup fee and 9 USD monthly service together in January 2026, then 9 USD in each of February and March (L82–109).
- Dashboard reports and charts defaulted to calendar months. Reports could take up to 24 hours to become downloadable. Custom accounting periods such as a 4-5-4 retail calendar had a separate beta support request. The guide listed reports and warned that accounting reports could disagree after import and setup without explaining the mismatch (L111–131).
- A Dashboard sandbox supported test reports. Rules could exclude transactions by customer, product, invoice or payment before going live (L133–139).
- Without Stripe Tax, businesses could set the invoice or line item tax parameter and apply a rule to report the amount under **Tax liability**. The AvaTax example treated 100% of the matching line item as tax (L145–157).
- In the 100 USD Service A example, the rule allocated 10% to passthrough fees and deferred 90% from invoice finalization for amortization over the line item's service period. Advanced controls covered amortization granularity and catch-up revenue treatment (L159–180).

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 setup guide describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-get-started-2026-11-07|revenue-recognition/get-started · 2026-11-07]]
