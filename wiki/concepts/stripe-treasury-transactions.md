---
title: "Stripe Treasury Transactions"
type: concept
category: technology
tags: [stripe, treasury, financial-accounts, transaction-entries, api-v1]
---

## Overview

Treasury Transactions represent changes to a FinancialAccount balance. The [[source-stripe-api-treasury-transactions|November 2026 Treasury Transactions reference]] maps legacy v1 Retrieve and List and directs new integrations to Treasury v2 Transactions.

## Transactions

- [[source-stripe-api-treasury-transactions-list#Filter by posting time|List Treasury Transactions]] requires a FinancialAccount. Filtering by `status_transitions.posted_at` also requires `status=posted` and `order_by=posted_at`.
- The [[source-stripe-api-treasury-transactions-object#Transaction status and balance impact|Treasury Transaction Object]] documents sub-balance changes at `open` with current balance unaffected until posting. At `posted`, funds entered or left and affected current balance. A `void` Transaction never impacted the balance.

- [[raw/stripe-api-treasury-transactions-retrieve-2026-11-07]] — Transactions Retrieve endpoint.

- [[source-stripe-api-v2-core-events-event-types#September 2026 preview Treasury transaction pointer on Money Management events]] — 2026-09-30.preview reference. Dated Treasury v1 pointer on named Money Management v2 event payloads.

## Transaction Entries

- A Treasury v1 TransactionEntry represents one unit of money movement within a single Treasury Transaction. The [[source-stripe-api-treasury-transaction-entries|Transaction Entries family reference]] maps v1 Retrieve and List and directs new integrations to v2 Transaction Entries.
- [[source-stripe-api-treasury-transaction-entries-list|List Treasury TransactionEntries]] requires FinancialAccount scope and permits filtering by Transaction and creation interval. It can order by creation or effective time.
- The [[source-stripe-api-treasury-transaction-entries-object|Treasury TransactionEntry Object]] distinguishes creation time from `effective_at`, when the entry affects the account balance. A parent Transaction provides correlation, while `flow_type` names the associated flow and `type` identifies the movement generating the entry.
- The [[source-stripe-api-treasury-transactions-object#Entries and flow details|Treasury Transaction Object]] describes `entries` expansion and excludes it on every list endpoint. Use the [[source-stripe-api-treasury-transaction-entries-list|dedicated TransactionEntries List]] to read entries in a list context.

- [[raw/stripe-api-treasury-transaction-entries-retrieve-2026-11-07]] — Transaction Entries Retrieve endpoint.

## Related routes

- [[source-stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions]] — Legacy v1 Treasury for platforms guide to financial account balances, platform reserve liability, transaction posting and entry finality.

> [!warning] Contradiction
> The legacy v1 guide described inbound_pending as always zero, yet its transaction and entry examples showed nonzero changes. See [[source-stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions]].

- [[source-stripe-treasury-connect-transactions-statements]] — Treasury Connect guide to enabling and retrieving monthly financial account statements.
- [[source-stripe-treasury-connect-transactions-working-with-transactions]] — Treasury for platforms v2 preview guide to retrieving connected-account transactions from thin events, tracing source flows and interpreting balance impacts by status.

- [[source-stripe-api-balance-transactions-object]] — Balance transactions in the Stripe processing balance have a separate object.

- [[stripe-financial-reporting]] — Financial Reporting runs generate report files through a separate API.

- [[source-stripe-api-account-sessions#November 2026 Connect embedded financial account transactions]] — Embedded Financial Account Transactions, presentation and scoped permissions.

## December 2026 documentation

- [[source-stripe-treasury-connect-transactions-working-with-transactions#December 29, 2026 · Working with Transactions|Working with Transactions]] — Stripe Treasury for platforms v2 preview guide to tracking transaction creation and updates, tracing balance changes and providing regulatory receipts.
