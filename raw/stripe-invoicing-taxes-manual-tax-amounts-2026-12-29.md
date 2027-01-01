<!-- Source URL: https://docs.stripe.com/invoicing/taxes/manual-tax-amounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Use tax amounts from unsupported systems with Stripe Billing

Use taxes calculated from an unsupported external system with Stripe Invoices.

If you use a third-party tax engine that doesn’t have a supported app in the [Stripe App Marketplace](https://docs.stripe.com/tax/third-party-apps.md) to calculate tax, you can manually set tax amounts on your invoices with the [tax_amounts](https://docs.stripe.com/api/invoice-line-item/update.md#update_line-tax_amounts) parameter.

To let Stripe calculate tax for you, use [Stripe Tax](https://docs.stripe.com/tax.md).

## Create an invoice with manual tax amounts 

This section describes adding manual tax amounts to invoice line items.

### Create an invoice with an invoice item 

The first step is to create an invoice. We assume you already have a customer created, but if you don’t, please reference the [customers](https://docs.stripe.com/invoicing/customer.md) guide.

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}"
```

Manual tax amounts can only be added to invoice line items, so add an invoice item to the invoice.

```curl
curl https://api.stripe.com/v1/invoiceitems \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "invoice={{INVOICE_ID}}" \
  -d amount=100 \
  -d currency=usd
```

### Update the invoice line item with tax amounts 

Use the [tax_amounts](https://docs.stripe.com/api/invoice-line-item/update.md#update_line-tax_amounts) parameter to directly set the tax amounts when you [update invoice line items](https://docs.stripe.com/api/invoices/update_line.md). You have to provide [tax_rate_data](https://docs.stripe.com/api/invoice-line-item/update.md#update_line-tax_amounts-tax_rate_data) with `tax_amounts` to ensure the relevant information is displayed to the customer. The following example shows how to update an invoice line item with the `tax_amounts` field:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/lines/{{LINE_ITEM_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "tax_amounts[0][amount]=10" \
  -d "tax_amounts[0][taxable_amount]=100" \
  -d "tax_amounts[0][tax_rate_data][percentage]=10" \
  -d "tax_amounts[0][tax_rate_data][inclusive]=false" \
  -d "tax_amounts[0][tax_rate_data][tax_type]=sales_tax" \
  -d "tax_amounts[0][tax_rate_data][display_name]=Sales Tax" \
  -d "tax_amounts[0][tax_rate_data][description]=Texas Sales Tax" \
  -d "tax_amounts[0][tax_rate_data][jurisdiction]=Texas" \
  -d "tax_amounts[0][tax_rate_data][jurisdiction_level]=state" \
  -d "tax_amounts[0][tax_rate_data][country]=US" \
  -d "tax_amounts[0][tax_rate_data][state]=TX"
```

All of the fields under `tax_amounts` are required except for `description`, `jurisdiction`, `jurisdiction_level`, `country`, `state`, `tax_type`, and `taxability_reason`. The [invoice line item object](https://docs.stripe.com/api/invoice-line-item/object.md) returns the tax amounts in its `taxes` field.

```json
{
  "id": "{{LINE_ITEM_ID}}",
  "object": "line_item",
  "amount": 100,
  "currency": "usd",
  ...
  "subtotal": 100,
  "taxes": [
    {
      "amount": 10,
      "tax_behavior": "exclusive",
      "tax_rate_details": {
        "tax_rate": "txr_0Ns7kW589O8KAxCGXoi7EAuS"
      },
      "taxability_reason": "not_available",
      "taxable_amount": 100,
      "type": "tax_rate_details"
    }
  ],
  ...
}
```

> Stripe automatically creates or reuses an existing tax rate based on `tax_rate_data`. However, Stripe calculates tax amounts on the invoice based only on the amount parameter. Other values, such as tax rate, are only used for rendering purposes to be shown on the invoice. No validations are run on these fields to make sure they’re consistent with the tax amounts specified.

### Finalize the invoice 

After all of the invoice line items are updated with tax amounts, you need to finalize the invoice. Tax amounts can’t change after the invoice is finalized. Refer to the [edit invoice](https://docs.stripe.com/invoicing/invoice-edits.md) guide if you need to modify the invoice after finalization.

```curl
curl -X POST https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

## Stripe automatically creates tax-rates 

For manual tax amounts, Stripe requires information about the corresponding tax rate. The tax rate is only used to display information to customers. It isn’t used in any calculations.

Stripe automatically creates tax rate objects in the background based on `tax_rate_data`. If the same tax rate data is passed in multiple times, Stripe references the existing tax rate object instead of creating another one. The following fields are used to deduplicate the tax rate: `percentage`, `inclusive`, `display_name`, `jurisdiction`, `jurisdiction_level`, `country`, `state`, and `tax_type`. In this example, assume a second invoice line item was updated on the invoice from the previous section with the same `tax_rate_data`.

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/lines/{{SECOND_LINE_ITEM_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "tax_amounts[0][amount]=50" \
  -d "tax_amounts[0][taxable_amount]=500" \
  -d "tax_amounts[0][tax_rate_data][percentage]=10" \
  -d "tax_amounts[0][tax_rate_data][inclusive]=false" \
  -d "tax_amounts[0][tax_rate_data][tax_type]=sales_tax" \
  -d "tax_amounts[0][tax_rate_data][display_name]=Sales Tax" \
  -d "tax_amounts[0][tax_rate_data][description]=Texas Sales Tax" \
  -d "tax_amounts[0][tax_rate_data][jurisdiction]=Texas" \
  -d "tax_amounts[0][tax_rate_data][jurisdiction_level]=state" \
  -d "tax_amounts[0][tax_rate_data][country]=US" \
  -d "tax_amounts[0][tax_rate_data][state]=TX"
```

```json
{
  "id": "{{SECOND_LINE_ITEM_ID}}",
  "object": "line_item",
  "amount": 500,
  "currency": "usd",
  ...
  "subtotal": 500,
  "taxes": [
    {
      "amount": 50,
      "tax_behavior": "exclusive",
      "tax_rate_details": {
        "tax_rate": "txr_0Ns7kW589O8KAxCGXoi7EAuS"
      },
      "taxability_reason": "not_available",
      "taxable_amount": 500,
      "type": "tax_rate_details"
    }
  ],
  ...
}
```

Both invoice line items have the same tax rate ID in `taxes[].tax_rate_details.tax_rate`. Stripe handles the tax rate creation and deduplication to minimize the burden on businesses. While the `tax_rate` ID maps to a valid tax rate object, the `tax_rates` parameter normally doesn’t accept an ID mapped to an automatically created tax rate. The only exception to that rule is [create a CreditNote](https://docs.stripe.com/api/credit_notes/create.md).

## Issue a credit note 

Credit notes allow for adjustments on invoices without needing to void an invoice. When issuing a credit note for an invoice line item with manual tax amounts, the API requires additional information to accurately create it.

### Create credit note 

The create credit note endpoint also accepts the `tax_amounts` parameter. The field is required when the corresponding invoice line item has manual tax amounts. This ensures accurate accounting of the credit note and maintains consistency with your invoices.

```curl
curl https://api.stripe.com/v1/credit_notes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "invoice={{INVOICE_ID}}" \
  -d reason=duplicate \
  -d "lines[0][type]=invoice_line_item" \
  -d "lines[0][invoice_line_item]={{LINE_ITEM_ID}}" \
  -d "lines[0][tax_amounts][0][amount]=10" \
  -d "lines[0][tax_amounts][0][taxable_amount]=100" \
  -d "lines[0][tax_amounts][0][tax_rate]={{TAX_RATE_ID}}"
```

## Limitations 

Keep in mind the following constraints when working with manual tax amounts.

### Invoice items don’t have tax amounts

Manual tax amounts can only be added to invoice line items.

### taxable_amount and tax_rates aren’t validated

The taxable amount and tax rate data passed in the request are only used for rendering purposes. They’re not validated against the tax amount in the request.

### Can’t mix tax_amounts and tax_rates

An invoice line item can’t have manual tax amounts if it also has a tax rate, and vice versa. Invoice line items also can’t have manual tax amounts if the invoice has a default tax rate or if any of the other invoice line items on the invoice has a tax rate.

### tax_amounts can grow stale when updating other fields

Existing manual tax amounts persist on the invoice line item unless directly edited. This can lead to stale tax amounts when [updating the invoice item](https://docs.stripe.com/api/invoiceitems/update.md) with fields relating to its amount, such as `amount`, `discounts`, or `price`.

### Automatically created tax rates can’t be directly used

Stripe automatically creates tax rate objects for manual tax amounts. These tax rates can’t be directly referenced on invoice or payment-related endpoints, except the credit note endpoint. They also can’t be directly updated and won’t be included on the all tax rates endpoint. However, the tax rate’s data is accessible by calling the retrieve tax rate endpoint with its token.

## See also

- [Collect taxes automatically with Stripe Tax](https://docs.stripe.com/tax.md)
- [Collect taxes with manual tax rates](https://docs.stripe.com/tax/tax-rates.md)
