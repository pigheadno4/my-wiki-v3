<!-- Source URL: https://docs.stripe.com/api/billing/meter -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Billing Meters

## Endpoints

### Create a billing meter

- [POST /v1/billing/meters](https://docs.stripe.com/api/billing/meter/create.md)

### Update a billing meter

- [POST /v1/billing/meters/:id](https://docs.stripe.com/api/billing/meter/update.md)

### Retrieve a billing meter

- [GET /v1/billing/meters/:id](https://docs.stripe.com/api/billing/meter/retrieve.md)

### List billing meters

- [GET /v1/billing/meters](https://docs.stripe.com/api/billing/meter/list.md)

### Deactivate a billing meter

- [POST /v1/billing/meters/:id/deactivate](https://docs.stripe.com/api/billing/meter/deactivate.md)

### Reactivate a billing meter

- [POST /v1/billing/meters/:id/reactivate](https://docs.stripe.com/api/billing/meter/reactivate.md)

## Events

- `billing.meter.created`
Occurs when a meter is created

- `billing.meter.deactivated`
Occurs when a meter is deactivated

- `billing.meter.reactivated`
Occurs when a meter is reactivated

- `billing.meter.updated`
Occurs when a meter is updated

Meters specify how to aggregate meter events over a billing period. Meter events represent the actions that customers take in your system. Meters attach to prices and form the basis of the bill.

Related guide: [Usage based billing](https://docs.stripe.com/billing/subscriptions/usage-based.md)
