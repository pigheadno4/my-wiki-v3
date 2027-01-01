<!-- Source URL: https://docs.stripe.com/api/tax/transactions -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax Transactions

## Endpoints

### Create a Transaction from a Calculation

- [POST /v1/tax/transactions/create_from_calculation](https://docs.stripe.com/api/tax/transactions/create_from_calculation.md)

### Create a reversal Transaction

- [POST /v1/tax/transactions/create_reversal](https://docs.stripe.com/api/tax/transactions/create_reversal.md)

### Retrieve a Transaction

- [GET /v1/tax/transactions/:id](https://docs.stripe.com/api/tax/transactions/retrieve.md)

### Retrieve a Transaction's line items

- [GET /v1/tax/transactions/:id/line_items](https://docs.stripe.com/api/tax/transactions/line_items.md)

A Tax Transaction records the tax collected from or refunded to your customer.

Related guide: [Calculate tax in your custom payment flow](https://docs.stripe.com/tax/payment-intent/custom.md#tax-transaction)
