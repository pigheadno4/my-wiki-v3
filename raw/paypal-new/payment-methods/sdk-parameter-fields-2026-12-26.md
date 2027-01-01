<!-- Source URL: https://developer.paypal.com/payment-methods/sdk-parameter-fields.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: JS SDK reference for payment fields
description: Look up JavaScript SDK query parameters, button options, and
  funding sources for payment fields.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# JS SDK reference for payment fields (/payment-methods/sdk-parameter-fields)



Set these query parameters in the JavaScript SDK script URL to configure payment fields:

| **Query param** | **Default** | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| --------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| client-id       | n/a         | Your PayPal REST client ID. This identifies your PayPal account and determines where transactions are paid.                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| components      | buttons     | A comma-separated list of components to enable. The `buttons`, `payment-fields`, `marks`, and `funding-eligibility` components are required for payment fields components.                                                                                                                                                                                                                                                                                                                                                                               |
| enable-funding  | none        | Funding sources to show in the buttons and marks. <br />                 By default, the JavaScript SDK provides smart logic to display only appropriate marks and buttons for the current buyer. This optional parameter bypasses the buyer country check for desired payment methods.<br />                  For example:<br />                   > **Note:** \`\`[https://www.paypal.com/sdk/js?client-id=YOUR\_CLIENT\_ID\&enable-funding=ideal,bancontact](https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID\&enable-funding=ideal,bancontact) |
| currency        | USD         | Currency of the transaction.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| locale          | automatic   | By default, PayPal detects the preferred locale for the buyer based on their geolocation and browser preferences. Pass this parameter with a [supported locale](/sdk/js/reference) if you want the payment fields components to render in the same language as the rest of your site.                                                                                                                                                                                                                                                                    |
| intent          | capture     | The funds are captured immediately, while the buyer is present on your site.                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| commit          | true        | This indicates that the final amount won't change after the buyer returns from PayPal to your site.                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| vault           | false       | Displays all funding sources including those that don't support vaulting.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |

## paypal.Buttons(options) [#paypalbuttonsoptions]

* [style](#style)
* [createOrder](#createorder)
* [onApprove](#onapprove)
* [onCancel](#oncancel)
* [onError](#onerror)

### `style` [#style]

Customize your buttons by passing in the `style` option.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal.Buttons({
  style: {
    layout: 'vertical',
    label:  'paypal'
  }
}).render('#paypal-button-container');
```

> **Note:** **Note:** Alternative payment methods support only vertical layout.

See additional, [optional parameters](/sdk/js/reference).

### `createOrder` [#createorder]

The `createOrder` parameter sets up the details of the transaction. It's called when the buyer clicks the PayPal button, which launches the PayPal Checkout window where the buyer logs in and approves the transaction on the paypal.com website.

<div className="pl-[1.625rem]" />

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

The `onApprove` function is called after the buyer approves the transaction.

Make the [capture call from your server](/api/orders/v2/orders-capture) to capture the funds from the transaction and show a message to the buyer to let them know the transaction is successful.

### `onCancel` [#oncancel]

When a buyer cancels a payment, they typically return to the parent page. You can instead use the `onCancel` function to show a cancellation page or return to the shopping cart.

### Data attributes [#data-attributes]

`orderId`: ID of the order.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal.Buttons({
  onCancel: function (data) {
    // Show a cancel page, or return to cart
  }
}).render('#paypal-button-container');
```

### `onError` [#onerror]

If an error prevents buyer checkout, alert the user that an error has occurred with the buttons using the `onError` callback:

<div className="pl-[1.625rem]" />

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

Before rendering marks and payment fields, you can use `paypal.Buttons().isEligible` to check if the funding source is eligible.

<div className="pl-[1.625rem]" />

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

Use these funding sources to show alternative payment methods.

| Funding source              | Payment button     |
| --------------------------- | ------------------ |
| `paypal.FUNDING.BANCONTACT` | Bancontact         |
| `paypal.FUNDING.EPS`        | eps                |
| `paypal.FUNDING.GIROPAY`    | giropay (Legacy) 1 |
| `paypal.FUNDING.IDEAL`      | iDEAL              |
| `paypal.FUNDING.BLIK`       | BLIK               |
| `paypal.FUNDING.MYBANK`     | MyBank             |
| `paypal.FUNDING.P24`        | Przelewy24         |
| `paypal.FUNDING.SOFORT`     | Sofort (Legacy) 2  |
| `paypal.FUNDING.APPLEPAY`   | Apple Pay          |

> **Note:** * **1**: &#x2A;*Important:** giropay was sunset on June 30, 2024. PayPal will not support giropay payments starting July 1, 2024. Offer your users PayPal wallet and other alternative payment methods. [Learn more](https://www.paypal.com/cshelp/article/giropay-deprecation-help1183).
> * **2**: &#x2A;*Important:** Sofort was sunset on April 18, 2024. PayPal will not support Sofort payments starting April 19, 2024. Offer your users PayPal wallet and other alternative payment methods. [Learn more](https://www.paypal.com/cshelp/article/sofort-deprecation-help1145).
