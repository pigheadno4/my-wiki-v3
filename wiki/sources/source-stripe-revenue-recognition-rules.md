---
title: "Stripe — Revenue Recognition rules"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/rules"
raw_files:
  - "stripe-revenue-recognition-rules-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Stripe Revenue Recognition determined when to recognize revenue by default and how businesses could override those treatments with custom Dashboard rules. It also covered rule priority, report processing, audit history and corrections for closed accounting periods.

## Key takeaways and detail locators

- By default, invoice line item amounts amortized evenly over their service periods. Without a service period, the full amount was recognized when the invoice finalized. Payments outside invoices followed imported service period or fulfillment data. Without either, revenue was recognized immediately upon payment. (L24–27)
- Custom rules could override applicable defaults for products, customers, invoice line items, payments outside invoices and credit notes. (L30–40)
- Only one rule could apply to each transaction during report processing, but a rule could allocate multiple revenue treatments to a single transaction amount. When several rules matched, the highest-ranked rule took priority. Users could change that priority by reordering the list. (L18, L44–51)
- Rules typically applied to reports within 24 hours. A rule became `active` when successfully applied in the latest report and otherwise remained `processing`. (L20)
- Activity logs recorded rule creation, updates, deletions and changes in priority. The Rules page menu’s **View activity** option showed who made changes and when. (L54–58)
- The guide recommended periodically reviewing rule priority and effective periods. If a new rule’s effective period overlapped a closed accounting period, applying it retroactively to transactions in that closed period generated corrections. To avoid those corrections, the guide advised reopening the accounting period before adding the rule. (L66–68)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-rules-2026-11-07|revenue-recognition/rules · 2026-11-07]]
