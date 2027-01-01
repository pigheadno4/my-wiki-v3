<!-- Source URL: https://developer.paypal.com/platforms/embedded-integration/build-merchant-onboarding-flow.md -->
<!-- Fetched: 2026-07-15 -->
<!-- Discovery: paypal-new sealed inventory -->

# Build merchant onboarding workflow (/platforms/embedded-integration/build-merchant-onboarding-flow)



After generating your Partner Referral URL and client token, use the Partner SDK to embed PayPal's merchant onboarding experience directly into your platform.

## 1. Load Embedded SDK [#1-load-embedded-sdk]

PayPal's Embedded SDK provides the necessary pre-built tools to render the embedded merchant onboarding flow on your webpage.

For production environment: `https://www.paypalobjects.com/sdk/v1/js/partner.js`

For sandbox environment: `https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js`

**Result:** The script introduces a `window.Paypal.onboard` element for initializing and rendering the merchant onboarding experience.

```javascript lineNumbers
<script src="https://www.paypalobjects.com/sdk/v1/js/partner.js" defer></script>
<!-- or for sandbox -->
<script src="https://www.paypalobjects.com/sdk/v1/js/sandbox.partner.js" defer></script>
```

**Important information**

* Review SDK security [best practices](/sdk/js/best-practices/#content-security-policy) and adjust your implementation accordingly.
* Use sandbox URLs for development and testing environments only.
* Switch to production URLs when deploying to live environments.

## 2. Initialize Embedded SDK [#2-initialize-embedded-sdk]

Use the `window.Paypal.onboard.initialize()` method to create a Partner SDK instance and include the following parameters:

* `accessToken`: The browser-safe client token generated from the OAuth API.
* `actionUrl`: The merchant onboarding URL generated from the Partner Referrals API.
* `style`: Optional styling object to customize the onboarding experience appearance. For more information about styling options, see [Customize SDK styles.](/platforms/embedded-integration/build-merchant-onboarding-flow)
* `callbacks`: Optional callback functions for handling onboarding events and user interactions. For more information about Partner SDK callbacks, see [Handle Partner SDK callbacks.](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-partner-sdk-callbacks)

**Response**: Creates an initialized onboarding instance ready to render the merchant signup experience on your platform.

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

## 3. Render Embedded SDK [#3-render-embedded-sdk]

After initializing the Embedded SDK, render the merchant onboarding experience on your webpage.

To render the onboarding experience:

1. **Define the container for the onboarding experience:** Include a container element in the HTML file corresponding to the webpage where you want to render the experience. Render the SDK on a dedicated page within your platform's logged-in customer experience. Ensure that the target element is a [block-level](https://developer.mozilla.org/en-US/docs/Glossary/Block-level_content) element.
2. **Render the onboarding experience:** Use the `window.Paypal.onboard.render()` method with your specific block-level element ID. Replace `ELEMENT_ID` with your specific block-level element id attribute.

```html lineNumbers
<div id="ELEMENT_ID"></div>
<script>
  window.Paypal.onboard.render('ELEMENT_ID');
</script>
```

**Result:** Renders the merchant onboarding experience for your customers.

> **Info:** **Notes**:
>
> * Onboarding status should be tracked by listening to webhook notifications
> * You can also send GET requests using the `tracking_id` from your Partner Referrals API request

## 4. Handle Embedded SDK callbacks [#4-handle-embedded-sdk-callbacks]

Manage onboarding events and user interactions by using callback functions during Partner SDK initialization.

The Partner SDK supports three main callback types:

* [onComplete()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-completion)
* [onError()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-errors)
* [onSDKError()](/platforms/embedded-integration/build-merchant-onboarding-flow/#handle-sdk-errors)

### Handle onboarding completion [#handle-onboarding-completion]

Implement logic in your app to handle when the merchant reaches the final page of the onboarding flow. Use the `onComplete()` callback function to handle completion events. This function runs immediately before the Done page appears, marking the final state of onboarding.

The final state may be any of the following:

* Successfully provisioned
* More information needed
* Uploaded documents pending review
* Denied provisioning

**Response:** Handles completion events when the merchant finishes the onboarding process.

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

In your app code, include the logic to handle errors during the merchant onboarding process. Use the `onError()` callback function, which receives `error` and `errorInfo` parameters. The `error` parameter contains the error thrown by the component, while `errorInfo` provides additional context including the componentStack trace.

**Response:** Processes onboarding-specific errors and provides error details for troubleshooting onboarding failures, including terminal errors after reaching maximum retry attempts.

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

Add logic to manage SDK-specific errors, such as module federation fetch failures. Use the `onSDKError()` callback function, which receives `error` and `errorInfo` parameters. By default, the SDK displays an error page with a retry button. This callback lets you define the behavior when merchants click the retry button.

**Response:** This callback handles SDK-specific errors, such as failures when fetching PayPal onboarding components. When errors occur, the SDK displays a default error page with a retry button. This callback defines what happens when merchants click retry.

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

After initializing the Partner SDK and rendering the onboarding experience, you can code your app to check on the merchant onboarding status in two ways:

* [Use webhooks](#use-webhooks)
* [Poll for updates](#poll-for-updates)

### Use webhooks [#use-webhooks]

Webhook events are external events your app does not know about unless it receives event notifications. For example, when a merchant account gets created or changes status, this triggers a webhook event.

You can subscribe to such events and register a callback (listener) URL. When the event occurs, PayPal sends a notification to the registered callback URL. You can code your app to complete relevant actions based on the event notification it receives.

To handle webhook events:

1. Review the list of webhook events for merchant onboarding and select the events for your app to subscribe:
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-CREATED`: Occurs when PayPal creates a merchant account
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-STATUS-CHANGED`: Occurs when PayPal changes the merchant's verification status
   * `CUSTOMER.MANAGED-ACCOUNT.ACCOUNT-UPDATED: `Occurs when PayPal updates the merchant account data
2. Subscribe to the selected webhook events through one of the following means:
   * **PayPal developer account**: Log in to your account, go to **App details** page > **Features** > **Webhooks**, and subscribe to [webhook events](/api/webhooks/v1).
   * [Webhooks management API.](/api/webhooks/v1)
3. In your server-side app code, define a webhook handler that:
   * [Listens to the webhook event](/api/rest/webhooks/rest/#subscribing-a-listener-url)
   * [Confirms receipt of the webhook event to PayPal](/api/rest/webhooks/#receiving-the-message)
   * [Verifies the source of the event notification](/api/rest/webhooks/#verifying-the-message-received)
   * Completes further actions based on event data

For more information, see [webhooks overview](/api/rest/webhooks/) and [webhooks integration guide](/api/rest/webhooks/rest/).

### Poll for updates [#poll-for-updates]

To check the status of merchant onboarding, you can send periodic GET requests to fetch the merchant status. Contact your PayPal Account Manager for the specific endpoints and implementation details.

After sending the GET request, analyze the response to verify that the required capabilities show an `ACTIVE` status. The following tables show the capabilities for each product and the possible status values:

| **Product**<br />                              | **Capability**<br />                     |
| ---------------------------------------------- | ---------------------------------------- |
| PayPal Branded (PayPal, PayLater, Venmo)<br /> | RECEIVE\_MONEY<br />                     |
| Withdraw to Bank Account<br />                 | WITHDRAW\_MONEY<br />                    |
| Card Fields<br />                              | CUSTOM\_CARD\_PROCESSING<br />           |
| Vaulting<br />                                 | PAYPAL\_WALLET\_VAULTING\_ADVANCED<br /> |
| Google Pay<br />                               | GOOGLE\_PAY<br />                        |
| Apple Pay<br />                                | APPLE\_PAY<br />                         |

| **Capability status**<br />           | **Description**<br />                                                                       |
| ------------------------------------- | ------------------------------------------------------------------------------------------- |
| ACTIVE<br />                          | Merchant is ready to use this capability.<br />                                             |
| APPROVED<br />                        | Merchant cannot use this capability for a short duration.<br />                             |
| PENDING/NEED\_DATA/IN-REVIEW<br />    | Merchant currently cannot use this capability until they provide more data via PayPal<br /> |
| SUSPENDED/REVOKED/DENY/INACTIVE<br /> | Merchant cannot use this capability.<br />                                                  |
