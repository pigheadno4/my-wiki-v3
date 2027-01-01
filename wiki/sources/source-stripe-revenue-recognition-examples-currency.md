---
title: "Stripe — Revenue Recognition FX and currency examples"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/examples/currency"
raw_files:
  - "stripe-revenue-recognition-examples-currency-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 Revenue Recognition guide illustrated how exchange rates at invoice finalization, payment and refund affected monthly accounting entries. It also showed how an account with multiple settlement currencies recorded revenue and cash separately by currency.

## Key takeaways and detail locators

- Unless otherwise stated, the examples used the default whole-day recognition increments. The guide also described configurable recognition by the second or by the month. All dated events in these examples occurred at 00:00:00 UTC. (L9, L15, L30–31, L49–51, L74–76)
- With USD settlement, a 30 EUR invoice finalized and paid immediately on January 1 at 1.20 USD per EUR produced January Revenue +36.00 USD and Cash +36.00 USD, with no FX gain or loss. (L13–24)
- With USD settlement, a 30 EUR invoice finalized on January 1 at 1.20 USD per EUR and paid on February 1 at 1.10 produced January AccountsReceivable +36.00 and Revenue +36.00. February entries were AccountsReceivable -36.00, Cash +33.00 and FxLoss +3.00, all in USD. (L28–43)
- In the USD settlement refund example, the 30 EUR invoice finalized on January 1 and was paid on February 1, both at 1.20 USD per EUR. January entries were AccountsReceivable +36.00 and Revenue +36.00. February entries were AccountsReceivable -36.00 and Cash +36.00. The full March 1 refund at 1.30 produced Refunds +36.00, Cash -39.00 and FxLoss +3.00, all in USD. A dispute used the disputes account in place of the refunds account. (L47–67)
- With USD as the default settlement currency and EUR also supported, two separate customers’ invoices finalized and were paid immediately on January 1. The 400 NOK invoice converted at 0.10 USD per NOK, while the 30 EUR invoice settled without conversion. January Revenue and Cash each recorded +40.00 USD and +30.00 EUR separately. (L71–85)

> [!warning] Contradiction
> **Default timing.** The November 7, 2026 [[source-stripe-revenue-recognition-get-started|setup guide]] describes recognition by the second as the default for simple Stripe Billing subscriptions. The [[source-stripe-revenue-recognition-revenue-settings|settings guide]] and [[source-stripe-revenue-recognition-examples|examples overview]] describe daily amortization as the default. The guides do not explain whether the difference is specific to those subscriptions.

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-examples-currency-2026-11-07|revenue-recognition/examples/currency · 2026-11-07]]
