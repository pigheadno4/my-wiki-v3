<!-- Source URL: https://developer.paypal.com/sdk/multibanco.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Multibanco using the JavaScript SDK
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Integrate Multibanco using the JavaScript SDK (/sdk/multibanco)



Merchants can use PayPal-hosted UI components, called payment fields, to collect payment information for alternative payment methods.

## Know before you code [#know-before-you-code]

* Request approval to enable Multibanco by visiting these sandbox and live links:
  * Sandbox: [https://www.sandbox.paypal.com/bizsignup/entry?product=multibanco\&capabilities=MULTIBANCO\&country.x=\<merchant's country>](https://www.sandbox.paypal.com/bizsignup/entry?product=multibanco\&capabilities=MULTIBANCO\&country.x=)
  * Live: [https://www.paypal.com/bizsignup/add-product?product=multibanco\&capabilities=MULTIBANCO\&country.x=\<merchant's country>](https://www.paypal.com/bizsignup/add-product?product=multibanco\&capabilities=MULTIBANCO\&country.x=)
* Partners: Be sure to onboard your merchants upfront, [before they accept payments](/platforms/seller-onboarding/before-payment/). Onboarding after making payments, specifically Progressive Onboarding, isn't supported for alternative payment methods.

> **Note:** **Note:** The integration steps for implementing alternative payment methods are similar. If you've integrated another alternative payment method before, you can reuse that code with adjustments for this payment method.

* Complete the steps in [Get started](/api/rest/) to get your sandbox account information from the Developer Dashboard:
  * Client ID: Authenticates your account with PayPal and identifies an app in your sandbox.
  * Client Secret: Authorizes an app inyour sandbox. Keep this secret safeand don't share it.
  * Business account credentials.
* Make sure the preference for receiving payments in your PayPal Business account is set to accept and convert them to the default currency. To verify, in your profile select **Account Settings > Payment preferences > Block payments** and select **Update** to mark this preference.
* This client-side and server-side integration uses the following:
  * [JavaScript SDK](/sdk/js/reference)
  * [Webhooks Management REST API](/api/webhooks/v1/)
  * [Orders REST API](/api/orders/v2/)

* Make sure you're [subscribed to the following webhook events](/payment-methods/webhooks):
  * Listen for the `CHECKOUT.ORDER.APPROVED` webhook in order to retrieve order details.
  * Listen for the `PAYMENT.CAPTURE.PENDING`, `PAYMENT.CAPTURE.COMPLETED`, and `PAYMENT.CAPTURE.DENIED` webhooks, which indicate payment capture status.

* By adding funding sources to your checkout integration, you agree to the [PayPal alternative payment methods agreement](https://www.paypal.com/webapps/mpp/ua/apm-tnc). This is in addition to the user agreement applicable to the country in which your business is physically located.

## To get started [#to-get-started]

> **Info:**
>
> ### Run in Postman [#run-in-postman]
>
> Use Postman to explore and test PayPal APIs. Learn more in our [Postman guide](/api/rest/postman/).

> **Info:**
>
> ### Get up and running in GitHub Codespaces [#get-up-and-running-in-github-codespaces]
>
> GitHub Codespaces are cloud-based development environments where you can code and test your PayPal integrations. [Learn more](/sandbox-testing/overview).
>
> [Open in Codespaces](https://github.com/login?return_to=https%3A%2F%2Fgithub.com%2Fcodespaces%2Fnew%2Fpaypal-examples%2Fbancontact)

## 1. Add JavaScript SDK [#1-add-javascript-sdk]

Add or update the JavaScript SDK script on your web page.

```javascript lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&components=buttons,payment-fields,marks,funding-eligibility&enable-funding=multibanco&currency=EUR">
</script>
```

This table lists the parameters you pass to the JavaScript SDK.

| **Query param**  | **Default** | **Description**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------------- | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `client-id`      | none        | Your PayPal REST client ID. This identifies your PayPal account and determines where transactions are paid.                                                                                                                                                                                                                                                                                                                                                                                       |
| `components`     | `buttons`   | A comma-separated list of components to enable. The `buttons`, `payment-fields`, `marks`, and `funding-eligibility` components are required for payment fields components.                                                                                                                                                                                                                                                                                                                        |
| `enable-funding` | none        | The enabled payment methods to show in buttons and marks.<br /><br />&#x2A;*Note:** By default, PayPal JavaScript SDK provides smart logic to display only appropriate marks and buttons for the current buyer. This optional parameter bypasses the buyer country check for desired payment methods.<br /><br />For example:`src=`[https://www.paypal.com/sdk/js?client-id=YOUR\_CLIENT\_ID\&enable-funding=venmo](https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID\&enable-funding=venmo) |
| `currency`       | `USD`       | This is the currency for the payment. This value needs to match the currency used when creating the order.                                                                                                                                                                                                                                                                                                                                                                                        |
| `locale`         | automatic   | The locale renders components. By default PayPal detects the correct locale for the buyer based on their geolocation and browser preferences. It is recommended to pass this parameter with a [supported locale](/sdk/js/reference) if you need the PayPal buttons to render in the same language as the rest of your site.                                                                                                                                                                       |
| `intent`         | `capture`   | The intent for the transaction. This determines whether the funds are captured immediately while the buyer is present on the page.                                                                                                                                                                                                                                                                                                                                                                |
| `commit`         | `true`      | This indicates that the final amount won't change after the buyer returns to your site from PayPal.                                                                                                                                                                                                                                                                                                                                                                                               |
| `vault`          | `false`     | Whether the payment information in the transaction will be saved. Save your customers' payment information for billing agreements, subscriptions, or recurring payments. Marking this parameter `false` shows all funding sources, including payment methods that can't be saved.                                                                                                                                                                                                                 |

See additional, [optional parameters](/sdk/js/reference).

## 2. Render payment mark [#2-render-payment-mark]

You can use a [mark integration](/v5/checkout/show-payment-method) for payment fields components to present the payment method options to the buyer as radio buttons.

<img src="https://www.paypalobjects.com/devdoc/Multibanco%20payment%20mark.png" alt="image" />

```javascript lineNumbers
paypal.Marks({
    fundingSource: paypal.FUNDING.MULTIBANCO
}).render('#multibanco-mark')
```

## 3. Render payment fields [#3-render-payment-fields]

Payment fields offer easy integration to collect payment information from buyers. Fields dynamically render based on the selected funding source and you can customize the fields to align with your brand.

The MULTIBANCO payment fields collect first name and last name.

<iframe sandbox="allow-scripts allow-same-origin allow-forms" src="https://www.sandbox.paypal.com/altpayfields/?fundingSource=multibanco" width="600" height="120" title="MULTIBANCO Buyer Experience" frameBorder="0" scrolling="no" />

If there are validation errors in the input fields, they'll show on the click of the button.

```javascript lineNumbers
paypal.PaymentFields({
  fundingSource: paypal.FUNDING.MULTIBANCO,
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
  }
})
.render("#multibanco-container");
```

For `style` parameters, please reference this style page: [Custom style for payment fields](/payment-methods/style)

## 4. Render payment button [#4-render-payment-button]

<iframe sandbox="allow-scripts allow-same-origin allow-forms" src="https://www.sandbox.paypal.com/smart/buttons?fundingSource=multibanco&style.label=pay&style.layout=horizontal&style.color=silver&style.shape=rect&style.tagline=false&components.0=buttons&components.1=payment-fields&components.2=marks&components.3=funding-eligibility&locale.country=PT&locale.lang=en&sdkMeta=eyJ1cmwiOiJodHRwczovL3d3dy5wYXlwYWwuY29tL3Nkay9qcz9jbGllbnQtaWQ9QWZQYmRVYlY0TEpkSzAtMEIwUVBlVXlIbnpHZ1ZoSXdaZkJPM3dZUm9hemFTWVJKQUlLd3dIbmZJMEViZWtKQjQyRkp1VmktMy12Z3NRdmkmY29tcG9uZW50cz1idXR0b25zLHBheW1lbnQtZmllbGRzLG1hcmtzLGZ1bmRpbmctZWxpZ2liaWxpdHkmZW5hYmxlLWZ1bmRpbmc9aWRlYWwmY3VycmVuY3k9RVVSIiwiYXR0cnMiOnsiZGF0YS11aWQiOiJ1aWRfem9tZGhzbW1tYnJqeHlzaXNxY2F5cnBla3NpZnZxIn19&clientID=AdvoIGpBT4HWYT8nReRmLMs4e5X8ycaosTllZ4mJyYF_xvTRmtPCg5qv6vMatPGXVnpnq6Wc_YhhAM38&sdkCorrelationID=a7514c275198d&storageID=c57e78594c_mtg6mdu6mjy&sessionID=uid_9c2f29d2d2_mtk6mzq6ndy&buttonSessionID=uid_030d90ee74_mtk6ndq6mdq&env=sandbox&fundingEligibility=eyJwYXlwYWwiOnsiZWxpZ2libGUiOnRydWUsInZhdWx0YWJsZSI6dHJ1ZX0sInBheWxhdGVyIjp7ImVsaWdpYmxlIjpmYWxzZSwicHJvZHVjdHMiOnsicGF5SW40Ijp7ImVsaWdpYmxlIjpmYWxzZSwidmFyaWFudCI6bnVsbH0sInBheWxhdGVyIjp7ImVsaWdpYmxlIjpmYWxzZSwidmFyaWFudCI6bnVsbH19fSwiY2FyZCI6eyJlbGlnaWJsZSI6dHJ1ZSwiYnJhbmRlZCI6dHJ1ZSwiaW5zdGFsbG1lbnRzIjpmYWxzZSwidmVuZG9ycyI6eyJ2aXNhIjp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJtYXN0ZXJjYXJkIjp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJhbWV4Ijp7ImVsaWdpYmxlIjp0cnVlLCJ2YXVsdGFibGUiOnRydWV9LCJkaXNjb3ZlciI6eyJlbGlnaWJsZSI6dHJ1ZSwidmF1bHRhYmxlIjp0cnVlfSwiaGlwZXIiOnsiZWxpZ2libGUiOmZhbHNlLCJ2YXVsdGFibGUiOmZhbHNlfSwiZWxvIjp7ImVsaWdpYmxlIjpmYWxzZSwidmF1bHRhYmxlIjp0cnVlfSwiamNiIjp7ImVsaWdpYmxlIjpmYWxzZSwidmF1bHRhYmxlIjp0cnVlfX19LCJ2ZW5tbyI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJpdGF1Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImNyZWRpdCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJhcHBsZXBheSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJzZXBhIjp7ImVsaWdpYmxlIjpmYWxzZX0sImlkZWFsIjp7ImVsaWdpYmxlIjp0cnVlfSwiYmFuY29udGFjdCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJnaXJvcGF5Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImVwcyI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJzb2ZvcnQiOnsiZWxpZ2libGUiOmZhbHNlfSwibXliYW5rIjp7ImVsaWdpYmxlIjpmYWxzZX0sInAyNCI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJ6aW1wbGVyIjp7ImVsaWdpYmxlIjpmYWxzZX0sIndlY2hhdHBheSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJwYXl1Ijp7ImVsaWdpYmxlIjpmYWxzZX0sImJsaWsiOnsiZWxpZ2libGUiOmZhbHNlfSwidHJ1c3RseSI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJveHhvIjp7ImVsaWdpYmxlIjp0cnVlfSwibWF4aW1hIjp7ImVsaWdpYmxlIjpmYWxzZX0sImJvbGV0byI6eyJlbGlnaWJsZSI6ZmFsc2V9LCJtZXJjYWRvcGFnbyI6eyJlbGlnaWJsZSI6ZmFsc2V9fQ==&platform=desktop&experiment.enableVenmo=false&experiment.disablePaylater=false&flow=purchase&currency=EUR&intent=capture&commit=true&vault=false&enableFunding.0=multibanco&renderedBut" width="500" height="55" title="MULTIBANCO Button" frameBorder="0" scrolling="no" />

```javascript lineNumbers
paypal.Buttons({
  fundingSource: paypal.FUNDING.MULTIBANCO,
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
        orderID: data.orderID
      })
    })
    .then((response) => response.json())
    .then((orderData) => {
      // Successful capture! For dev/demo purposes:
      console.log('Capture result', orderData, JSON.stringify(orderData, null, 2));
      const transaction = orderData.purchase_units[0].payments.captures[0];
      console.log('Transaction Status:',  transaction.status);
      console.log('Transaction ID:', transaction.id);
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
  }
}).render("#multibanco-btn");
```

Use `paypal.Buttons().isEligible()` to check if the funding source is eligible.

```javascript lineNumbers
var mark = paypal.Marks({
  fundingSource: paypal.FUNDING.MULTIBANCO
})
var fields = paypal.PaymentFields({
  fundingSource: paypal.FUNDING.MULTIBANCO,
})
var button = paypal.Buttons({
  fundingSource: paypal.FUNDING.MULTIBANCO
})

if(button.isEligible()) {
  mark.render('#multibanco-mark');
  fields.render("#multibanco-container");
  button.render("#multibanco-btn");
}
```

* `createOrder`

  Implement the `createOrder` function to allow the JavaScript SDK to submit buyer information and set up the transaction on the click of the button.

  > **Note:** **Note:** Create Bancontact orders in EUR currency.

  Use your server-side [Create order](/api/orders/v2/orders-create) call to set up the details of a one-time transaction including the amount, line item detail, and more.

  If order creation fails, the Orders API [returns an error](/api/orders/v2/error-messages) in the console.

  After order creation, orders are confirmed with the buyer-selected payment source. If the order cannot be processed with the selected payment source, relevant errors are returned in the console.
* `onCancel`

  Implement the optional `onCancel()` function to show a cancellation page or return to the shopping cart.
* `onError`

  Implement the optional `onError()` function to handle errors and display generic error message or page to the buyers. This error handler is a catch-all. Errors at this point are not expected to be handled beyond showing a generic error message or page.

## 5. Handle webhook events [#5-handle-webhook-events]

A webhook handler is a script you create on your server that completes specific actions on webhooks that hit your listener URL.

* `CHECKOUT.ORDER.APPROVED` - Listen for this webhook to retrieve order details, including the `BARCODE_URL` for the voucher. Use this URL to send the voucher in emails or to display it again. Order capture is performed automatically. No additional code required.
* `PAYMENT.CAPTURE.PENDING` - The funds for this payment were not yet credited to the payee's PayPal account. The buyer has not yet completed the transaction.
* `PAYMENT.CAPTURE.COMPLETED` - The funds for this payment were credited to the payee's PayPal account. The buyer completed the transaction and goods can be delivered.
* `PAYMENT.CAPTURE.DENIED` - The funds could not be captured. The buyer did not complete the transaction before the voucher's expiration.

See [Subscribe to checkout webhooks](/api/webhooks) for more information.

Here are some additional resources as you create webhook handler code:

* [Webhook Management API](/api/webhooks/v1/) - Manage webhooks, list event notifications, and more.
* Webhook event
  * [Checkout webhook events](/api/rest/webhooks/event-names/#checkout-buyer-approval) - Checkout buyer approval-related webhooks.
  * [Order webhook events](/api/rest/webhooks/event-names/) - Other order-related webhooks.
* [Show order details endpoint](/api/orders/v2/orders-get) - Determine the status of an order.

## Next steps [#next-steps]

> **Info:** Test integration
>
> Test the integration in the PayPal sandbox environment.

> **Info:** Go live
>
> Take your application live in the PayPal production environment once testing is successful.
