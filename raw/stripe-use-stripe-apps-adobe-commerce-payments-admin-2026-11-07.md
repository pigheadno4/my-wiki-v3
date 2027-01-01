<!-- Source URL: https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/admin -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Using the Adobe Commerce admin panel

Learn how to use the Adobe Commerce admin panel to configure the Stripe module for the Adobe Commerce platform.

## Issuing refunds

1. Go to **Sales > Orders** to find the order you want to refund.
2. If you set *Payment Action* to *Authorize Only*, the only action you need to take is to press the **Cancel** button at the top of the page. However, if you chose to *Authorize and Capture*, proceed to the next step.
3. From the left sidebar, click **Invoices**, then click the *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice) to refund it.
4. At the top right-hand corner, click **Credit Memo**.
5. Adjust the amount (if necessary) and click **Refund** at the bottom of the page to perform a live refund. By clicking **Refund Offline**, you only issue the refund in Adobe Commerce and not in Stripe.
![](https://d37ugbyn3rpeym.cloudfront.net/docs-magento/refund-order.mp4)
1. For a partial refund, you can adjust the **Adjustment Fee**. This is the amount you don’t want to refund. In the screenshot above, by setting the adjustment fee to 10 USD, we’re refunding 53.87 USD and 10 USD is kept as a fee. You can ignore the **Adjustment Refund** field because we won’t refund an amount that is greater than the original payment of the customer.
![](https://d37ugbyn3rpeym.cloudfront.net/docs-magento/refund-partial-order.mp4)
The amount is now fully or partially refunded in Stripe and a note appears in the **Comments History** of the order.

## Authorizing card payments and capturing later 

In your [card settings](https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/configuration.md#payments), you can set **Payment Action** to only authorize card payments when placing an order. The bank guarantees the amount and holds it on the customer’s card for up to 7 days. Failure to *capture* (Another way to say that you receive payment for a charge is to say that you "capture" the charge. Capturing the charge is often asynchronous and takes place after authorization. The capture is what transfers the money from the customer to you) the payment by this time cancels the authorization and releases the funds.

Optionally, you can set **Expired Authorizations** to attempt to re-authorize the payment in case you miss the 7-day window but it isn’t guaranteed to succeed.

When ready to capture (for example, you shipped the product), follow these steps:

1. Go to **Sales > Orders**.
2. Find the relevant order.
3. Click **Invoice**.
4. If you need to issue a partial invoice, adjust the invoice items as shown in the video below. You can reduce the item quantity but not increase it.
5. Click **Submit Invoice** to capture and finalize the payment.
![](https://d37ugbyn3rpeym.cloudfront.net/docs-magento/capture-auth.mp4)
After clicking **Submit Invoice**, you can see the captured funds in the Stripe Dashboard.

## Creating orders

You can create an order and charge a customer’s card with details that you’ve received over the phone, directly from the Adobe Commerce admin panel:

1. Go to **Sales > Orders**.
2. At the top right hand side, click **Create New Order**.
3. Choose a customer, the store, and any products for that order.
4. Select a shipping method (if applicable) before filling in payment details.
5. When you’re ready to submit the order, select a saved payment method. Clicking the **Add new** button redirects you to the customer page in Stripe, where you can securely enter a new payment method.
6. Click **Submit Order**.
![](https://b.stripecdn.com/docs-statics-srv/assets/admin-create-orders.be0947d1846510897ad2fa16e62c72ab.png)

Payment information for admin orders

If you set **Payment Action** to authorize and capture, we charge the card immediately. If you set **Payment Action** to authorize only, you must also [capture the payment](https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/admin.md#capturing-later).

## Send an invoice to the customer

When creating a new order from your Adobe Commerce admin, you have the option to send an invoice link to the customer by email:
![](https://b.stripecdn.com/docs-statics-srv/assets/admin-send-invoice.34d613716de37f499925b2adb83845f9.png)

Send an invoice to the customer

You can change the due date to help keeping track of late payments in your Stripe Dashboard.

Using this method is more secure than paying by card from the Admin Panel as you avoid collecting sensitive payment information over the phone. By opening the link in the email, the customer opens a [hosted invoice page](https://docs.stripe.com/invoicing/hosted-invoice-page.md) which includes a payment form.

## Request a payment through bank transfer

By using the bank transfers payment method, you create an invoice through Stripe Billing. Billing only accepts bank transfers as a payment method:
![](https://b.stripecdn.com/docs-statics-srv/assets/admin-bank-transfers.ba97c8d66d75f9ba7bec875800846434.png)

Request a bank transfer payment from a customer

The created invoice in Stripe has the same invoice number as the one in Adobe Commerce. It also lists the same invoice items, discounts, shipping and taxes. There are some cases where the order items can’t be itemized on the invoice, for example when tax is applied on shipping, or when taxes are applied after discounts. In those cases, the invoice is still created without an itemized breakdown. Instead, it only lists the order number and the amount due. A warning also displays in the admin area when the order is placed.

## See also

- [Troubleshooting](https://docs.stripe.com/use-stripe-apps/adobe-commerce/payments/troubleshooting.md)
