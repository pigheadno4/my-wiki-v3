<!-- Source URL: https://docs.stripe.com/use-stripe-apps/quickbooks -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe Tax for QuickBooks Online

Calculate tax on your QuickBooks Online invoices and refund receipts with Stripe Tax.

Connect QuickBooks Online to Stripe Tax to calculate tax on your QuickBooks invoices and refund receipts. When you create or update an invoice or refund receipt, Stripe Tax calculates tax for each line item and writes it back to the document in QuickBooks. When you email an invoice or refund receipt from QuickBooks, Stripe Tax records a tax transaction.

Stripe Tax for QuickBooks Online is in private preview.

### Request access to Stripe Tax for QuickBooks Online

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/use-stripe-apps/quickbooks" \
  -d '{"email": "EMAIL", "preview": "tax_quickbooks_connector_preview"}'
```

## Before you begin

Confirm that you have:

- Access to the private preview for Stripe Tax for QuickBooks Online.
- A QuickBooks Online account with [sales tax enabled](https://quickbooks.intuit.com/learn-support/en-us/help-article/sales-taxes/set-sales-tax-quickbooks-online/L2uNuHuYS_US_en_US). You don’t need to create a tax agency in QuickBooks.
- Permission in the Stripe Dashboard to write tax transactions and manage API keys.
- Stripe Tax [configured](https://docs.stripe.com/tax/set-up.md) with your origin address and [tax registrations](https://docs.stripe.com/tax/registering.md).
- A business name entered in QuickBooks for every customer.
- A shipping or billing address on each QuickBooks customer that you invoice.

## Set up product tax

Before using the connector, mark all products as taxable in QuickBooks. Stripe Tax uses each product’s **Product** > **Sales** > **Sales tax category** to map it to a Stripe product tax code. That code determines the product’s tax treatment, together with the customer location and your Stripe tax registrations.

You can override the mapped Stripe product tax code for a product if you need to:

1. Choose the appropriate code from the [Stripe product tax code catalog](https://docs.stripe.com/tax/tax-codes.md).
2. In QuickBooks, open the product and go to **Product** > **Basic info** > **Category**.
3. Set **Category** to the Stripe product tax code, then save the product.

## Connect QuickBooks Online

1. In the Stripe Dashboard, go to [Tax overview](https://dashboard.stripe.com/tax), select **Add connection**, and select **QuickBooks**.
2. Select **Continue to QuickBooks**. QuickBooks redirects you to sign in, select your QuickBooks account, and authorize the app.
3. After QuickBooks redirects you back to Stripe, review **Confirm the Stripe account** and confirm that the displayed account is the one you want to connect.
4. Select **Create connection** to finish connecting your account.

## How Stripe Tax calculates tax

Stripe Tax calculates tax on QuickBooks invoices and refund receipts as follows:

- **Customer location**: Stripe Tax uses the shipping address on the invoice or refund receipt, with the billing address as a fallback.
- **Product tax treatment**: Stripe Tax uses the product tax code mapped from the QuickBooks sales tax category, or your manual override. If there’s no mapping, Stripe Tax uses your default product tax code. See [Set up product tax](https://docs.stripe.com/use-stripe-apps/quickbooks.md#set-up-product-tax).
- **Tax behavior**: Stripe Tax treats prices as tax-exclusive and adds tax to each line item.
- **Reporting**: Emailing the invoice or refund receipt in QuickBooks records the tax transaction in Stripe.

> #### Wait for tax before you send an invoice or refund receipt
> 
> Save the invoice or refund receipt without sending it. Wait for Stripe Tax to calculate tax, refresh the page in QuickBooks, and confirm that you see the calculated tax before you email the document.

## Calculate tax on an invoice

1. In QuickBooks, create an invoice as usual.
2. Select **Automatic Calculation** as the tax rate.
3. Save the invoice without sending it.
4. Wait a few seconds, then refresh the page to see the calculated tax.
5. Confirm that the tax is correct before you email the invoice from QuickBooks.

Emailing the invoice records the tax transaction in Stripe. Saving the invoice alone doesn’t record it.

## Calculate tax on a refund receipt

Create refund receipts only from an invoice’s **Refund** quick action. You must have emailed the original invoice from QuickBooks before you create the refund receipt.

> #### Keep the original-invoice reference note
> 
> Leave the original-invoice reference note on the refund receipt exactly as QuickBooks created it. Stripe Tax uses this note to match the refund to the original invoice. Editing it, adding text to it, or removing it prevents Stripe Tax from matching and recording the refund.

1. In QuickBooks, open the original invoice and select the **Refund** quick action.
2. Select **Automatic Calculation** as the tax rate on the refund receipt.
3. Save the refund receipt without sending it.
4. Wait a few seconds, then refresh the page to see the calculated tax.
5. Confirm that the tax is correct, then email the refund receipt from QuickBooks so you can see the transaction in Stripe.

## Mark a customer tax exempt

For a customer with a tax exemption, mark the customer as tax exempt in QuickBooks.

## Delete a QuickBooks connection

1. In the Stripe Dashboard, go to **Data management** > [Connectors](https://dashboard.stripe.com/data-management/connectors).
2. Select your QuickBooks connection.
3. Open the overflow menu in the top right and select **Delete connector**.
4. In the confirmation dialog, select **Delete**.
