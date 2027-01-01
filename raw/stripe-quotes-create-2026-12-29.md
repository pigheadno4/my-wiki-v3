<!-- Source URL: https://docs.stripe.com/quotes/create -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Create and send a quote

Learn how to create, send, and accept a quote.

A quote is a way to show prospective or existing customers the costs for a set of products and services. Quotes show the cost of either a one-off *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice) or *subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis). Create and finalize a quote, then download its PDF and email it to your customer for review. After your customer agrees to the quote, mark it as accepted. Stripe then creates an invoice, subscription, or subscription schedule.

## Access live quotes 

You can test quotes in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes). To finalize, download, or accept live-mode quotes for one-time invoices through the API or Dashboard, you need [Invoicing Plus](https://stripe.com/invoicing/pricing). Live-mode quotes for subscriptions are included with [Stripe Billing](https://stripe.com/billing/subscriptions/pricing).

To sign up for a plan, log in to the Stripe Dashboard and go to [Your plans](https://dashboard.stripe.com/settings/plans).

## Create a quote

Create a quote for your customer, configure its line items, and finalize it when you’re ready for the customer to review it.

#### Dashboard

1. Open the [quote editor](https://dashboard.stripe.com/test/quotes/create).
2. Select an existing customer or add a new customer.
3. In **Items**, select a product or add one. Before you finalize the quote, optionally [add a coupon](https://docs.stripe.com/quotes/create.md#add-discount-dashboard) or [add tax](https://docs.stripe.com/quotes/create.md#add-tax-dashboard).
4. Choose an expiration date.
5. (Optional) Write a memo. In **Advanced options**, add a custom header and footer. You can set default text for future quotes in the [quote template](https://dashboard.stripe.com/settings/billing/quote).
6. Click **Download preview** to preview the PDF. Draft previews use a placeholder quote number. Finalizing the quote assigns its number.
7. Click **Finalize quote**.

### Add a coupon 

Apply a coupon while the quote is still a draft. If you don’t have a coupon, [create one](https://docs.stripe.com/billing/subscriptions/coupons.md#create-a-coupon) first.

1. With a customer and products selected in the quote editor, click **Add coupon**.
2. In the **Add coupon** dialog, click **Select a coupon…** and choose the coupon.
3. Click **Submit** and review the updated total.

Check that the coupon supports the quote’s currency and applies to the products you’re quoting. For recurring prices, review the coupon’s duration: a coupon for a single invoice doesn’t discount every future invoice.

### Add tax 

Choose automatic tax or manual tax rates before you finalize the quote:

- **Automatic tax**: [Set up Stripe Tax](https://docs.stripe.com/tax/set-up.md), then turn on **Collect tax automatically** in the quote editor. Review the customer’s address and the calculated tax.
- **Manual tax**: Turn off **Collect tax automatically**, then click **Add tax manually**. In the **Add default tax** dialog, select the tax rates and click **Add tax**. To apply a rate to a specific product instead, use **Add product tax** on that item’s row.

Don’t combine automatic tax with manual tax rates. Default manual tax rates apply only to items that don’t have their own tax rates. Make sure the price’s tax behavior matches whether the manual rate includes or excludes tax. If automatic tax can’t determine the customer’s location, update their address before finalizing the quote.

#### API

If you use a restricted API key, grant it the `quote_write` permission to create, update, finalize, accept, or cancel quotes. Grant only the additional permissions needed for other resources you create, such as customers, coupons, or tax rates. See the [API permissions reference](https://docs.stripe.com/keys/permissions-reference.md) and [best practices for managing API keys](https://docs.stripe.com/keys-best-practices.md).

### Create a customer 

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

Before finalizing a quote, attach an object that represents your customer: either a customer-configured [Account](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-customer) or a [Customer](https://docs.stripe.com/api/customers/object.md). Use an existing customer or create one and store its ID for later use.

### Create a draft quote 

Create a draft quote with [customer_account](https://docs.stripe.com/api/quotes/create.md#create_quote-customer_account) or [customer](https://docs.stripe.com/api/quotes/create.md#create_quote-customer), and [line_items](https://docs.stripe.com/api/quotes/create.md#create_quote-line_items). You can omit these when creating a draft, but you must add a customer and at least one line item before finalizing. Learn how to [set up your product catalog](https://docs.stripe.com/products-prices.md) to use prices with quotes.

Specify a [price](https://docs.stripe.com/api/quotes/create.md#create_quote-line_items-price) and [quantity](https://docs.stripe.com/api/quotes/create.md#create_quote-line_items-quantity) for each line item. The following example combines five monthly software licenses with a one-time installation fee.

A newly created quote has a `draft` status. You can modify draft quotes by adding or removing [line items](https://docs.stripe.com/api/quotes/update.md#update_quote-line_items).

#### Accounts v2

```curl
curl https://api.stripe.com/v1/quotes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d "line_items[0][price]={{RECURRING_PRICE_ID}}" \
  -d "line_items[0][quantity]=5" \
  -d "line_items[1][price]={{ONE_TIME_PRICE_ID}}"
```

#### Customers v1

```curl
curl https://api.stripe.com/v1/quotes \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "line_items[0][price]={{RECURRING_PRICE_ID}}" \
  -d "line_items[0][quantity]=5" \
  -d "line_items[1][price]={{ONE_TIME_PRICE_ID}}"
```

Customize the PDF with a [header](https://docs.stripe.com/api/quotes/create.md#create_quote-header), [footer](https://docs.stripe.com/api/quotes/create.md#create_quote-footer), and [description](https://docs.stripe.com/api/quotes/create.md#create_quote-description). Set defaults for these fields in the [Quote template](https://dashboard.stripe.com/settings/billing/quote).

### Add a coupon 

[Create a coupon](https://docs.stripe.com/api/coupons/create.md), then pass its ID in `discounts[0][coupon]` when you create or update the draft quote. Attach the customer before applying the discount.

Check the coupon’s currency, eligible products, and duration before finalizing. For example, a coupon with `duration=once` doesn’t discount every invoice on the resulting subscription.

### Add tax 

Choose one tax calculation method:

- **Automatic tax**: [Set up Stripe Tax](https://docs.stripe.com/tax/set-up.md), attach a customer with a valid tax location, and set `automatic_tax[enabled]` to `true`. The setting applies to the quote and the resulting invoices and subscriptions.
- **Manual tax**: [Create tax rates](https://docs.stripe.com/api/tax_rates/create.md) and pass their IDs in `default_tax_rates`. These rates apply to line items that don’t have their own `tax_rates`. To override them for an item, set `line_items[n][tax_rates]` on that item.

Don’t combine automatic tax with manual tax rates. For automatic tax, make sure each price’s tax behavior specifies whether it includes or excludes tax, either on the price or through your default tax settings. For manual tax, make sure the rate’s inclusive or exclusive setting matches the price’s tax behavior. Resolve missing customer location information before finalizing the quote.

### Configure a subscription 

To create a subscription using a quote, add at least one line item with a recurring price. If the quote’s [computed.recurring](https://docs.stripe.com/api/quotes/object.md#quote_object-computed-recurring) field isn’t `null`, Stripe creates a subscription or subscription schedule when you mark the quote as accepted.

Configure the subscription with [subscription_data](https://docs.stripe.com/api/quotes/create.md#create_quote-subscription_data). For example, set [trial_period_days](https://docs.stripe.com/api/quotes/create.md#create_quote-subscription_data-trial_period_days) to specify the trial’s duration in days.

```curl
curl https://api.stripe.com/v1/quotes/{{QUOTE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "subscription_data[trial_period_days]=7"
```

To charge your customer automatically, [collect their payment details](https://docs.stripe.com/payments/checkout/save-and-reuse.md) and set a default payment method before payment is due. The quote’s [collection_method](https://docs.stripe.com/api/quotes/create.md#create_quote-collection_method) defaults to `charge_automatically`, but this setting doesn’t collect a payment method for you.

When you mark a quote as accepted without a future effective date, Stripe creates a subscription and a first invoice in the `draft` status with `auto_advance=true`. A subscription with a trial starts in the `trialing` status instead of `active`. Invoice finalization timing depends on your invoice settings and webhook responses.

#### Create a subscription schedule from a quote 

To start the subscription later, set [subscription_data.effective_date](https://docs.stripe.com/api/quotes/create.md#create_quote-subscription_data-effective_date) to a future Unix timestamp. Stripe creates a [subscription schedule](https://docs.stripe.com/billing/subscriptions/subscription-schedules.md) when you mark the quote as accepted. Replace the example timestamp with your desired start date:

```curl
curl https://api.stripe.com/v1/quotes/{{QUOTE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "subscription_data[effective_date]=1893456000"
```

### Finalize a quote 

When you’re ready to send the quote, use the [Finalize a quote method](https://docs.stripe.com/api/quotes/finalize.md) to move it from `draft` to `open`. You must attach a customer before finalizing.

```curl
curl -X POST https://api.stripe.com/v1/quotes/{{QUOTE_ID}}/finalize \
  -u "<<YOUR_SECRET_KEY>>:"
```

Finalizing a quote assigns a [quote number](https://docs.stripe.com/quotes.md#finalize) and emits a `quote.finalized` event.

## Download a quote PDF

Download the finalized quote as a PDF and attach it to an email for your customer to review before you mark it as accepted. Keep the quote in the `open` status while your customer reviews it. 

#### Dashboard

1. Go to the [Quotes](https://dashboard.stripe.com/quotes) page in the Dashboard.
2. Select the finalized quote.
3. In the **Summary** section, click **Quote PDF** to download it.

Attach the PDF to an email for your customer to review. After the customer agrees to the terms, mark the quote as accepted in the Dashboard or with the API.

For a draft quote, use **Download preview** in the quote editor instead. A preview doesn’t finalize the quote. Keep the finalized quote in the `open` status while your customer reviews it.

#### API

If you use a restricted API key only to [download quote PDFs](https://docs.stripe.com/api/quotes/pdf.md), grant it the `quote_read` permission. This operation doesn’t require `quote_write`.

```curl
curl https://files.stripe.com/v1/quotes/{{QUOTE_ID}}/pdf \
  -u "<<YOUR_SECRET_KEY>>:"
```

The PDF method returns a stream of PDF bytes instead of JSON.
![Quote PDF](https://b.stripecdn.com/docs-statics-srv/assets/generated-quote-pdf.712c5fe734adfbfbc1a7efc136e00636.png)

The generated quote PDF

## Mark a quote as accepted

After your customer agrees to the quote, mark it as accepted to create an invoice, subscription, or subscription schedule.

#### Dashboard

Convert a finalized, `open` quote to an invoice or subscription to mark it as accepted. A quote with only one-time prices creates a one-off invoice. A quote with at least one recurring price creates a subscription or subscription schedule.

### Convert a quote to an invoice 

1. Open the quote’s details page in the Dashboard, then click **Convert to invoice** to mark the quote as accepted and create a draft invoice.
2. In the invoice editor that opens, modify the draft invoice as needed.
3. Email the invoice or automatically charge the customer.

### Convert a quote to a subscription 

1. Open the quote’s details page in the Dashboard, then click **Convert to subscription**.
2. Choose **Start subscription immediately** or **Schedule subscription start date**.
3. Review the subscription details and payment settings, then click **Create subscription**.

For an immediate start, Stripe creates a subscription and a draft invoice with automatic finalization enabled. A subscription with a trial starts in the `trialing` status. Invoice finalization timing depends on your invoice settings and webhook responses. For a future start date, Stripe creates a subscription schedule.

Depending on the subscription’s payment terms, Stripe collects payment by either charging the customer’s payment method on file or sending them an invoice.

#### API

Mark the `open` quote as `accepted`. Stripe automatically creates an invoice, subscription, or subscription schedule, depending on the quote’s [recurring prices and effective date](https://docs.stripe.com/quotes.md#accept). For a quote without recurring prices, Stripe creates an invoice in the `draft` status with `auto_advance` set to `false`. You can modify the invoice before finalizing and [sending it to your customer](https://docs.stripe.com/invoicing/integration.md). 

```curl
curl -X POST https://api.stripe.com/v1/quotes/{{QUOTE_ID}}/accept \
  -u "<<YOUR_SECRET_KEY>>:"
```

Accepting a quote emits a `quote.accepted` event.

## Optional: Cancel a quote

If your customer rejects the quote or you no longer want it to be valid, cancel the `draft` or `open` quote. Quotes also cancel automatically when they reach their expiration date. You can’t accept canceled quotes.

#### Dashboard

1. In the Stripe Dashboard, go to the [Quotes](https://dashboard.stripe.com/quotes) page.
2. Select the quote you want to cancel.
3. On the quote details page, click the overflow menu (⋯), then click **Cancel quote**.

#### API

Cancel the quote with the [Cancel a quote method](https://docs.stripe.com/api/quotes/cancel.md).

```curl
curl -X POST https://api.stripe.com/v1/quotes/{{QUOTE_ID}}/cancel \
  -u "<<YOUR_SECRET_KEY>>:"
```

Canceling a quote emits a `quote.canceled` event.

## See also

- [How quotes work](https://docs.stripe.com/quotes.md)
- [Renegotiate a quote](https://docs.stripe.com/quotes/clone.md)
