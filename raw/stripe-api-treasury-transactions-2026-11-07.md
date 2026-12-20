<!-- Source URL: https://docs.stripe.com/api/treasury/transactions -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Transactions

## Endpoints

### Retrieve a Transaction

- [GET /v1/treasury/transactions/:id](https://docs.stripe.com/api/treasury/transactions/retrieve.md)

### List all Transactions

- [GET /v1/treasury/transactions](https://docs.stripe.com/api/treasury/transactions/list.md)

Legacy Transactions are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Transactions](https://docs.stripe.com/api/v2/money-management/transactions.md) instead of building a new v1 integration.

Transactions represent changes to a [FinancialAccount’s](https://docs.stripe.com/api/treasury/transactions.md#financial_accounts) balance.
