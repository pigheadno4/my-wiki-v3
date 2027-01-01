<!-- Source URL: https://developer.paypal.com/platforms/checkout/pay-with-venmo/integrate.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Integrate Venmo for your sellers with JavaScript SDK v5
description: Add the Venmo button to a standard checkout integration for sellers
  you onboard, available to select partners only.
badges:
  - type: neutral
    text: JavaScript SDK v5
---

# Integrate Venmo for your sellers with JavaScript SDK v5 (/platforms/checkout/pay-with-venmo/integrate)



Add the Venmo button to your standard PayPal Checkout integration.

## Know before you code [#know-before-you-code]

* This integration is available to select partners only.
* Complete [Onboard Sellers](/platforms/seller-onboarding/) before you begin this integration.
* You need an [access token](/platforms/get-started/).
* To run test transactions, set `client-id` to your sandbox client ID.
* Complete a [standard PayPal Checkout integration](/platforms/checkout/standard/).

## Add Venmo button [#add-venmo-button]

1. Add the JavaScript SDK code to show the Venmo button on your product and checkout pages.
2. Decide where the SDK renders the Venmo button. Use button options to control the button layout.

Add the following code to your page, and replace `YOUR_CLIENT_ID` with your client ID.

```text lineNumbers
<!-- Set up a container element for the button -->
<div id="paypal-button-container"></div>

<!-- Include the PayPal JavaScript SDK. Replace `YOUR_CLIENT_ID` with your client ID.-->
<!-- Note that `enable-funding=venmo` is added as a query parameter -->
<script src="https://www.paypal.com/sdk/js?client-id=YOUR_CLIENT_ID&enable-funding=venmo"></script>

<script>
  // Render the Venmo button into #paypal-button-container
  paypal.Buttons().render('#paypal-button-container')
</script>
```

### Step result [#step-result]

<iframe sandbox="allow-scripts allow-same-origin" src="https://www.paypal.com/webapps/hermes/button?version=5&env=production&style.size=large&funding.allowed=venmo,paylater&sessionID=46171950e0&locale.x=en_US&logLevel=warn&uid=f6713002fd&xcomponent=1&style.shape=rect&style.label=paypal&style.layout=vertical&funding.disallowed=card,credit" width="300" frameBorder="0" scrolling="no" />

## Test and go live [#test-and-go-live]

**Note:** Venmo is available in the US only. To simulate the Venmo button in the PayPal sandbox, add the `buyer-country=US` parameter to your JavaScript SDK code.

Pay with Venmo is a mobile experience, so be sure you have the Venmo iOS or Android app installed. You can test this feature in Safari on iOS or Chrome on Android.

In the sandbox environment, you can test your integration without moving any money. For more information on testing Venmo, see [Test Venmo in sandbox](/platforms/checkout/pay-with-venmo/test/).

## Best practices [#best-practices]

Follow these practices to show Venmo correctly in your checkout.

### Enable Venmo as a funding source [#enable-venmo-as-a-funding-source]

PayPal Checkout integrations don't show Venmo as a payment option by default. Add `enable-funding=venmo` as a query parameter to your JavaScript SDK `<script>` tag to show Venmo as a payment option.

### Allow for Venmo placement [#allow-for-venmo-placement]

If you have an existing vertical button stack, an additional Venmo button renders under the stack. Leave enough room on your page for the Venmo button.

### Display funding source used [#display-funding-source-used]

If your confirmation page or notification shows the funding source the payer used, use an `onClick` handler to show Venmo in the confirmation notification.

```text lineNumbers
let fundingSource

paypal.Buttons({
  onClick: (data) => {
    // fundingSource = "venmo"
    fundingSource = data.fundingSource

    // Use this value to determine what funding source was used to pay
    // Update your confirmation pages and notifications from "PayPal" to "Venmo"
  },
})
```
