<!-- Source URL: https://docs.stripe.com/api/treasury/financial_account_features -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Financial Account Features

## Endpoints

### Update FinancialAccount Features

- [POST /v1/treasury/financial_accounts/:id/features](https://docs.stripe.com/api/treasury/financial_account_features/update.md)

### Retrieve FinancialAccount Features

- [GET /v1/treasury/financial_accounts/:id/features](https://docs.stripe.com/api/treasury/financial_account_features/retrieve.md)

Encodes whether a FinancialAccount has access to a particular Feature, with a `status` enum and associated `status_details`. Stripe or the platform can control Features via the requested field.
