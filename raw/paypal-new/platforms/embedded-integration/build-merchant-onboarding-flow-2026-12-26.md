<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/build-merchant-onboarding-flow.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Build merchant onboarding with the Partner SDK
description: Load, initialize, and render the SDK, handle callbacks, and track
  merchant onboarding status.
---

# Build merchant onboarding with the Partner SDK (/platforms/embedded-integration/build-merchant-onboarding-flow)



Use the Partner SDK to embed PayPal's merchant onboarding experience in your platform after you create your partner referral URL and client token.

## 1. Load Partner SDK [#1-load-partner-sdk]

The Partner SDK provides pre-built tools that render the embedded merchant onboarding flow on your webpage.

For the live environment: `https://www.paypalobjects.com/sdk/v1/js/partner.js`

For the sandbox environment: `https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js`

**Result:** The script introduces a `window.Paypal.onboard` element for initializing and rendering the merchant onboarding experience.

```javascript lineNumbers
<script src="https://www.paypalobjects.com/sdk/v1/js/partner.js" defer></script>
<!-- or for sandbox -->
<script src="https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js" defer></script>
```

**Important information**

* Review the SDK security [best practices](/sdk/js/v5/best-practices) and update your implementation to match.
* Use sandbox URLs only in development and testing environments.
* Switch to live URLs when you deploy to the live environment.

## 2. Initialize Partner SDK [#2-initialize-partner-sdk]

Use the `window.Paypal.onboard.initialize()` method to create a Partner SDK instance and include the following parameters:

