<!-- Source URL: https://developer.paypal.com/boleto-bancario.md -->
<!-- Fetched: 2026-07-15 -->
<!-- Discovery: paypal-new sealed inventory -->

# Boleto Bancário (/boleto-bancario)



![Boleto,logo](https://www.paypalobjects.com/images/checkout/latinum/Altpay_logo_boleto.svg)
Boleto Bancário, simply referred to as Boleto, is a payment method in Brazil.

| Countries     | Payment type | Payment flow | Currencies | Maximum amount | Refunds |
| ------------- | ------------ | ------------ | ---------- | -------------- | ------- |
| Brazil (`BR`) | voucher      | redirect     | `BRL`      | 35,000         | N/A     |

## How it works [#how-it-works]

### Checkout flow [#checkout-flow]

![Alternative,payment,methods,diagram](https://www.paypalobjects.com/devdoc/img/docs/apm/unbranded-flow-non-instant.svg)

1. Buyer chooses to pay with Boleto.
2. Buyer provides their first name, last name, email, tax info and billing address.
3. The payment voucher is presented to the buyer.
4. Buyer can either print the Boleto and pay cash in bank/post office or pay the Boleto via online banking.
5. Merchant receives the successful payment completion webhook notification and PayPal moves the funds to the merchant account.
6. Merchant ships the goods.

## Eligibility [#eligibility]

* Available to merchants in Brazil only.
* Billing agreements, multiple seller payments, and shipping callback aren't supported.
* Only supports order capture. Doesn't support order authorization. See [Payments webhooks](/api/rest/webhooks/event-names/#link-payments).
* Chargebacks aren't supported.

1. JS SDK
2. Orders API

### Buyer experience [#buyer-experience]

<iframe src="https://www.sandbox.paypal.com/altpayfields/examples/boleto" title="Boleto Buyer Experience" frameBorder="0" scrolling="no" />

## Know before you code [#know-before-you-code]

* Complete the steps in [Get started](/api/rest/) to get your sandbox account information from the Developer Dashboard:
  * Client ID
  * Client Secret
  * Business account credentials
* Make sure the preference for receiving payments in your PayPal business account is set to accept and convert them to the default currency. To verify, in your profile select **Account Settings > Payment preferences > Block payments** and select **Update** to mark this preference.
* This client-side and server-side integration uses the following:
  * [PayPal JavaScript SDK](/sdk/js/)
  * [Webhooks Management REST API](/api/webhooks/v1/)
  * [Orders REST API](/api/orders/v2/)
* Make sure you're [subscribed to the following webhook events](/api/webhooks):
  * Listen for the `CHECKOUT.ORDER.APPROVED` webhook in order to retrieve order details.
  * Listen for the `PAYMENT.CAPTURE.PENDING`, `PAYMENT.CAPTURE.COMPLETED`, and `PAYMENT.CAPTURE.DENIED` webhooks, which indicate payment capture status.
* By adding funding sources to your checkout integration, you agree to the [PayPal alternative payment methods agreement](https://www.paypal.com/us/webapps/mpp/ua/apm-tnc). This is in addition to the user agreement applicable to the country in which your business is physically located.
*
* Integration steps for implementing alternate payment methods are similar. If an alternate payment method has been previously integrated, most of the code may be reused.

## 1. Add PayPal JavaScript SDK [#1-add-paypal-javascript-sdk]

Add or update the JavaScript SDK script on your web page.

<div className="pl-[1.625rem]" />

```html lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,payment-fields,marks,funding-eligibility&enable-funding=boletobancario¤cy=BRL"></script>
```

This table lists the parameters you pass to the JavaScript SDK.

| **Query param**  | **Default** | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| ---------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `client-id`      | none        | Your PayPal REST client ID. This identifies your PayPal account and determines where transactions are paid.                                                                                                                                                                                                                                                                                                                                                                                      |
| `components`     | `buttons`   | A comma-separated list of components to enable. The `buttons`, `payment-fields`, `marks`, and `funding-eligibility` components are required for payment fields components.                                                                                                                                                                                                                                                                                                                       |
| `enable-funding` | none        | The enabled payment methods to show in buttons and marks. > **Note:** &#x2A;*Note:** By default, PayPal JavaScript SDK provides smart logic to display only appropriate marks and buttons for the current buyer. This optional parameter bypasses the buyer country check for desired payment methods. For example: `src="`[https://www.paypal.com/sdk/js?client-id=YOUR\_CLIENT\_ID\&enable-funding=venmo](https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID\&enable-funding=venmo)"<br /> |
| `currency`       | `USD`       | This is the currency for the payment. This value needs to match the currency used when creating the order.                                                                                                                                                                                                                                                                                                                                                                                       |
| `locale`         | automatic   | The locale renders components. By default PayPal detects the correct locale for the buyer based on their geolocation and browser preferences. It is recommended to pass this parameter with a [supported locale](/sdk/js/configuration/#link-locale) if you need the PayPal buttons to render in the same language as the rest of your site.                                                                                                                                                     |
| `intent`         | `capture`   | The intent for the transaction. This determines whether the funds are captured immediately while the buyer is present on the page.                                                                                                                                                                                                                                                                                                                                                               |
| `commit`         | `true`      | This indicates that the final amount won't change after the buyer returns to your site from PayPal.                                                                                                                                                                                                                                                                                                                                                                                              |
| `vault`          | `false`     | Whether the payment information in the transaction will be saved. Save your customers' payment information for billing agreements, subscriptions, or recurring payments. Marking this parameter `false` shows all funding sources, including payment methods that can't be saved.                                                                                                                                                                                                                |

See additional, [optional parameters](/sdk/js/configuration/).

## 2. Render payment mark [#2-render-payment-mark]

You can use a [mark integration](/v5/checkout/show-payment-method) for payment fields components to present the payment method options to the buyer as radio buttons.

<div className="pl-[1.625rem]" />

```javascript lineNumbers
paypal
  .Marks({
    fundingSource: paypal.FUNDING.BOLETOBANCARIO,
  })
  .render("#boleto-mark");
```

## 3. Render payment fields [#3-render-payment-fields]

Payment fields offer easy integration to collect payment information from buyers. Fields dynamically render based on the selected funding source and you can customize the fields to align with your brand.

The Boleto payment fields collect first name, last name, billing address, tax info, and email.

<iframe src="https://www.sandbox.paypal.com/altpayfields/?fundingSource=boletobancario" width="600" height="323" title="Boleto Buyer Experience" frameBorder="0" scrolling="no" />

If there are validation errors in the input fields, they'll show on the click of the button.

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

For `style` parameters, please reference this style page: [Custom style for payment fields](/payment-methods/style)

## 4. Render payment button [#4-render-payment-button]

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

Use `paypal.Buttons().isEligible()` to check if the funding source is eligible.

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

Implement the `createOrder` function to allow the JavaScript SDK to submit buyer information and set up the transaction on the click of the button.

> **Note:** **Note:** Boleto requires orders to be created in a currency of BRL.

Use your server-side [Create order](/api/orders/v2/orders-create/) call to set up the details of a one-time transaction including the amount, line item detail, and more.

If order creation fails, the Orders API can [return an error](/api/rest/reference/orders/v2/errors/) in the console.

After order creation, orders are confirmed with buyer-selected payment source. If the order cannot be processed with the selected payment source, the relevant errors are returned in the console.

### onCancel [#oncancel]

Implement the optional `onCancel()` function to show a cancellation page or return to the shopping cart.

### onError [#onerror]

Implement the optional `onError()` function to handle errors and display generic error message or page to the buyers. This error handler is a catch-all. Errors at this point aren't expected to be handled beyond showing a generic error message or page.

## 5. Handle webhook events [#5-handle-webhook-events]

A webhook handler is a script you create on your server that completes specific actions on webhooks that hit your listener URL.

* `CHECKOUT.ORDER.APPROVED` - Listen for this webhook to retrieve order details, including the `BARCODE_URL` for the voucher. Use this URL to send the voucher in emails or to display it again. Order capture is performed automatically. No additional code required.
* `PAYMENT.CAPTURE.PENDING` - The funds for this payment were not yet credited to the payee's PayPal account. The buyer has not yet completed the transaction.
* `PAYMENT.CAPTURE.COMPLETED` - The funds for this payment were credited to the payee's PayPal account. The buyer completed the transaction and goods can be delivered.
* `PAYMENT.CAPTURE.DENIED` - The funds could not be captured. The buyer did not complete the transaction before the voucher's expiration.

See [Subscribe to checkout webhooks](/api/webhooks) for more information.

Here are some additional resources as you create webhook handler code:

* [Webhook Management API](/api/webhooks/v1/) - Manage webhooks, list event notifications, and more.
* Webhook events
  * [Checkout webhook events](/api/rest/webhooks/event-names/#checkout-buyer-approval) - Checkout buyer approval-related webhooks.
  * [Order webhook events](/api/rest/webhooks/event-names/) - Other order-related webhooks.
* [Show order details endpoint](/api/orders/v2/orders-get/) - Determine the status of an order.

## Sample integration [#sample-integration]

See a sample Boleto integration in the [PayPal GitHub repository](https://github.com/paypal-examples/boletobancario).

## Next steps [#next-steps]

* [Test in PayPal sandbox](/sandbox-testing/overview), then [go live in PayPal's production environment](/reference/production/).
