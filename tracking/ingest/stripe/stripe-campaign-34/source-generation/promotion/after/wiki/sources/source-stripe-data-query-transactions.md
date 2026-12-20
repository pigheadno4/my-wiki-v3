---
title: "Stripe — Query transactional data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-transactions"
raw_files:
  - "stripe-data-query-transactions-2026-11-07.md"
tags: [stripe, sigma, reconciliation, balance-transactions, payouts]
---

## November 2026 Stripe transactional data queries

The November 7 [[stripe]] guide starts accounting queries with the `balance_transactions` ledger. It describes a refund as a separate ledger row that leaves the original charge entry intact. Use the specialized tables to add details about charges, customers, refunds and fees (raw lines 5–50).

### Fees, charges and refunds

- Join `balance_transaction_fee_details.balance_transaction_id` to the ledger's `id`. The fee example's prose mentions a description, while the SQL selects the fee and its type without a description (raw lines 48–75).
- The failed-charge sample selects brand, failure code and failure message. Its separate Customer example adds email with an inner join on `customers.id = charges.customer_id` (raw lines 77–125).
- Join `refunds.balance_transaction_id` to the ledger's `id` and use `refunds.charge_id` to relate the refund to its charge. The refund example's prose describes a creation-date cutoff, but the SQL filters by ledger type and has no date predicate (raw lines 128–157).
- In this guide's account of partial capture, the uncaptured amount is released and recorded with refund reason `partial_capture` and an associated ledger row. The customer refund rate example joins `refunds.id` to ledger `source_id` and excludes that reason (raw lines 159–175).

### Automatic payout attribution and historical reversal wording

The `transfers` table includes bank payouts and, on Connect, transfers to connected Stripe accounts. For automatic bank payouts, the guide describes attributing component ledger rows via `balance_transactions.automatic_transfer_id = transfers.id`. The prose says the example shows charges and refunds, but the printed SQL returns charges only. A manual bank payout reflects the requested amount and has no automatic attribution to specific balance transactions (raw lines 178–212).

The guide records legacy `tr_` payout identifiers before April 6, 2017. Its dated reporting text describes reversing a still-unpaid manual payout or transfer using funds returned to the available balance, places the reversal in `transfer_reversals` and excludes automatic payouts. Use the separate operation references below for cancellation or reversal eligibility (raw lines 214–220).

## Related Pages

- [[source-stripe-api-balance-transactions-object#Accounting and source objects|Balance Transaction API object and accounting scope]]
- [[source-stripe-payouts-reconciliation#API Flow|Payout reconciliation API workflow]]
- [[source-stripe-payouts#Cancel a pending payout|Cancel a pending Payout]]
- [[source-stripe-payouts#Reverse an eligible payout|Reverse an eligible Payout]]
- [[stripe-connect-transfers#Transfer Reversals|Connect Transfer reversals]]

## Raw Sources

- [[raw/stripe-data-query-transactions-2026-11-07|November 2026 capture]]
