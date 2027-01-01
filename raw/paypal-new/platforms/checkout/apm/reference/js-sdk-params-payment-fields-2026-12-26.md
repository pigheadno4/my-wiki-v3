<!-- Source URL: https://developer.paypal.com/platforms/checkout/apm/reference/js-sdk-params-payment-fields.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: JavaScript SDK reference for payment fields
description: Reference for the JavaScript SDK query parameters, button options,
  and funding sources that alternative payment methods use.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# JavaScript SDK reference for payment fields (/platforms/checkout/apm/reference/js-sdk-params-payment-fields)



Configure the JavaScript SDK script URL and the PayPal buttons for alternative payment methods by using the following parameters and options.

| **Query param** | **Default** | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| --------------- | ----------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| client-id       | n/a         | Your PayPal REST client ID. This identifies your PayPal account and determines where transactions are paid.                                                                                                                                                                                                                                                                                                                                                                                                                  |
| components      | buttons     | A comma-separated list of components to enable. The `buttons`, `payment-fields`, `marks`, and `funding-eligibility` components are required for payment fields components.                                                                                                                                                                                                                                                                                                                                                   |
| enable-funding  | none        | Funding sources to show in the buttons and marks. <br />                 By default, the PayPal JavaScript SDK displays only the marks and buttons that suit the current buyer. This optional parameter bypasses the buyer country check for the payment methods you choose.<br />                  For example:<br />                  [https://www.paypal.com/sdk/js?client-id=YOUR\_CLIENT\_ID\&enable-funding=ideal,bancontact](https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID\&enable-funding=ideal,bancontact) |
| currency        | USD         | Currency of the transaction.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| locale          | automatic   | By default, PayPal detects the preferred locale for the buyer based on their geolocation and browser preferences. To render the payment fields components in the same language as the rest of your site, pass this parameter with a [supported locale](/sdk/js/configuration/).                                                                                                                                                                                                                                              |
| intent          | capture     | The funds are captured immediately, while the buyer is present on your site.                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| commit          | true        | Indicates that the final amount doesn't change after the buyer returns from PayPal to your site.                                                                                                                                                                                                                                                                                                                                                                                                                             |
| vault           | false       | Displays all funding sources including those that don't support vaulting.                                                                                                                                                                                                                                                                                                                                                                                                                                                    |

## `paypal.Buttons(options)` [#paypalbuttonsoptions]

Configure the PayPal buttons with the following options:

* [style](#style)
* [createOrder](#createorder)
* [onApprove](#onapprove)
* [onCancel](#oncancel)
* [onError](#onerror)

### `style` [#style]

Customize your buttons by passing in the `style` option.

```javascript lineNumbers
paypal.Buttons({
  style: {
    layout: 'vertical',
    label:  'paypal'
  }
}).render('#paypal-button-container');
```

> **Note:** **Note:** Alternative payment methods supports only vertical layout.

For more options, see the [optional parameters](/sdk/js/configuration/).

### `createOrder` [#createorder]

The `createOrder` parameter sets up the transaction details. The SDK calls it when the buyer clicks the PayPal button, which opens the PayPal Checkout window. In that window, the buyer logs in and approves the transaction on the paypal.com website.

```html lineNumbers
<script>
  paypal.Buttons({
    // Order is created on the server and the order id is returned
    createOrder() {
      return fetch("/my-server/create-paypal-order", {
        method: "post",
        headers: {
          "Content-Type": "application/json",
        },
        // use the "body" param to optionally pass additional order information
        // like product skus and quantities
        body: JSON.stringify({
          cart: [
            {
              sku: "YOUR_PRODUCT_STOCK_KEEPING_UNIT",
              quantity: "YOUR_PRODUCT_QUANTITY",
            },
          ],
        }),
      })
      .then((response) => response.json())
      .then((order) => order.id);
    },
  }).render('#paypal-button-container');
</script>
```

### `onApprove` [#onapprove]

The SDK calls the `onApprove` function after the buyer approves the transaction.

Make the [capture call from your server](/api/orders/v2/orders-capture) to capture the funds from the transaction. Then show the buyer a message that the transaction succeeded.

### `onCancel` [#oncancel]

When a buyer cancels a payment, they typically return to the parent page. You can instead use the `onCancel` function to show a cancellation page or return to the shopping cart.

```javascript lineNumbers
paypal.Buttons({
  onCancel: function (data) {
    // Show a cancel page, or return to cart
  }
}).render('#paypal-button-container');
```

### `onError` [#onerror]

If an error prevents the buyer from checking out, use the `onError` callback to alert the user:

```javascript lineNumbers
paypal.Buttons({
  onError: function (err) {
    // For example, redirect to a specific error page
    window.location.href = "/your-error-page-here";
  }
}).render('#paypal-button-container');
```

> **Note:** **Note:** This error handler is a catch-all. Errors at this point are not expected to be handled beyond showing a generic error message or page.

### `paypal.Buttons().isEligible` [#paypalbuttonsiseligible]

Before you render marks and payment fields, use `paypal.Buttons().isEligible` to check whether the funding source is eligible.

```javascript lineNumbers
// Loop over each funding source / payment method
paypal.getFundingSources().forEach(function(fundingSource) {

  // Initialize the buttons
  var button = paypal.Buttons({
    fundingSource: fundingSource
  });

  // Check if the button is eligible
  if (button.isEligible()) {

    // Render the standalone button for that funding source
    button.render('#paypal-button-container');
  }
});
```

## Funding [#funding]

The following table lists the available alternative payment methods:

| Funding source              | Payment button |
| --------------------------- | -------------- |
| `paypal.FUNDING.BANCONTACT` | Bancontact     |
| `paypal.FUNDING.EPS`        | eps            |
| `paypal.FUNDING.IDEAL`      | iDEAL          |
| `paypal.FUNDING.BLIK`       | BLIK           |
| `paypal.FUNDING.MYBANK`     | MyBank         |
| `paypal.FUNDING.P24`        | Przelewy24     |
| `paypal.FUNDING.APPLEPAY`   | Apple Pay      |
