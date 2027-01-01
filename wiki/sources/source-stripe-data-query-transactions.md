---
title: "Stripe — Query transactional data"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-transactions"
raw_files:
  - "stripe-data-query-transactions-2026-12-29.md"
  - "stripe-data-query-transactions-2026-11-07.md"
tags: [stripe, sigma, reconciliation, balance-transactions, payouts]
---

## December 29, 2026 · Query transactional data

Start Stripe accounting reports with `balance_transactions` and join specialized tables for fees, charges, customers and refunds. For partial captures, the API version used at capture determines which ledger entries appear.

- Authorization alone creates no balance transaction. From `2025-03-31.basil`, partial capture records only the captured amount and releases the remainder without a refund. Earlier versions record the full authorized amount at capture and a separate `partial_capture` refund for the remainder. Exclude that reason from customer refund counts while retaining null reasons.
- Match automatic bank payouts through `balance_transactions.automatic_transfer_id = transfers.id`. Manual payouts cannot be attributed to specific ledger entries. For Connect platforms, `transfers` also includes transfers to connected Stripe accounts.

> [!warning] Contradiction
> The fee example promises a description, but its SQL selects the fee and fee type without a description (lines 53–66).

On November 7, 2026, the guide placed the full ledger entry at authorization and described a partial capture refund without a version limit. On December 29, 2026, it places the entry at capture, distinguishes versions before and from `2025-03-31.basil`, and retains null refund reasons in the filter (both captures, lines 159–175). December also replaces plural transaction type examples with singular values and removes unsupported claims about a refund date cutoff and refunds in the payout sample. The refund query still has no date cutoff and the payout query still selects only charges (November 7, lines 13–18, 135–148, 187–203 and December 29, lines 13–18, 135–148, 187–202).

Evidence — [[raw/stripe-data-query-transactions-2026-12-29|Query transactional data, December 29]] · Lines 9–45 cover the ledger, 48–125 fees and charge details, 128–175 refunds and partial capture, and 178–219 transfers, payouts and reversal reporting.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-data-query-transactions-2026-12-29|December 29, 2026 · Query transactional data]]

- [[raw/stripe-data-query-transactions-2026-11-07|November 2026 capture]]
