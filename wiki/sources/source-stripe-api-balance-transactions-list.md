---
title: "Stripe — List all balance transactions"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-balance-transactions]
canonical_url: "https://docs.stripe.com/api/balance_transactions/list"
raw_files:
  - "stripe-api-balance-transactions-list-2026-12-29.md"
  - "stripe-api-balance-transactions-list-2026-11-07.md"
---

## December 29, 2026 · List all balance transactions

Callers of `GET /v1/balance_transactions` cannot combine the optional `payout` and `source` filters. The endpoint lists transactions that contributed to the Stripe account balance, most recent first.

Use `payout` only for automatic Stripe payouts to find transactions paid out under a specified payout ID. Use `source` to find transactions associated with a given object. The optional `limit` ranges from 1 to 100 and defaults to 10. The response contains up to `limit` transactions in `data`, which is empty when no more transactions are available.

On November 7, 2026, the reference described `payout` for automatic Stripe payouts only and `source` for transactions associated with a given object, without addressing whether callers could combine them (lines 63–67). On December 29, 2026, both descriptions retain those scopes and explicitly prohibit using the two filters together (lines 63–67). The curl example also adds a trailing colon to the secret-key argument and changes `Stripe-Version` from `2026-10-28.endive` to `2026-12-16.endive` (both captures, lines 14–17). The edits establish neither prior acceptance of combined filters nor when enforcement began.

Evidence — [[raw/stripe-api-balance-transactions-list-2026-12-29|List all balance transactions, December 29]] · December 29, 2026, lines 7–9 for scope and ordering, Request lines 13–17 for the curl example, Parameters lines 51–73 for filters and pagination, especially lines 63–67 for mutual exclusion, and Returns line 77 for the result.

## Related

[[stripe]] · [[stripe-balance-transactions]]

## Raw Sources

- [[raw/stripe-api-balance-transactions-list-2026-12-29|December 29, 2026 · List all balance transactions]]

- [[raw/stripe-api-balance-transactions-list-2026-11-07|Previous November 7 capture for comparison]]

