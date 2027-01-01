---
title: "Stripe — Retrieve a Customer"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/retrieve"
raw_files:
  - "stripe-api-customers-retrieve-2026-11-07.md"
tags: [stripe, customers, billing, retrieval, deletion, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] Customers v1 REST reference documents `GET /v1/customers/:id`. The path requires a Customer ID. The `2026-10-28.endive` fixture first creates a Customer, then retrieves that ID and illustrates a full test-mode Customer response (raw lines 5–55, 57–64).

## Deleted Customer response

The reference documents a reduced response for a valid identifier that belongs to a deleted Customer. It includes `deleted: true` and only a subset of the Customer's information. The capture does not enumerate the full subset. Use ordinary Customer fields only after distinguishing this response from an active Customer record. The separate Delete reference explains the irreversible operation and why historical retrieval continues (raw line 64).

## Related

- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2 routes
- [[source-stripe-billing-apis#11 API objects]] — the Billing model
- [[source-stripe-api-customers-object]] — available Customer fields
- [[source-stripe-api-customers-delete]] — deletion and its effects
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — separate Accounts v2 customer route

## Raw Sources

- [[raw/stripe-api-customers-retrieve-2026-11-07|2026-11-07 Retrieve a customer API reference]]
