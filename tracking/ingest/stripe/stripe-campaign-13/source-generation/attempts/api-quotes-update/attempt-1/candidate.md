---
title: "Stripe — Update a Billing Quote"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/quotes/update"
raw_files:
  - "stripe-api-quotes-update-2026-11-07.md"
tags: [stripe, api-v1, billing, quotes, subscriptions]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/quotes/{id}` uses a required string [[stripe-billing-quotes|Billing Quote]] ID and returns the updated Quote. Its `2026-10-28.endive` example sets `metadata[order_id]` and shows a non-live draft. The setup uses a monthly recurring Price, while the example response shows `computed.recurring: null`. The response illustrates the metadata update and leaves the recurrence mismatch unresolved (lines 13–27, 31–102, 104–107 and 172–174).

## Recipient and expiration fields

The optional `customer` field description says a Customer is required before finalization. The separate optional `customer_account` description says a Customer or account is required before finalization. Each says its value cannot change once specified. Account-only finalization and precedence with both fields are unresolved in this capture (lines 124–128).

A future `expires_at`, in Unix seconds, specifies when to cancel a Quote that remains `open` or `draft`. For metadata, use an empty value to clear a key or clear all keys on `metadata` itself (lines 141–142 and 160–161).

## Recurring items and resulting objects

- `application_fee_amount` requires no recurring-price items. `application_fee_percent` requires at least one and is a 0–100 percentage of the subscription invoice total with at most two decimal places (lines 109–113).
- A subscription or subscription schedule requires a recurring-price item. When one of those objects is created, a future `subscription_data[effective_date]` selects a schedule. Otherwise, the reference specifies a subscription (lines 166–167).
- See lines 115–122 for tax and collection options, and lines 130–170 for the remaining inputs.

## Related Pages

- [[source-stripe-api-quotes]] and [[source-stripe-api-quotes-object]] — Billing Quote routes and states.
- [[source-stripe-api-quotes-finalize]] and [[source-stripe-api-quotes-accept]] — finalization and acceptance as separate actions.

## Raw Sources

- [[raw/stripe-api-quotes-update-2026-11-07|Update a quote, captured 2026-11-07]]
