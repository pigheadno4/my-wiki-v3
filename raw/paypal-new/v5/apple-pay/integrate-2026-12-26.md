<!-- Source URL: https://developer.paypal.com/v5/apple-pay/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Apple Pay with JS SDK for direct merchants
description: Add Apple Pay to your checkout to accept payments for physical
  goods, digital goods, and services on the web and iOS devices.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Integrate Apple Pay with JS SDK for direct merchants (/v5/apple-pay/integrate)



## Apple Pay integration [#apple-pay-integration]

Accept Apple Pay on your website so buyers can pay on the web and iOS devices. Apple Pay is a mobile payment and digital wallet service provided by Apple Inc.

Buyers can use Apple Pay to make payments on the web using the Safari web browser or an iOS device.

Sellers can use Apple Pay to sell:

* Physical goods, such as clothes and electronics.
* Digital goods, such as software.
* Intangible professional services, such as concerts or gym memberships.

For more information about Apple Pay, see the [Apple Pay developer documentation](https://developer.apple.com/documentation/passkit/apple_pay).

<img src="https://www.paypalobjects.com/ppdevdocs/img/applepay-sheet-xxl-m.png" alt="Apple Pay integration" />

## Supported countries and currencies [#supported-countries-and-currencies]

Apple Pay supports payments in 34 countries and 22 currencies:

* **Countries:** Australia, Austria, Belgium, Bulgaria, Canada, China, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hong Kong, Hungary, Ireland, Italy, Japan, Latvia, Liechtenstein, Lithuania, Luxembourg, Malta, Netherlands, Norway, Poland, Portugal, Romania, Singapore, Slovakia, Slovenia, Spain, Sweden, United States, United Kingdom
* **Currencies:** `AUD`, `BRL`, `CAD`, `CHF`, `CZK`, `DKK`, `EUR`, `GBP`, `HKD`, `HUF`, `ILS`, `JPY`, `MXN`, `NOK`, `NZD`, `PHP`, `PLN`, `SEK`, `SGD`, `THB`, `TWD`, `USD`

> **Info:** If you want to integrate additional methods of accepting payment beyond Apple Pay, visit our [Advanced Checkout guide](/platforms/checkout/advanced/integrate) for additional integration choices.

> **Info:** Apple Pay Recurring for Japan is not supported.

## How it works [#how-it-works]

The Apple Pay button shows up on your website when a customer uses the Safari web browser on an eligible device.

When your buyer selects the Apple Pay button:

1. Your website shows the buyer a payment sheet.
2. The buyer confirms the purchase details, such as the shipping address and payment method.
3. The buyer authorizes the purchase on the payment sheet.

The payment sheet helps streamline the checkout process by showing the customer the information needed to make the payment.

Payment sheets can show the user's name, address, shipping information, and email address. You can customize this payment sheet to include the user details and payment information you need for your Apple Pay integration.

For more details about Apple Pay compatibility, see the [Apple support article](https://support.apple.com/en-us/HT208531).

<img src="https://www.paypalobjects.com/ppdevdocs/img/applepay_mobile.png" alt="How it works" />

## Integration video [#integration-video]

Watch our video tutorial for this integration:

<iframe src="https://www.youtube-nocookie.com/embed/E3gUASHQMrU?si=6xjmiONzmpDgg-oA" title="How to integrate Apple Pay" frameBorder="0" scrolling="no" />

## Know before you code [#know-before-you-code]

> **Info:** You must be an approved partner to integrate the Apple Pay SDK.
>
> For customers to pay with Apple Pay, they must be in a region where Apple Pay is supported, and their devices must meet the following requirements:
>
> * Device compatibility: The device must support Apple Pay.
> * iOS version: iOS 12.1 or later.
> * Desktop: macOS 10.14.1 or later.
> * Supported browsers: Safari. With the [latest Apple Pay SDK](https://applepay.cdn-apple.com/jsapi/1.latest/apple-pay-sdk.js), customers can also pay using non-Safari browsers.
>
> PayPal also provides iframe support for Apple Pay. To use Apple Pay within an iframe:
>
> * The iframe tag must have the attribute `allow="payment"`.
> * The parent domain hosting the iframe needs to have its domain validated by following the usual process with PayPal.
>
> [Check Compatibility](https://support.apple.com/en-us/102896)

> **Info:** Currently supports Apple Pay one-time payments with the buyer present.
>
> * Review Apple's terms and conditions for the Apple Pay platform.
> * See Apple's developer terms for more information.
>
> [Apple Terms and Conditions](https://www.apple.com/legal/applepayments/)
>
> [App Store Review Guidelines](https://developer.apple.com/app-store/review/guidelines/)

Get up and running in GitHub Codespaces

GitHub Codespaces are cloud-based development environments where you can code and test your PayPal integrations. [Learn more](/sandbox-testing/overview)

[Open in Codespaces](https://github.com/codespaces/new/paypal-examples/applepay)

## 1. Set up your sandbox account to accept Apple Pay [#1-set-up-your-sandbox-account-to-accept-apple-pay]

Before you can accept Apple Pay on your website, verify that your sandbox business account supports Apple Pay. Use the PayPal Developer Dashboard to set up your sandbox account to accept Apple Pay.

1. Log into the [PayPal Developer Dashboard](https://developer.paypal.com/dashboard/) and go to your sandbox account.
2. Go to **Apps & Credentials**.
3. Make sure you are in the PayPal sandbox environment by selecting **Sandbox** at the top.
4. Select or create an app.
5. Scroll down to **Features** and check if Apple Pay is enabled. If Apple Pay isn't enabled, select the **Apple Pay** checkbox and select the **Save** link to enable Apple Pay.

If you created a sandbox business account through [sandbox.paypal.com](https://sandbox.paypal.com/), and the Apple Pay status for the account shows as disabled, [complete the sandbox onboarding steps](https://www.sandbox.paypal.com/bizsignup/add-product?product=payment_methods\&capabilities=APPLE_PAY&_ga=1.255056589.491931369.1702610895) to enable Apple Pay.

> **Info:** **Tip:** When your integration is ready to go live, read the Go live section for details about the additional steps needed for Apple Pay onboarding.

## 2. Get started in your testing environment [#2-get-started-in-your-testing-environment]

Before you develop your Apple Pay on the Web integration, you need to complete
[Get started](/api/rest/) to set up your PayPal account, client ID, and sandbox emails for testing.

1. **Download and host** the domain association file for your sandbox environment.
2. **Register your sandbox domain.**
3. **Create an Apple Pay sandbox account** for testing. You don't need an Apple developer account to go live.

> **Info:** **Important:** You need to verify any domain names that you want to show an Apple Pay button. Apple rejects payments from unverified domains. The Apple Pay payment method won't work if the domain isn't registered.

## Download and host sandbox domain association file [#download-and-host-sandbox-domain-association-file]

1. Download the domain association file for your sandbox environment.
2. Host the file on your test environment at `/.well-known/apple-developer-merchantid-domain-association.`

[Download](https://paypalobjects.com/devdoc/apple-pay/sandbox/apple-developer-merchantid-domain-association)

## Register your sandbox domains [#register-your-sandbox-domains]

1. Go to your PayPal Developer Dashboard.
2. Register all high-level domains and subdomains that show the Apple Pay button, such as businessexample.com and checkout.businessexample.com.
3. After you register the domains and subdomains, you can test the Apple Pay buttons.

## Create Apple Pay sandbox account [#create-apple-pay-sandbox-account]

Create an Apple Pay sandbox account on the Apple Developer website to get a test wallet and test cards to test your Apple Pay integration.

If you already have an Apple sandbox account, you can use that account and move on to the next step.

1. Create an [Apple developer account](https://developer.apple.com/).
2. Create an [Apple sandbox account](https://developer.apple.com/apple-pay/sandbox-testing/).
3. Get test cards from your Apple sandbox account.

## 3. Integrate Apple Pay checkout [#3-integrate-apple-pay-checkout]

Follow this integration process to add Apple Pay as a checkout option, customize the payment experience, and process payments.

> **Info:** **Important:** You can find a complete example in the [GitHub repo](https://github.com/paypal-examples/applepay).

### Call the Orders API [#call-the-orders-api]

To accept Apple Pay directly on your website, create API endpoints on your server that communicate with the
[PayPal Orders v2 API](/api/orders/v2). These endpoints can create an order, authorize payment, and capture payment for an order.

### Server-side example (Node.js) [#server-side-example-nodejs]

The following example uses the
[PayPal Orders v2 API](/api/orders/v2) to add routes to an Express server for creating orders and capturing payments.

#### server.js

```javascript lineNumbers
import * as PayPal from "./paypal-api.js";

/* Create Order route Handler */
app.post("/api/orders", async (req, res) => {
  const order = await PayPal.createOrder();
  res.json(order);
});

/* Capture Order route Handler */
app.post("/api/orders/:orderID/capture", async (req, res) => {
  const { orderID } = req.params;
  const captureData = await PayPal.capturePayment(orderID);
  res.json(captureData);
});
```

#### paypal-api.js

```javascript lineNumbers
// create an order
export async function createOrder() {
  const purchaseAmount = "100.00";
  const accessToken = await generateAccessToken();
  const url = `${base}/v2/checkout/orders`;
  const response = await fetch(url, {
    method: "post",
    headers: {
      "Content=Type": "application/json",
      Authorization: `Bearer ${accessToken}`,
    },
    body: JSON.stringify({
      intent: "CAPTURE",
      purchase_units: [
        {
          amount: {
            currency_code: "USD",
            value: purchaseAmount,
          },
        },
      ],
    }),
  });
  const data = await response.json();
  return data;
}

// capture payment for an order
export async function capturePayment(orderId) {
  const accessToken = await generateAccessToken();
  const url = `${base}/v2/checkout/orders/${orderId}/capture`;
  const response = await fetch(url, {
    method: "post",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${accessToken}`,
    },
  });
  const data = await response.json();
  return data;
}
```

## 4. Set up your Apple Pay button [#4-set-up-your-apple-pay-button]

You need to integrate with the Apple Pay JavaScript SDK and the JavaScript SDK to add Apple Pay to your site.

### Integrate JavaScript SDK [#integrate-javascript-sdk]

Use this script to integrate with the JavaScript SDK:

```html lineNumbers
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&currency=USD&buyer-country=US&merchant-id=SUB_MERCHANT_ID&components=applepay"></script>
```

Include `applepay` in the `components` list.

## Integrate Apple JavaScript SDK [#integrate-apple-javascript-sdk]

Use this script to integrate with the Apple JavaScript SDK:

```html lineNumbers
<script src="https://applepay.cdn-apple.com/jsapi/1.latest/apple-pay-sdk.js"></script>
```

PayPal's Apple Pay component interacts with your JavaScript code in 4 areas:

1. Checking merchant eligibility for Apple Pay: `paypal.Applepay().config()`.
2. Creating an Apple Pay session.
3. Handling the `onvalidatemerchant` callback: `paypal.Applepay().validateMerchant()`.
4. Handling the `onpaymentauthorized` callback: `paypal.Applepay().confirmOrder()`.

Before you show the Apple Pay button, make sure that you can create an Apple Pay instance and that the device can make an Apple Pay payment.

Use `ApplePaySession.canMakePayments` to check if the device can make Apple Pay payments.

> **Info:** **Tip:** When testing, you need to be logged into the iCloud account for your testing environment. Testing in the sandbox requires you to log into an [iTunes Connect sandbox tester account](https://developer.apple.com/apple-pay/sandbox-testing/), which you can create with an [Apple Developer account](https://developer.apple.com/help/account/). When you test in a live environment, log into a live iCloud account.

Check for device and merchant eligibility before setting up the Apple Pay button.

To check eligibility, use the JavaScript SDK API `paypal.Applepay().config()`.

```html lineNumbers
<div id="applepay-container"></div>
```

```javascript lineNumbers
if (!window.ApplePaySession) {
  console.error("This device does not support Apple Pay");
}
if (!ApplePaySession.canMakePayments()) {
  console.error("This device is not capable of making Apple Pay payments");
}
const applepay = paypal.Applepay();
applepay
  .config()
  .then((applepayConfig) => {
    if (applepayConfig.isEligible) {
      document.getElementById("applepay-container").innerHTML =
        '<apple-pay-button id="btn-appl" buttonstyle="black" type="buy" locale="en">';
    }
  })
  .catch((applepayConfigError) => {
    console.error("Error while fetching Apple Pay configuration.");
  });
```

> **Info:** **Tip:** You can find more details on how to set up the Apple Pay button in [Apple's developer documentation](https://developer.apple.com/documentation/applepayjs/displaying_apple_pay_buttons).

## 5. Create Apple Pay session [#5-create-apple-pay-session]

The `ApplePaySession` object manages the Apple Pay payment process on the web. Create a new `ApplePaySession` each time a buyer explicitly requests a payment, such as inside an `onclick` event. If you don't create an `ApplePaySession` each time, you get a "Must create a new `ApplePaySession` from a user gesture handler" JavaScript exception. For more information about this error, visit Apple's Creating an Apple Pay Session page.

For each `ApplePaySession`, create an [`ApplePayPaymentRequest`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest) object, which includes information about payment processing capabilities, the payment amount, and shipping information.

The response object of the JavaScript SDK API `paypal.Applepay().config()` provides the following parameters in the `ApplePayPaymentRequest` object:

* `countryCode`
* `merchantCapabilities`
* `supportedNetworks`

```javascript lineNumbers
const paymentRequest = {
  countryCode: applepayConfig.countryCode,
  merchantCapabilities: applepayConfig.merchantCapabilities,
  supportedNetworks: applepayConfig.supportedNetworks,
  currencyCode: "USD",
  requiredShippingContactFields: ["name", "phone", "email", "postalAddress"],
  requiredBillingContactFields: ["postalAddress"],
  total: {
    label: "Demo",
    type: "final",
    amount: "100.00",
  },
};
const session = new ApplePaySession(4, paymentRequest);
```

Include the new `ApplePaySession` inside a gesture handler, such as an `onclick` event or an `addEventListener` click handler.

Creating an `ApplePaySession` object throws a JavaScript exception if any of the following occurs:

* Any Apple Pay JavaScript API is called from an insecure page that doesn't use `https`.
* An incorrect payment request is passed. Payment requests are incorrect if they contain missing, unknown, or not valid properties, or if the total amount is negative.

## onvalidatemerchant callback [#onvalidatemerchant-callback]

Use `paypal.Applepay().validateMerchant()` in the `onvalidatemerchant` callback to create a validated Apple Pay session object:

```javascript lineNumbers
session.onvalidatemerchant = (event) => {
  applepay
    .validateMerchant({
      validationUrl: event.validationURL,
      displayName: "My Store",
    })
    .then((validateResult) => {
      session.completeMerchantValidation(validateResult.merchantSession);
    })
    .catch((validateError) => {
      console.error(validateError);
      session.abort();
    });
};
```

## onpaymentauthorized callback [#onpaymentauthorized-callback]

Safari calls the `onpaymentauthorized` callback with an `event` object. The `event` object passes a `token` which you need to send to PayPal to confirm the order.

Capture the order using the [PayPal Orders v2 API](/api/orders/v2). Use `paypal.Applepay().confirmOrder()` to send the `orderID`, the Apple Pay token, billing contact details, and confirm the order.

```javascript lineNumbers
session.onpaymentauthorized = (event) => {
  console.log("Your billing address is:", event.payment.billingContact);
  console.log("Your shipping address is:", event.payment.shippingContact);
  fetch("/api/orders", {
    method: "post",
    body: {},
  })
    .then((res) => res.json())
    .then((createOrderData) => {
      var orderId = createOrderData.id;
      applepay
        .confirmOrder({
          orderId: orderId,
          token: event.payment.token,
          billingContact: event.payment.billingContact,
        })
        .then((confirmResult) => {
          session.completePayment(ApplePaySession.STATUS_SUCCESS);
          fetch(`/api/orders/${orderId}/capture`, {
            method: "post",
          })
            .then((res) => res.json())
            .then((captureResult) => {
              console.log(captureResult);
            })
            .catch((captureError) => console.error(captureError));
        })
        .catch((confirmError) => {
          if (confirmError) {
            console.error("Error confirming order with applepay token");
            console.error(confirmError);
            session.completePayment(ApplePaySession.STATUS_FAILURE);
          }
        });
    });
};
```

## 6. Show the payment sheet [#6-show-the-payment-sheet]

After you have created the Apple Pay session and added the callbacks, call the `session.begin` method to show the payment sheet. You can only call the `begin` method when a buyer explicitly requests a payment, such as inside an `onclick` event. The `begin` method throws a JavaScript exception if the buyer does not explicitly request the action:

```javascript lineNumbers
session.begin();
```

After the buyer starts a payment in the browser, they use their Apple device to authorize the payment.

### Customize payment [#customize-payment]

Customize the payment experience using the
[Apple Pay JavaScript SDK](https://developer.apple.com/documentation/apple_pay_on_the_web).

Per Apple's development guidelines, your Apple Pay integration needs to follow these rules:

1. The last step of an Apple Pay transaction should be when the buyer uses the payment sheet to confirm the payment.
2. Don't ask the buyer to complete additional confirmation after they use the Apple Pay payment sheet to confirm the payment.
3. Don't allow changes to the order after the buyer confirms the payment on the Apple Pay payment sheet.

The commonly used customizations for Apple Pay are:

| Customization                                                                                         | Apple Pay SDK Details                                                                                                                                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| A set of line items that explain the subtotal, tax, discount, and additional charges for the payment. | [`lineItems`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/1916120-lineitems)                                                                                                                                                                                                                                                                                   |
| The billing information fields that the buyer must provide to fulfill the order.                      | [`requiredBillingContactFields`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/2216120-requiredbillingcontactfields)                                                                                                                                                                                                                                             |
| The shipping information fields that the buyer must provide to fulfill the order.                     | [`requiredShippingContactFields`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/2216121-requiredshippingcontactfields)                                                                                                                                                                                                                                           |
| The buyer's billing contact information.                                                              | [`billingContact`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/1916125-billingcontact)                                                                                                                                                                                                                                                                         |
| The buyer's shipping contact information.                                                             | [`requiredShippingContactFields`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaypaymentrequest/2216121-requiredshippingcontactfields)<br />Call the [`onshippingcontactselected`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaysession/1778009-onshippingcontactselected)event handler when the user selects a shipping contact in the payment sheet. |
| The shipping method for a payment request.                                                            | [`ApplePayShippingMethod`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepayshippingmethod)<br />Call the [`onshippingmethodselected`](https://developer.apple.com/documentation/apple_pay_on_the_web/applepaysession/1778028-onshippingmethodselected) event handler when the user selects a shipping method in the payment sheet.                                                |

## 7. Test your integration [#7-test-your-integration]

Test your Apple Pay integration in the PayPal sandbox and production environments to ensure that your app works correctly.

Use your personal sandbox login information during checkout to complete a payment using Apple Pay. Then, log into the sandbox site [sandbox.paypal.com](https://sandbox.paypal.com) to see that the money has moved into your account.

1. Open your test page with the Safari web browser on an iOS device or computer.
2. Get a test card from your Apple sandbox account.
3. Add the test card to your Apple Wallet on your iOS device or by using the Safari browser on the web.
4. Select the **Apple Pay** button to open a pop-up with the Apple Pay payment sheet.
5. Make a payment using the Apple Pay payment sheet.
6. If you have an additional confirmation page on your merchant website, continue to confirm the payment.
7. Log in to your merchant account and continue to your confirmation page to confirm that the money you used for payment showed up in the account.

## 8. Go live [#8-go-live]

Make Apple Pay available to buyers using your website or app.

> **Info:** **Important:** Before going live, complete [production onboarding](https://www.paypal.com/bizsignup/add-product?product=payment_methods\&capabilities=APPLE_PAY) to process Apple Pay payments with your live PayPal account.

### Live environment [#live-environment]

If you're a new merchant, sign up for a [PayPal business account](https://www.paypal.com/business).

Use your personal production login information during checkout to complete an Apple Pay transaction. Then log into **paypal.com** to see the money move out of your account.

### Get started in your live environment [#get-started-in-your-live-environment]

Verify any domain names in your live environment that will show an Apple Pay button. Apple Pay transactions only work on a domain and site registered to you.

* [Download and host](#download-and-host-live-domain-association-file) the domain association file for your live environment.
* [Register your live domain](#register-your-live-domain-on-paypal) on your PayPal Developer Dashboard.

> **Info:** **Important:** The Apple Pay payment method won't work if the domain and site aren't registered. The merchant that owns the domain is responsible for registering that domain.

**Prerequisites**

Enable Apple Pay for your live account:

1. Log into the PayPal Developer Dashboard with your live PayPal account.
2. Select the **Sandbox/Live** toggle so it shows **Live**.
3. Go to **Apps & Credentials**.
4. Scroll down to **Features**.
5. Select the **Apple Pay** checkbox and select the **Save** link.

Create an app:

1. Log into the PayPal Developer Dashboard with your live PayPal account.
2. Select the **Sandbox/Live** toggle so it shows **Live**.
3. Go to **Apps & Credentials**.
4. Create an app similar to what you created in the sandbox. You don't need to log into a separate test account.

### Download and host live domain association file [#download-and-host-live-domain-association-file]

Host a domain association file for each high-level domain and subdomain that show the Apple Pay button.

1. Download the domain association file for your live environment.
2. Host the file on your live site for each domain and subdomain you want to register, at `/.well-known/apple-developer-merchantid-domain-association`. For example:
   * `https://example.com/.well-known/apple-developer-merchantid-domain-association`
   * `https://subdomain.example.com/.well-known/apple-developer-merchantid-domain-association`

[Download](https://paypalobjects.com/devdoc/apple-pay/well-known/apple-developer-merchantid-domain-association)

> **Info:** **Note:** Remove the file extension from the domain association file when you host it on your server.

### Register your live domain on PayPal [#register-your-live-domain-on-paypal]

Add all high-level domains that show the Apple Pay button.

1. Log into the PayPal Developer Dashboard with your live PayPal account.
2. Select the **Sandbox/Live** toggle so it shows **Live**.
3. Go to **Apps & Credentials**.
4. Select your app.
5. Scroll down to **Features** > **Accept payments** > **Advanced Credit and Debit Card Payments**.
6. Check if Apple Pay is enabled. If Apple Pay isn't enabled, select the **Apple Pay** checkbox and select the **Save** link to enable Apple Pay.
7. Select the **Manage** link in the **Apple Pay** section.
8. Select **Add Domain** and enter your domain name.
9. Select **Register Domain**. If registration fails, check that the domain association file is live and saved to the right place on your live site.

> **Info:** **Note:** When Apple verifies a domain, it makes a request to retrieve the domain verification file. Ensure that:
>
> * The file is not served with a `3XX` status code. Apple does not support HTTP URL redirects for the domain association file.
> * This file is served over HTTPS 1.1.
> * **Important:** This file is served with `Content-Type: application/octet-stream` to indicate that this is a binary file download.
> * The HTTP response for this request returns this file as a binary object and not as HTML, or plain text.
> * Access to this file is not behind a firewall. See [Apple documentation](https://developer.apple.com/documentation/apple_pay_on_the_web/setting_up_your_server) on allowing Apple IP addresses.

After your domain is registered:

* The domain appears under **Domains registered with Apple Pay**.
* Buyers can make payments using the Apple Pay button on the registered website.

## Testing in your live environment [#testing-in-your-live-environment]

When testing a purchase in production, consider:

* The business account receiving money can't also make the purchase.
* If you create a personal account with the same information as the business account, those accounts might experience restrictions.

How to test Apple Pay payments in a live environment:

1. Open your test page with Safari on iOS or desktop.
2. Select the **Apple Pay** button to open a pop-up with the Apple Pay payment sheet.
3. Proceed with the Apple Pay checkout transaction.
4. If you have an additional confirmation page on your merchant website, confirm the payment.
5. Log in to your merchant account and confirm that the money has moved into that account.

## Troubleshoot your integration [#troubleshoot-your-integration]

Make sure that there are no browser console warnings or errors. The JavaScript SDK configuration attributes have distinct validation checks for input formatting and values.

If the validation fails, the web browser's developer console shows warning messages that say which property is incorrect and what you need to do to address the issue. The library generally attempts to revert to the safe default values if missing or incorrect inputs exist.

## Next steps & customizations [#next-steps--customizations]

Get started testing, add security to your checkout experience or create customizations for your audience.

> **Info:** [Advanced Credit and Debit Card Payments](/v5/expanded/overview/)
>
> Add PayPal payment buttons and customized card fields.
