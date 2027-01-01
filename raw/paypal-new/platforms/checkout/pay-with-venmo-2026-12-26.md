<!-- Source URL: https://developer.paypal.com/platforms/checkout/pay-with-venmo.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Pay with Venmo
description: Understand how Venmo payments work for your sellers, who can use
  them, and which features they support.
---

# Pay with Venmo (/platforms/checkout/pay-with-venmo)



Add the Venmo button to your existing PayPal Checkout integration so payers can check out with Venmo.

When you integrate with Venmo, your payers get:

* A streamlined checkout process.
* Choice of any payment method added to the Venmo wallet.
* The ability to split purchases among friends.
* The option to share purchase information on a social feed.

## Eligibility [#eligibility]

Venmo has the following requirements:

* US-based sellers and US-based payers only.
* Payments must be in US dollars.
* You must integrate using the [JavaScript SDK](/sdk/js/).
* Payers on mobile devices must use Safari on iOS or Chrome on Android.
* Payers on desktop web browsers can use any major web browser.
* Payers must have the Venmo iOS or Android app installed.

## Integration methods [#integration-methods]

### [Pay with Venmo](/platforms/checkout/pay-with-venmo/integrate/)

Add the Venmo button to your standard payments integration.

### [JavaScript SDK reference](/sdk/js/reference/)

After you integrate, check that your buttons render in the layout you want.

## How it works [#how-it-works]

Your existing PayPal buttons show a Venmo button. When payers select Venmo, they can pay in the Venmo app.

Payers can use Venmo on the same pages they use PayPal, including your product page, cart page, and checkout page.

<iframe sandbox="allow-scripts allow-same-origin" src="https://www.paypal.com/webapps/hermes/button?version=4&env=production&style.size=large&funding.allowed=venmo&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal" width="300" height="70" frameBorder="0" scrolling="no" />

> **Note:** **Note:** Payers must have the Venmo app installed.

### Mobile workflow [#mobile-workflow]

Payers can switch to the Venmo app to authorize and complete the payment.

<img src="https://www.paypalobjects.com/devdoc/VenmoFlowUpdated.png" alt="Payer,experience,on,mobile" />

1. The payer selects the Venmo button. Their mobile device switches to the Venmo app to complete payment.
2. The payer selects **Pay**.
3. The payer returns to your website.

> **Note:** **Note:** Payers on mobile devices must use Safari on iOS or Chrome on Android.

### Desktop browser checkout flow [#desktop-browser-checkout-flow]

Payers can scan a QR code using their Venmo app to authorize and complete the payment.

1. The payer selects the Venmo button on the desktop to generate a QR code.

<img src="https://www.paypalobjects.com/devdoc/MerchantDesktop.jpg" />

<img src="https://www.paypalobjects.com/devdoc/Merchant%20-%20QR.jpg" />

2. The payer scans the QR code from the Venmo app on a mobile device or using the mobile device camera.

<img src="https://www.paypalobjects.com/devdoc/MerchantQR_ScanBorder.png" />

3. The payer completes the payment review on the Venmo app.

<img src="https://www.paypalobjects.com/devdoc/MerchantQR_Paysheet.png" />

4. The payer returns to your website to complete the payment.

<img src="https://www.paypalobjects.com/devdoc/Merchant_desktopconfirmation.jpg" />

## Supported features [#supported-features]

| Feature                                                        | Supported |
| -------------------------------------------------------------- | --------- |
| One-time payments                                              | Yes       |
| Authorization and capture                                      | Yes       |
| Online purchases                                               | Yes       |
| [Save Venmo during purchase](/sdk/js/save-with-purchase/venmo) | Yes       |
| [Shipping module](/v5/checkout/add-shipping)                   | Yes       |
| [Multi-seller payments](/platforms/checkout)                   | No        |
| Save Venmo for purchase later                                  | No        |
| Buy online, pay in store                                       | No        |
| Contact module                                                 | No        |
