<!-- Source URL: https://docs.stripe.com/api/treasury/transaction_entries -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Transaction Entries

## Endpoints

### Retrieve a TransactionEntry

- [GET /v1/treasury/transaction_entries/:id](https://docs.stripe.com/api/treasury/transaction_entries/retrieve.md)

### List all TransactionEntries

- [GET /v1/treasury/transaction_entries](https://docs.stripe.com/api/treasury/transaction_entries/list.md)

Legacy TransactionEntries are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Transaction Entries](https://docs.stripe.com/api/v2/money-management/transaction-entries.md) instead of building a new v1 integration.

TransactionEntries represent individual units of money movements within a single [Transaction](https://docs.stripe.com/api/treasury/transaction_entries.md#transactions).
