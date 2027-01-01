<!-- Source URL: https://docs.stripe.com/api/billing/credit-balance-transaction -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Credit Balance Transactions

## Endpoints

### Retrieve a credit balance transaction

- [GET /v1/billing/credit_balance_transactions/:id](https://docs.stripe.com/api/billing/credit-balance-transaction/retrieve.md)

### List credit balance transactions

- [GET /v1/billing/credit_balance_transactions](https://docs.stripe.com/api/billing/credit-balance-transaction/list.md)

## Events

- `billing.credit_balance_transaction.created`
Occurs when a credit balance transaction is created

A credit balance transaction is a resource representing a transaction (either a credit or a debit) against an existing credit grant.
