---
title: "Stripe — Payout Reconciliation"
type: source
date_ingested: 2026-05-11
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payouts/reconciliation"
raw_files:
  - "stripe-payouts-reconciliation-2026-12-29.md"
  - "stripe-payouts-reconciliation-2026-11-07.md"
  - "stripe-payouts-reconciliation-2026.md"
tags: [stripe, payouts, reconciliation, balance-transactions, api, webhook]
---

## December 29, 2026 · Payout reconciliation

Identify the transactions in a Stripe automatic payout through the Dashboard, the payout reconciliation report or the Balance Transactions API. Reconcile manual payouts against the relevant account’s transaction history yourself.

- Filter balance transactions by `payout`. To check for a specific object, compare each returned `source` with its ID across all pages. The `source` filter cannot accompany `payout`, but you can expand `data.source`.
- Connect platforms must set `Stripe-Account` to the connected account’s ID and use a payout ID from that account. Restricted keys need `balance_read` for connected accounts. Expanding `data.source` when the payout includes application fees also requires `application_fee_read` for connected accounts or the request might return `403`.

The November 7, 2026 guide described payout filtering and source expansion and ended with a Ruby example (lines 41–53, 85–98, 130–139). The December 29, 2026 guide retains that flow, clarifies how to check for a specific object without combining filters and adds Connect account scope and restricted-key permissions (lines 41–55, 87–98, 143–156).

Evidence — [[raw/stripe-payouts-reconciliation-2026-12-29|Payout reconciliation, December 29]] · Lines 17–29, 41–53, 87–98 and 143–156.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The May 11 and November 7, 2026 guides explain how to identify the transactions in a [[stripe]] automatic payout through the Dashboard, the payout reconciliation report, or the Balance Transactions API.

## Key Rules

- **Automatic payouts** — Stripe tracks the transactions included in payouts it makes on the account's payout schedule.
- **Manual payouts** — the merchant controls timing and amount and reconciles the payout against its own transaction history.
- **`payout.reconciliation_completed` webhook** — one way to obtain the payout ID for reconciliation.

- [[source-stripe-data-query-transactions#November 2026 Stripe transactional data queries]] — Balance ledger SQL, transaction joins and automatic payout reconciliation scope.

## API Flow

The Node.js request examples come from the May guide. The November guide shows the same list and expansion parameters in cURL. See [[source-stripe-api-payouts-object]] for the `reconciliation_status=completed` condition for listing components of a standard automatic payout.

1. Get the payout ID (`po_xxx`) from `payout.reconciliation_completed`, the List Payouts API, or your database. Retrieving that Payout returns properties such as amount, currency, and status. Use the Balance Transactions list for its component entries.
2. List BalanceTransactions with the automatic payout's ID in the `payout` filter. The default is up to 10 results. Set `limit` to change the page size, and use Stripe's auto-pagination to retrieve every page when reconciling the full payout. See the [November List Balance Transactions API reference](../../raw/stripe-api-balance-transactions-list-2026-11-07.md#L60-L70).
   ```js
   stripe.balanceTransactions.list({ payout: 'po_xxx' })
   ```
3. Optionally expand source objects inline:
   ```js
   stripe.balanceTransactions.list({ payout: 'po_xxx', expand: ['data.source'] })
   ```

- [[source-stripe-api-expanding-objects#November 2026 response expansion use cases]] — Response expansion use cases, including payouts and source-object access.

## BalanceTransaction `type` Values

Examples include `charge`, `refund`, `stripe_fee`, and `payout` for the payout itself.

## `source` Property

Identifies the underlying object, such as `ch_xxx` for a Charge or `re_xxx` for a Refund. Expanding `data.source` includes those objects without a separate retrieval call for each entry.

## Related Pages

- [[stripe-payouts]] — payout reconciliation concept
- [[source-stripe-payouts]] — payout overview

- [[source-stripe-api-reporting-report-run]] — Financial Reporting API Report Runs and result files. Payout reconciliation still uses its documented balance-transaction flow.

- [[source-stripe-api-account-sessions-object#November 2026 Connect embedded payout reconciliation report]] — Embedded payout reconciliation report, capability and Account Session permission.

- [[source-stripe-get-started-account-add-funds#November 2026 adding funds to a Stripe balance]] — Merchant balance funding, eligibility and distinction from Connect funding.

## Raw Sources

- [[raw/stripe-payouts-reconciliation-2026-12-29|December 29, 2026 · Payout reconciliation]]

- [[raw/stripe-payouts-reconciliation-2026-11-07|November 7, 2026 payout reconciliation guide]]
- [[raw/stripe-payouts-reconciliation-2026|May 11, 2026 payout reconciliation guide]] — verbatim payout reconciliation guide
