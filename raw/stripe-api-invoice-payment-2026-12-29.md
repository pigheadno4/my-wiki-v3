<!-- Source URL: https://docs.stripe.com/api/invoice-payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Invoice Payments

## Endpoints

### Retrieve an InvoicePayment

- [GET /v1/invoice_payments/:id](https://docs.stripe.com/api/invoice-payment/retrieve.md)

### List all payments for an invoice

- [GET /v1/invoice_payments](https://docs.stripe.com/api/invoice-payment/list.md)

## Events

- `invoice_payment.paid`
Occurs when an InvoicePayment is successfully paid.

Invoice Payments represent payments made against invoices. Invoice Payments can be accessed in two ways:

1. By expanding the `payments` field on the [Invoice](https://docs.stripe.com/api/invoices/object.md#invoice_object-payments) resource.
2. By using the Invoice Payment retrieve and list endpoints.

Invoice Payments include the mapping between payment objects, such as Payment Intent, and Invoices. This resource and its endpoints allows you to easily track if a payment is associated with a specific invoice and monitor the allocation details of the payments.
