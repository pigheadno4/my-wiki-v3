---
title: "Stripe — Query card issuing data"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/query-issuing-data"
raw_files:
  - "stripe-data-query-issuing-data-2026-11-07.md"
tags: [stripe, sigma, data-pipeline, issuing, connect]
---

## November 2026 Stripe Issuing data queries

The November 7 [[stripe]] guide covers [[stripe-issuing|Issuing]] authorizations, transactions, cards and cardholders in Sigma and Data Pipeline. For Connect, look for the `connected_account_` prefix, such as `connected_account_issuing_authorizations`. The captured analytical schema omits authorization `request_history` and Card and Cardholder `spending_controls`. See raw lines 5–19 and 100–111.

- [[source-stripe-issuing-consumer-issuing-data-schema]] — November 2026 Stripe guide — Query Consumer Credit Issuing data.

### Issuing table joins

- Join authorizations to cards via `card_id`. Join transactions to authorizations via `authorization_id`, which can be empty for force captures and some refunds. Transactions also link to cards and cardholders via their IDs. To find a card's holder, join on `cardholder_id` (raw lines 15–19, 42–50 and 100–111).
- Join `issuing_transactions.balance_transaction_id` to `balance_transactions.id` for ledger information. The monthly fee example joins onward to `balance_transaction_fee_details`. The inner joins can omit transactions without matching detail, and multiple detail rows in a group can multiply the transaction amount in the sum (raw lines 44–50 and 77–98).
- Object metadata has a separate `_metadata` table. The example builds a dictionary with `map_agg` from `issuing_transactions_metadata`, joins via `issuing_transaction_id` and keeps transactions with a non-null `my_label` value (raw lines 133–165).

### SQL fixture limitations

The authorization query emits monthly approved and total counts. Its displayed table is split by approval state. The over-capture example considers only captures with matching authorizations and tests `-1 * it.amount > ia.amount`; the displayed 1,450 authorized and 1,050 captured row fails that predicate. The active-cardholder example applies `LIMIT 3` with no ordering, so the query cannot establish which rows are most recent. See raw lines 22–40, 53–75 and 114–131.

## Related Pages

- [[source-stripe-data-query-connect-data#Find connected-account transactions by charge flow|Connect analytical tables and charge flows]]
- [[source-stripe-api-issuing-authorizations-object#Pending request and verification history|Issuing Authorization API request history]]
- [[source-stripe-api-issuing-transactions-object#Links and optional fields|Issuing Transaction API links and optional fields]]

## Raw Sources

- [[raw/stripe-data-query-issuing-data-2026-11-07|November 2026 capture]]
