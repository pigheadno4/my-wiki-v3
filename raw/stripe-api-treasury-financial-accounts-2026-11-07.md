<!-- Source URL: https://docs.stripe.com/api/treasury/financial_accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Financial Accounts

## Endpoints

### Create a FinancialAccount

- [POST /v1/treasury/financial_accounts](https://docs.stripe.com/api/treasury/financial_accounts/create.md)

### Update a FinancialAccount

- [POST /v1/treasury/financial_accounts/:id](https://docs.stripe.com/api/treasury/financial_accounts/update.md)

### Retrieve a FinancialAccount

- [GET /v1/treasury/financial_accounts/:id](https://docs.stripe.com/api/treasury/financial_accounts/retrieve.md)

### List all FinancialAccounts

- [GET /v1/treasury/financial_accounts](https://docs.stripe.com/api/treasury/financial_accounts/list.md)

Legacy FinancialAccounts are part of the v1 version of Treasury for platforms and do not support many of the features introduced in [Treasury for platforms v2](https://docs.stripe.com/treasury/connect.md). Use [Financial Accounts](https://docs.stripe.com/api/v2/money-management/financial-accounts.md) instead of building a new v1 integration.

Stripe Treasury for Platforms provides users with a container for money called a FinancialAccount that is separate from their Payments balance. FinancialAccounts serve as the source and destination of Treasury for Platform’s money movement APIs.
