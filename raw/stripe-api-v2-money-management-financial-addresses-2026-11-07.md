<!-- Source URL: https://docs.stripe.com/api/v2/money-management/financial-addresses -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Financial Addresses

## Endpoints

### Create a Financial Address

- [POST /v2/money_management/financial_addresses](https://docs.stripe.com/api/v2/money-management/financial-addresses/create.md)

### Retrieve a Financial Address

- [GET /v2/money_management/financial_addresses/:id](https://docs.stripe.com/api/v2/money-management/financial-addresses/retrieve.md)

### List Financial Addresses

- [GET /v2/money_management/financial_addresses](https://docs.stripe.com/api/v2/money-management/financial-addresses/list.md)

### Credit a Financial Address

- [POST /v2/money_management/test_helpers/financial_addresses/:id/credit](https://docs.stripe.com/api/v2/money-management/financial-addresses/credit.md)

A financial address contains information needed to transfer money to a financial account. A financial account can have multiple financial addresses, subject to currency-specific creation limits. For funding from an external bank, the default limit is one active or pending financial address per currency per financial account.
