<!-- Source URL: https://docs.stripe.com/elements/express-checkout-element/accept-a-payment -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept a payment with the Express Checkout Element

Use a single integration to accept payments through one-click payment buttons.
![Express Checkout Element](https://b.stripecdn.com/docs-statics-srv/assets/link-in-express-checkout-element.67be6745e5a37c1c09074b0f43763cff.png)

The Express Checkout Element is an integration for accepting payments through one-click payment method buttons. Supported payment methods include [Link](https://docs.stripe.com/payments/link.md), [Apple Pay](https://docs.stripe.com/apple-pay.md), [Google Pay](https://docs.stripe.com/google-pay.md), [PayPal](https://docs.stripe.com/payments/paypal.md), [Klarna](https://docs.stripe.com/payments/klarna.md), and [Amazon Pay](https://docs.stripe.com/payments/amazon-pay.md).

Customers see different payment buttons depending on their device and browser. Compatible devices automatically support Google Pay and Link. You must complete additional steps to support Apple Pay and PayPal.

## Try the demo 

Toggle the prebuilt options in the demo to change the background color, layout, size, and shipping address collection. The demo displays Google Pay and Apple Pay only on their available platforms. Payment method buttons are only shown in their supported countries.

If you don’t see the demo, try viewing this page in a [supported browser](https://docs.stripe.com/elements/express-checkout-element.md#supported-browsers).

| Option | Description |
| --- | --- |
| **Merchant country** | Set this using the [publishable key](https://docs.stripe.com/keys.md#obtain-api-keys) that you use to [initialize Stripe.js](https://docs.stripe.com/js/initializing). To change the country, you must unmount the Express Checkout Element, update the publishable key, then re-mount the Express Checkout Element. |
| **Background color** | Set colors using the [Elements Appearance API](https://docs.stripe.com/elements/appearance-api.md). Button themes are inherited from the Appearance API but you can also [define them directly when you create the Element](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-buttonTheme). |
| **Desktop and mobile size** | Use the dropdown to set the max pixel width of the parent element that the Express Checkout Element is mounted to. You can set it to 750px (Desktop) or 320px (Mobile). |
| **Max columns and max rows** | Set these values using the [layout](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-layout) parameter when you [Create the Express Checkout Element](https://docs.stripe.com/js/elements_object/create_express_checkout_element). |
| **Overflow menu** | Set this using the [layout](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-layout) parameter when you [Create the Express Checkout Element](https://docs.stripe.com/js/elements_object/create_express_checkout_element). |
| **Collect shipping address** | To collect shipping information, you must pass options when [creating](https://docs.stripe.com/js/elements_object/create_express_checkout_element) the Express Checkout Element. Learn more about [collecting customer details and displaying line items](https://docs.stripe.com/elements/express-checkout-element/accept-a-payment.md#handle-create-event). |

## Integrate the Express Checkout Element 

Follow these steps to accept payments through one-click payment buttons with the Express Checkout Element and the Payment Intents API. If you use the Checkout Sessions API, see [Accept a payment with the Express Checkout Element and Checkout Sessions](https://docs.stripe.com/payments/checkout/express-checkout-element.md).

We recommend that you collect payment details before creating an Intent when using the Express Checkout Element. If you previously integrated with the [Payment Element](https://docs.stripe.com/payments/payment-element.md), you might need to [update your integration](https://docs.stripe.com/payments/accept-a-payment-deferred.md) to this preferred approach.

## Before you begin

- Add a payment method to your browser. For example, you can add a card to your Google Pay account or to your Apple Wallet.
- Serve your application over HTTPS. This is required in development and in production. You can use a service such as [ngrok](https://ngrok.com/).
- [Register your domain](https://dashboard.stripe.com/settings/payment_method_domains) in both a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) and live mode.

## Set up Stripe [Server-side]

First, [create a Stripe account](https://dashboard.stripe.com/register) or [sign in](https://dashboard.stripe.com/login).

Coding agents: [install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system. Open a new terminal and run `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. It doesn’t require account registration.

Use our official libraries to access the Stripe API from your application:

#### Ruby

```bash
# Available as a gem
sudo gem install stripe
```

```ruby
# If you use bundler, you can add this line to your Gemfile
gem 'stripe'
```

## Enable payment methods

By default, Stripe uses your [payment methods settings](https://dashboard.stripe.com/settings/payment_methods) to determine which payment methods are enabled in the Express Checkout Element.

To allow specific payment methods, use the appropriate allowed payment methods parameter for your integration:

- If you collect payment before creating an Intent, use [allowedPaymentMethodTypes](https://docs.stripe.com/js/elements_object/create_without_intent#stripe_elements_no_intent-options-allowedPaymentMethodTypes) in your Elements provider options.
- If you create an Intent before rendering Elements, use [allowed_payment_method_types](https://docs.stripe.com/api/payment_intents/object.md#payment_intent_object-allowed_payment_method_types) on your Intent.

Stripe automatically renders the relevant payment methods from the types you specify.

### Supported payment methods

Apple Pay and Google Pay are automatically enabled when using `card` payment method type. When using Link, you must also pass the `card` payment method type.

| Payment method name | Payment method API parameters |
| --- | --- |
| Apple Pay | `card` |
| Google Pay | `card` |
| Link | `link, card` |
| PayPal | `paypal` |
| Amazon Pay | `amazon_pay` |
| Klarna | `klarna` |

## Set up Stripe Elements [Client-side]

#### HTML + JS

The Express Checkout Element is automatically available as a feature of Stripe.js. Include the Stripe.js script on your checkout page by adding it to the head of your HTML file. Always load Stripe.js directly from js.stripe.com to remain PCI compliant. Don’t include the script in a bundle or host a copy of it yourself.

```html
<head>
  <title>Checkout</title>
  <script src="https://js.stripe.com/endive/stripe.js"></script>
</head>
```

Create an instance of Stripe with the following JavaScript on your checkout page:

```javascript
// Set your publishable key: remember to change this to your live publishable key in production
// See your keys here: https://dashboard.stripe.com/apikeys
const stripe = Stripe('<<YOUR_PUBLISHABLE_KEY>>');
```

Then, create an instance of Elements with the [mode](https://docs.stripe.com/js/elements_object/create_without_intent#stripe_elements_no_intent-options-mode) (payment, setup, or subscription), [amount](https://docs.stripe.com/js/elements_object/create_without_intent#stripe_elements_no_intent-options-amount), and [currency](https://docs.stripe.com/js/elements_object/create_without_intent#stripe_elements_no_intent-options-currency). These values determine which payment methods to show to your customer. See the next step for more configurable Elements options.

```javascript
const options = {
  mode: 'payment',
  amount: 1099,
  currency: 'usd',
  // Customizable by using the Appearance API.
  appearance: {/*...*/},
};

// Set up Stripe.js and Elements to use in checkout form.
const elements = stripe.elements(options);
```

#### React

The Express Checkout Element is automatically available as a feature of Stripe.js. Install [React Stripe.js](https://www.npmjs.com/package/@stripe/react-stripe-js) and the [Stripe.js loader](https://www.npmjs.com/package/@stripe/stripe-js) from the npm public registry.

```bash
npm install --save @stripe/react-stripe-js @stripe/stripe-js
```

To use the Express Checkout Element component, wrap your checkout page component in an [Elements provider](https://docs.stripe.com/sdks/stripejs-react.md?ui=elements#elements-provider). Call `loadStripe` with your publishable key, and pass the returned `Promise` to the `Elements` provider.

The `Elements` provider also accepts the mode (payment, setup, or subscription), amount, and currency. Many payment methods, including Apple Pay and Google Pay, use these values within their UI. See the next step for more configurable Elements options.

```jsx
import React from 'react';
import ReactDOM from 'react-dom';
import {Elements} from '@stripe/react-stripe-js';
import {loadStripe} from '@stripe/stripe-js';

import CheckoutPage from './CheckoutPage';

// Make sure to call `loadStripe` outside of a component's render to avoid
// recreating the `Stripe` object on every render.
const stripePromise = loadStripe('<<YOUR_PUBLISHABLE_KEY>>');

function App() {
  const options = {
    mode: 'payment',
    amount: 1099,
    currency: 'usd',
    // Customizable with appearance API.
    appearance: {/*...*/},
  };

  return (
    <Elements stripe={stripePromise} options={options}>
      <CheckoutPage />
    </Elements>
  );
};

ReactDOM.render(<App />, document.getElementById('root'));
```

## Optional: Additional Elements options [Client-side]

The [Elements object](https://docs.stripe.com/js/elements_object/create_without_intent) accepts additional options that influence payment collection. Based on the options provided, the Express Checkout Element displays available payment methods from those you’ve enabled. Learn more about [payment method support](https://docs.stripe.com/payments/payment-methods/payment-method-support.md).

Make sure the Elements options you provide (such as `captureMethod`, `setupFutureUsage`, and `paymentMethodOptions`) match the equivalent parameters you pass when creating and confirming the Intent. Mismatched parameters can result in unexpected behavior or errors.

If your integration renders the Payment Element before creating an Intent, we suppress microdeposit verification for US bank accounts when the payment amount is 0.

| Property | Type | Description | Required |
| --- | --- | --- | --- |
| `mode` | - `payment` - `setup` - `subscription` | Indicates whether the Express Checkout Element is used with a *PaymentIntent* (The Payment Intents API tracks the lifecycle of a customer checkout flow and triggers additional authentication steps when required by regulatory mandates, custom Radar fraud rules, or redirect-based payment methods), *SetupIntent* (The Setup Intents API lets you build dynamic flows for collecting payment method details for future payments. It tracks the lifecycle of a payment setup flow and can trigger additional authentication steps if required by law or by the payment method), or *Subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis). | Yes |
| `currency` | `string` | The currency of the amount to charge the customer. | Yes |
| `amount` | `number` | The amount to charge the customer, shown in Apple Pay, Google Pay, or BNPL UIs. | For `payment` and `subscription` mode |
| `setupFutureUsage` | - `off_session` - `on_session` | Indicates that you intend to make future payments with the payment details collected by the Express Checkout Element. Not supported for Klarna using the Express Checkout Element. | No |
| `captureMethod` | - `automatic` - `automatic_async` - `manual` | Controls when to capture the funds from the customer’s account. | No |
| `onBehalfOf` | `string` | Connect only. The Stripe account ID, which is the business of record. See [use cases](https://docs.stripe.com/connect/charges.md) to determine if this option is relevant for your integration. | No |
| `allowedPaymentMethodTypes` | `string[]` | A list of payment method types to allow. From this list, Stripe automatically renders the relevant payment methods. You can omit this parameter and instead manage your payment methods in the [Dashboard](https://dashboard.stripe.com/settings/payment_methods). | No |
| `paymentMethodConfiguration` | `string` | The [payment method configuration](https://docs.stripe.com/api/payment_method_configurations.md) to use when managing your payment methods in the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods). If not specified, your default configuration is used. | No |
| `paymentMethodCreation` | `manual` | Allows PaymentMethods to be created from the Elements instance using [stripe.createPaymentMethod](https://docs.stripe.com/js/payment_methods/create_payment_method_elements). | No |
| `paymentMethodOptions` | `{us_bank_account: {verification_method: string}}` | Verification options for the `us_bank_account` payment method. Accepts the same verification methods as [Payment Intents](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-payment_method_options-us_bank_account-verification_method). | No |
| `paymentMethodOptions` | `{card: {installments: {enabled: boolean}}}` | Allows manually enabling the card installment plan selection UI if applicable when you aren’t managing your payment methods in the [Stripe Dashboard](https://dashboard.stripe.com/settings/payment_methods). You must set `mode='payment'` *and* explicitly specify `allowedPaymentMethodTypes`. Otherwise an error is raised. Incompatible with `paymentMethodCreation='manual'`. | No |
| `paymentMethodOptions` | `{[paymentMethod]: {setup_future_usage: string}}` | Allows you to specify `setup_future_usage` for only payment methods that support reuse. Only applicable when `mode` is `payment`. The value for each payment method must match the corresponding `payment_method_options[paymentMethod][setup_future_usage]` on the PaymentIntent during confirmation. See the [Stripe.js reference](https://docs.stripe.com/js/elements_object/create_without_intent#stripe_elements_no_intent-options-paymentMethodOptions) for supported payment methods and values. | No |

## Create and mount the Express Checkout Element [Client-side]

The Express Checkout Element contains an iframe that securely sends the payment information to Stripe over an HTTPS connection. The checkout page address must also start with `https://`, rather than `http://`, for your integration to work.

#### HTML + JS

The Express Checkout Element needs a place to live on your payment page. Create an empty DOM node (container) with a unique ID in your payment form.

```html
<div id="express-checkout-element">
  <!-- Express Checkout Element will be inserted here -->
</div>
<div id="error-message">
  <!-- Display an error message to your customers here -->
</div>
```

After the form loads, create an instance of the Express Checkout Element and mount it to the container DOM node. Pass `emailRequired: true` so that wallets, such as Apple Pay and Google Pay, expose an email field during checkout. These wallets don’t share the customer’s email by default. This option ensures you receive the email in the `onConfirm` callback, which is required for order confirmation emails, receipts, and existing customer lookups.

```javascript
// Create and mount the Express Checkout Element
const expressCheckoutElement = elements.create('expressCheckout', {
  emailRequired: true
});
expressCheckoutElement.mount('#express-checkout-element');
```

#### React

Add the `ExpressCheckoutElement` component to your payment page. Pass `emailRequired: true` in the `options` prop so that wallets, such as Apple Pay and Google Pay, expose an email field during checkout. These wallets don’t share the customer’s email by default. This option ensures you receive the email in the `onConfirm` callback, which is required for order confirmation emails, receipts, and existing customer lookups.

```jsx
import React from 'react';
import {ExpressCheckoutElement} from '@stripe/react-stripe-js';

const CheckoutPage = () => {
  const options = {
    emailRequired: true
  };

  return (
    <div id="checkout-page">
      <ExpressCheckoutElement onConfirm={onConfirm} options={options} />
    </div>
  );
};
```

## Collect customer details and display line items [Client-side]

Pass options when [creating](https://docs.stripe.com/js/elements_object/create_express_checkout_element) the Express Checkout Element.

#### HTML + JS

### Collect payer information 

Set `emailRequired: true` to collect emails, and `phoneNumberRequired: true` to collect phone numbers.

The `billingAddressRequired` default depends on your integration:

- If you pass `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems`, or `business` when creating the Express Checkout Element, or pass `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, or `emailRequired` to `element.update()`, `billingAddressRequired` defaults to false.
- Otherwise, `billingAddressRequired` defaults to true.

```javascript
elements.create('expressCheckout', {
  emailRequired: true,
  phoneNumberRequired: true
});
```

PayPal normally doesn’t provide the customer’s phone number. If it isn’t provided, the confirm event has an empty string for the [phone](https://docs.stripe.com/js/elements_object/express_checkout_element_confirm_event#express_checkout_element_on_confirm-handler-billingDetails-phone) property. If you require the customer’s phone number, then the Express Checkout Element doesn’t display the PayPal button unless that information is available.

### Collect shipping information 

Set `shippingAddressRequired: true` and pass an array of [shippingRates](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-shippingRates).

```javascript
elements.create('expressCheckout', {
  shippingAddressRequired: true,
  allowedShippingCountries: ['US'],
  shippingRates: [
    {
      id: 'free-shipping',
      displayName: 'Free shipping',
      amount: 0,
      deliveryEstimate: {
        maximum: {unit: 'day', value: 7},
        minimum: {unit: 'day', value: 5}
      }
    },
  ]
});
```

Listen to the [shippingaddresschange event](https://docs.stripe.com/js/elements_object/express_checkout_element_shippingaddresschange_event) to detect when a customer selects a shipping address. You must call either `resolve` or `reject` if you choose to handle this event.

> #### Shipping address privacy
> 
> To maintain privacy, browsers might anonymize the shipping address by removing sensitive information that isn’t necessary to calculate shipping costs. Depending on the country, some fields can be missing or partially redacted. For example, the shipping address in the US can only contain a city, state, and postal code. The full shipping address appears in the [confirm event](https://docs.stripe.com/js/elements_object/express_checkout_element_confirm_event#express_checkout_element_on_confirm-handler-shippingAddress) object after the purchase is confirmed in the browser’s payment interface.

```javascript
expressCheckoutElement.on('shippingaddresschange', async (event) => {
  const response = await fetch('/calculate-shipping', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      shippingAddress: event.address
    })
  });
  const result = await response.json();
  event.resolve({
    lineItems: result.updatedLineItems,
  });
});
```

Listen to the [shippingratechange event](https://docs.stripe.com/js/elements_object/express_checkout_element_shippingratechange_event) to detect when a customer selects a shipping rate. You must call either `resolve` or `reject` if you choose to handle this event.

```javascript
expressCheckoutElement.on('shippingratechange', async (event) => {
  const response = await fetch('/calculate-and-update-amount', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      shippingRate: event.shippingRate
    })
  });
  const result = await response.json();
  elements.update({amount: result.amount})
  event.resolve({
    lineItems: result.updatedLineItems,
  });
});
```

Listen to the [cancel event](https://docs.stripe.com/js/elements_object/express_checkout_element_cancel_event) to detect when a customer dismisses the payment interface. Reset the amount to the initial amount.

```javascript
expressCheckoutElement.on('cancel', () => {
  elements.update({amount: 1099})
});
```

### Display line items 

Pass in an array of [lineItems](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-lineItems):

```javascript
elements.create('expressCheckout', {
  lineItems: [
    {
      name: 'Sample item',
      amount: 1000
    },
    {
      name: 'Tax',
      amount: 100
    },
    {
      name: 'Shipping cost',
      amount: 1000
    }
  ]
});
```

### Configure the Apple Pay interface

Learn how to configure the Apple Pay interface.

### Merchant initiated transactions (MIT) 

To support recurring payments, deferred payments, or automatic reloads after your customer checks out with Apple Pay, request the relevant [merchant token type](https://docs.stripe.com/apple-pay/merchant-tokens.md?pay-element=ece#configure-apple-pay-merchant-tokens). Apple Pay merchant tokens help maintain payment continuity when customers change devices.

#### React

### Collect payer information 

Set `emailRequired: true` to collect emails, and `phoneNumberRequired: true` to collect phone numbers.

The `billingAddressRequired` default depends on your integration:

- If you pass `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems`, or `business` when creating the Express Checkout Element, or add `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, or `emailRequired` to its `options` later, `billingAddressRequired` defaults to false.
- Otherwise, `billingAddressRequired` defaults to true.

```jsx
const options = {
  emailRequired: true,
  phoneNumberRequired: true
};
```

### Collect shipping information 

Set `shippingAddressRequired: true` and pass an array of [shippingRates](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-shippingRates):

```jsx
const options = {
  emailRequired: true,
  phoneNumberRequired: true,
  shippingAddressRequired: true,
  allowedShippingCountries: ['US'],
  shippingRates: [
    {
      id: 'free-shipping',
      displayName: 'Free shipping',
      amount: 0,
      deliveryEstimate: {
        maximum: {unit: 'day', value: 7},
        minimum: {unit: 'day', value: 5}
      }
    },
  ]
};
```

Listen to the [shippingaddresschange event](https://docs.stripe.com/js/elements_object/express_checkout_element_shippingaddresschange_event) to detect when a customer selects a shipping address. You must call either `resolve` or `reject` if you choose to handle this event.

```jsx
const onShippingAddressChange = async ({resolve, address}) => {
  const response = await fetch('/calculate-shipping', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      shippingAddress: address
    })
  });
  const result = await response.json();
  resolve({
    lineItems: result.updatedLineItems,
  });
};
```

Listen to the [shippingratechange event](https://docs.stripe.com/js/elements_object/express_checkout_element_shippingratechange_event) to detect when a customer selects a shipping rate. You must call either `resolve` or `reject` if you choose to handle this event.

```jsx
const onShippingRateChange = async ({resolve, shippingRate}) => {
  const response = await fetch('/calculate-and-update-amount', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({
      shippingRate: shippingRate
    })
  });
  const result = await response.json();
  elements.update({amount: result.amount})
  resolve({
    lineItems: result.updatedLineItems,
  });
};
```

Listen to the [cancel event](https://docs.stripe.com/js/elements_object/express_checkout_element_cancel_event) to detect when a customer dismisses the payment interface. Reset the amount to the initial amount.

```jsx
const onCancel = () => {
  elements.update({amount: 1099})
};
```

Add the event handlers when creating the Element.

```jsx
<ExpressCheckoutElement
  options={options}
  onConfirm={onConfirm}
  onShippingAddressChange={onShippingAddressChange}
  onShippingRateChange={onShippingRateChange}
  onCancel={onCancel}
/>
```

### Display line items 

Pass in an array of [lineItems](https://docs.stripe.com/js/elements_object/express_checkout_element_click_event#express_checkout_element_on_click-handler-resolve-lineItems).

```jsx
const options = {
  lineItems: [
    {
      name: 'Sample item',
      amount: 1000
    },
    {
      name: 'Tax',
      amount: 100
    },
    {
      name: 'Shipping cost',
      amount: 1000
    }
  ]
};
```

### Configure the Apple Pay interface

Learn how to configure the Apple Pay interface.

### Merchant initiated transactions (MIT) 

We provide specific options to configure for Apple Pay. Set the `applePay.recurringPaymentRequest` [option](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-applePay-recurringPaymentRequest) to specify a request to set up a recurring payment. When specified, Apple Pay issues a [merchant token](https://developer.apple.com/apple-pay/merchant-tokens/) and provides the customer with a way to manage payment methods for a recurring payment.

```jsx
const options = {
  applePay: {
    recurringPaymentRequest: {
      paymentDescription: 'My subscription',
      managementURL: 'https://example.com/billing',
      regularBilling: {
        amount: 2500,
        label: 'Monthly subscription fee',
        recurringPaymentIntervalUnit: 'month',
        recurringPaymentIntervalCount: 1,
      },
    }
  }
};
```

## Optional: Listen to the availablepaymentmethodschange event [Client-side]

After mounting, the Express Checkout Element doesn’t show buttons for a brief period. To animate the Element when buttons appear, listen to the [availablepaymentmethodschange event](https://docs.stripe.com/js/elements_object/express_checkout_element_availablepaymentmethodschange_event). Inspect the `paymentMethods` value to determine which buttons, if any, display in the Express Checkout Element.

#### HTML + JS

```javascript
// Optional: If you're doing custom animations, hide the Element
const expressCheckoutDiv = document.getElementById('express-checkout-element');
expressCheckoutDiv.style.visibility = 'hidden';

expressCheckoutElement.on('availablepaymentmethodschange', ({paymentMethods}) => {
  if (!paymentMethods) {
    // No buttons will show
  } else {
    // Optional: Animate in the Element
    expressCheckoutDiv.style.visibility = 'initial';
  }
});
```

#### React

```jsx
import React, {useState} from 'react';
import {ExpressCheckoutElement} from '@stripe/react-stripe-js';
import {onConfirm} from './confirmHandler';

const CheckoutPage = () => {
  // Optional: If you're doing custom animations, hide the Element
  const [visibility, setVisibility] = useState('hidden');

  const onAvailablePaymentMethodsChange = ({paymentMethods}) => {
    if (!paymentMethods) {
      // No buttons will show
    } else {
      // Optional: Animate in the Element
      setVisibility('initial');
    }
  };

  return (
    <div id="checkout-page">
      <div id="express-checkout-element" style={{visibility}}>
        <ExpressCheckoutElement
          onConfirm={onConfirm}
          onAvailablePaymentMethodsChange={onAvailablePaymentMethodsChange}
        />
      </div>
    </div>
  );
};
```

## Optional: Control when to show payment buttons [Client-side]

You can manage the payment methods that appear in the Express Checkout Element in several ways:

- In the Stripe Dashboard’s [payment methods settings](https://dashboard.stripe.com/settings/payment_methods).
- By using the [paymentMethods property](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-paymentMethods) to disable payment buttons. Using this property gives you finer control over what your customers see.

The Express Checkout Element displays Apple Pay or Google Pay when the customer is on a supported platform and has an active card. If you want to always display Apple Pay and Google Pay even when the customer doesn’t have an active card, you can also configure this with `paymentMethods`.

## Optional: Style the button [Client-side]

You can [style](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-buttonTheme) each payment method button differently. For examples of button themes and types, see [Google’s](https://developers.google.com/pay/api/web/guides/resources/customize) and [Apple’s](https://developer.apple.com/design/human-interface-guidelines/apple-pay#Using-Apple-Pay-buttons) resources. You can also use the `borderRadius` variable in the [Appearance API](https://docs.stripe.com/elements/appearance-api.md?platform=web#commonly-used-variables):

#### HTML + JS

```javascript
const appearance = {
  variables: {
    // This controls the border-radius of the rendered Express Checkout Element
    borderRadius: '4px',
  }
};

// Pass the appearance object to the Elements instance
const elements = stripe.elements({clientSecret, appearance});

elements.create('expressCheckout', {
  // Specify a type per payment method
  // Defaults to 'buy' for Google, 'plain' for Apple, and 'paypal' for PayPal
  buttonType: {
    googlePay: 'checkout',
    applePay: 'check-out',
    paypal: 'buynow',
  },
  // Specify a theme per payment method
  // Default theme is based on appearance API settings
  buttonTheme: {
    applePay: 'white-outline'
  },
  // Height in pixels. Defaults to 44. The width is always '100%'.
  buttonHeight: 55
});
```

#### React

```jsx
const options = {
  mode: 'payment',
  amount: 1099,
  currency: 'usd',
  appearance: {
    variables: {
      // This controls the border-radius of the rendered Express Checkout Element
      borderRadius: '4px'
    }
  }
};

const expressCheckoutOptions = {
  // Specify a type per payment method
  // Defaults to 'buy' for Google and 'plain' for Apple
  buttonType: {
    googlePay: 'checkout',
    applePay: 'check-out'
  },
  // Specify a theme per payment method
  // Default theme is based on appearance API settings
  buttonTheme: {
    applePay: 'white-outline'
  },
  // Height in pixels. Defaults to 44. The width is always '100%'.
  buttonHeight: 55
};
```

Pass in these `options` while creating the Element and `Elements` provider.

```jsx
<Elements stripe={stripePromise} options={options}>
  <ExpressCheckoutElement
    options={expressCheckoutOptions}
    onConfirm={onConfirm}
  />
</Elements>
```

## Optional: Create a ConfirmationToken [Client-side]

When the customer authorizes a payment, you can create a *ConfirmationToken* (ConfirmationTokens help capture data from your client, such as your customer's payment instruments and shipping address, and are used to confirm a PaymentIntent or SetupIntent) to send to your server for additional validation or business logic prior to confirmation. You must immediately use the created ConfirmationToken to confirm a PaymentIntent or SetupIntent.

#### HTML + JS

```javascript
const handleError = (error) => {
  const messageContainer = document.querySelector('#error-message');
  messageContainer.textContent = error.message;
}

expressCheckoutElement.on('confirm', async (event) => {
  ...

  const {error: submitError} = await elements.submit();
  if (submitError) {
    handleError(submitError);
    return;
  }

  // Create a ConfirmationToken using the details collected by the Express Checkout Element
  const {error, confirmationToken} = await stripe.createConfirmationToken({
    elements,
    params: {
      payment_method_data: {
        billing_details: {
          name: 'Jenny Rosen',
        }
      },
      return_url: 'https://example.com/order/123/complete'
    }
  });

  if (error) {
    // This point is only reached if there's an immediate error when
    // confirming the payment. Show the error to your customer (for example, payment details incomplete)
    handleError(error);
    return;
  }

  // Send the ConfirmationToken ID to your server for additional logic and attach the ConfirmationToken
  const res = await fetch('/create-intent', {
    method: 'POST',
    body: confirmationToken.id
  });
  const {client_secret: clientSecret} = await res.json();

  // Confirm the PaymentIntent
  const {error: confirmError} = await stripe.confirmPayment({
    clientSecret,
    confirmParams: {
      confirmation_token: confirmationToken.id
    },
  });

  if (confirmError) {
    // This point is only reached if there's an immediate error when
    // confirming the payment. Show the error to your customer (for example, payment details incomplete)
    handleError(confirmError);
  } else {
    // The payment UI automatically closes with a success animation.
    // Your customer is redirected to your `return_url`.
  }
});
```

#### React

```jsx
import React, { useState } from 'react';
import {useStripe, useElements, ExpressCheckoutElement} from '@stripe/react-stripe-js';

const CheckoutPage = () => {
  const stripe = useStripe();
  const elements = useElements();
  const [errorMessage, setErrorMessage] = useState();

  const onConfirm = async (event) => {
    if (!stripe) {
      // Stripe.js hasn't loaded yet.
      // Make sure to disable form submission until Stripe.js has loaded.
      return;
    }

    const {error: submitError} = await elements.submit();
    if (submitError) {
      setErrorMessage(submitError.message);
      return;
    }

    // Create a ConfirmationToken using the details collected by the Express Checkout Element
    const {error, confirmationToken} = await stripe.createConfirmationToken({
      elements,
      params: {
        payment_method_data: {
          billing_details: {
            name: 'Jenny Rosen',
          },
        },
        return_url: 'https://example.com/order/123/complete',
      }
    });

    if (error) {
      // This point is only reached if there's an immediate error when
      // creating the ConfirmationToken. Show the error to your customer (for example, payment details incomplete)
      setErrorMessage(error.message);
      return;
    }

    // Send the ConfirmationToken ID to your server for additional logic and attach the ConfirmationToken
    const res = await fetch('/create-intent', {
      method: 'POST',
      body: confirmationToken.id
    });
    const {client_secret: clientSecret} = await res.json();

    // Confirm the PaymentIntent
    const {error: confirmError} = await stripe.confirmPayment({
      clientSecret,
      confirmParams: {
        confirmation_token: confirmationToken.id
      },
    });

    if (confirmError) {
      // This point is only reached if there's an immediate error when
      // confirming the payment. Show the error to your customer (for example, payment details incomplete)
      setErrorMessage(confirmError.message);
    } else {
      // The payment UI automatically closes with a success animation.
      // Your customer is redirected to your `return_url`.
    }
  };

  return (
    <div id="checkout-page">
      <ExpressCheckoutElement onConfirm={onConfirm} />
      {errorMessage && <div>{errorMessage}</div>}
    </div>
  );
};
```

## Create a PaymentIntent [Server-side]

Stripe uses a *PaymentIntent* (The Payment Intents API tracks the lifecycle of a customer checkout flow and triggers additional authentication steps when required by regulatory mandates, custom Radar fraud rules, or redirect-based payment methods) object to represent your intent to collect payment from a customer, tracking charge attempts and payment state changes throughout the process.

Create a PaymentIntent on your server with an amount and currency. This must match what you set on the `stripe.elements` instance in [step 3](https://docs.stripe.com/elements/express-checkout-element/accept-a-payment.md#set-up-elements). Always decide how much to charge on the server-side, a trusted environment, as opposed to the client-side. This prevents malicious customers from choosing their own prices.

#### Accounts v2

#### Ruby

```ruby
require 'stripe'
# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
Stripe.api_key = '<<YOUR_SECRET_KEY>>'

post '/create-intent' do
  # If you used a Tax Calculation, optionally recalculate taxes
  # confirmation_token = Stripe::ConfirmationToken.retrieve(params[:confirmation_token_id])
  # summarized_payment_details = summarize_payment_details(confirmation_token)

  intent = Stripe::PaymentIntent.create({
    # To allow saving and retrieving payment methods, provide the Account ID.
    customer_account: customer_account.id,
    # If you used a Tax Calculation, use its `amount_total`.
    # amount: summarized_payment_details.amount_total,
    amount: 1099,
    currency: 'usd',
    # Specifying the `automatic_payment_methods` parameter is optional because Stripe enables its functionality by default.
    automatic_payment_methods: {enabled: true},
    # If you used a Tax Calculation, link it to the PaymentIntent to make sure any transitions accurately reflect the tax.
    # hooks: {
    #  inputs: {
    #    tax: {
    #      calculation: tax_calculation.id
    #    }
    #  }
    #}
  },
  #{
  #  stripe_version: '2025-09-30.preview' }
  )
  {client_secret: intent.client_secret}.to_json
end
```

#### Customers v1

#### Ruby

```ruby
require 'stripe'
# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')

post '/create-intent' do
  # If you used a Tax Calculation, optionally recalculate taxes
  # confirmation_token = client.v1.confirmation_tokens.retrieve(params[:confirmation_token_id])
  # summarized_payment_details = summarize_payment_details(confirmation_token)

  intent = client.v1.payment_intents.create({
    # To allow saving and retrieving payment methods, provide the Customer ID.
    customer: customer.id,
    # If you used a Tax Calculation, use its `amount_total`.
    # amount: summarized_payment_details.amount_total,
    amount: 1099,
    currency: 'usd',
    # Specifying the `automatic_payment_methods` parameter is optional because Stripe enables its functionality by default.
    automatic_payment_methods: {enabled: true},
    # If you used a Tax Calculation, link it to the PaymentIntent to make sure any transitions accurately reflect the tax.
    # hooks: {
    #  inputs: {
    #    tax: {
    #      calculation: tax_calculation.id
    #    }
    #  }
    #}
  },
  #{
  #  stripe_version: '2025-09-30.preview' }
  )
  {client_secret: intent.client_secret}.to_json
end
```

The returned PaymentIntent includes a *client secret* (The client secret is a unique key returned from Stripe as part of a PaymentIntent. This key lets the client access important fields from the PaymentIntent (status, amount, currency) while hiding sensitive ones (metadata, customer)), which the client-side uses to securely complete the payment process instead of passing the entire PaymentIntent object. You can use different approaches to pass the client secret to the client-side.

## Submit the payment to Stripe [Client-side]

Use [stripe.confirmPayment](https://docs.stripe.com/js/payment_intents/confirm_payment) to complete the payment using details from the Express Checkout Element.

> #### Pre-authorized amounts
> 
> For Amazon Pay, Klarna, and PayPal, the amount you confirm in the PaymentIntent must match the amount the customer pre-authorized. If the amounts don’t match, the payment is declined.

When a customer pays with a wallet payment method such as Apple Pay or Google Pay, the Express Checkout Element prioritizes billing details provided by the wallet over any `billing_details` you pass in `confirmParams.payment_method_data`. Only the fields that the wallet doesn’t populate use the `billing_details` you provide. This differs from the Payment Element, where `billing_details` that you pass in `confirmParams` override wallet-provided values. To access the billing information collected by the wallet, use the `billingDetails` object returned in the [confirm event](https://docs.stripe.com/js/elements_object/express_checkout_element_confirm_event).

Provide a [return_url](https://docs.stripe.com/api/payment_intents/create.md#create_payment_intent-return_url) to this function to indicate where Stripe should redirect the user after they complete the payment. Your user might be initially redirected to an intermediate site before being redirected to the `return_url`. Payments immediately redirect to the `return_url` when a payment is successful.

If you don’t want to redirect after payment completion, set [redirect](https://docs.stripe.com/js/payment_intents/confirm_payment#confirm_payment_intent-options-redirect) to `if_required`. This only redirects customers that check out with redirect-based payment methods.

#### HTML + JS

```javascript
const handleError = (error) => {
  const messageContainer = document.querySelector('#error-message');
  messageContainer.textContent = error.message;
}

expressCheckoutElement.on('confirm', async (event) => {
  const {error: submitError} = await elements.submit();
  if (submitError) {
    handleError(submitError);
    return;
  }

  // Create the PaymentIntent and obtain clientSecret
  const res = await fetch('/create-intent', {
    method: 'POST',
  });
  const {client_secret: clientSecret} = await res.json();

  const {error} = await stripe.confirmPayment({
    // `elements` instance used to create the Express Checkout Element
    elements,
    // `clientSecret` from the created PaymentIntent
    clientSecret,
    confirmParams: {
      return_url: 'https://example.com/order/123/complete',
    },
  });

  if (error) {
    // This point is only reached if there's an immediate error when
    // confirming the payment. Show the error to your customer (for example, payment details incomplete)
    handleError(error);
  } else {
    // The payment UI automatically closes with a success animation.
    // Your customer is redirected to your `return_url`.
  }
});
```

#### React

```jsx
import React, {useState} from 'react';
import {useStripe, useElements, ExpressCheckoutElement} from '@stripe/react-stripe-js';

const CheckoutPage = () => {
  const stripe = useStripe();
  const elements = useElements();
  const [errorMessage, setErrorMessage] = useState();

  const onConfirm = async (event) => {
    if (!stripe) {
      // Stripe.js hasn't loaded yet.
      // Make sure to disable form submission until Stripe.js has loaded.
      return;
    }

    const {error: submitError} = await elements.submit();
    if (submitError) {
      setErrorMessage(submitError.message);
      return;
    }

    // Create the PaymentIntent and obtain clientSecret
    const res = await fetch('/create-intent', {
      method: 'POST',
    });
    const {client_secret: clientSecret} = await res.json();

    // Confirm the PaymentIntent using the details collected by the Express Checkout Element
    const {error} = await stripe.confirmPayment({
      // `elements` instance used to create the Express Checkout Element
      elements,
      // `clientSecret` from the created PaymentIntent
      clientSecret,
      confirmParams: {
        return_url: 'https://example.com/order/123/complete',
      },
    });

    if (error) {
      // This point is only reached if there's an immediate error when
      // confirming the payment. Show the error to your customer (for example, payment details incomplete)
      setErrorMessage(error.message);
    } else {
      // The payment UI automatically closes with a success animation.
      // Your customer is redirected to your `return_url`.
    }
  };

  return (
    <div id="checkout-page">
      <ExpressCheckoutElement onConfirm={onConfirm} />
      {errorMessage && <div>{errorMessage}</div>}
    </div>
  );
};
```

## Test the integration

Before you go live, [test](https://docs.stripe.com/testing.md) each payment method integration. To determine a payment method’s browser compatibility, see [supported browsers](https://docs.stripe.com/elements/express-checkout-element.md#supported-browsers). If you use the Express Checkout Element within an iframe, the iframe must have the [allow](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/iframe#attr-allowpaymentrequest) attribute set to `payment *`.

#### Link

> Don’t store real user data in *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) Link accounts. Treat them as if they’re publicly available, because these test accounts are associated with your publishable key.

Link supports credit cards, debit cards, and qualified US bank account purchases.

You can create sandbox accounts for Link using any valid email address. The following table shows the fixed one-time passcode values that Stripe accepts for authenticating sandbox accounts:

| Value | Outcome |
| --- | --- |
| Any other 6 digits not listed below | Success |
| 000001 | Error, code invalid |
| 000002 | Error, code expired |
| 000003 | Error, max attempts exceeded |

#### Wallets

> #### Regional testing
> 
> Stripe accounts based in India don’t support Google Pay. For Stripe accounts based outside India, users with IP addresses in India can test Google Pay in a sandbox, but can’t use Google Pay in live mode. Apple Pay doesn’t display for IP addresses in India in any mode.

### Apple Pay 

You can’t save Stripe test card information to Apple Pay. Instead, Stripe recognizes when you’re using your test [API keys](https://docs.stripe.com/keys.md) and returns a successful test card token for you to use. This allows you to make test payments using a live card without charging it.

Make sure you’re on a [registered domain](https://docs.stripe.com/payments/payment-methods/pmd-registration.md), [supported browser](https://docs.stripe.com/elements/express-checkout-element.md#supported-browsers), and have an active card saved to your Apple Pay wallet. Alternatively, set the [paymentMethods](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-paymentMethods) `applePay` option to `always` to remove the requirement for an active saved card.

### Google Pay 

You can’t save Stripe test card information to Google Pay. Instead, Stripe recognizes when you’re using your test API keys and returns a successful test card token for you to use. This allows you to make test payments using a live card without charging it. You can also use Google Pay’s [test card suite](https://developers.google.com/pay/api/web/guides/resources/test-card-suite) to test your integration.

Make sure you’re on a [registered domain](https://docs.stripe.com/payments/payment-methods/pmd-registration.md), [supported browser](https://docs.stripe.com/elements/express-checkout-element.md#supported-browsers) and have an active card saved to your Google Pay wallet. Alternatively, set the [paymentMethods](https://docs.stripe.com/js/elements_object/create_express_checkout_element#express_checkout_element_create-options-paymentMethods) `googlePay` option to `always` to remove the requirement for an active saved card.

### PayPal 

To test your PayPal integration:

1. Create a [sandbox test account](https://developer.paypal.com/dashboard/accounts), ensuring you’re in sandbox mode.
2. Click the **PayPal** button in the Express Checkout Element and use the generated email and password from the sandbox account to log in. You can’t use a personal PayPal account in a sandbox.
3. If you haven’t yet, [register](https://docs.stripe.com/payments/payment-methods/pmd-registration.md) your domain.

#### Amazon Pay

To create a sandbox test account for Amazon Pay:

1. Click the Amazon Pay button in sandbox mode.
2. Click **Create your Amazon Account**.
3. Use your sandbox account to test your integration using your test [API keys](https://docs.stripe.com/keys.md).

Use the following cards to simulate payments in Amazon Pay Sandbox:

| Card | Outcome |
| --- | --- |
| Discover ending in 9424 | Success |
| Visa ending in 1111 | Success |
| Visa ending in 0701 | 3D Secure |
| Amex ending in 0005 | Decline |
| JCB ending in 0000 | Decline |

#### Klarna

Klarna requires [domain registration](https://docs.stripe.com/payments/payment-methods/pmd-registration.md).

> Klarna uses cookies for session tracking. To test different customer locations, log out of the Klarna sandbox from the previous session and use the relevant triggers. Alternatively, start a new private or incognito browsing session.

Use the test data applicable to the following supported customer countries. In a sandbox, Klarna approves or denies a transaction based on the supplied email address and phone number.

#### Australia

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 03-05-1994 |
| First Name | Test | John |
| Last Name | Person-au | snow |
| Street | Wharf St | Silverwater Rd |
| House number | 4 | 1-5 |
| Postal Code | 4877 | 2128 |
| City | Port Douglas | Silverwater |
| Region | QLD | NSW |
| Phone | +61473752244 | +61473763254 |
| Email | customer@email.au | customer+denied@email.au |

#### Austria

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-at | Person-at |
| Email | customer@email.at | customer+denied@email.at |
| Street | Mariahilfer Straße | Mariahilfer Straße |
| House number | 47 | 47 |
| City | Wien | Wien |
| Postal code | 1060 | 1060 |
| Phone | +4306762600456 | +4306762600745 |

#### Belgium

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-be | Person-be |
| Email | customer@email.be | customer+denied@email.be |
| Street | Grote Markt | Grote Markt |
| House number | 1 | 1 |
| City | Brussel | Brussel |
| Postal code | 1000 | 1000 |
| Phone | +32485121291 | +32485212123 |

#### Canada

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-ca | Person-ca |
| Street | 2693 Byron Rd | 2693 Byron Rd |
| Postal Code | V7H 1L9 | V7H 1L9 |
| City | North Vancouver | North Vancouver |
| Region | BC | BC |
| Phone | +15197438620 | +15197308624 |
| Email | customer@email.ca | customer+denied@email.ca |

#### Czechia

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-01-1970 | 27-06-1992 |
| First Name | Test | Test |
| Last Name | Person-cz | Person-cz |
| Email | customer@email.cz | customer+denied@email.cz |
| Street | Zazvorkova 1480/11 | Zázvorkova 1480/11 |
| Postal code | 155 00 | 155 00 |
| City | Praha | PRAHA 13 |
| Phone | +420771613715 | +420771623691 |

#### Denmark

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-01-1980 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-dk | Person-dk |
| Email | customer@email.dk | customer+denied@email.dk |
| Street | Dantes Plads | Nygårdsvej |
| House number | 7 | 65 |
| City | København Ø | København Ø |
| Postal code | 1556 | 2100 |
| Phone | +4542555628 | +4552555348 |

#### Finland

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-01-1999 | 01-01-1999 |
| First Name | Test | Person FI |
| Last Name | Person-fi | Test |
| Email | customer@email.fi | customer+denied@email.fi |
| Street | Mannerheimintie | Mannerheimintie |
| House number | 34 | 34 |
| City | Helsinki | Helsinki |
| Postal code | 00100 | 00100 |
| Phone | +358401234567 | +358401234568 |

#### France

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1990 | 10-07-1990 |
| Place of Birth | Paris | Paris |
| First Name | Test | Test |
| Last Name | Person-fr | Person-fr |
| Email | customer@email.fr | customer+denied@email.fr |
| Street | rue La Fayette | rue La Fayette |
| House number | 33 | 33 |
| City | Paris | Paris |
| Postal code | 75009 | 75009 |
| Phone | +33689854321 | +33687984322 |

#### Germany

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Mock | Test |
| Last Name | Mock | Person-de |
| Email | customer@email.de | customer+denied@email.de |
| Street | Neue Schönhauser Str. | Neue Schönhauser Str. |
| House number | 2 | 2 |
| City | Berlin | Berlin |
| Postal code | 10178 | 10178 |
| Phone | +49017614284340 | +49017610927312 |

#### Greece

|  | Approved | Denied |
| --- | --- | --- |
| Tax number | 090000045 | 090000045 |
| Date of Birth | 01-01-1960 | 11-11-1970 |
| First Name | Test | Test |
| Last Name | Person-gr | Test-gr |
| Email | customer@email.gr | customer+denied@email.gr |
| Street | Kephisias | Baralo |
| House number | 37 | 56 |
| Postal code | 151 23 | 123 67 |
| City | Athina | Athina |
| Phone | +306945553624 | +306945553625 |

#### Ireland

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-ie | Person-ie |
| Email | customer@email.ie | customer+denied@email.ie |
| Street | King Street South | King Street South |
| House Number | 30 | 30 |
| City | Dublin | Dublin |
| EIR Code | D02 C838 | D02 C838 |
| Phone | +353855351400 | +353855351401 |

#### Italy

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-01-1980 | 01-01-1980 |
| First Name | Test | Test |
| Last Name | Person-it | Person-it |
| Email | customer@email.it | customer+denied@email.it |
| Fiscal code | RSSBNC80A41H501B | RSSBNC80A41H501B |
| Street | Via Enrico Fermi | Via Enrico Fermi |
| House number | 150 | 150 |
| City | Roma | Roma |
| Postal code | 00146 | 00146 |
| Phone | +393339741231 | +393312232389 |

#### Netherlands

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-nl | Person-nl |
| Email | customer@email.nl | customer+denied@email.nl |
| Street | Osdorpplein | Osdorpplein |
| House number | 137 | 137 |
| City | Amsterdam | Amsterdam |
| Postal code | 1068 SR | 1068 SR |
| Phone | +31689124321 | +31632167678 |

#### New Zealand

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-nz | Person-nz |
| Street | Mount Wellington Highway | Mount Wellington Highway |
| House number | 286 | 286 |
| Postal Code | 6011 | 6011 |
| City | Auckland | Wellington |
| Phone | +6427555290 | +642993007712 |
| Email | customer@email.nz | customer+denied@email.nz |

#### Norway

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-08-1970 | 01-08-1970 |
| First Name | Jane | Test |
| Last Name | Test | Person-no |
| Email | customer@email.no | customer+denied@email.no |
| Personal number | NO1087000571 | NO1087000148 |
| Street | Edvard Munchs Plass | Sæffleberggate |
| House Number | 1 | 56 |
| City | Oslo | Oslo |
| Postal code | 0194 | 0563 |
| Phone | +4740123456 | +4740123457 |

#### Poland

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 05-05-1967 | 05-05-1967 |
| First Name | Test | Test |
| Last Name | Person-pl | Person-pl |
| Street | Ul. Górczewska | Ul. Górczewska |
| House number | 124 | 124 |
| Postal Code | 01-460 | 01-460 |
| City | Warszawa | Warszawa |
| Phone | +48795222223 | +48795223325 |
| Email | customer@email.pl | customer+denied@email.pl |

#### Portugal

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-pt | Person-pt |
| Street | Avenida Dom João II | Avenida Dom João II |
| House number | 40 | 40 |
| Postal Code | 1990-094 | 1990-094 |
| City | Lisboa | Lisboa |
| Phone | +351935556731 | +351915593837 |
| Email | customer@email.pt | customer+denied@email.pt |

#### Romania

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 25-12-1970 | 25-12-1970 |
| First Name | Test | Test |
| Last Name | Person-ro | Person-ro |
| Email | customer@email.ro | customer+denied@email.ro |
| Street | Drumul Taberei | Drumul Taberei |
| House number | 35 | 35 |
| City | București | București |
| Sector | Sectorul 6 | Sectorul 6 |
| Postal code | 061357 | 061357 |
| Phone | +40741209876 | +40707127444 |
| Personal Identification Number (CNP) | 1701225193558 |  |

#### Spain

|  | Approved | Denied |
| --- | --- | --- |
| DNI/NIE | 99999999R | 99999999R |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-es | Person-es |
| Email | customer@email.es | customer+denied@email.es |
| Street | C. de Atocha | C. de Atocha |
| House number | 27 | 27 |
| City | Madrid | Madrid |
| Postal code | 28012 | 28012 |
| Phone | +34672563009 | +34682425101 |

#### Sweden

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 21-03-1941 | 28-10-1941 |
| First Name | Alice | Test |
| Last Name | Test | Person-se |
| Email | customer@email.se | customer+denied@email.se |
| Street | Södra Blasieholmshamnen | Karlaplan |
| House number | 2 | 3 |
| City | Stockholm | Stockholm |
| Postal code | 11 148 | 11 460 |
| Phone | +46701740615 | +46701740620 |

#### Switzerland

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 01-01-1990 | 01-01-2000 |
| First Name | Accepted | Customer |
| Last Name | Person-ch | Person-ch |
| Street | Augustinergasse | Bahnhofstrasse |
| House number | 2 | 77 |
| Postal Code | 4051 | 8001 |
| City | Basel | Zürich |
| Phone | +41758680000 | +41758680001 |
| Email | customer@email.ch | customer+denied@email.ch |

#### United Kingdom

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 10-07-1970 | 10-07-1970 |
| First Name | Test | Test |
| Last Name | Person-uk | Person-uk |
| Email | customer@email.uk | customer+denied@email.uk |
| Street | New Burlington Street | New Burlington Street |
| House number | 10 | 10 |
| Apartment | Apt 214 | Apt 214 |
| Postal code | W1S 3BE | W1S 3BE |
| City | London | London |
| Phone | +447755564318 | +447355505530 |

#### United States

|  | Approved | Denied |
| --- | --- | --- |
| Date of Birth | 07-10-1970 | 07-10-1970 |
| First Name | Test | Test |
| Last Name | Person-us | Person-us |
| Email | customer@email.us | customer+denied@email.us |
| Street | Amsterdam Ave | Amsterdam Ave |
| House number | 509 | 509 |
| City | New York | New York |
| State | New York | New York |
| Postal code | 10024-3941 | 10024-3941 |
| Phone | +13106683312 | +13106354386 |

### Two-step authentication

Any six digit number is a valid two-step authentication code. Use `999999` for authentication to fail.

### Repayment method

Inside the Klarna flow, you can use the following test values to try various repayment types:

| Type | Value |
| --- | --- |
| Direct Debit | DE11520513735120710131 |
| Bank transfer | Demo Bank |
| Credit Card | - Number: 4111 1111 1111 1111 - CVV: 123 - Expiration: any valid date in the future |
| Debit Card | - Number: 4687 3888 8888 8881 - CVV: 123 - Expiration: any valid date in the future |

> #### Test Financing in the US
> 
> In the US, use the test debit card to test Financing. If Klarna prompts you for a Social Security number (SSN), use `123456789`.

## Optional: Use the Express Checkout Element with Stripe Connect

*Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) platforms that either create direct charges or add the token to a customer on the connected account must take additional steps.

1. On your front end, before creating the `ExpressCheckoutElement`, set the `stripeAccount` option on the Stripe instance:

   ```javascript
   const stripe = Stripe('<<YOUR_PUBLISHABLE_KEY>>', {
     apiVersion: "2026-12-16.endive",
     stripeAccount: '{{CONNECTED_ACCOUNT_ID}}',
   });
   ```

2. [Register all of the domains](https://docs.stripe.com/payments/payment-methods/pmd-registration.md?dashboard-or-api=api#register-your-domain-while-using-connect) where you plan to show the Express Checkout Element.

## Optional: Add custom payment methods [Client-side]

You can add custom payment method buttons to the Express Checkout Element button row, where they appear alongside wallets such as Apple Pay and Google Pay.

To add custom payment methods, configure the `customPaymentMethods` option when you create your Elements instance. For the full integration guide, see [Add custom payment methods](https://docs.stripe.com/payments/payment-element/custom-payment-methods.md).

## Disclose Stripe to your customers 

Stripe collects information on customer interactions with Elements to provide services to you, prevent fraud, and improve its services. This includes using cookies and IP addresses to identify which Elements a customer saw during a single checkout session. You’re responsible for disclosing and obtaining all rights and consents necessary for Stripe to use data in these ways. For more information, visit our [privacy center](https://stripe.com/legal/privacy-center#as-a-business-user-what-notice-do-i-provide-to-my-end-customers-about-stripe).

## See also

- [Stripe Elements](https://docs.stripe.com/payments/elements.md)
- [Collect payment details before creating an Intent](https://docs.stripe.com/payments/accept-a-payment-deferred.md)
- [Finalize payments on the server](https://docs.stripe.com/payments/finalize-payments-on-the-server.md)
