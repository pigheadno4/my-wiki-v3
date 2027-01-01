<!-- Source URL: https://docs.stripe.com/api/billing/credit-grant -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Credit Grants

## Endpoints

### Create a credit grant

- [POST /v1/billing/credit_grants](https://docs.stripe.com/api/billing/credit-grant/create.md)

### Update a credit grant

- [POST /v1/billing/credit_grants/:id](https://docs.stripe.com/api/billing/credit-grant/update.md)

### Retrieve a credit grant

- [GET /v1/billing/credit_grants/:id](https://docs.stripe.com/api/billing/credit-grant/retrieve.md)

### List credit grants

- [GET /v1/billing/credit_grants](https://docs.stripe.com/api/billing/credit-grant/list.md)

### Expire a credit grant

- [POST /v1/billing/credit_grants/:id/expire](https://docs.stripe.com/api/billing/credit-grant/expire.md)

### Void a credit grant

- [POST /v1/billing/credit_grants/:id/void](https://docs.stripe.com/api/billing/credit-grant/void.md)

## Events

- `billing.credit_grant.created`
Occurs when a credit grant is created

- `billing.credit_grant.updated`
Occurs when a credit grant is updated

A credit grant is an API resource that documents the allocation of billing credits to a customer you invoice for a metered subscription.

Related guide: [Billing credits](https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits.md)
