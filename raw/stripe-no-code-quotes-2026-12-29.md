<!-- Source URL: https://docs.stripe.com/no-code/quotes -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Send quotes

Send a quote and convert it to a payment or subscription.

- **Compatible with:** Subscriptions, invoices
- **Requires:** Stripe account
- **Good for:** Online sellers, individual creators, solo entrepreneurs, early-stage startups
- **Pricing:** [Pay-as-you-go](https://stripe.com/pricing), [Stripe Billing pricing](https://stripe.com/billing/pricing) for recurring payments, [Invoicing pricing](https://stripe.com/invoicing/pricing) for advanced invoicing features

Use quotes to provide price estimates to your customers that you can convert into *invoices* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice) or *subscriptions* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis). You can combine recurring and one-off line items, including any discounts or taxes.
![Quote PDF](https://b.stripecdn.com/docs-statics-srv/assets/quote-pdf.fbd3abb09a59b6be9f1c692ab402691c.png)

The generated quote PDF

## Create a quote

1. Open the [quote editor](https://dashboard.stripe.com/test/quotes/create).
2. Select an existing customer or add a new customer.
3. In **Items**, select a product or add one. Before you finalize the quote, optionally [add a coupon](https://docs.stripe.com/no-code/quotes.md#add-discount-dashboard) or [add tax](https://docs.stripe.com/no-code/quotes.md#add-tax-dashboard).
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

## Download a quote PDF

1. Go to the [Quotes](https://dashboard.stripe.com/quotes) page in the Dashboard.
2. Select the finalized quote.
3. In the **Summary** section, click **Quote PDF** to download it.

Attach the PDF to an email for your customer to review. After the customer agrees to the terms, mark the quote as accepted in the Dashboard or with the API.

For a draft quote, use **Download preview** in the quote editor instead. A preview doesn’t finalize the quote. Keep the finalized quote in the `open` status while your customer reviews it.

## Mark a quote as accepted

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

## See also

- [Accessing quotes](https://support.stripe.com/questions/how-to-access-quotes)
- [How quotes work](https://docs.stripe.com/quotes.md)
