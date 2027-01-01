<!-- Source URL: https://docs.stripe.com/use-stripe-apps/netsuite/sales-order-payment-page -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# NetSuite sales order payment page

Allow customers to use a Stripe payment flow to pay NetSuite sales orders with an embedded payment page link.

Use the Stripe Connector for NetSuite to embed a payment page link directly on your NetSuite sales orders. When a customer clicks the link, they’re taken to a Stripe-hosted Checkout page where they can pay the full order total. After payment, the connector automatically records a customer deposit in NetSuite and attaches it to the sales order.

## How it works

1. A sales order is created in NetSuite and a unique payment page link is automatically added to the order record. The payment page contains:

   - NetSuite sales order number
   - NetSuite total amount due
   - Payment methods, based on the customer region
   - Currency of the NetSuite sales order, if supported by Stripe

2. You share the link with your customer through an email, PDF, or other communication.

3. The customer clicks the link, reviews the order total and payment methods, and completes payment. *Simple payment link ends here*.

4. The connector syncs the payment to Stripe and creates a customer deposit in NetSuite, attached to the sales order.

5. The payout from Stripe is automatically reconciled to your NetSuite bank account.

A high level overview of the sales order payment page flow (See full diagram at https://docs.stripe.com/use-stripe-apps/netsuite/sales-order-payment-page)

```text
[NetSuite] -- Sales order is created in NetSuite, and SCN automatically generates a payment page link --> [Business]
[Business] -- You send the payment link to your customer --> [Customer]
[Customer] -- The customer submits payment through Stripe Checkout --> [Stripe]
[Stripe] -- Stripe creates a payment. The free version ends here. --> [Stripe]
[Stripe] -- SCN syncs the customer payment and applies it to the original sales order --> [NetSuite]
[Stripe] -- 2 business days later, Stripe sends a payout to your bank account --> [Stripe]
[Stripe] -- SCN creates a deposit and moves the payment from the Undeposited Funds account to a general ledger account --> [NetSuite]
```

## Payment page details

Creating a sales order immediately creates a [Checkout payment page](https://docs.stripe.com/payments/checkout.md) with a unique, secure URL that’s single-use to prevent duplicate payments on the same sales order. The URL generates in a custom transaction body field.

When a customer opens the payment page, they see the sales order number, the full order total, and the payment methods available for their region. Each payment page has a unique URL that’s stored on the sales order record. You can access this URL from the **Stripe Payment Page** field on the sales order.

Payment page links are generated automatically for new sales orders. For existing sales orders created before the connector was installed, you’ll need to run a one-time backfill to generate links for those records by installing the `Stripe Payment Page GUID Backfill` bundle, ID `581482`. See [Install the payment page](https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-link/installation.md) for setup instructions.

The payment page is only active for orders that are open. If a customer clicks a link for a cancelled or closed order, they’ll see a message letting them know the order is no longer available for payment.

## Authorize only

Use authorize only when you want to confirm a customer’s payment method at the time of order without collecting funds immediately. For example, when you want to verify if the customer has the funds available but need to verify inventory or finalize order details before charging.

When the **Stripe Authorize Only** checkbox is checked on a sales order, the payment page places a temporary hold on the customer’s payment method for the full order amount. The customer sees the following message at checkout:

> “A temporary hold will be placed on your payment method for this amount. You’ll only be charged when your order is finalized.”

After the customer authorizes, the connector writes the authorization code back to the **Stripe Associated Charge ID** field on the sales order record in NetSuite. When you’re ready to collect funds from the customer, you can either trigger the capture of funds from NetSuite using the Stripe Add-on [Payment Linker add-on](https://docs.stripe.com/use-stripe-apps/netsuite/custom-payment-application.md#payment-linker-add-on) by creating an invoice from the sales order, or capture the payment manually directly from the Stripe Dashboard.

Keep in mind that card authorizations expire after 7 days. If you don’t capture the payment before the authorization expires, the hold is released and the customer isn’t charged. The Payment Linker add-on does have a feature to bill the saved payment method for the full amount if the authorization has failed. See more details in the [Payment Linker add-on docs](https://docs.stripe.com/use-stripe-apps/netsuite/custom-payment-application.md#payment-linker-add-on). Not all payment methods support authorize only. Most card types do, but bank-based methods like ACH generally don’t.

## Automate bank reconciliation

The connector automatically reconciles Stripe payouts to your NetSuite bank account. For each Stripe payout, the connector creates a bank deposit record and reconciles all the payments contained in the payout. Stripe fees are broken out, and currency conversions are calculated, eliminating significant manual work from your accounting team.

## Support multiple subsidiaries

The connector works with both single-entity and OneWorld multi-subsidiary NetSuite accounts. For OneWorld, you can connect each subsidiary to a separate Stripe account, allowing payments and reconciliation to stay isolated per subsidiary.

## Support multiple currencies and payment methods

The payment page uses the currency set on the sales order and displays payment methods appropriate for that currency and the customer’s region. You don’t need to configure anything else. Stripe automatically shows the most relevant payment methods based on the order details.

To see which currencies Stripe supports, refer to the [supported presentment currencies](https://docs.stripe.com/currencies.md) documentation. To manage which payment methods display, update the [payment method settings](https://dashboard.stripe.com/settings/payment_methods). These can be found in **Settings** > **Payments** > **Payment methods**. Edit the `Default` payment configuration, type `Stripe Connector for NetSuite account`.

## Save payment methods for future use

You can configure the connector to save a customer’s payment method to their Stripe account after they pay. Saved payment methods can then be used with the [Auto-Pay add-on](https://docs.stripe.com/use-stripe-apps/netsuite/overview.md) to automatically charge customers on future invoices or orders without requiring them to re-enter their details.

> #### Compliance
> 
> Before saving a payment method and using it for future or off-session charges, you must obtain your customer’s explicit agreement. Make sure your checkout flow and terms of service clearly communicate that you’ll store their payment method and how you’ll use it.

## Customize the payment page

You can customize the appearance of the Stripe Checkout page to match your brand. Update your logo, colors, and business name in your [Stripe Dashboard branding settings](https://dashboard.stripe.com/settings/branding). You can also set a statement descriptor so customers recognize the charge on their bank statement. Configure this under [public business details](https://dashboard.stripe.com/settings/public) in the Dashboard.

## Add the payment page to your communications

Netsuite stores the payment page link on the sales order record and you can include it anywhere you communicate with customers:

- **Email templates**: Add the link to your order confirmation or fulfillment emails in NetSuite.
- **PDF templates**: Map the link field into your sales order PDF template as a “Pay now” button or hyperlink.
- **Customer portal**: Show the link in a self-service portal so customers can pay on their own schedule.

For detailed steps on adding a “Pay now” button to NetSuite PDF templates, see the [Pay Now button support article](https://support.stripe.com/questions/stripe-connector-for-netsuite-pay-now-button).

## Send email receipts for payments

You have two options for sending payment receipts:

- **Stripe receipts**: Enable **Successful payments** in your [Stripe email settings](https://dashboard.stripe.com/settings/emails) to have Stripe automatically send a receipt to the customer after payment.
- **NetSuite receipts**: Disable Stripe receipts and configure NetSuite to send a custom receipt or order confirmation from your own email templates. This gives you more control over the receipt format and sender.

## Test the payment page

Before going live, verify that the payment page works end-to-end in a sandbox:

1. Create a test sales order in NetSuite with an amount greater than 0.50 USD.
2. Open the sales order and confirm the **Stripe Payment Page** field is populated with a link.
3. Click the link and verify the Checkout page shows the correct order number and amount.
4. Complete a payment using a [Stripe test card](https://docs.stripe.com/testing.md). Use the card to [bypass pending balance](https://docs.stripe.com/testing.md#available-balance) to test for payout syncing.
5. In the Stripe Dashboard, confirm that you can see the payment and that it’s marked as `succeeded`.
6. In NetSuite, confirm a customer deposit has been created and attached to the sales order. This typically happens within 30 seconds.

To test authorize only, enable the **Stripe Authorize Only** field on the test sales order before clicking the payment link. After completing the authorization, confirm the authorization code appears on the sales order record in NetSuite, then capture the payment with the [Payment Linker add-on](https://docs.stripe.com/use-stripe-apps/netsuite/custom-payment-application.md#payment-linker-add-on) by creating an invoice from the sales order, or directly from the Stripe Dashboard.

## See also

- [Invoice payment page](https://docs.stripe.com/use-stripe-apps/netsuite/invoice-payment-page.md)
- [Customer payment page](https://docs.stripe.com/use-stripe-apps/netsuite/customer-payment-page.md)
- [Deposit automation](https://docs.stripe.com/use-stripe-apps/netsuite/deposit-automation.md)
- [Refunds](https://docs.stripe.com/use-stripe-apps/netsuite/stripe-refunds-netsuite.md)
