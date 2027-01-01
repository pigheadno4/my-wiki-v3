<!-- Source URL: https://developer.paypal.com/cards/standalone-payment-button.md -->
<!-- Fetched: 2026-12-26 -->
<!-- Discovery: paypal-new sealed inventory -->

---
title: Standalone payment buttons
description: Add standalone card payment buttons.
badges:
  - type: neutral
    text: JavaScript SDK
---

# Standalone payment buttons (/cards/standalone-payment-button)



With PayPal's JavaScript SDK v6, you can accept basic card and debit card processing without requiring payers to log in or create a PayPal account. You'll set up a test environment, add the needed frontend and backend, and then launch your standalone payment button in both sandbox and production.

> **Info:** The code examples on this page use USD and US-based scenarios. PayPal supports multiple currencies and countries. See [currency codes](/api/codes/currency) and [country codes](/api/codes/country-region) for the full list, and [payment methods](/payment-methods) for country-specific options.

## Prerequisites [#prerequisites]

Before beginning your integration, meet these requirements:

* Create a [PayPal Developer account](https://developer.paypal.com).
* Create a PayPal app in the **Apps & Credentials** section of your account.
* Use the **Sandbox** environment for testing.
* Note your **Client ID** and **Secret** for server configuration.

## Development setup [#development-setup]

Before you run the integration locally, complete both server and client setup.

## Server set up [#server-set-up]

1. Navigate to your demo directory and install dependencies:

```bash
npm install
```

2. Create environment configuration:

```bash
# .env file
PAYPAL_SANDBOX_CLIENT_ID=your_client_id
PAYPAL_SANDBOX_CLIENT_SECRET=your_client_secret
```

3. Start the server:

```bash
npm start
```

To load the application, see `http://localhost:8080`.

## Client set up [#client-set-up]

1. Navigate to the demo directory:

```bash
cd client/components/paypalGuestPayments/html
```

2. Install dependencies:

```bash
npm install
```

3. Start development server:

```bash
npm start
```

To load the application, see `http://localhost:3000`.

## Integration patterns [#integration-patterns]

The v6 SDK supports a variety of standalone payment button integration flows. The following patterns help you tailor the user experience for different requirements.

### Standard button [#standard-button]

Use the standard button implementation for payers to select a button to start the standalone payment button flow (Recommended).

* **File**: `html/src/recommended/app.js`

```javascript
// 1. Initialize SDK when script loads
async function onPayPalWebSdkLoaded() {
  const clientToken = await getBrowserSafeClientToken();
  const sdkInstance = await window.paypal.createInstance({
    clientToken,
    components: ["paypal-guest-payments"],
  });
  
  setupGuestPaymentButton(sdkInstance);
}

// 2. Setup the payment session
async function setupGuestPaymentButton(sdkInstance) {
  // Check eligibility
  const eligiblePaymentMethods = await sdkInstance.findEligibleMethods({
    currencyCode: "USD",
  });

  // Create payment session with callbacks
  const paypalGuestPaymentSession = 
    await sdkInstance.createPayPalGuestOneTimePaymentSession({
      onApprove,
      onCancel, 
      onComplete,
      onError,
      onWarn,
    });

  // 3. Start checkout on button click
  document.getElementById("paypal-basic-card-button")
    .addEventListener("click", async () => {
      const startOptions = {
        presentationMode: "auto",
      };
      await paypalGuestPaymentSession.start(startOptions, createOrder());
    });
}
```

#### HTML setup [#html-setup]

```html
<paypal-basic-card-container>
  <paypal-basic-card-button id="paypal-basic-card-button">
  </paypal-basic-card-button>
</paypal-basic-card-container>

<script src="app.js"></script>
<script 
  async
  src="https://www.sandbox.paypal.com/web-sdk/v6/core"
  onload="onPayPalWebSdkLoaded()">
</script>
```

### Auto-start on load [#auto-start-on-load]

Use the auto-start on load integration to automatically initiate the standalone payment button.

* **File**: `html/src/onload/app.js`

```javascript
async function onPayPalWebSdkLoaded() {
  // ... standard setup ...
  
  const checkoutButton = document.getElementById("paypal-basic-card-button");
  
  // Auto-start checkout on page load
  startGuestPaymentSession(checkoutButton, paypalGuestPaymentSession);
  
  // Also setup button for manual trigger
  setupGuestPaymentButton(checkoutButton, paypalGuestPaymentSession);
}

// Reusable function for starting checkout
async function startGuestPaymentSession(checkoutButton, paypalGuestPaymentSession) {
  const startOptions = {
    targetElement: checkoutButton,
    presentationMode: "auto",
  };
  await paypalGuestPaymentSession.start(startOptions, createOrder());
}
```

### Shipping callbacks [#shipping-callbacks]

Use the shipping callback integration to handle address validation and shipping option changes.

* **File**: `html/src/shipping/app.js`

```javascript
const paypalGuestPaymentSession =
  await sdkInstance.createPayPalGuestOneTimePaymentSession({
    onApprove,
    onCancel,
    onComplete, 
    onError,
    onWarn,
    onShippingAddressChange,  // New callback
    onShippingOptionsChange,  // New callback
  });

// Validate shipping address (example: US-only)
function onShippingAddressChange(data) {
  const countryCode = data?.shippingAddress?.countryCode ?? "US";
  if (countryCode !== "US") {
    throw new Error(data?.errors?.COUNTRY_ERROR);
  }
}

// Handle shipping option changes
function onShippingOptionsChange(data) {
  const selectedShippingOption = data?.selectedShippingOption?.id;
  if (selectedShippingOption === "SHIP_UNV") {
    throw new Error(data?.errors?.METHOD_UNAVAILABLE);
  }
}
```

#### Sample order creation with shipping options [#sample-order-creation-with-shipping-options]

```javascript
async function createOrder() {
  const orderPayload = {
    intent: "CAPTURE",
    purchaseUnits: [{
      amount: {
        currencyCode: "USD",
        value: "10.00",
        breakdown: {
          itemTotal: { currencyCode: "USD", value: "10.00" },
        },
      },
      shipping: {
        options: [
          {
            id: "SHIP_FRE",
            label: "Free",
            type: "SHIPPING", 
            selected: true,
            amount: { value: "0.00", currencyCode: "USD" },
          },
          {
            id: "SHIP_EXP",
            label: "Expedited",
            type: "SHIPPING",
            selected: false, 
            amount: { value: "5.00", currencyCode: "USD" },
          },
        ],
      },
    }],
  };

  const response = await fetch("/paypal-api/checkout/orders/create", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(orderPayload),
  });
  
  const { id } = await response.json();
  return { orderId: id };
}
```

## Implementation support functions [#implementation-support-functions]

These helper functions allow the client to interact with your backend for token generation, order creation, and payment capture.

### Get client token [#get-client-token]

```javascript
async function getBrowserSafeClientToken() {
  const response = await fetch("/paypal-api/auth/browser-safe-client-token", {
    method: "GET",
    headers: { "Content-Type": "application/json" },
  });
  const { accessToken } = await response.json();
  return accessToken;
}
```

### Create order [#create-order]

```javascript
async function createOrder() {
  const response = await fetch(
    "/paypal-api/checkout/orders/create-with-sample-data", 
    {
      method: "POST",
      headers: { "Content-Type": "application/json" },
    }
  );
  const { id } = await response.json();
  return { orderId: id };
}
```

### Capture order [#capture-order]

```javascript
async function captureOrder({ orderId }) {
  const response = await fetch(
    `/paypal-api/checkout/orders/${orderId}/capture`,
    {
      method: "POST", 
      headers: { "Content-Type": "application/json" },
    }
  );
  return await response.json();
}
```

## Callback functions [#callback-functions]

Define the callback functions to handle key events during the standalone payment button flow, such as approvals, cancellations, errors, and warnings.

### Required callbacks [#required-callbacks]

```javascript
// Handle successful payment approval
async function onApprove(data) {
  console.log("onApprove", data);
  const orderData = await captureOrder({ orderId: data.orderId });
  console.log("Capture result", orderData);
}

// Handle payment cancellation
function onCancel(data) {
  console.log("onCancel", data);
  // Handle cancellation logic
}

// Handle payment completion
function onComplete(data) {
  console.log("onComplete", data);
  // Handle completion logic (success page, etc.)
}

// Handle errors
function onError(data) {
  console.log("onError", data);
  // Handle error display to user
}

// Handle warnings
function onWarn(data) {
	console.log("onWarn", data);
	// Handle warnings as needed
}
```

The `data` argument to `onWarn` will always have the following shape:

```json
{
	"message": "PayPalGuestCheckoutSession form submit failed: GUEST_CHECKOUT_INLINE_FORM_SUBMIT_FAILURE",
	"name":"PaymentFlowWarning",
	"code":"WARN_FLOW_GUEST_CHECKOUT_SUBMIT_ERROR"
}
```

When the `onWarn` callback executes, the buyer has encountered an error after they pressed the form submit button. These errors could include
card failures, first/last name formatting errors, or address errors.

## Start options [#start-options]

When starting a payment session, you can configure presentation mode.

```javascript
const startOptions = {
  presentationMode: "auto", // "auto", "modal", "popup", or "redirect"
  targetElement: checkoutButton, // Optional: element to attach to
};

await paypalGuestPaymentSession.start(startOptions, createOrder());
```

## API endpoints [#api-endpoints]

Your backend server must provide these endpoints:

* `GET /paypal-api/auth/browser-safe-client-token` - Returns client token for SDK initialization
* `POST /paypal-api/checkout/orders/create-with-sample-data` - Creates PayPal order with sample data
* `POST /paypal-api/checkout/orders/create` - Creates PayPal order with custom data
* `POST /paypal-api/checkout/orders/{order-id}/capture` - Captures the authorized payment

## Testing [#testing]

See the steps for running and validating your integration.

1. Ensure both server and client are running.
2. Navigate to the demo page.
3. Use PayPal Sandbox test accounts.
4. Test all three integration patterns:
   * Standard button
   * Auto-start on load
   * Shipping callbacks

## Best practices [#best-practices]

* **Error handling**: Always wrap PayPal API calls in try-catch blocks.
* **Eligibility check**: Call `findEligibleMethods()` to determine available payment options.
* **Security**: Never expose client secrets in frontend code, and use client tokens.
* **User experience**: Choose the most suitable presentation mode for your use case.
* **Validation**: Validate shipping callbacks if needed.
* **Testing**: Test thoroughly in PayPal Sandbox before going live.

## Troubleshooting [#troubleshooting]

Quick solutions for common issues:

* **SDK load errors**: Ensure the JavaScript SDK v6 script loads before `onPayPalWebSdkLoaded()`.

* **Client token issues**: Verify server endpoints are running and accessible.

* **Eligibility issues**: Check that your standalone payments are enabled in PayPal app settings.

* **CORS errors**: Confirm proper CORS configuration between client and server.
