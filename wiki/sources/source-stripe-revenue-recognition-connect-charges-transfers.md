---
title: "Stripe — Revenue Recognition for separate charges and transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/connect/charges-transfers"
raw_files:
  - "stripe-revenue-recognition-connect-charges-transfers-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Stripe Revenue Recognition accounted for separate charges, transfers and transfer reversals on a Connect platform account.

## Key takeaways and detail locators

- Revenue Recognition treated separate platform charges like other charges and invoices. It did not automatically link charges to transfers because they might have no direct connection. It booked separate transfers as contra revenue and canceled that contra revenue when the transfers were reversed (L9–11).
- The example set `amount="1000"` on the separate transfer. The platform charged 15 USD on January 1 and transferred 10 USD on January 2. It refunded 15 USD on February 1 and separately reversed the 10 USD transfer on February 2 (L13–18).
- In the illustrative summary viewed after February ended, January showed revenue of +15.00 USD, transfer of +10.00 USD and cash of +5.00 USD. February showed refund of +15.00 USD, transfer of -10.00 USD and cash of -5.00 USD (L20–27).

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-connect-charges-transfers-2026-11-07|revenue-recognition/connect/charges-transfers · 2026-11-07]]
