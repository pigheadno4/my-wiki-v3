---
title: "Stripe — Revenue Recognition exclusion examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/exclusion"
raw_files:
  - "stripe-revenue-recognition-examples-exclusion-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Revenue Recognition guide illustrated how excluding transactions affected revenue, cash and journal entries depending on payment status, funding source and whether the accounting period was open or closed.

## Key takeaways and detail locators

- The examples assumed whole-day recognition by default unless otherwise stated. The guide also described configurable recognition by the second or month. (L9)
- For cash payments, Stripe offset recognized revenue through the Exclusion account without reversing cash received. For payments funded by customer credit, Stripe debited Customer balance and credited Customer balance adjustments. Excluding already-paid transactions in a closed accounting period incurred corrections. (L13–19)
- The paid example assumed a one-time 10 USD payment on January 5, 2025 at 09:00 UTC, immediate recognition by default and exclusion on February 5. January could be open or closed. The illustrative summary showed January Cash +10.00 USD and Revenue +10.00 USD, followed by February Revenue −10.00 USD and Exclusion +10.00 USD. Net revenue fell to zero while cash remained at 10 USD. (L23–42)
- The unpaid example assumed a 31 USD subscription covering January 1–31, 2025, a finalized but unpaid invoice and exclusion on February 1 while January remained open. Stripe removed the invoice activity and generated no journal entries for finalization or exclusion. Cash and Customer balance were uninvolved. (L46–54)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-exclusion-2026-11-07|revenue-recognition/examples/exclusion · 2026-11-07]]
