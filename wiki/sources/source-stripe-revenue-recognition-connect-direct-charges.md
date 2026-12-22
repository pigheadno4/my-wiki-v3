---
title: "Stripe — Revenue Recognition for Connect direct charges"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/connect/direct-charges"
raw_files:
  - "stripe-revenue-recognition-connect-direct-charges-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Stripe immediately recognized a platform’s application fee on a Connect direct charge and recorded refunded application fees as contra revenue.

## Key takeaways and detail locators

- A platform could set the optional `application_fee_amount` on a direct charge made on a connected account. In the January 15 example, `application_fee_amount="200"` transferred 2 USD of a 10 USD charge to the platform and left 8 USD in the connected account. The platform recorded January Revenue +2.00 USD and Cash +2.00 USD (L9–22).
- Setting `refund_application_fee` to `true` included the application fee in the refund request. With `false`, the platform had to refund the fee separately through the API. Stripe booked the refunded fee as contra revenue in either case (L24–26).
- In the two-month example, Stripe refunded the full 10 USD charge and the full 2 USD application fee on February 21. The platform’s February entries were Cash −2.00 USD and Refunds +2.00 USD. The table retained January Revenue +2.00 USD (L28–39).

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-connect-direct-charges-2026-11-07|revenue-recognition/connect/direct-charges · 2026-11-07]]
