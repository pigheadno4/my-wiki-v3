<!-- Source URL: https://docs.stripe.com/invoicing/automatic-reconciliation -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# [Deprecated] Automatic reconciliation

Let Stripe handle the cash reconciliation for credit transfer payment methods.

The content on this page is deprecated and is superseded by:

- [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md)
- [Migrate from Sources-based ACH Credit Transfers](https://docs.stripe.com/payments/customer-balance/migrating-from-sources.md)

> #### Deprecated
> 
> This guide documents the deprecated Sources API implementation of credit transfers. If you currently integrate with Credit Transfers, you must [migrate to the Payment Methods API](https://docs.stripe.com/payments/payment-methods/transitioning.md).

​​Businesses often use credit transfer payments for large deals or new business relationships. Credit transfer payments can generate a lot of manual work for your team. Stripe facilitates this process by accepting transfers that pay open invoices.

For each of your customers, Stripe auto-generates a US virtual bank account number that can be paid in USD with ACH credit or wires. When your customer sees an invoice with this virtual bank account, they can send payment to it. ​​Stripe automatically reconciles the payment with the virtual bank account and the invoice. Stripe then marks the invoice as paid.

### Transfers versus debits

A stored credit card or bank account is a *debit* payment method. With a debit payment method, charges are made by debiting funds into Stripe. By contrast, *transfer* payments involve money being pushed into Stripe. Wire and bank transfers are examples of transfer payments.

Using automatic reconciliation means that you don’t need to expose your sensitive bank account details to users or manually reconcile open invoices with your bank. With auto-reconciliation for invoices, Stripe can:

- Match incoming payments with invoice amounts.
- Manage overpayment or underpayment, when the amount paid doesn’t match the invoice.
- Reduce the number of API calls required to transfer funds into Stripe.
- Manage payment retries on open invoices.

## Pay an invoice 

If a customer doesn’t have an [ach_credit_transfer](https://docs.stripe.com/api/sources/object.md) source, Stripe creates and attaches one when an eligible invoice requires it. Stripe assigns each customer a unique payment address that applies to all of their invoices. Customers can use the `ach_credit_transfer` source to send funds through the US ACH network or by domestic wire transfer and include the invoice number in the memo field.

> ​​ACH credit transfers only support USD.

As soon as a customer makes a transfer, Stripe matches the payment to an invoice by checking for an invoice number in the memo field of the transfer. We fulfill any invoices that we find a match for. If we can’t find a match, we fulfill the oldest outstanding invoice of the same amount. If we can’t find any outstanding invoice that has the same amount, then we’ll fulfill as many outstanding invoices that can be fulfilled with the transfer amount, starting with the oldest payable invoice. When an invoice is fulfilled, an `invoice.paid` event occurs (you can receive this event by using [webhooks](https://docs.stripe.com/invoicing/integration/workflow-transitions.md)).

You can inspect the status of any ACH credit transfer by viewing the list of payment methods for the customer in the [Dashboard](https://dashboard.stripe.com/customers). You can also see the status by viewing a customer’s sources in the API:

```bash
curl https://api.stripe.com/v1/customers/cus_9jWC3097MQwYwF/sources \
  -u <<YOUR_SECRET_KEY>>:
```

Stripe returns a list of sources attached to that customer. The source `type` for an ACH credit transfer has a value of `ach_credit_transfer`. In the following response example, the ACH credit transfer receiver is awaiting payment from the customer:

```json
{
  "object": "list",
  "data": [
    {
      "id": "src_19Q3AILlRB0eXbMt81RVDnM9",
      "object": "source",
      "amount": null,
      "client_secret": "src_client_secret_Z0zPIgnR0BVafiMLaJcxI3HS",
      "created": 1481585102,
      "currency": "usd",
      "customer": "cus_9jWC3097MQwYwF",
      "flow": "receiver",
      "livemode": false,
      "metadata": {},
      "owner": {
        "address": null,
        "email": "jenny.rosen@example.com",
        "name": null,
        "phone": null,
        "verified_address": null,
        "verified_email": null,
        "verified_name": null,
        "verified_phone": null
      },
      "receiver": {
        "address": "110000000-test_12e2b7d44ea6",
        "amount_charged": 0,
        "amount_received": 0,
        "amount_returned": 0,
        "refund_attributes_method": "email",
        "refund_attributes_status": "missing"
      },
      "status": "chargeable",
      "type": "ach_credit_transfer",
      "usage": "reusable",
      "ach_credit_transfer": {
        "account_number": "test_12e2b7d44ea6",
        "fingerprint": "3eoX8Ufbxh0oVDim",
        "routing_number": 110000000
      }
    }
  ],
  "has_more": false,
  "url": "/v1/customers/cus_9jWC3097MQwYwF/sources"
}
```

Occasionally, customers might want to use payment methods outside of Stripe, such as paper checks. In these situations, Stripe allows you to keep track of your invoice’s payment status. After you receive an invoice payment from a customer outside of Stripe, you can manually mark their invoice as paid:

```curl
curl https://api.stripe.com/v1/invoices/{{INVOICE_ID}}/pay \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d paid_out_of_band=true
```

## Handle exceptions 

If your customer pays an amount that doesn’t match an invoice amount, the funds aren’t charged and remain in the `Source​` object. If you want to use these funds to fulfill your invoice, you have a few options:

- **Overpayment**—If a user sends more funds than the invoice requests, Stripe automatically marks the invoice as paid, using the funds that match the open invoice. The remaining funds stay in the `Source` receiver. You can manually apply these funds to an invoice. If you have multiple matching open invoices, Stripe applies the funds to the oldest invoice.
- **Underpayment**—In your [Subscription and emails settings](https://dashboard.stripe.com/settings/billing/automatic), you can specify rules around underpayment in the **Partial payments** section. You can specify that within a certain margin of error, Stripe auto-reconciles invoices and credits the difference.

A typical scenario for underpayment might be that a customer’s bank takes funds from the total amount sent. For example, ​​if the customer sends 100 USD to pay their 100 USD invoice, the customer’s bank might take 20 USD, which leaves you with 80 USD. If this difference (which is usually within 20 USD) is acceptable, you can ​​minimize manual effort by specifying this margin ahead of time.

For any other exceptions:

- ​If the receiver has enough money to pay your invoice, you can claim those funds in the Dashboard by clicking the **Charge customer** button on the invoice, or by calling the [Pay invoice](https://docs.stripe.com/api/invoices/pay.md) endpoint and specifying the ACH credit transfer object as the source.
- ​​If the funds to pay the invoice are insufficient and you don’t forgive the difference, you can ask your customer to send the remaining amount. You can also void the old invoice, open a new one for the lesser amount, and immediately click **Charge customer** on it.

If your customer has an ACH credit transfer source with sufficient funds, or a credit card or bank account on file, you can use those sources to pay the invoice by calling the [Pay invoice](https://docs.stripe.com/api/invoices/pay.md) endpoint with the source you want to use.

## Refund payments 

You can refund ACH credit transfer and check payments through either the [Dashboard](https://dashboard.stripe.com/payments) or by creating a [Refund](https://docs.stripe.com/api/refunds/create.md). However, the customer must specify the account to return the funds to. Stripe automatically contacts the customer at the email address provided. As soon as the customer provides us with their account information, we process the refund automatically.

A refund’s initial status is `pending`. If the refund fails, ​​you receive the `refund.failed` event, and the status of the refund transitions to `failed`. This means Stripe can’t process the refund, and you must return the funds to your customer outside of Stripe. This is rare, but might happen if the refunded account is frozen. Completed refunds have a `succeeded` status.

## Test payment 

If ​​you’re in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes), you can simulate transferring money into the receiver by updating the owner email on the source to `amount_XXXX@any_domain.com`, where `XXXX` is the amount of money you want to simulate transferring. ​​The payment won’t be associated with the invoice unless Stripe has frozen the invoice from editing. This happens either one hour after *webhooks* (A webhook is a real-time push notification sent to your application as a JSON payload through HTTPS requests) have been delivered, or when you’ve sent the customer an email for the invoice. In the Dashboard, you can immediately send an email by clicking the invoice’s **Send invoice** button.

```curl
curl https://api.stripe.com/v1/sources/{{SOURCE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  --data-urlencode "owner[email]=amount_1000@example.com"
```

A few moments after the update request, you can retrieve the `receiver` parameter:

```curl
curl https://api.stripe.com/v1/sources/{{SOURCE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:"
```

If the update request succeeded, the `receiver` attribute shows the funds:

```json
{
  "object": "list",
  "data": [
    {
      "id": "src_19Q3AILlRB0eXbMt81RVDnM9",
      "object": "source",
      "amount": null,
      "client_secret": "src_client_secret_Z0zPIgnR0BVafiMLaJcxI3HS",
      "created": 1481585102,
      "currency": "usd",
      "customer": "cus_4fdAW5ftNQow1a",
      "flow": "receiver",
      "livemode": false,
      "metadata": {},
      "owner": {
        "address": null,
        "email": "amount_1000@test.com",
        "name": null,
        "phone": null,
        "verified_address": null,
        "verified_email": null,
        "verified_name": null,
        "verified_phone": null
      },
      "receiver": {
        "address": "110000000-test_12e2b7d44ea6",
        "amount_charged": 1000,
        "amount_received": 1000,
        "amount_returned": 0,
        "refund_attributes_method": "email",
        "refund_attributes_status": "missing"
      },
      "status": "chargeable",
      "type": "ach_credit_transfer",
      "usage": "reusable",
      "ach_credit_transfer": {
        "account_number": "test_12e2b7d44ea6",
        "fingerprint": "3eoX8Ufbxh0oVDim",
        "routing_number": 110000000
      }
    }
  ],
  "has_more": false,
  "url": "/v1/customers/cus_4fdAW5ftNQow1a/sources"
}
```

In this instance, the customer’s open invoice (of the same amount) transitions to paid. It has a corresponding payment object that displays the details of the payment.
