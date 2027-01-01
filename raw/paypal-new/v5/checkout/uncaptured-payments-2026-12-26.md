<!-- Source URL: https://developer.paypal.com/v5/checkout/uncaptured-payments.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Handle uncaptured payments
description: Listen for the payment approval reversed webhook event and notify
  buyers when PayPal cancels an order that you didn't capture in time.
---

# Handle uncaptured payments (/v5/checkout/uncaptured-payments)



Notify your buyer when PayPal cancels an order because the payment wasn't captured in time.

If you don't capture a transaction within the capture window after the buyer approves it through the payment method, PayPal sends a `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook event, cancels the order, and refunds the buyer's account. You control the capture window; the default is 3 hours.

Listen for the `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook event so you can send your buyer a customized notification, branded to your company, with possible next steps, such as contacting customer support.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### Get started [#get-started]
>
> * Complete the steps in [Get started](/api/rest/) to get your sandbox account information from the Developer Dashboard:
>   * Client ID
>   * Access token
> * [Subscribe to the CHECKOUT.PAYMENT-APPROVAL.REVERSED webhook event](/payment-methods/webhooks).
> * This task uses [Webhooks](/api/webhooks).
> * Use Postman to explore and test PayPal APIs.

## 1. Listen for the `CHECKOUT.PAYMENT-APPROVAL.REVERSED` webhook event [#1-listen-for-the-checkoutpayment-approvalreversed-webhook-event]

A webhook handler is a script on your server that acts on webhooks sent to your listener URL. Each handler is different, but your handler script must listen for the `CHECKOUT.PAYMENT-APPROVAL.REVERSED` event. Notify the buyer of the canceled transaction, and update the records in your systems to show the order was canceled if needed. The following resources can help you build your webhook handler:

* [Webhook Management API](/api/webhooks/v1#webhooks) - Manage webhooks, list event notifications, and more.
* Webhook event
  * [Checkout webhook events](/api/rest/webhooks/event-names/#checkout-buyer-approval) - Checkout buyer approval-related webhooks.
  * [Order webhook events](/api/rest/webhooks/event-names/#orders-v2) - Other order-related webhooks.
* [Show order details endpoint](/api/orders/v2/orders-get) - Determine the status of an order.

**Sample CHECKOUT.PAYMENT-APPROVAL.REVERSED webhook event**

```bash lineNumbers
{
  "id": "WH-COC11055RA711503B-4YM959094A144403T",
  "create_time": "2020-01-25T21:21:49.000Z",
  "event_type": "CHECKOUT.PAYMENT-APPROVAL.REVERSED",
  "summary": "A payment has been reversed after approval.",
  "resource": {
    "order_id": "5O190127TN364715T",
    "purchase_units": [
      {
        "reference_id": "d9f80740-38f0-11e8-b467-0ed5f89f718b",
        "custom_id": "MERCHANT_CUSTOM_ID",
        "invoice_id": "MERCHANT_INVOICE_ID"
      }
    ],
    "payment_source": {
      "ideal": {
        "name": "John Doe",
        "country_code": "NL"
      }
    }
  }
  "event_version": "1.0"
}
```

## 2. Notify the buyer of the cancellation [#2-notify-the-buyer-of-the-cancellation]

Send your buyer a notification that explains the problem and the next steps they can take, such as contacting customer support. When you integrate alternative payment methods with the Orders API, you can fully customize the checkout experience, including error situations.
