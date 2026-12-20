<!-- Source URL: https://docs.stripe.com/api/tax/registrations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax Registrations

## Endpoints

### Create a registration

- [POST /v1/tax/registrations](https://docs.stripe.com/api/tax/registrations/create.md)

### Update a registration

- [POST /v1/tax/registrations/:id](https://docs.stripe.com/api/tax/registrations/update.md)

### Retrieve a registration

- [GET /v1/tax/registrations/:id](https://docs.stripe.com/api/tax/registrations/retrieve.md)

### List registrations

- [GET /v1/tax/registrations](https://docs.stripe.com/api/tax/registrations/all.md)

A Tax `Registration` lets us know that your business is registered to collect tax on payments within a region, enabling you to [automatically collect tax](https://docs.stripe.com/tax.md).

Stripe doesn’t register on your behalf with the relevant authorities when you create a Tax `Registration` object. For more information on how to register to collect tax, see [our guide](https://docs.stripe.com/tax/registering.md).

Related guide: [Using the Registrations API](https://docs.stripe.com/tax/registrations-api.md)
