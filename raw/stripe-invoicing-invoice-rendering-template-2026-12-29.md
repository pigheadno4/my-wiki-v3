<!-- Source URL: https://docs.stripe.com/invoicing/invoice-rendering-template -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Invoice rendering templates

Use invoice rendering templates to personalize your invoice appearance for different customers

You can tailor content on your invoices for specific groups of customers. Examples might include:

- Displaying specific text in your invoice’s footer field for customers from a particular country
- Displaying a specific memo note for customers with a particular revenue channel
- Grouping line items in a certain manner for customers with complex transactions

This guide describes how you can use invoice rendering templates to:

- Store and reuse common values for invoice fields instead of entering them for every relevant invoice
- Store, manage, and update invoice field values that apply to large sets of customers
- Configure Line Item Grouping rules, which can’t be set outside of invoice rendering templates
- For subscription invoices, customize invoice values without interacting directly with the invoice

## Set up invoice rendering templates

You can create invoice rendering templates only in the Dashboard. You can’t create them using the API.

1. Go to **Settings** > **Billing** > **Invoices** > [Templates](https://dashboard.stripe.com/settings/billing/invoices/templates).
2. Click **Create template**, or select an existing template.
3. Enter a name and configure the memo, footer, custom fields, or [line item groups](https://docs.stripe.com/invoicing/group-line-items.md) you want to use.

## Optional: Customize PDF layout and content

This step is optional. Use the Dashboard template editor to change the order of supported sections on invoice PDFs and add custom content.

In your template, select a section in the list, then use the arrows under **Position** to move it. You can also drag it to another position.

### Add custom content 

Click **Add custom content**, then select a **Content type**:

- **Static**: Enter plain text in **Content** to display the same text on each invoice.
- **Dynamic**: Use a Common Expression Language (CEL)  expression in **Content** to show different text based on invoice or customer information, such as customer country or metadata.

Move the block with the **Position** arrows or by dragging it. Select a custom content block to **Duplicate** or **Delete** it. A template supports up to 12 custom content blocks. Content is plain text, without HTML formatting.

### Write dynamic content 

You can use dynamic content to display different text to different users based on conditions. You can write dynamic content using a CEL expression. For example, you can write a CEL expression which displays a different footer on the invoice depending on the size of the invoice.

#### Example: Choose contact information by invoice amount 

Use `invoice.total` to choose contact information based on the invoice amount. This integer is in the currency’s minor unit. For USD, `100000` cents is 1,000 USD. This illustrative rule shows a billing email for USD invoices at or above that amount, and a general support email for smaller USD invoices or any other currency.

```cel
invoice.currency == "usd" && invoice.total >= 100000 ? "Contact our billing team at billing@example.com" : "Contact support at support@example.com"
```

The `&&` operator requires both the currency and amount checks to pass before selecting the billing email. Replace the placeholder email addresses with your own contact details, and adjust the USD threshold to suit your business.

#### Example: Select terms by billing country 

Show one set of terms when the customer’s country is the US and show different terms for different customer countries.

```cel
invoice.customer_address.country == "US" ? "Example US terms of service" : "Example non-US terms of service"
```

The expression uses the text after `?` for the US and the text after `:` for other countries.

#### Example: Show a shipping ID 

This example displays a shipping ID stored in the invoice’s `shipping_id` metadata field. If the value is `SHIP-48213`, it displays `Shipping ID: SHIP-48213`.

```cel
"shipping_id" in invoice.metadata ? "Shipping ID: " + invoice.metadata["shipping_id"] : "No shipping ID provided"
```

The `in` check protects against a missing value. The `?` and `:` separate the text to use when the check succeeds from the fallback text. Quotes mark fixed text, and `+` joins it to the saved ID.

## Preview and save your template

1. Select an invoice under **Preview invoice using** to check the result. Values set directly on that invoice override the corresponding template values.
2. Click **Create invoice template** or **Update invoice template** to save.

## Apply invoice rendering templates to invoices

#### Dashboard

In the Dashboard, you can apply a template to invoices in the following ways:

- In the Invoice editor
- In the Subscriptions editor, to apply to all invoices associated with the subscription
- In a customer’s invoice settings, to apply to all future invoices associated with that customer

#### API

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

#### Accounts v2

With the API, you can apply a template to invoices in the following ways:

- When you create a draft invoice using the [Invoicing API](https://docs.stripe.com/api/invoices/create.md#create-rendering-template):

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d collection_method=send_invoice \
  -d days_until_due=30 \
  -d "rendering[template]={{INVOICE_RENDERING_TEMPLATE_ID}}"
```

- When you create or update a customer-configured `Account`, use [configuration.customer.billing.invoice.rendering.template](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-customer-billing-invoice-rendering-template) to apply a template to all future invoices associated with that customer, including subscription-generated invoices:

```curl
curl -X POST https://api.stripe.com/v2/core/accounts \
  -H "Authorization: Bearer <<YOUR_SECRET_KEY>>" \
  -H "Stripe-Version: 2026-12-16.preview" \
  --json '{
    "contact_email": "jenny.rosen@example.com",
    "display_name": "Jenny Rosen",
    "configuration": {
        "customer": {
            "billing": {
                "invoice": {
                    "rendering": {
                        "template": "{{INVOICE_RENDERING_TEMPLATE_ID}}"
                    }
                }
            }
        }
    },
    "include": [
        "configuration.customer"
    ]
  }'
```

#### Customers v1

With the API, you can apply a template to invoices in the following ways:

- When you create a draft invoice using the [Invoicing API](https://docs.stripe.com/api/invoices/create.md#create-rendering-template):

```curl
curl https://api.stripe.com/v1/invoices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d collection_method=send_invoice \
  -d days_until_due=30 \
  -d "rendering[template]={{INVOICE_RENDERING_TEMPLATE_ID}}"
```

- When you create or update a `Customer`, use [invoice_settings.rendering_options.template](https://docs.stripe.com/api/customers/create.md#create_customer-invoice_settings-rendering_options-template) to apply a template to all future invoices associated with that customer, including subscription-generated invoices:

```curl
curl https://api.stripe.com/v1/customers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "name=Jenny Rosen" \
  -d "invoice_settings[rendering_options][template]={{INVOICE_RENDERING_TEMPLATE_ID}}"
```

You can’t use the API to apply invoice templates directly to subscriptions, subscription schedules, or quotes. Instead, you can attach a template to a customer to apply to all future invoices associated with that customer, or apply a template to invoices while they’re in draft status.

## Override and update templates

You can configure invoice footer, memo, and custom field values in multiple places. When multiple values can apply to an invoice field, they’re prioritized in the following order, from highest to lowest:

| Priority | Setting | Method |
| --- | --- | --- |
| 1 | On the invoice | Dashboard or API |
| On the subscription | Dashboard only |
| 2 | Template applied to the invoice | Dashboard or API |
| Template applied to the subscription | Dashboard only |
| 3 | Template attached to the customer | Dashboard or API |
| 4 | Invoice settings on the customer | API only |
| 5 | Invoice settings on the account | Dashboard only |

> Defined invoice settings always apply unless overridden by a higher-priority setting. For example, to create a one-time invoice for a customer that overrides the customer’s attached template, you must either apply a different template to the invoice or set the invoice values directly.

When you update or replace a template, the new values apply to all future invoices associated with the template. For example, if you update a value in a customer’s template, the new value applies to all future invoices for that customer’s existing subscriptions unless the subscription template overrides it.
