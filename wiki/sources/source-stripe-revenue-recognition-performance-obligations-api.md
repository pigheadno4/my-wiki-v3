---
title: "Stripe — Revenue Recognition Performance Obligations API"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/revenue-recognition/performance-obligations-api"
raw_files:
  - "stripe-revenue-recognition-performance-obligations-api-2026-11-07.md"
tags: [stripe, revenue-recognition]
---

## Overview

The November 7, 2026 guide described a preview API for recording fulfillment against an invoice line item. A prepaid package example showed how usage moved deferred revenue into recognized revenue for a subscription or a standalone invoice. Readers could request preview access by email.

## Key takeaways and detail locators

- The example billed 100 units at 1 USD each through a subscription item or a standalone invoice item. Deferring the 100 USD upon invoicing required a revenue recognition rule. With no fulfillment events, the guide said revenue would be recognized over the specified period, which defaulted to one year. (L33–49)
- For a June 1, 2025 invoice and 10 units used on July 29, 2025, the example sent a secret-key-authenticated request to `/v1/revenue_recognition/performance_obligations`. The request body identified the invoice line item and supplied `period[start]=1753747200`, `amount=1000` and `currency=usd`. (L52–66)
- Before any recorded usage, the example’s debits and credits report showed AccountsReceivable +100 USD and DeferredRevenue +100 USD in June 2025. It showed recognition 12 months later in June 2026, with DeferredRevenue −100 USD and Revenue +100 USD. That timing was specific to the example. (L70–78)
- After partial fulfillment, the report showed DeferredRevenue −10 USD and Revenue +10 USD in July 2025, with DeferredRevenue −90 USD and Revenue +90 USD in June 2026. (L80–88)
- When the remaining 90 USD of usage was recorded on August 10, 2025, the report instead showed DeferredRevenue −90 USD and Revenue +90 USD in August 2025, completing recognition. (L90–98)

## Related

- [[stripe]]
- [[stripe-revenue-recognition]]

## Raw Sources

- [[raw/stripe-revenue-recognition-performance-obligations-api-2026-11-07|revenue-recognition/performance-obligations-api · 2026-11-07]]
