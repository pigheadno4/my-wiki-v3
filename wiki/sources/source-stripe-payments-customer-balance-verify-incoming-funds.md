---
title: "Stripe — Verify incoming bank transfer funds"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-customer-balance]
canonical_url: "https://docs.stripe.com/payments/customer-balance/verify-incoming-funds"
raw_files:
  - "stripe-payments-customer-balance-verify-incoming-funds-2026-12-29.md"
---

## December 29, 2026 · Verify incoming bank transfer funds

Stripe’s December 29, 2026 private preview lets you review sender metadata before incoming bank transfers become available in a customer’s cash balance. Approval makes funds available for reconciliation to a PaymentIntent or invoice. Declining starts an automatic return to the sender.

- Request private preview access by email. In the Dashboard, open the customer’s cash balance for the transfer currency, select the `pending` transaction, review the amount and sender details, then use the transaction toggle to approve or decline.
- For the API, use `2026-07-29.preview` or a later supported preview version for both the event destination and requests. Listen for `customer_cash_balance_transaction.pending_creation`, inspect `data.object`, save the transaction `id` and use it with the customer ID at the approve or decline endpoint.
- Approval sets `approved` and emits `customer_cash_balance_transaction.created`. Declining sets `declined` and emits `customer_cash_balance_transaction.declined`. Stripe returns funds through the originating network in approximately 7 business days for ACH or 2 business days for wires. Subscribe to `customer_cash_balance_transaction.returned` to track successful returns.
- A reversal while `pending` sets `pending_reversed` and prevents either decision. Approved funds follow the normal funding reversal flow. For declined funds, Stripe aborts the return to prevent a duplicate.

Evidence — [[raw/stripe-payments-customer-balance-verify-incoming-funds-2026-12-29|Verify incoming bank transfer funds, December 29]] · December 29, 2026 capture, lines 9–24 for private preview access and reconciliation, lines 26–38 for Dashboard review, lines 40–56 for API version, event handling and approval, lines 58–69 for decline and return tracking, and lines 71–77 for reversals.

## Related

[[stripe]] · [[stripe-customer-balance]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-verify-incoming-funds-2026-12-29|December 29, 2026 · Verify incoming bank transfer funds]]

