<!-- Source URL: https://developer.paypal.com/boleto-bancario.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Accept Boleto Bancário payments
description: Integrate Boleto with the JavaScript SDK v5 and Orders v2 API, from
  payment fields and buttons to webhook handling.
badges:
  - type: warning
    text: BETA
  - type: neutral
    text: JavaScript SDK v5
---

# Accept Boleto Bancário payments (/boleto-bancario)



Offer Boleto Bancário (Boleto), a voucher payment method, to buyers in Brazil.

| Countries     | Payment type | Payment flow | Currencies | Maximum amount | Refunds |
| ------------- | ------------ | ------------ | ---------- | -------------- | ------- |
| Brazil (`BR`) | voucher      | redirect     | `BRL`      | 35,000         | N/A     |

## How it works [#how-it-works]

With Boleto, the buyer receives a voucher and pays it at a bank or post office, or through online banking.

### Checkout flow [#checkout-flow]

![Alternative payment methods flow diagram](https://www.paypalobjects.com/devdoc/img/docs/apm/unbranded-flow-non-instant.svg)

1. The buyer chooses to pay with Boleto.
2. The buyer provides their first name, last name, email, tax info, and billing address.
3. PayPal presents the payment voucher to the buyer.
4. The buyer prints the Boleto and pays cash at a bank or post office, or pays the Boleto through online banking.
5. The merchant receives the successful payment completion webhook notification, and PayPal moves the money to the merchant account.
6. The merchant ships the goods.

## Eligibility [#eligibility]

Boleto has the following eligibility requirements and limitations:

* Available to merchants in Brazil only.
* Billing agreements, multiple seller payments, and shipping callback aren't supported.
* Supports order capture only. Order authorization isn't supported. See [Payments webhooks](/api/rest/webhooks/event-names/#link-payments).
* Chargebacks aren't supported.

## Know before you code [#know-before-you-code]

* Complete the steps in [Get started](/api/rest/) to get your sandbox account information from the Developer Dashboard:
  * Client ID
  * Client Secret
  * Business account credentials
* Make sure the preference for receiving payments in your PayPal Business account is set to accept and convert them to the default currency. To verify, in your profile select **Account Settings > Payment preferences > Block payments** and select **Update** to mark this preference.
* This client-side and server-side integration uses the following:
  * [JavaScript SDK](/sdk/js/)
  * [Webhooks Management REST API](/api/webhooks/v1/)
  * [Orders v2 API](/api/orders/v2/)
* Make sure you're [subscribed to the following webhook events](/api/webhooks):
  * Listen for the `CHECKOUT.ORDER.APPROVED` webhook to retrieve order details.
  * Listen for the `PAYMENT.CAPTURE.PENDING`, `PAYMENT.CAPTURE.COMPLETED`, and `PAYMENT.CAPTURE.DENIED` webhooks, which indicate payment capture status.
* When you add funding sources to your checkout integration, you also agree to the [PayPal alternative payment methods agreement](https://www.paypal.com/webapps/mpp/ua/apm-tnc), in addition to the user agreement for the country where your business is physically located.
* Integration steps are similar across alternative payment methods. If you already integrated an alternative payment method, you can reuse most of the code.

## 1. Add the JavaScript SDK [#1-add-the-javascript-sdk]

Add or update the JavaScript SDK script on your web page.

<div className="pl-[1.625rem]" />

```html lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,payment-fields,marks,funding-eligibility&enable-funding=boletobancario¤cy=BRL"></script>
```

Pass the following query parameters in the JavaScript SDK script URL:

| **Query param**  | **Default** | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ---------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `client-id`      | none        | Your PayPal REST client ID. This identifies your PayPal account and determines where transactions are paid.                                                                                                                                                                                                                                                                                                                                                                                      |
| `components`     | `buttons`   | A comma-separated list of components to enable. The `buttons`, `payment-fields`, `marks`, and `funding-eligibility` components are required for payment fields components.                                                                                                                                                                                                                                                                                                                       |
| `enable-funding` | none        | The enabled payment methods to show in buttons and marks. > **Note:** &#x2A;*Note:** By default, PayPal JavaScript SDK provides smart logic to display only appropriate marks and buttons for the current buyer. This optional parameter bypasses the buyer country check for desired payment methods. For example: `src="`[https://www.paypal.com/sdk/js?client-id=YOUR\_CLIENT\_ID\&enable-funding=venmo](https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID\&enable-funding=venmo)"<br /> |
| `currency`       | `USD`       | The currency for the payment. This value needs to match the currency you use when you create the order.                                                                                                                                                                                                                                                                                                                                                                                          |
| `locale`         | automatic   | The locale renders components. By default PayPal detects the correct locale for the buyer based on their geolocation and browser preferences. Pass this parameter with a [supported locale](/sdk/js/configuration/#link-locale) if you need the PayPal buttons to render in the same language as the rest of your site.                                                                                                                                                                          |
| `intent`         | `capture`   | The intent for the transaction. This determines whether the funds are captured immediately while the buyer is present on the page.                                                                                                                                                                                                                                                                                                                                                               |
| `commit`         | `true`      | This indicates that the final amount won't change after the buyer returns to your site from PayPal.                                                                                                                                                                                                                                                                                                                                                                                              |
| `vault`          | `false`     | Whether PayPal saves the payment information in the transaction. Save your customers' payment information for billing agreements, subscriptions, or recurring payments. Marking this parameter `false` shows all funding sources, including payment methods that can't be saved.                                                                                                                                                                                                                 |

See [optional parameters](/sdk/js/configuration/).

## 2. Render payment mark [#2-render-payment-mark]

Use a [mark integration](/v5/checkout/show-payment-method) for payment fields components to present the payment method options to the buyer as radio buttons.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal
  .Marks({
    fundingSource: paypal.FUNDING.BOLETOBANCARIO,
  })
  .render("#boleto-mark");
```

## 3. Render payment fields [#3-render-payment-fields]

Use payment fields to collect payment information from buyers. Fields render dynamically based on the selected funding source, and you can customize them to align with your brand.

The Boleto payment fields collect first name, last name, billing address, tax info, and email.

<iframe src="https://www.sandbox.paypal.com/altpayfields/?fundingSource=boletobancario" width="600" height="323" title="Boleto Buyer Experience" frameBorder="0" scrolling="no" />

When the buyer selects the button, PayPal shows any validation errors in the input fields.

To customize the fields, see [Custom style for payment fields](/payment-methods/style) for the `style` parameters.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal
  .PaymentFields({
    fundingSource: paypal.FUNDING.BOLETOBANCARIO,
    /* style object (optional) */
    style: {
      /* customize field attributes (optional) */
      variables: {},
      /* set custom rules to apply to fields classes (optional) */
      rules: {},
    },
    fields: {
      /* fields prefill info (optional) */
      name: {
        value: "John Doe",
      },
      email: {
        value: "jdoe@example.com",
      },
      taxId: {
        value: "71265469000109",
      },
      addressLine1: {
        value: "1048 - Bela Vista",
      },
      city: {
        value: "São Paulo",
      },
      state: {
        value: "SP",
      },
      postalCode: {
        value: "01310-100",
      },
    },
  })
  .render("#boleto-container");
```

## 4. Render payment button [#4-render-payment-button]

Render the Boleto button and implement its callbacks.

<iframe src="https://www.sandbox.paypal.com/smart/buttons?fundingSource=boletobancario&style.label=pay&style.layout=horizontal&style.color=silver&style.shape=rect&style.tagline=false&components.0=buttons&components.1=payment-fields&components.2=marks&components.3=funding-eligibility&locale.country=BR&locale.lang=en&sdkMeta=eyJ1cmwiOiJodHRwczovL3d3dy5wYXlwYWwuY29tL3Nkay9qcz9jbGllbnQtaWQ9QWZQYmRVYlY0TEpkSzAtMEIwUVBlVXlIbnpHZ1ZoSXdaZkJPM3dZUm9hemFTWVJKQUlLd3dIbmZJMEViZWtKQjQyRkp1VmktMy12Z3NRdmkmY29tcG9uZW50cz1idXR0b25zLHBheW1lbnQtZmllbGRzLG1hcmtzLGZ1bmRpbmctZWxpZ2liaWxpdHkmZW5hYmxlLWZ1bmRpbmc9aWRlYWwmY3VycmVuY3k9RVVSIiwiYXR0cnMiOnsiZGF0YS11aWQiOiJ1aWRfem9tZGhzbW1tYnJqeHlzaXNxY2F5cnBla3NpZnZxIn19&clientID=Af6T5LxdXmSs9SjZDctsnoVMmSKLWhIgMAWwuFjw4KsJXkbgMaM6K5DvsfWjemNWNXBhSIlAuYzioLty&sdkCorrelationID=a7514c275198d&storageID=c57e78594c_mtg6mdu6mjy&sessionID=uid_9c2f29d2d2_mtk6mzq6ndy&buttonSessionID=uid_030d90ee74_mtk6ndq6mdq&env=sandbox&fundingEligibility=eyJwYXlwYWwiOnsiZWxpZ2libGUiOnRydWUsInZhdWx0YWJsZSI6dHJ1ZX0sInBheWxhdGVyIjp7ImVsaWdpYmxlIjpmYWxzZSwicHJvZHVjdHMiOnsicGF5SW40Ijp7ImVsaWdpYmxlIjpmYWxzZSwidmFyaWFudCI6bnVsbH0sInBheWxhdGVyIjp7ImVsaWdpYmxlIjpmYWxzZSwidmFyaWFudCI6bnVsbH19fSwiY2FyZCI6eyJlbGlnaWJsZSI6dHJ1ZSwiYnJhbmRlZCI6dHJ1ZSwiaW5zdGFsbG1lbnRzIjpmYWxzZSwidmVuZG9ycyI6eyJ2aXNhIjp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJtYXN0ZXJjYXJkIjp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJhbWV4Ijp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJkaXNjb3ZlciI6eyJlbGlnaWJsZSI6dHJ1ZSwidmF1bHRhYmxlIjp0cnVlfSwiaGlwZXIiOnsiZWxpZ2libGUiOmZhbHNlLCJ2YXVsdGFibGUiOmZhbHNlfSwiZWxvIjp7ImVsaWdpYmxlIjpmYWxzZSwidmF1bHRhYmxlIjp0cnVlfSwiamNiIjp7ImVsaWdpYmxlIjpmYWxzZSwidmF1bHRhYmxlIjp0cnVlfX19LCJ2ZW5tbyI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJpdGF1Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImNyZWRpdCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJhcHBsZXBheSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJzZXBhIjp7ImVsaWdpYmxlIjpmYWxzZX0sImlkZWFsIjp7ImVsaWdpYmxlIjp0cnVlfSwiYmFuY29udGFjdCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJnaXJvcGF5Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImVwcyI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJzb2ZvcnQiOnsiZWxpZ2libGUiOmZhbHNlfSwibXliYW5rIjp7ImVsaWdpYmxlIjpmYWxzZX0sInAyNCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJ6aW1wbGVyIjp7ImVsaWdpYmxlIjpmYWxzZX0sIndlY2hhdHBheSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJwYXl1Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImJsaWsiOnsiZWxpZ2libGUiOmZhbHNlfSwidHJ1c3RseSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJveHhvIjp7ImVsaWdpYmxlIjp0cnVlfSwibWF4aW1hIjp7ImVsaWdpYmxlIjpmYWxzZX0sImJvbGV0byI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJtZXJjYWRvcGFnbyI6eyJlbGlnaWJsZSI6ZmFsc2V9fQ==&platform=desktop&experiment.enableVenmo=false&experiment.disablePaylater=false&flow=purchase&currency=BRL&intent=capture&commit=true&vault=false&enableFunding.0=boletobancario&renderedButtons.0=boletobancario&debug=false&applePaySupport=false&supportsPopups=true&supportedNativeBrowser=false" width="500" height="55" title="Boleto Button" frameBorder="0" scrolling="no" />

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal
  .Buttons({
    fundingSource: paypal.FUNDING.BOLETOBANCARIO,
    style: {
      label: "pay",
    },
    createOrder() {
      return fetch("/my-server/create-paypal-order", {
        method: "post",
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
    onApprove(data) {
      return fetch("/my-server/capture-paypal-order", {
        method: "post",
        body: JSON.stringify({
          orderID: data.orderID,
        }),
      })
        .then((response) => response.json())
        .then((orderData) => {
          // Successful capture! For dev/demo purposes:
          console.log(
            "Capture result",
            orderData,
            JSON.stringify(orderData, null, 2),
          );
          const transaction = orderData.purchase_units[0].payments.captures[0];
          console.log("Transaction Status:", transaction.status);
          console.log("Transaction ID:", transaction.id);
          // When ready to go live, remove the alert and show a success message within this page. For example:
          // const element = document.getElementById('paypal-button-container');
          // element.innerHTML = '<h3>Thank you for your payment!</h3>';
          // Or go to another URL:  window.location.href = 'thank_you.html';
        });
    },
    onCancel(data, actions) {
      /* Incomplete checkout. Buyer closed the window before order confirmation. */
      /* Show a message to restart the checkout process. */
      console.log(`Order Canceled - ID: ${data.orderID}`);
    },
    onError(err) {
      console.error(err);
    },
  })
  .render("#boleto-btn");
```

Use `paypal.Buttons().isEligible()` to check whether the funding source is eligible.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
var mark = paypal.Marks({
  fundingSource: paypal.FUNDING.BOLETOBANCARIO,
});
var fields = paypal.PaymentFields({
  fundingSource: paypal.FUNDING.BOLETOBANCARIO,
});
var button = paypal.Buttons({
  fundingSource: paypal.FUNDING.BOLETOBANCARIO,
});

if (button.isEligible()) {
  mark.render("#boleto-mark");
  fields.render("#boleto-container");
  button.render("#boleto-btn");
}
```

### createOrder [#createorder]

Implement the `createOrder` function so the JavaScript SDK can submit buyer information and set up the transaction when the buyer selects the button.

> **Note:** **Note:** Boleto requires orders in BRL.

Use your server-side [Create order](/api/orders/v2/orders-create/) call to set up the details of a one-time transaction, including the amount and line item details.

If order creation fails, the Orders v2 API can [return an error](/api/rest/reference/orders/v2/errors/) in the console.

After you create the order, PayPal confirms it with the buyer-selected payment source. If PayPal can't process the order with the selected payment source, the console shows the relevant errors.

### onCancel [#oncancel]

Implement the optional `onCancel()` function to show a cancellation page or return to the shopping cart.

### onError [#onerror]

Implement the optional `onError()` function to handle errors and show a generic error message or page to buyers. This catch-all handler only needs to show a generic error message or page.

## 5. Handle webhook events [#5-handle-webhook-events]

Create a webhook handler script on your server to complete specific actions when webhooks reach your listener URL.

Handle the following webhook events:

* `CHECKOUT.ORDER.APPROVED` - Listen for this webhook to retrieve order details, including the `BARCODE_URL` for the voucher. Use this URL to send the voucher in emails or to show it again. PayPal captures the order automatically, so you need no additional code.
* `PAYMENT.CAPTURE.PENDING` - PayPal hasn't credited the money for this payment to the payee's PayPal account yet. The buyer hasn't completed the transaction.
* `PAYMENT.CAPTURE.COMPLETED` - PayPal credited the money for this payment to the payee's PayPal account. The buyer completed the transaction, and you can deliver the goods.
* `PAYMENT.CAPTURE.DENIED` - PayPal couldn't capture the money. The buyer didn't complete the transaction before the voucher expired.

Use these resources as you create webhook handler code:

* Webhook events
  * [Checkout webhook events](/api/rest/webhooks/event-names/#checkout-buyer-approval) - Checkout buyer approval-related webhooks.
  * [Order webhook events](/api/rest/webhooks/event-names/) - Other order-related webhooks.
* [Show order details endpoint](/api/orders/v2/orders-get/) - Determine the status of an order.

## Sample integration [#sample-integration]

See a sample Boleto integration in the [PayPal GitHub repository](https://github.com/paypal-examples/boletobancario).

## Next steps [#next-steps]

* [Test in the PayPal sandbox](/sandbox-testing/overview), then [go live](/reference/production/).
* [Subscribe to checkout webhooks](/api/webhooks).
* [Webhook Management API](/api/webhooks/v1/): Manage webhooks, list event notifications, and more.
