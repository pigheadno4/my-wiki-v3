<!-- Source URL: https://docs.stripe.com/api/customer_portal/configurations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customer Portal Configurations

## Endpoints

### Create a portal configuration

- [POST /v1/billing_portal/configurations](https://docs.stripe.com/api/customer_portal/configurations/create.md)

### Update a portal configuration

- [POST /v1/billing_portal/configurations/:id](https://docs.stripe.com/api/customer_portal/configurations/update.md)

### Retrieve a portal configuration

- [GET /v1/billing_portal/configurations/:id](https://docs.stripe.com/api/customer_portal/configurations/retrieve.md)

### List portal configurations

- [GET /v1/billing_portal/configurations](https://docs.stripe.com/api/customer_portal/configurations/list.md)

## Events

- `billing_portal.configuration.created`
Occurs whenever a portal configuration is created.

- `billing_portal.configuration.updated`
Occurs whenever a portal configuration is updated.

A portal configuration describes the functionality and behavior you embed in a portal session. Related guide: [Configure the customer portal](https://docs.stripe.com/customer-management/configure-portal.md).
