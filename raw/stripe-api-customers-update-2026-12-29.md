<!-- Source URL: https://docs.stripe.com/api/customers/update -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Update a customer

Updates the specified customer by setting the values of the parameters passed. Any parameters not provided are left unchanged. For example, if you pass the **source** parameter, that becomes the customer’s active source (such as a card) to be used for all charges in the future. When you update a customer to a new valid card source by passing the **source** parameter: for each of the customer’s current subscriptions, if the subscription bills automatically and is in the `past_due` state, then the latest open invoice for the subscription with automatic collection enabled is retried. This retry doesn’t count as an automatic retry, and doesn’t affect the next regularly scheduled payment for the invoice. Changing the **default\_source** for a customer doesn’t trigger this behavior.

This request accepts mostly the same arguments as the customer creation call.

## Prerequisites

Before you can run the following code snippet, you need to call these APIs with the provided parameters to set up the prerequisite API object(s).

1. createCustomer
POST /v1/customers {"name":"Jenny Rosen","email":"jennyrosen@example.com"}

## Request

```curl
curl https://api.stripe.com/v1/customers/{{CUSTOMER_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-12-16.endive" \
  -d "metadata[order_id]=6735"
```

### Response

```json
{
  "id": "cus_NffrFeUfNV2Hib",
  "object": "customer",
  "address": null,
  "balance": 0,
  "created": 1680893993,
  "currency": null,
  "default_source": null,
  "delinquent": false,
  "description": null,
  "email": "jennyrosen@example.com",
  "invoice_prefix": "0759376C",
  "invoice_settings": {
    "custom_fields": null,
    "default_payment_method": null,
    "footer": null,
    "rendering_options": null
  },
  "livemode": false,
  "metadata": {
    "order_id": "6735"
  },
  "name": "Jenny Rosen",
  "next_invoice_sequence": 1,
  "phone": null,
  "preferred_locales": [],
  "shipping": null,
  "tax_exempt": "none",
  "test_clock": null
}
```

## Parameters

- `id` (string, required)
  Unique identifier for the object.

- [`address`](https://docs.stripe.com/api/customers/update.md?query=address) (object, required if calculating taxes)
  The customer’s address. Learn about [country-specific requirements for calculating tax](https://docs.stripe.com/invoicing/taxes.md?dashboard-or-api=dashboard#set-up-customer).

- `balance` (integer, optional)
  An integer amount in the smallest currency unit that represents the customer’s current balance, which affect the customer’s future invoices. A negative amount represents a credit that decreases the amount due on an invoice; a positive amount increases the amount due on an invoice.

- `business_name` (string, optional)
  The customer’s business name. This may be up to *150 characters*.

  The maximum length is 150 characters.

- [`cash_balance`](https://docs.stripe.com/api/customers/update.md?query=cash_balance) (object, optional)
  Balance information and default balance settings for this customer.

- `default_source` (string, optional)
  If you are using payment methods created via the PaymentMethods API, see the [invoice_settings.default_payment_method](https://docs.stripe.com/api/customers/update.md#update_customer-invoice_settings-default_payment_method) parameter.

  Provide the ID of a payment source already attached to this customer to make it this customer’s default payment source.

  If you want to add a new payment source and make it the default, see the [source](https://docs.stripe.com/api/customers/update.md#update_customer-source) property.

  The maximum length is 500 characters.

- `description` (string, optional)
  An arbitrary string that you can attach to a customer object. It is displayed alongside the customer in the dashboard.

- `email` (string, optional)
  Customer’s email address. It’s displayed alongside the customer in your dashboard and can be useful for searching and tracking. This may be up to *512 characters*.

  The maximum length is 512 characters.

- `individual_name` (string, optional)
  The customer’s full name. This may be up to *150 characters*.

  The maximum length is 150 characters.

- `invoice_prefix` (string, optional)
  The prefix for the customer used to generate unique invoice numbers. Must be 1–12 uppercase letters or numbers.

- [`invoice_settings`](https://docs.stripe.com/api/customers/update.md?query=invoice_settings) (object, optional)
  Default invoice settings for this customer.

- [`marketing_attributions`](https://docs.stripe.com/api/customers/update.md?query=marketing_attributions) (array of objects, optional)
  Advertising attribution information for this customer. Up to 10 attributions are supported, and they can only be set once.

- `metadata` (map, optional)
  Set of [key-value pairs](https://docs.stripe.com/api/metadata.md) that you can attach to an object. This can be useful for storing additional information about the object in a structured format. Individual keys can be unset by posting an empty value to them. All keys can be unset by posting an empty value to `metadata`.

- `name` (string, optional)
  The customer’s full name or business name.

  The maximum length is 256 characters.

- `next_invoice_sequence` (integer, optional)
  The sequence to be used on the customer’s next invoice. Defaults to 1.

- `phone` (string, optional)
  The customer’s phone number.

  The maximum length is 20 characters.

- `preferred_locales` (array of strings, optional)
  Customer’s preferred languages, ordered by preference.

- [`shipping`](https://docs.stripe.com/api/customers/update.md?query=shipping) (object, optional)
  The customer’s shipping information. Appears on invoices emailed to this customer.

- `source` (string, optional)
  The source can be a [Token](https://docs.stripe.com/api/customers/update.md#tokens) or a [Source](https://docs.stripe.com/api/customers/update.md#sources), as returned by [Elements](https://docs.stripe.com/elements.md). You must provide a source if the customer does not already have a valid source attached, and you are subscribing the customer to be charged automatically for a plan that is not free.

  Passing `source` will create a new source object, make it the customer default source, and delete the old customer default if one exists. If you want to add an additional source, instead use the [card creation API](https://docs.stripe.com/api/customers/update.md#create_card) to add the card and then the [customer update API](https://docs.stripe.com/api/customers/update.md#update_customer) to set it as the default.

  Whenever you attach a card to a customer, Stripe will automatically validate the card.

- [`tax`](https://docs.stripe.com/api/customers/update.md?query=tax) (object, recommended if calculating taxes)
  Tax details about the customer.

- `tax_exempt` (enum, optional)
  The customer’s tax exemption. One of `none`, `exempt`, or `reverse`.
Possible enum values:
  - `exempt`
  - `none`
  - `reverse`

## Returns

Returns the customer object if the update succeeded. Raises [an error](https://docs.stripe.com/api/errors.md) if update parameters are invalid (for example, specifying an invalid source).
