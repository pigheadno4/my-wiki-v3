<!-- Source URL: https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-page -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# NetSuite invoice payment page

Allow customers to use a Stripe payment flow to pay NetSuite invoices.

To learn more and get a demo of the Stripe Connector for NetSuite, go to the [Stripe App Marketplace](https://marketplace.stripe.com/apps/netsuite-connector) and click **Install app**.

The Stripe Connector for NetSuite creates a payment page for each of your NetSuite invoices. Customers can pay invoices using a Stripe payment flow, and pay with any of the [payment methods](https://dashboard.stripe.com/test/settings/payment_methods) that you enable. Every accepted payment includes automated payment processing, cash application, deposit automation, and fee calculation.

> You can also install the [free, self-serve version](https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-link/overview.md) of the connector. This version allows you to accept payments with a Stripe payment link, without syncing payments or other data to NetSuite.

## How it works

1. When you create a NetSuite invoice, the payment page link is created and added immediately. The payment page includes the following information:

   - NetSuite invoice number
   - NetSuite total amount due
   - Payment methods based on the customer region
   - Currency of the NetSuite invoice (if [supported by Stripe](https://docs.stripe.com/currencies.md))

2. Provide the invoice payment page link to your customer in a NetSuite invoice email, invoice PDF template, a portal on your website, or another communication method. The customer pays the full amount due on the NetSuite invoice.

3. The connector syncs the payment into NetSuite and applies it against the invoice.

4. After the Stripe payout syncs as a bank deposit to NetSuite, the connector reconciles the payment against the corresponding bank deposit, recording processing fees and any currency conversion. This workflow is called [deposit automation](https://docs.stripe.com/use-stripe-apps/netsuite/deposit-automation.md). [Disputes](https://docs.stripe.com/use-stripe-apps/netsuite/stripe-disputes-netsuite.md) and [refunds](https://docs.stripe.com/use-stripe-apps/netsuite/stripe-refunds-netsuite.md) sync to NetSuite automatically.

A high level overview of the invoice payment page flow (See full diagram at https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-page)

```text
[NetSuite] -- NetSuite creates an invoice and automatically generates a payment page link --> [Business]
[Business] -- You send the payment link to your customer (automatically or manually) --> [Customer]
[Customer] -- The customer submits payment through Stripe Checkout --> [Stripe]
[Stripe] -- Stripe creates a payment --> [Stripe]
[Stripe] -- NetSuite syncs the customer payment and applies it to the original invoice --> [NetSuite]
[Stripe] -- 2 business days later, Stripe sends a payout to your bank account --> [Stripe]
[Stripe] -- NetSuite creates a deposit and moves the payment from the Undeposited Funds account to a general ledger account --> [NetSuite]
```

## Payment page details

Creating an invoice immediately creates a [Checkout payment page](https://docs.stripe.com/payments/checkout.md) with a unique, secure URL that’s single-use to prevent duplicate payments on the same invoice. You can access this URL in the custom transaction body field.

The payment page only works for new invoices. If you want to use the payment page with past invoices, contact your implementation partner for a script that enables access to past invoices.

You can view payment information in the Stripe Dashboard, and a link to the NetSuite customer payment in the metadata.

The customer’s payment method is only saved for future use if you select **Save payment method to Stripe customers** on the connector’s **Control** tab, under **NetSuite payment pages**. Saved payment methods are created under a new or existing Stripe customer and linked to the NetSuite customer.

You can find the record sync and related record links in the [Stripe Dashboard](https://dashboard.stripe.com/test/dashboard).

## Automate bank reconciliation

The payment page includes [deposit automation](https://docs.stripe.com/use-stripe-apps/netsuite/deposit-automation.md), which automates the bank reconciliation process for all payments, refunds, and disputes from a Stripe payout to a NetSuite bank deposit.

## Support multiple subsidiaries

The payment page is compatible with either single subsidiary (entity) or multi-subsidiary (OneWorld) NetSuite accounts. You can enable the payment page on any subsidiaries that have an individual Stripe Connector for NetSuite connection within a multi-subsidiary account. The custom transaction body field for the payment link applies to the NetSuite invoice forms.

## Support multiple currencies and payment methods

Accept payments in the [supported presentment currencies](https://docs.stripe.com/currencies.md#presentment-currencies) in your region. The payment page displays the currency that’s specified on the NetSuite invoice. Stripe then creates a payment based on that currency.

You can enable the payment methods you want to accept on the [Payment methods](https://dashboard.stripe.com/settings/payment_methods) page. Stripe supports many categories of [payment methods](https://docs.stripe.com/payments/payment-methods/overview.md) based on your region and business needs.

## Save payment methods for future use

You can use the payment page to save payment methods for future use. For example, a connector add-on (such as Auto-Pay) might use the saved payment method to charge a customer for future invoices. Stripe saves the payment method to a new or existing customer (either a customer-configured [Account](https://docs.stripe.com/api/v2/core/accounts/object.md) object or a [Customer](https://docs.stripe.com/api/customers.md) object).

> #### Compliance
> 
> You’re responsible for your compliance with all applicable laws, regulations, and network rules when saving a customer’s payment details. For example, if you want to save a customer’s payment method for future use, you need their agreement to be billed outside of the connector’s payment flow. Getting that agreement up front allows you to save the payment details, and to charge the customer for future invoices if needed.
> 
> If you plan to charge the customer while they’re offline, make sure that your terms also cover the following, at minimum:
> 
> - The customer’s agreement to your initiating a payment or a series of payments on their behalf for specified transactions.
> - The anticipated timing and frequency of payments (for example, whether charges are for scheduled installment or subscription payments, or for unscheduled top-ups).
> - How the payment amount is determined.
> - Your cancellation policy, if you’re setting up the payment method for a subscription service.
> 
> Make sure you keep a record of your customer’s written agreement to these terms.

## Customize the payment page

You can customize the look and feel of the payment page to match the design of your site. Modify the payment page color and design on the [Branding settings](https://dashboard.stripe.com/settings/branding) page in the Stripe Dashboard. Modify your name and statement descriptor on the [Public details](https://dashboard.stripe.com/settings/public) page.

## Add the payment page to your communications

You can integrate the payment page into your customer communications in NetSuite. For example, you might choose to map the payment page’s unique link to a [Pay Now button](https://support.stripe.com/questions/stripe-connector-for-netsuite-pay-now-button) in your NetSuite email templates, invoice PDF templates, or manual outreach.

## Send email receipts for payments

You have two options for sending email receipts to your customers:

- Use Stripe to [automatically send email receipts](https://docs.stripe.com/receipts.md#automatic). The connector provides the invoice ID and NetSuite customer email.

- Use NetSuite to send email receipts for payments. You must [disable email receipts in the Stripe Dashboard](https://dashboard.stripe.com/settings/emails) and then set up a workflow to send customized email receipts from NetSuite.

## Test the invoice payment page

1. In NetSuite, create an invoice with the same items, taxes, and other details that you’d create in production. The invoice must have a balance greater than 0.50.

2. On the newly created invoice, verify the presence of the invoice payment page field. If it isn’t present, configure your invoice forms to show the invoice payment page field.

3. Click the payment page link to confirm it displays the checkout form correctly. If not, verify that the URL structure is configured correctly. You can find this by editing the custom transaction body field under **Validation and Defaulting**. For example, `https://netsuite-connector.stripe.com/payment/[Stripe Account ID]/["test" or "live"]/invoice/[guid code_Internal ID]`.

4. Make payments with various [test payment methods](https://docs.stripe.com/testing.md) and payment scenarios.

5. Click **Pay** and verify that the payment record is created in Stripe and NetSuite. This typically occurs within 30 seconds. Look for the synced records in the Stripe Connector for NetSuite app in the Stripe Dashboard.

6. Accessing the customer payment page creates a Stripe customer object (either a customer-configured `Account` or a `Customer`) and attaches it to the NetSuite customer. Verify that the created customer exists in the Stripe Dashboard. If you chose to save payment methods, the connector saves the payment method to the `Account` or `Customer` when the payment completes.

7. Verify that the NetSuite customer payment was created and applied correctly by checking the original invoice:

   - The invoice status changes from `Open` to `Paid in Full`.
   - The payment shows as `Undeposited`.
   - The general ledger account shows as `Undeposited Funds`.

## See also

- [Customer payment page](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md)
- [Deposit automation](https://docs.stripe.com/use-stripe-apps/netsuite/deposit-automation.md)
- [Refunds](https://docs.stripe.com/use-stripe-apps/netsuite/stripe-refunds-netsuite.md)
- [Disputes](https://docs.stripe.com/use-stripe-apps/netsuite/stripe-disputes-netsuite.md)
