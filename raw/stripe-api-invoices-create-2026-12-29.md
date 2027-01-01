<!-- Source URL: https://docs.stripe.com/api/invoices/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create an invoice

This endpoint creates a draft invoice for a given customer. The invoice remains a draft until you [finalize](https://docs.stripe.com/api/invoices/finalize.md) the invoice, which allows you to [pay](https://docs.stripe.com/api/invoices/pay.md) or [send](https://docs.stripe.com/api/invoices/send.md) the invoice to your customers.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}

## Request

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d customer={{CUSTOMER_ID}}
```

### Response

```json
{
  "id": "in_1MtHbELkdIwHu7ixl4OzzPMv",
  "object": "invoice",
  "account_country": "US",
  "account_name": "Stripe Docs",
  "account_tax_ids": null,
  "amount_due": 0,
  "amount_paid": 0,
  "amount_overpaid": 0,
  "amount_remaining": 0,
  "amount_shipping": 0,
  "application": null,
  "attempt_count": 0,
  "attempted": false,
  "auto_advance": false,
  "automatic_tax": {
    "enabled": false,
    "liability": null,
    "status": null
  },
  "billing_reason": "manual",
  "collection_method": "charge_automatically",
  "created": 1680644467,
  "currency": "usd",
  "custom_fields": null,
  "customer": "cus_NeZwdNtLEOXuvB",
  "customer_address": null,
  "customer_email": "jennyrosen@example.com",
  "customer_name": "Jenny Rosen",
  "customer_phone": null,
  "customer_shipping": null,
  "customer_tax_exempt": "none",
  "customer_tax_ids": [],
  "default_payment_method": null,
  "default_source": null,
  "default_tax_rates": [],
  "description": null,
  "discounts": [],
  "due_date": null,
  "ending_balance": null,
  "footer": null,
  "from_invoice": null,
  "hosted_invoice_url": null,
  "invoice_pdf": null,
  "issuer": {
    "type": "self"
  },
  "last_finalization_error": null,
  "latest_revision": null,
  "lines": {
    "object": "list",
    "data": [],
    "has_more": false,
    "total_count": 0,
    "url": "/v1/invoices/in_1MtHbELkdIwHu7ixl4OzzPMv/lines"
  },
  "livemode": false,
  "metadata": {},
  "next_payment_attempt": null,
  "number": null,
  "on_behalf_of": null,
  "parent": null,
  "payment_settings": {
    "default_mandate": null,
    "payment_method_options": null,
    "payment_method_types": null
  },
  "period_end": 1680644467,
  "period_start": 1680644467,
  "post_payment_credit_notes_amount": 0,
  "pre_payment_credit_notes_amount": 0,
  "receipt_number": null,
  "shipping_cost": null,
  "shipping_details": null,
  "starting_balance": 0,
  "statement_descriptor": null,
  "status": "draft",
  "status_transitions": {
    "finalized_at": null,
    "marked_uncollectible_at": null,
    "paid_at": null,
    "voided_at": null
  },
  "subtotal": 0,
  "subtotal_excluding_tax": 0,
  "test_clock": null,
  "total": 0,
  "total_discount_amounts": [],
  "total_excluding_tax": 0,
  "total_taxes": [],
  "webhooks_delivered_at": 1680644467
}
```

## Parameters

- `account_tax_ids` (array of strings, optional)
  The account tax IDs associated with the invoice. Only editable when the invoice is a draft.

- `application_fee_amount` (integer, optional)
  A fee in the smallest currency unit that will be applied to the invoice and transferred to the application owner’s Stripe account. The request must be made with an OAuth key or the Stripe-Account header in order to take an application fee. For more information, see the application fees [documentation](https://docs.stripe.com/billing/invoices/connect.md#collecting-fees).

- `auto_advance` (boolean, optional)
  Controls whether Stripe performs [automatic collection](https://docs.stripe.com/invoicing/integration/automatic-advancement-collection.md) of the invoice. If `false`, the invoice’s state doesn’t automatically advance without an explicit action. Defaults to false.

- [`automatic_tax`](https://docs.stripe.com/api/invoices/create.md?query=automatic_tax) (object, optional)
  Settings for automatic tax lookup for this invoice.

- `automatically_finalizes_at` (timestamp, optional)
  The time when this invoice should be scheduled to finalize (up to 5 years in the future). The invoice is finalized at this time if it’s still in draft state.

- `collection_method` (enum, optional)
  Either `charge_automatically`, or `send_invoice`. When charging automatically, Stripe will attempt to pay this invoice using the default source attached to the customer. When sending an invoice, Stripe will email this invoice to the customer with payment instructions. Defaults to `charge_automatically`.
Possible enum values:
  - `charge_automatically`
  - `send_invoice`

- `currency` (enum, optional)
  The currency to create this invoice in. Defaults to that of `customer` if not specified.

- [`custom_fields`](https://docs.stripe.com/api/invoices/create.md?query=custom_fields) (array of objects, optional)
  A list of up to 4 custom fields to be displayed on the invoice.

- `customer` (string, required unless from_invoice is provided)
  The ID of the customer to bill.

- `customer_account` (string, optional)
  The ID of the account to bill.

- `days_until_due` (integer, optional)
  The number of days from when the invoice is created until it is due. Valid only for invoices where `collection_method=send_invoice`.

- `default_payment_method` (string, optional)
  ID of the default payment method for the invoice. It must belong to the customer associated with the invoice. If not set, defaults to the subscription’s default payment method, if any, or to the default payment method in the customer’s invoice settings.

- `default_source` (string, optional)
  ID of the default payment source for the invoice. It must belong to the customer associated with the invoice and be in a chargeable state. If not set, defaults to the subscription’s default source, if any, or to the customer’s default source.

- `default_tax_rates` (array of strings, optional)
  The tax rates that will apply to any line item that does not have `tax_rates` set.

- `description` (string, optional)
  An arbitrary string attached to the object. Often useful for displaying to users. Referenced as ‘memo’ in the Dashboard.

- [`discounts`](https://docs.stripe.com/api/invoices/create.md?query=discounts) (array of objects, optional)
  The coupons and promotion codes to redeem into discounts for the invoice. If not specified, inherits the discount from the invoice’s customer. Pass an empty string to avoid inheriting any discounts.

- `due_date` (timestamp, optional)
  The date on which payment for this invoice is due. Valid only for invoices where `collection_method=send_invoice`.

- `effective_at` (timestamp, optional)
  The date when this invoice is in effect. Same as `finalized_at` unless overwritten. When defined, this value replaces the system-generated ‘Date of issue’ printed on the invoice PDF and receipt.

- `footer` (string, optional)
  Footer to be displayed on the invoice.

- [`from_invoice`](https://docs.stripe.com/api/invoices/create.md?query=from_invoice) (object, required unless customer is provided)
  Revise an existing invoice. The new invoice will be created in `status=draft`. See the [revision documentation](https://docs.stripe.com/invoicing/invoice-revisions.md) for more details.

- [`issuer`](https://docs.stripe.com/api/invoices/create.md?query=issuer) (object, optional)
  The connected account that issues the invoice. The invoice is presented with the branding and support information of the specified account.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `number` (string, optional)
  Set the number for this invoice. If no number is present then a number will be assigned automatically when the invoice is finalized. In many markets, regulations require invoices to be unique, sequential and / or gapless. You are responsible for ensuring this is true across all your different invoicing systems in the event that you edit the invoice number using our API. If you use only Stripe for your invoices and do not change invoice numbers, Stripe handles this aspect of compliance for you automatically.

  The maximum length is 26 characters.

- `on_behalf_of` (string, optional)
  The account (if any) for which the funds of the invoice payment are intended. If set, the invoice will be presented with the branding and support information of the specified account. See the [Invoices with Connect](https://docs.stripe.com/billing/invoices/connect.md) documentation for details.

- [`payment_settings`](https://docs.stripe.com/api/invoices/create.md?query=payment_settings) (object, optional)
  Configuration settings for the PaymentIntent that is generated when the invoice is finalized.

- `pending_invoice_items_behavior` (enum, optional)
  How to handle pending invoice items on invoice creation. Defaults to `exclude` if the parameter is omitted.
Possible enum values:
  - `exclude`
    Always create an empty invoice draft regardless if there are pending invoice items or not.

  - `include`
    Include any pending invoice items, and create an empty draft invoice if no pending invoice items exist.

- [`rendering`](https://docs.stripe.com/api/invoices/create.md?query=rendering) (object, optional)
  The rendering-related settings that control how invoices render in customer-facing interfaces such as the PDF or hosted invoice page.

- [`shipping_cost`](https://docs.stripe.com/api/invoices/create.md?query=shipping_cost) (object, optional)
  Settings for the cost of shipping for this invoice.

- [`shipping_details`](https://docs.stripe.com/api/invoices/create.md?query=shipping_details) (object, optional)
  Shipping details for the invoice. The Invoice PDF will use the `shipping_details` value if it is set, otherwise the PDF will render the shipping address from the customer.

- `statement_descriptor` (string, optional)
  Extra information about a charge for the customer’s credit card statement. It must contain at least one letter. If not specified and this invoice is part of a subscription, the default `statement_descriptor` will be set to the first subscription item’s product’s `statement_descriptor`.

  The maximum length is 22 characters.

- `subscription` (string, optional)
  The ID of the subscription to invoice, if any. If set, the created invoice will only include pending invoice items for that subscription. The subscription’s billing cycle and regular subscription events won’t be affected.

- [`transfer_data`](https://docs.stripe.com/api/invoices/create.md?query=transfer_data) (object, optional)
  If specified, the funds from the invoice will be transferred to the destination and the ID of the resulting transfer will be found on the invoice’s charge.

## Returns

Returns the invoice object. Raises [an error](https://docs.stripe.com/api/errors.md) if the customer ID provided is invalid.