* `accessToken`: The browser-safe client token that you generate with the OAuth API.
* `actionUrl`: The merchant onboarding URL that the Partner Referrals API returns.
* `style`: An optional object that customizes the appearance of the onboarding experience. For more information about styling options, see [Customize SDK styles](/platforms/embedded-integration/reference#customize-sdk-styles).
* `onComplete`, `onError`, and `onSDKError`: Optional callback functions that handle onboarding events and user interactions. For more information about Partner SDK callbacks, see [Handle Partner SDK callbacks](/platforms/embedded-integration/build-merchant-onboarding-flow/#4-handle-partner-sdk-callbacks).

**Response**: The method creates an initialized onboarding instance that can render the merchant signup experience on your platform.

```javascript lineNumbers
<script>
  window.Paypal.onboard.initialize({
    accessToken: ACCESS_TOKEN,
    actionUrl: ACTION_URL,
    style: PAYPAL_THEME, // custom styling
    ... // callbacks
  });
</script>
```

## 3. Render Partner SDK [#3-render-partner-sdk]

After you initialize the Partner SDK, render the merchant onboarding experience on your webpage.

To render the onboarding experience:

1. **Define the container for the onboarding experience:** Include a container element in the HTML file for the webpage where you want to render the experience. Render the SDK on a dedicated page in your platform's logged-in customer experience. Make sure the target element is a [block-level](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) element.
2. **Render the onboarding experience:** Use the `window.Paypal.onboard.render()` method with the ID of your block-level element. Replace `ELEMENT_ID` with the `id` attribute of your block-level element.

```html lineNumbers
<div id="ELEMENT_ID"></div>
<script>
  window.Paypal.onboard.render('ELEMENT_ID');
</script>
```

**Result:** The SDK renders the merchant onboarding experience for your customers.

> **Info:** **Notes**:
>
> * Track onboarding status by listening to webhook notifications.
> * You can also send `GET` requests with the `tracking_id` from your Partner Referrals API request.

## 4. Handle Partner SDK callbacks [#4-handle-partner-sdk-callbacks]

Manage onboarding events and user interactions with callback functions that you pass during Partner SDK initialization.

The Partner SDK supports the following callback types:

* [onComplete()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-onboarding-completion)
* [onError()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-errors)
* [onSDKError()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-sdk-errors)

### Handle onboarding completion [#handle-onboarding-completion]

Use the `onComplete()` callback function to run logic in your app when the merchant reaches the final page of the onboarding flow. This function runs immediately before the Done page appears, which marks the final state of onboarding.

The final state is one of the following:

* Successfully provisioned
* More information needed
* Uploaded documents pending review
* Denied provisioning

**Response:** The callback runs when the merchant finishes the onboarding process.

```javascript lineNumbers
window.Paypal.onboard.initialize({
  accessToken: 'CLIENT_TOKEN',
  actionUrl: 'ACTION_URL',
  onComplete: function() {
    alert("Onboard completed!");
    window.location.href = "https://www.mypartnerwebsite.com/";
  }
}).render('root');
```

### Handle errors [#handle-errors]

Use the `onError()` callback function to handle errors during the merchant onboarding process. The function receives the `error` and `errorInfo` parameters. The `error` parameter contains the error that the component throws, and `errorInfo` provides additional context, including the `componentStack` trace.

**Response:** The callback processes onboarding-specific errors and provides error details for troubleshooting onboarding failures, including terminal errors after the maximum number of retry attempts.

```javascript lineNumbers
window.Paypal.onboard.initialize({
  accessToken: 'CLIENT_TOKEN',
  actionUrl: 'ACTION_URL',
  onError: function(error, errorInfo) {
    alert("There is an error\nError: " + error + "\nError Description: \n" + errorInfo);
    window.location.reload();
  }
}).render('root');
```

### Handle SDK errors [#handle-sdk-errors]

Use the `onSDKError()` callback function to handle SDK-specific errors, such as failures when the SDK fetches PayPal onboarding components. The function receives the `error` and `errorInfo` parameters. By default, the SDK shows an error page with a retry button. Use this callback to define what happens when merchants select the retry button.

**Response:** The callback handles SDK-specific errors and defines what happens when merchants select the retry button.

```javascript lineNumbers
window.Paypal.onboard.initialize({
  accessToken: 'CLIENT_TOKEN',
  actionUrl: 'ACTION_URL',
  onSDKError: function(error, errorInfo) {
    alert("There is an error\nError: " + error + "\nError Description: \n" + errorInfo.componentStack);
    window.location.reload();
  }
}).render('root');
```

## Track onboarding status [#track-onboarding-status]

After you initialize the Partner SDK and render the onboarding experience, check the merchant onboarding status in one of two ways:

* [Use webhooks](#use-webhooks)
* [Poll for updates](#poll-for-updates)

### Use webhooks [#use-webhooks]

A webhook event is an external event that your app knows about only when it receives a notification. For example, PayPal triggers a webhook event when it creates a merchant account or when the account status changes.

Subscribe to webhook events and register a callback URL, also called a listener URL. When an event occurs, PayPal sends a notification to the registered callback URL. Code your app to complete actions based on the notifications it receives.

To handle webhook events:

1. Review the list of webhook events for merchant onboarding and select the events that your app subscribes to:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED`: Occurs when PayPal creates a merchant account
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED`: Occurs when PayPal changes the merchant's verification status
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-UPDATED`: Occurs when PayPal updates the merchant account data
2. Subscribe to the selected webhook events in one of the following ways:
   * **PayPal developer account**: Log into your account, go to the **App details** page > **Features** > **Webhooks**, and subscribe to webhook events.
   * [Webhooks management API](/api/webhooks/v1)
3. In your server-side app code, define a webhook handler that:
   * [Listens to the webhook event](/api/rest/webhooks/rest/#subscribing-a-listener-url)
   * [Confirms receipt of the webhook event to PayPal](/api/rest/webhooks/#receiving-the-message)
   * [Verifies the source of the event notification](/api/rest/webhooks/#verifying-the-message-received)
   * Completes further actions based on event data

For more information, see [webhooks overview](/api/rest/webhooks/) and [webhooks integration guide](/api/rest/webhooks/rest/).

### Poll for updates [#poll-for-updates]

To check the status of merchant onboarding, send periodic `GET` requests to fetch the merchant status. Contact your PayPal account manager for the endpoints and implementation details.

After you send the `GET` request, check that the required capabilities in the response show an `ACTIVE` status. The following tables list the capabilities for each feature and the possible status values:

| **Feature**<br />                           | **Capability**<br />                    |
| ------------------------------------------- | --------------------------------------- |
| PayPal, Pay Later, and Venmo payments<br /> | `RECEIVE_MONEY`<br />                   |
| Withdraw to bank account<br />              | `WITHDRAW_MONEY`<br />                  |
| Card fields<br />                           | `CUSTOM_CARD_PROCESSING`<br />          |
| Vaulting<br />                              | `PAYPAL_WALLET_VAULTING_ADVANCED`<br /> |
| Google Pay<br />                            | `GOOGLE_PAY`<br />                      |
| Apple Pay<br />                             | `APPLE_PAY`<br />                       |

| **Capability status**<br />                      | **Description**<br />                                                                      |
| ------------------------------------------------ | ------------------------------------------------------------------------------------------ |
| `ACTIVE`<br />                                   | The merchant is ready to use this capability.<br />                                        |
| `APPROVED`<br />                                 | The merchant cannot use this capability for a short time.<br />                            |
| `PENDING`, `NEED_DATA`, `IN-REVIEW`<br />        | The merchant cannot use this capability until they provide more data through PayPal.<br /> |
| `SUSPENDED`, `REVOKED`, `DENY`, `INACTIVE`<br /> | The merchant cannot use this capability.<br />                                             |
