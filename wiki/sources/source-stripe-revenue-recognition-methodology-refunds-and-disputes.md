---
title: "Stripe — Revenue Recognition with refunds and disputes"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/methodology/refunds-and-disputes"
raw_files:
  - "stripe-revenue-recognition-methodology-refunds-and-disputes-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described how Stripe Revenue Recognition accounted for refunds, disputes and dispute wins, including the option to report same-period refunds separately.

## Key takeaways and detail locators

- A refund or dispute returned cash to the customer, offset previously recognized revenue through the respective Refunds or Disputes contra revenue account, and cleared unrecognized deferred revenue (L13–19).
- In the one-time payment example, a January 1 payment of 90 USD produced January Revenue of +90 USD. The February 1 refund produced February Refunds of +90 USD (L21–31).
- For a 90 USD payment fully refunded in the same accounting period, the default report omitted both amounts. Enabling **Record refunds separately** showed 90 USD each in Revenue and Refunds. Both presentations netted to 0 USD (L33–35).
- In the subscription example, a customer paid 90 USD for three months starting January 1. January showed Cash of +90 USD, Revenue of +31 USD for 31 days of service and DeferredRevenue of +59 USD. The February 1 dispute produced Cash of −90 USD, DeferredRevenue of −59 USD and Disputes of +31 USD (L37–50).
- Winning that dispute on March 1 returned cash to the merchant. March showed Cash of +90 USD offset by Recoverables of +90 USD. Recognized and deferred revenue remained unchanged (L52–70).

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-methodology-refunds-and-disputes-2026-11-07|revenue-recognition/methodology/refunds-and-disputes · 2026-11-07]]
