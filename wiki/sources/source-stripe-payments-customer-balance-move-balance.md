---
title: "Stripe — Move funds between customer cash balances"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-customer-balance]
canonical_url: "https://docs.stripe.com/payments/customer-balance/move-balance"
raw_files:
  - "stripe-payments-customer-balance-move-balance-2026-12-29.md"
---

## December 29, 2026 · Move funds between customer cash balances

Stripe’s December 29, 2026 guide describes a Dashboard-only private preview for correcting a bank transfer sent to another customer’s virtual bank account number (VBAN). The moved funds become available in the correct customer’s cash balance for subsequent reconciliation to a payment or invoice.

- Request access by email through the form. Stripe reviews requests before enabling access. You also need the Admin or Operator role and permission to edit customers.
- Both customers must belong to the same Stripe account and their cash balances must use the same currency. Move only available incoming bank transfer funds, up to the source customer’s available cash balance. Unreconcile funds already applied to a payment or invoice first.
- On the source customer’s Dashboard page, open **Payment methods** → **Cash Balance** → **⋯** → **Move balance**. Only incoming funding transactions with a positive available amount appear. Reduce the default full available funding amount for a partial move. Select the destination customer, click **Review**, confirm the details and click **Submit**.
- Both customers’ cash balance transaction lists show the movement. Reconciling previously reconciled funds again can incur a second bank transfer fee. For customers who usually pay a single VBAN, consider manual reconciliation on the source customer to prevent automatic application before a move.

Evidence — [[raw/stripe-payments-customer-balance-move-balance-2026-12-29|Move funds between customer cash balances, December 29]] · December 29, 2026, lines 7–17 and 27–29 for purpose, preview access and permissions, lines 31–43 for eligibility and unreconciliation, lines 45–58 for Dashboard steps, lines 63–67 for destination availability and transaction records, and lines 69–73 for fees and optional manual reconciliation.

## Related

[[stripe]] · [[stripe-customer-balance]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-move-balance-2026-12-29|December 29, 2026 · Move funds between customer cash balances]]

