---
title: "Stripe — Flexible payment scenarios"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/flexible-payments"
raw_files:
  - "stripe-payments-flexible-payments-2026-11-07.md"
tags: [stripe, payment-intents]
---

## Overview

The November 7, 2026 overview compares five acquiring features for managing payment authorization and capture. It describes all five as available to all users on IC+ pricing without establishing that access is exclusive to that plan.

## Key takeaways and detail locators

- **Multicapture** allows multiple partial captures of one PaymentIntent, for example as separate shipments are fulfilled. (L13)
- **Overcapture** allows capture above the authorized amount, such as when collecting a tip. **Incremental authorization** increases the authorized amount before capture, such as when adding an item to an order. (L15–L17)
- **Extended authorization** can extend the capture window from 7 days to as many as 30 days. The overview gives a hotel reservation as an example and does not guarantee a 30-day window for every transaction. (L19)
- **Partial authorization** allows authorization of part of the requested card transaction amount when the available balance cannot cover the full amount. (L21)
- The shared availability statement and explanation of IC+ pricing appear at L11.

## Related

- [[stripe]]
- [[stripe-payment-intents]]

## Raw Sources

- [[raw/stripe-payments-flexible-payments-2026-11-07|payments/flexible-payments · 2026-11-07]]
