<!-- Source URL: https://docs.stripe.com/api/tax_ids -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Tax IDs

## Endpoints

### Create a Customer tax ID

- [POST /v1/customers/:id/tax_ids](https://docs.stripe.com/api/tax_ids/customer_create.md)

### Create a tax ID

- [POST /v1/tax_ids](https://docs.stripe.com/api/tax_ids/create.md)

### Retrieve a Customer tax ID

- [GET /v1/customers/:id/tax_ids/:id](https://docs.stripe.com/api/tax_ids/customer_retrieve.md)

### Retrieve a tax ID

- [GET /v1/tax_ids/:id](https://docs.stripe.com/api/tax_ids/retrieve.md)

### List all Customer tax IDs

- [GET /v1/customers/:id/tax_ids](https://docs.stripe.com/api/tax_ids/customer_list.md)

### List all tax IDs

- [GET /v1/tax_ids](https://docs.stripe.com/api/tax_ids/list.md)

### Delete a Customer tax ID

- [DELETE /v1/customers/:id/tax_ids/:id](https://docs.stripe.com/api/tax_ids/customer_delete.md)

### Delete a tax ID

- [DELETE /v1/tax_ids/:id](https://docs.stripe.com/api/tax_ids/delete.md)

## Events

- `customer.tax_id.created`
Occurs whenever a tax ID is created for a customer.

- `customer.tax_id.deleted`
Occurs whenever a tax ID is deleted from a customer.

- `customer.tax_id.updated`
Occurs whenever a customer’s tax ID is updated.

You can add one or multiple tax IDs to a [customer](https://docs.stripe.com/api/customers.md) or account. Customer and account tax IDs get displayed on related invoices and credit notes.

Related guides: [Customer tax identification numbers](https://docs.stripe.com/billing/taxes/tax-ids.md), [Account tax IDs](https://docs.stripe.com/invoicing/connect.md#account-tax-ids)
