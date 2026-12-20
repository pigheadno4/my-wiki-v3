---
title: "Stripe — Delete a Customer"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/customers/delete"
raw_files:
  - "stripe-api-customers-delete-2026-11-07.md"
tags: [stripe, customers, billing, subscriptions, deletion, api]
---

## Overview

The 2026-11-07 [[stripe|Stripe]] Customers v1 REST reference documents `DELETE /v1/customers/:id`. **Deletion is permanent and immediately cancels all active subscriptions on that Customer.** It also removes credit card details and prevents further operations on the Customer, including adding a subscription (raw lines 5–7, 34–43).

- [[source-stripe-api-customers-object#November 2026 Invoicing customer profiles]] — Invoicing customer profile, locale and currency guidance with scoped deletion navigation.

## Cash balance and historical retrieval

The separate [[raw/stripe-api-cash-balance-object-2026-11-07|2026-11-07 Cash Balance object reference]] says a Customer with any cash balances cannot be deleted, even if the balance is zero (Cash Balance object line 30). See [[source-stripe-customer-balance#Cash Balance object and Customer deletion]] for that restriction. The Delete endpoint says the deleted Customer remains retrievable through the API to track its history (Delete API line 43).

> [!warning] Conflicting Stripe guidance on zero cash balance
> The November [[raw/stripe-billing-customer-balance-2026-11-07|Billing Customer invoice balance guide]] allows deletion when a Customer’s cash balance is zero (line 227). The Cash Balance object reference above bars deletion even at zero (line 30). The Customers Delete endpoint capture leaves eligibility for that case unresolved.

## Request and result

Pass the required Customer ID. Success returns an object with a deletion flag and a nonexistent ID raises an error. The example first creates a Customer, submits the versioned `2026-10-28.endive` DELETE, and shows `deleted: true` (raw lines 9–41).

- [[raw/stripe-cli-delete-2026-11-07]] — Exact website HTTP DELETE reference and explicit request modes.

## Related

- [[stripe-subscriptions#Customer Models]] — Customers v1 and Accounts v2 routes
- [[stripe-customer-balance#Cash Balance]] — customer cash balance
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — separate Accounts v2 account closure context

## Raw Sources

- [[raw/stripe-api-customers-delete-2026-11-07|2026-11-07 Delete a customer API reference]]
