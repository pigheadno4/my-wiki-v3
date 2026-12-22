---
title: "Stripe — Revenue Recognition with multiple currencies"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/methodology/multi-currency"
raw_files:
  - "stripe-revenue-recognition-methodology-multi-currency-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide explained how Revenue Recognition handled presentment and settlement currencies, selected exchange rates for journal entries, recorded foreign exchange gains and losses, and translated transactions into an optional functional currency.

## Key takeaways and detail locators

- Customers paid in the presentment currency. When it matched a supported settlement currency, Revenue Recognition recorded entries directly in that currency. Otherwise, transactions automatically converted to the account’s default settlement currency. (L9–16)
- Payments and paid invoices used the actual exchange rate reflected on the balance transaction. One-time payments and invoices paid immediately at finalization had no FX exposure from the payment itself. For invoices paid later, activity booked before payment used the estimated rate at finalization, with any difference from the actual rate recorded in `FxLoss`. (L18–26)
- In the USD settlement example, a 30 EUR invoice finalized on January 1 at 1.20 USD per EUR and was paid on February 1 at 1.10. January recorded `AccountsReceivables` +36 USD and `Revenue` +36 USD. February recorded `AccountsReceivables` −36 USD, `Cash` +33 USD and `FxLoss` +3 USD, a loss. (L28–40)
- A later refund could create FX exposure even for a one-time payment. With the same dates, rates and USD settlement, the customer paid 30 EUR on January 1 and received a 30 EUR refund on February 1. January recorded `Revenue` and `Cash` at +36 USD each. The February table showed `Cash` −36 USD, `Refunds` +33 USD and `FxLoss` −3 USD, a gain. (L42–58)
- When enabled, functional currency translation applied to transactions occurring on or after the selected start date, including those settled in another currency. In the example, a business settling in both EUR and USD chose USD as its functional currency. The 30 EUR invoice billed January 1 at 1.20 and paid February 1 at 1.10 produced the same USD journal entries as the delayed-payment example, including `FxLoss` +3 USD. (L60–75)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-methodology-multi-currency-2026-11-07|revenue-recognition/methodology/multi-currency · 2026-11-07]]
