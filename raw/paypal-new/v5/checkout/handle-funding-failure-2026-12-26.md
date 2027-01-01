<!-- Source URL: https://developer.paypal.com/v5/checkout/handle-funding-failure.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Handle funding failures
description: Learn how to handle funding failures and restart payments using the Orders API.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Handle funding failures (/v5/checkout/handle-funding-failure)



If your payer's funding source fails, the Orders API returns an `INSTRUMENT_DECLINED` error. A funding source might fail for the following reasons:

* The billing address associated with the payment method is incorrect.
* The transaction exceeds the card limit.
* The card issuer denied the transaction.

To handle this error, restart the payment so the payer can select a different payment option.

## Know before you code [#know-before-you-code]

> **Info:**
>
> ### PayPal Checkout [#paypal-checkout]
>
> Complete the steps in [Get started](/api/rest/) to get your sandbox account login information and access token from the Developer Dashboard.
>
> This feature modifies an existing [PayPal Checkout integration](/v5/checkout/getting-started/) and uses the following:
>
> * [JavaScript SDK](/sdk/js/configuration/)
> * [Orders REST API](/docs/api/orders/v2/) - [Create order](/api/orders/v2/orders-create) endpoint

> **Info:**
>
> ### Explore PayPal APIs with Postman [#explore-paypal-apis-with-postman]
>
> You can use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman).

## Restart the payment [#restart-the-payment]

Restarting the payment is required if you directly call the Orders API from your server. If you use `actions.order.capture()`, the script automatically restarts the checkout flow and prompts the payer to select a different funding source.

Restart the payment in the `onApprove` function as follows:

```text lineNumbers
paypal.Buttons({
  onApprove: function (data, actions) {
    return fetch('/my-server/capture-paypal-transaction', {
      headers: {
        'content-type': 'application/json'
      },
      body: JSON.stringify({
        orderID: data.orderID
      })
    }).then(function(res) {
      return res.json();
    }).then(function(captureData) {
      if (captureData.error === 'INSTRUMENT_DECLINED'); // Your server response structure and key names are what you choose
        return actions.restart();
      }
    });
  }
}).render('#paypal-button-container');
```
