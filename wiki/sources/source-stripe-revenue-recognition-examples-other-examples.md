---
title: "Stripe — Revenue Recognition examples for external payments, refunds and fees"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/other-examples"
raw_files:
  - "stripe-revenue-recognition-examples-other-examples-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Revenue Recognition guide illustrated how invoices paid outside Stripe, subsequent refunds and Stripe processing fees affected accounting entries. Unless otherwise stated, the examples used the default whole-day recognition increments. The guide also described second and month settings (L9).

## Key takeaways and detail locators

- Both external payment examples assumed a 31 USD monthly subscription starting January 1 at 00:00:00 UTC, with the invoice finalized that day. Manually marking it paid outside Stripe increased ExternalAsset without changing Cash. The guide linked to Data Import for consolidating third-party transactions (L13–19, L34–36).
- When the invoice was marked paid on February 5, January showed AccountsReceivable +31.00 and Revenue +31.00 USD. February showed AccountsReceivable -31.00 and ExternalAsset +31.00 USD (L17–26).
- In the refund example, the invoice was marked paid on January 5. January showed AccountsReceivable +31.00 and -31.00, Revenue +31.00 and ExternalAsset +31.00 USD. The February 10 full refund produced ExternalAsset -31.00 and ExternalAssetRefunds +31.00 USD. The latter was contra revenue offsetting previously recognized revenue (L30–44).
- The guide dated the start of Stripe fee booking to March 1, 2025. Fees were booked to the Fees account on a cash basis. Showing earlier periods required a support ticket (L48–52).
- The guide linked to instructions for reconciling fees with the Balance change from activity report. Stripe omitted fees for charges paid before March to avoid displaying partial fees. This could cause discrepancies when those fees were associated with charges in later periods, including disputes (L50).
- The fee example specified no year. A three-month subscription started January 1 at 00:00:00 UTC. The invoice finalized and the customer paid 90 USD with a 0.02 USD processing fee. The illustrative summary after March showed January Cash +89.98 and Fees +0.02 USD. From January through March, Revenue was +31.00, +28.00 and +31.00 USD, while DeferredRevenue was +59.00, -28.00 and -31.00 USD (L54–68).

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-other-examples-2026-11-07|revenue-recognition/examples/other-examples · 2026-11-07]]
