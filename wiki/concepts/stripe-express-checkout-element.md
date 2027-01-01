---
title: "Stripe Express Checkout Element"
type: concept
category: technology
tags: [stripe, elements, express-checkout, apple-pay, google-pay, paypal, link, klarna, amazon-pay, one-click-payments, wallet]
---

## Definition

The Express Checkout Element is a Stripe UI component that renders multiple one-click payment buttons in a single integration. It replaces the older Payment Request Button Element and has six built-in methods: **Link**, **Apple Pay**, **Google Pay**, **PayPal**, **Klarna**, and **Amazon Pay**. The `@stripe/stripe-js@9.14.0` declarations also add a beta embedded Custom Payment Method button surface.

- [[raw/stripe-js-element-express-checkout-element-2026-11-07]] — November 2026 raw reference — The Express Checkout Element.

## How It Works

The element mounts to a single DOM node. Which buttons can appear depends on the method and current environment:
1. Merchant/account eligibility and any method-specific Dashboard enablement
2. Support on the customer's browser, device, and platform
3. A supported transaction currency
4. Customer wallet setup when applicable; `paymentMethods.applePay: 'always'` or `paymentMethods.googlePay: 'always'` can allow a button to appear without prior setup, subject to the other gates

Stripe sorts eligible buttons by relevance to the customer's location. The November 2026 overview uses `availablepaymentmethodschange` with `paymentMethods` to check availability in the customer's current environment; its React prop is `onAvailablePaymentMethodsChange`. The April 2026 overview used `ready` with `availablePaymentMethods` for this check. The captures do not establish removal of `ready` for every purpose or actual payment completion.

## Supported Payment Methods

| Method | Notes |
| --- | --- |
| Apple Pay | Requires domain registration; desktop Chromium needs `paymentMethods.applePay: 'always'` |
| Google Pay | Firefox/Safari support requires `paymentMethods.googlePay: 'always'` |
| Link | Stripe's saved-payment network. In the November matrix, desktop Firefox, Edge on iOS 16+ and in-app webviews are unsupported. Firefox on iOS 16+ is listed as supported, subject to the remaining eligibility gates. |
| PayPal | Broad browser support; not available on Firefox iOS or Edge iOS |
| Klarna | BNPL option; not supported in Firefox |
| Amazon Pay | Single button type; broad support |

## Browser Support

The November browser table lists Firefox desktop Apple Pay with the non-Safari desktop `paymentMethods.applePay: 'always'` condition, while Firefox still lacks Link and Klarna. The April table marked Firefox Apple Pay unsupported and its desktop Chromium footnote said macOS-only. November omits that OS restriction without proving support on every desktop OS. The November webview matrix excluded Link. By December 29, Link can work in a webview if it can finish without a pop-up or the host app supports Link pop-ups. PayPal, Klarna and Amazon Pay remain unsupported. Apple Pay can work in eligible iOS webviews. Google Pay must be able to complete without a pop-up, and Android webviews also need host Payment Request API support. Standard browser and method eligibility still apply. Check `availablepaymentmethodschange` for the customer’s environment and consider the native iOS or Android SDK for mobile apps. See [[source-stripe-express-checkout-element#December 29, 2026 · Express Checkout Element|December 29 guide]].

Full browser support matrix: [[source-stripe-express-checkout-element]].

## Customization

### Button Type (`buttonType`)
Controls the call-to-action text shown alongside each wallet's logo. Key options:
- Apple Pay: `buy`, `check-out`, `subscribe`, `donate`, `order`, `plain`, and 8 more
- Google Pay: `buy`, `checkout`, `pay`, `subscribe`, `donate`, `order`, `plain`
- PayPal: `checkout`, `buynow`, `pay`, `paypal` (logo only)
- Klarna: `continue`, `pay`

### Button Theme (`buttonTheme`)
- Apple Pay: `black`, `white`, `white-outline`
- Google Pay: `black`, `white`
- PayPal: `gold`, `blue`, `silver`, `white`, `black`
- Themes auto-selected from the Appearance API background color when not explicitly set

### Appearance Limits
Wallets control their logos and brand colors. You can customize `buttonHeight` and button themes. On December 29 the [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Accept a payment with the Express Checkout Element|acceptance guide]] illustrates `variables.borderRadius` and the [[source-stripe-express-checkout-element-migration#December 29, 2026 · Migrate to the express checkout element|migration guide]] shows `buttonExpressCheckoutBorderRadius`. The guides do not specify precedence.

### Layout
Default: grid layout, with an overflow menu for low-relevance methods if space is limited. Configurable via `layout` option (max columns, max rows, overflow menu behavior).

## Controlling Which Methods Appear

- **Activate/deactivate**: via Stripe Dashboard
- **Order**: `paymentMethodOrder` option overrides Stripe's relevance-based default
- **Hide**: `paymentMethods.applePay: 'never'` or `paymentMethods.googlePay: 'never'`
- **Allow when wallet is not set up**: `paymentMethods.applePay: 'always'` or `paymentMethods.googlePay: 'always'` can allow the button to appear, subject to merchant/account and current-device eligibility. It cannot force display on an unsupported platform or for an unsupported currency.

> [!info] Regulations in Finland and Sweden require debit payment methods to appear before credit methods.

## Availability Event Pattern

The November overview uses the event below to check the methods currently available for the Element to display and to choose a fallback UI when none are available:

```js
expressCheckoutElement.on("availablepaymentmethodschange", ({ paymentMethods }) => {
  if (!paymentMethods) showPaymentElement();
});
```

React uses `onAvailablePaymentMethodsChange={({ paymentMethods }) => ...}` on `<ExpressCheckoutElement>`. The April overview used `ready`/`availablePaymentMethods` and React `onReady` for this availability example; that is dated historical guidance, not proof that `ready` itself was removed. An availability callback does not prove merchant eligibility or payment completion.

## Integration Paths

The 2026-04-21 [[source-stripe-express-checkout-element-accept-payment]] guide documents Checkout Sessions and Payment Intents paths with different initialization and confirmation. Its Payment Intents path recommends collecting details before creating an Intent; neither that guide nor the 2026-11-07 base-URL index ranks Checkout Sessions over Payment Intents.

### Historical Explicit Method Lists and Endive Changes

The April 21, 2026 acceptance guide defaults to Dashboard settings. Its explicit method lists are optional overrides. The historical guide gives these mappings when choosing explicit types.

| Payment method | Historical explicit type(s) |
| --- | --- |
| Apple Pay | `card` |
| Google Pay | `card` |
| Link | `link`, `card` |
| PayPal | `paypal` |
| Amazon Pay | `amazon_pay` |
| Klarna | `klarna` in the Payment Intents table. The historical Checkout Sessions table does not list Klarna. |

Separate Endive notes govern later fields. At `2026-09-30.endive`, Checkout Session Create rejects the writable `payment_method_types` request with HTTP 400, keeps the computed response field, and documents `allowed_payment_method_types` for explicit server configuration. At that API version, PaymentIntent Create, Update and Confirm and SetupIntent Create and Update reject writable `payment_method_types` with HTTP 400 `payment_method_types_no_longer_supported`. Their computed response field is read-only. The Intent note separately names `2026-08-26.preview` in upgrade guidance. The Endive Stripe.js note separately replaces `paymentMethodTypes` with `allowedPaymentMethodTypes` for deferred Elements creation and `elements.update()`. See [[source-stripe-express-checkout-element-accept-payment]] and [[source-stripe-express-checkout-link#Acceptance and Versioned Method Lists]].

### Checkout Sessions Path (2026-04-21 guide)

Server: create session with `ui_mode: 'elements'` → client secret.

Client:

```js
const checkout = stripe.initCheckoutElementsSdk({ clientSecret });
const ece = checkout.createExpressCheckoutElement();
ece.mount('#express-checkout-element');
const loadActionsResult = await checkout.loadActions();
if (loadActionsResult.type === 'success') {
  ece.on('confirm', (event) =>
    loadActionsResult.actions.confirm({ expressCheckoutConfirmEvent: event })
  );
}
```

React: `CheckoutElementsProvider` + `useCheckout()` hook + `<ExpressCheckoutElement onConfirm={...} />` from `@stripe/react-stripe-js/checkout`.

- [[source-stripe-express-checkout-element#November 2026 Checkout Sessions Express Checkout factory|November 2026 Checkout Sessions factory]] documents button sizing, layout constraints, method ordering, and wallet display settings for the Checkout Elements SDK.
- [[source-stripe-collect-addresses#November 2026 Checkout shipping address action|Checkout shipping address action]] documents that Express Checkout obtains shipping from the wallet instead of the address supplied by the Checkout action.

- [[source-stripe-js-custom-checkout-confirm]] — November 2026 Stripe guide — Confirm the Checkout Session.

- [[raw/stripe-js-custom-checkout-get-express-checkout-element-2026-11-07]] — November 2026 raw reference — Get the Express Checkout Element.

- [[raw/stripe-js-custom-checkout-update-phone-number-2026-11-07]] — November 2026 raw reference — Update the Customer's phone number.

### Payment Intents Path

Client:

```js
const elements = stripe.elements({ mode: 'payment', amount: 1099, currency: 'usd' });
const ece = elements.create('expressCheckout');
ece.mount('#express-checkout-element');
ece.on('confirm', async (event) => {
  const { error: submitError } = await elements.submit();
  if (submitError) return handleError(submitError);
  const response = await fetch('/create-intent', { method: 'POST' });
  const { client_secret: clientSecret } = await response.json();
  const { error } = await stripe.confirmPayment({
    elements,
    clientSecret,
    confirmParams: { return_url: '...' },
  });
  if (error) handleError(error);
});
```

React: `<Elements>` provider + `<ExpressCheckoutElement onConfirm={...} />` from `@stripe/react-stripe-js`.

- [[raw/stripe-js-elements-object-get-express-checkout-element-2026-11-07]] — November 2026 raw reference — Get an Express Checkout Element.

## Customer Detail Collection (Payment Intents Path)

Options passed when creating the ECE:

- `emailRequired: true` — collect email
- `phoneNumberRequired: true` requests the customer’s phone number. PayPal does not provide one even when requested. Google Pay tries to return the registered number but does not guarantee it. See [[source-stripe-js-react-stripe-js-elements-express-checkout-element#December 29, 2026 · ExpressCheckoutElement|Express Checkout wallet options]].
- `billingAddressRequired` defaults to `true` unless you supply one of these options at creation or update. At creation, `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `shippingRates`, `applePay`, `lineItems` or `business` make it default to `false`. For subsequent updates the exceptions are limited to `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` and `emailRequired`.
- `shippingAddressRequired: true` requires valid `shippingRates` at `create`, `click` or `shippingaddresschange`. All shipping countries are allowed by default. Optionally restrict them with two-letter country codes in `allowedShippingCountries`. See [[source-stripe-js-elements-object-create-express-checkout-element#December 29, 2026 · Create the Express Checkout Element|Express Checkout shipping options]].

**PayPal payer information.** The April 2026 PaymentIntents integration guide says PayPal generally omits the phone number and provides only the country from the billing address. If required details are unavailable, the Express Checkout Element hides the PayPal button. The November capture of that integration guide is a variant selector. The separate May PayPal button guide specifically required `billingAddressRequired: false` for recurring payments. Its November revision omits the billing instructions and retains the phone and recurring shipping scenarios. See [[source-stripe-paypal-button]].

> Browsers may omit or redact shipping address fields depending on the country. In the US, for example, a browser may send only the city, state and ZIP code. The full address appears in the `confirm` event after the customer confirms the purchase in the browser’s payment interface. See [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingaddresschange event|Shipping address changes]].

## Wallet Events

| Event | Trigger | Action Required |
| --- | --- | --- |
| `confirm` | Customer confirms payment | Use `stripe.confirmPayment` for Payment Intents. For Checkout Sessions, pass `expressCheckoutConfirmEvent` to Checkout confirmation. |
| `availablepaymentmethodschange` (November overview) | `paymentMethods` reports methods available to display | Show/hide fallback UI; April overview used `ready`/`availablePaymentMethods` for this check |
| `shippingaddresschange` | Customer selects a shipping address in ordinary Elements on the Payment Intents path. Unavailable for Elements with Checkout Sessions. | `resolve({lineItems})` for a valid address or `reject()` for an invalid address. See the [[source-stripe-express-checkout-element-accept-payment#November 2026 standard Elements shipping address event\|November 2026 event reference]]. |
| `shippingratechange` | Customer selects a shipping rate in ordinary Elements on the Payment Intents path. Unavailable for Elements with Checkout Sessions. | `resolve({lineItems})` for a valid rate or `reject()` for an invalid rate. The April 2026 Payment Intents example also uses `elements.update({amount})`. See the [[source-stripe-express-checkout-element-accept-payment#November 2026 standard Elements shipping rate event\|November 2026 event reference]]. |
| `cancel` | Customer dismisses UI | In an ordinary Elements integration that changed the amount, reset it with `elements.update({amount: original})`. Checkout Sessions manage order amounts on the server. |
| `click` | Customer clicks a button | For applicable Apple Pay merchant-initiated transactions, see the merchant token guidance below. |

- [[raw/stripe-js-custom-checkout-element-events-on-cancel-2026-11-07]] — November 2026 raw reference — Cancel event.

- [[raw/stripe-js-custom-checkout-element-events-on-confirm-2026-11-07]] — November 2026 raw reference — Confirm event.

- [[raw/stripe-js-custom-checkout-element-events-on-ready-2026-11-07]] — November 2026 raw reference — Ready event.

- The [[source-stripe-express-checkout-element#November 2026 ordinary Express Checkout Element update|ordinary Express Checkout Element update reference]] locates instance-level shipping, contact, and button layout options.

- [[raw/stripe-js-element-events-on-ready-2026-11-07]] — November 2026 raw reference — Ready event.

- [[raw/stripe-js-elements-object-express-checkout-element-availablepaymentmethodschange-event-2026-11-07]] — November 2026 raw reference — Available payment methods change event.

- [[raw/stripe-js-elements-object-express-checkout-element-cancel-event-2026-11-07]] — November 2026 ordinary Elements cancel event. May follow confirmation. This archived callback guide describes refunding an already-created payment when cancel is used to cancel the order.

- [[raw/stripe-js-elements-object-express-checkout-element-click-event-2026-11-07]] — November 2026 standard Express Checkout click handler. Resolve or reject within one second when handling the event.

- [[raw/stripe-js-elements-object-express-checkout-element-confirm-event-2026-11-07]] — November 2026 raw reference — Confirm event.

- [[raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — express checkout element.

### Checkout Sessions availability typing in Stripe.js 10.4.0

`@stripe/stripe-js@10.4.0` adds `on`, `once`, and `off` overloads for `availablepaymentmethodschange` on the Express Checkout Element returned by the Checkout Sessions SDK. It reuses the standard Elements payload (`elementType: 'expressCheckout'` and potentially undefined `paymentMethods` with per-method `available` flags). The standard Elements event was already declared. This addition proves Checkout Sessions typing, not wallet eligibility or callback timing. See [[source-github-stripe-js]].

## Custom Payment Methods in v9.14

The `@stripe/stripe-js@9.14.0` type contract allows a `cpmt_` Custom Payment Method to define an `expressCheckout` configuration with `type: 'embedded'`, a required `handleRender(container)` callback, and optional `handleDestroy()` cleanup. The `availablepaymentmethodschange` event can report dynamically keyed custom payment-method IDs alongside the six built-in method keys.

> [!warning] Versioned availability
> The April 2026 product overview said methods could not be specified. The November 2026 Express Checkout overview describes `customPaymentMethods` buttons on `stripe.elements()` with valid Dashboard `cpmt_` IDs and a working `handleRender`. The separate November custom payment methods overview marks Express Checkout Element private preview and describes custom buttons alongside wallets such as Apple Pay and Google Pay. The separately captured v9.14 declarations describe the beta typed surface. General rollout, individual account eligibility and successful rendering remain outside these captures. See [[source-stripe-custom-payment-methods]].

## Apple Pay Merchant Tokens (MIT)

For Apple Pay recurring payments, deferred payments or automatic reloads, Stripe recommends the relevant merchant token. The migration guide describes this as optional. The React recurring-payment example configures `applePay.recurringPaymentRequest` through options. A `click` handler is not a universal requirement.

## Klarna Limitation

`setupFutureUsage` is not supported for Klarna when using the Express Checkout Element.

## Testing

| Method | How |
| --- | --- |
| Link | In the 2026-04-21 guide's sandbox, any other 6-digit OTP succeeds; 000001 = invalid, 000002 = expired, 000003 = max attempts |
| Apple Pay | Use test API keys — Stripe returns test token; live card not charged |
| Google Pay | Use test API keys; also supports Google's own test card suite |
| PayPal | Create sandbox account at developer.paypal.com (sandbox mode only) |
| Amazon Pay | Sandbox test cards: Discover 9424 / Visa 1111 = success; Visa 0701 = 3DS; Amex 0005 / JCB 0000 = decline |

> For Indian IP addresses, Apple Pay never displays. Stripe accounts based outside India can test Google Pay from those addresses in a sandbox, but live Google Pay is unavailable there. Stripe accounts based in India do not support Google Pay. See the [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Accept a payment with the Express Checkout Element|December 29 payment guide]].

## Connect Integration

- **Checkout Sessions**: pass `Stripe-Account: CONNECTED_ACCOUNT_ID` header on session creation
- **Payment Intents.** If the platform creates direct charges or adds the token to a customer on the connected account, set `stripeAccount` on the frontend Stripe instance before creating the Express Checkout Element. Register each domain that displays it.
- Both paths require domain registration for all domains where the ECE appears

## Migrating from Payment Request Button Element

The Express Checkout Element replaces the older Payment Request Button Element. The table below covers the Payment Intents path. For Checkout Sessions, use the [[source-stripe-payments-checkout-express-checkout-element-migration#December 29, 2026 · Migrate to the Express Checkout Element with Checkout Sessions|Checkout Sessions migration instructions]]. Configure amounts on the server. Check `availablePaymentMethods` in the `ready` event.

| Area | Payment Request Button | Express Checkout Element |
| --- | --- | --- |
| Elements init | `stripe.elements()` | `stripe.elements({ mode, amount, currency })` |
| Availability check | `paymentRequest.canMakePayment()` required | No `paymentRequest.canMakePayment()` preflight is required. Listen for `availablepaymentmethodschange` and provide another payment option if no wallets are available. |
| Element creation | `stripe.paymentRequest({...})` + `elements.create('paymentRequestButton', ...)` | `elements.create('expressCheckout', {...})` |
| Card saving during payment | At confirm time | Set the intended future use when creating Elements and match it in the server PaymentIntent’s `setup_future_usage`. Methods that cannot be saved are hidden during future-payment setup. See the client naming discrepancy below. |
| Confirmation | `stripe.confirmCardPayment(clientSecret, { payment_method: id })` | `stripe.confirmPayment({ elements, clientSecret, confirmParams })` |
| Styling | `style.paymentRequestButton.type/theme/height` | `buttonType`, `buttonTheme`, `buttonHeight` + Appearance API |
| Apple Pay MPAN | Not supported | Supported — recommended for MIT (recurring/deferred/auto-reload) |

> For the [[source-stripe-payments-checkout-express-checkout-element-migration#December 29, 2026 · Migrate to the Express Checkout Element with Checkout Sessions|Checkout Sessions migration]], move a Charges API integration using tokens to Checkout Sessions before adopting the Express Checkout Element. If you already use Payment Intents and want to keep it, follow the separate Payment Intents migration guide.

For the existing Charges-to-Payment Intents route and the historical Payment Request Button token and completion-callback behavior, see [[source-stripe-legacy-apis]]. The September 2026 changelog says Element creation throws starting with Endive and remains supported through Dahlia.

Payment Request Button → ECE migration: [[source-stripe-express-checkout-element-migration]] preserves the Payment Intents steps captured on 2026-04-21 and identifies the Checkout Sessions and Payment Intents variant routes in Stripe's 2026-11-07 index. The index does not establish either variant's current implementation details.

The September 30, 2026 Endive changelog documents a Web Elements runtime cutoff: `elements.create('paymentRequestButton')` throws starting with Endive, including integrations using React `PaymentRequestButtonElement`. The November Link guide says earlier Stripe.js versions retain the Element only while those versions are supported. See [[source-stripe-payment-request-button-link]] for the runtime and legacy Link conditions.

- [[raw/stripe-changelog-endive-2026-09-30-deprecate-payment-request-button-2026-11-07]] — 2026-09-30.endive Stripe.js release. Dated hosted Payment Request Button deprecation and migration.

- [[source-stripe-js-appendix-payment-response|Stripe.js PaymentResponse appendix]] documents the lower-level PaymentRequest event payload, browser completion callback and conditional payer and shipping data.

- [[source-stripe-js-appendix-update-details|Stripe.js UpdateDetails appendix]] covers the lower-level PaymentRequest shipping update callback and its browser status values.

- [[source-stripe-js#November 2026 PaymentRequest readiness and custom buttons|November 2026 PaymentRequest readiness reference]] — lower-level wallet readiness and custom-button branding conditions.

- [[source-stripe-js#November 2026 PaymentRequest creation options|November 2026 PaymentRequest creation reference]] — lower-level object options for networks, payer details, shipping and wallet configuration.

- [[raw/stripe-js-payment-request-2026-11-07]] — November 2026 lower-level PaymentRequest chapter, including the conditional refund when a cancel event is used to cancel the corresponding order after a payment was created (lines 324–332).

### React wrapper boundary at 7.0.0

`@stripe/react-stripe-js@7.0.0` removes the root `PaymentRequestButtonElement` export, its React props/component types, the React `getElement` overload, and the class/hooks demo and Storybook pairs. `ExpressCheckoutElement` remains exported. Existing v6 code importing the removed wrapper must migrate before adopting v7; this is not a drop-in name change because initialization, availability, event and confirmation contracts differ as described above. It does not prove removal of all lower-level Payment Request APIs or a new wallet rollout. The v7 wrapper requires `@stripe/stripe-js >=10.0.0 <11.0.0`; underlying declaration/runtime behavior has its own evidence boundary. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## Integration Notes

### Stripe.js 10.0.0 declaration boundary

The separately collected `@stripe/stripe-js@10.0.0` Endive baseline removes `StripePaymentRequestButtonElement`, its barrel export, group creation/lookup overloads and Element-union membership, while retaining `stripe.paymentRequest()` and its lower-level events. This complements the independently owned React 7.0.0 wrapper removal above. Express Checkout remains a separate integration, not a renamed Payment Request Button; no wallet availability or hosted behavior is established solely by the declaration change. See [[source-github-stripe-js]].

The unreleased [[source-github-stripe-js#Payment Request shipping at d733afe|Stripe.js d733afe shipping change]] requires `status` in the lower-level Payment Request's `updateWith()`. Do not copy it into Express Checkout: on the ordinary Elements / Payment Intents path, `shippingaddresschange` and `shippingratechange` still use `resolve()` or `reject()` as documented above.

- Domain must be registered in Stripe in both test and live mode
- Reuses an existing Elements instance — compatible with Payment Element in the same group
- Dashboard activation alone does not guarantee display. Currency, payment method restrictions and intended use still affect availability. Methods that cannot be saved are excluded when setting up future payments.
- Supersedes the Payment Request Button Element — see migration table above
- Must serve over HTTPS in both development and production
- Match Elements options such as `captureMethod`, `setupFutureUsage` and `paymentMethodOptions` to the equivalent PaymentIntent parameters at both creation and confirmation. Mismatches can cause unexpected behavior or errors.

> [!warning] Contradiction
> The December 29 payment acceptance guide names the top-level Elements option `setupFutureUsage`. The same day’s migration examples use `setup_future_usage` on the client. Verify the client spelling against your SDK before use. The examples do not establish that both work. The PaymentIntent field on the server is `setup_future_usage` and must match the intended client value.

- [[raw/stripe-js-appendix-payment-item-object-2026-11-07]] — November 2026 raw reference — The PaymentItem object.

- [[raw/stripe-js-appendix-shipping-option-2026-11-07]] — November 2026 raw reference — The ShippingOption object.

## Key Players

- [[stripe]] — the sole provider of this element

## Sources

- [[source-stripe-express-checkout-element-migration#November 2026 · stripe-js/elements/payment-request-button]] — November 2026 Payment Request Button deprecation notice and Express Checkout replacement guides for Apple Pay, Google Pay, and Link.

- [[source-github-react-stripe-js]] - version-qualified React 7.0.0 Payment Request Button removal and retained Express Checkout wrapper
- [[source-stripe-express-checkout-element]] — April and November overview captures for built-in methods, qualified Firefox/webview matrix, custom buttons, styling, and dated availability events
- [[source-stripe-express-checkout-element-accept-payment]] — full integration guide: both API paths, customer detail collection, wallet events, testing, Connect
- [[source-stripe-express-checkout-element-migration]] — migration guide: Payment Request Button → ECE, before/after code, MPAN support
- [[source-github-stripe-js]] — package-qualified v9.14 beta Custom Payment Method button and dynamic availability-event typing

## December 2026 documentation

- [[source-stripe-js-elements-object-create-express-checkout-element#December 29, 2026 · Create the Express Checkout Element|Create the Express Checkout Element]] — December 29, 2026 Stripe.js reference for ordinary `elements.create('expressCheckout', options)`, including row overflow and billing address defaults.
- [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingaddresschange event|Shippingaddresschange event]] — December 29, 2026 Stripe.js reference for the ordinary Express Checkout Element’s `shippingaddresschange` callback and Apple Pay deferred payment request options.
- [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingratechange event|Shippingratechange event]] — December 29, 2026 Stripe.js event reference for handling Express Checkout Element shipping rate changes in ordinary Elements, including deferred Apple Pay requests in the resolve payload.
- [[source-stripe-express-checkout-element#December 29, 2026 · Update an Express Checkout Element|Update an Express Checkout Element]] — December 29, 2026 Stripe.js reference for updating an ordinary Express Checkout Element, including billing address defaults and button overflow settings.
- [[source-stripe-js-react-stripe-js-elements-express-checkout-element#December 29, 2026 · ExpressCheckoutElement|ExpressCheckoutElement]] — December 29, 2026 React Stripe.js reference for `ExpressCheckoutElement` inside `Elements`, covering button overflow, billing address defaults and the `onReady` payload.

- [[source-stripe-payments-checkout-express-checkout-element#December 29, 2026 · Accept a payment with the Express Checkout Element|Accept a payment with the Express Checkout Element]] — December 29, 2026 web integration guide for one-click payments with the Express Checkout Element and Checkout Sessions, covering Session method controls and confirmation in JavaScript and React.

- [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Accept a payment with the Express Checkout Element|Accept a payment with the Express Checkout Element]] — December 29, 2026 web guide to accepting Payment Intents with the Express Checkout Element, wallet billing precedence and regional testing rules.
- [[source-stripe-express-checkout-element-migration#December 29, 2026 · Migrate to the express checkout element|Migrate to the express checkout element]] — December 29, 2026 Payment Intents guide for migrating the Payment Request Button to Express Checkout in HTML + JS and React, including API prerequisites, saving card details and payment confirmation.

- [[source-stripe-payments-checkout-express-checkout-element-migration#December 29, 2026 · Migrate to the Express Checkout Element with Checkout Sessions|Migrate to the Express Checkout Element with Checkout Sessions]] — December 2026 Payment Request Button migration guide for Express Checkout with Checkout Sessions, covering the Charges-with-tokens prerequisite, server-created Sessions, eligible wallet buttons, confirmation and fulfillment webhooks.

- [[source-stripe-express-checkout-element#December 29, 2026 · Express Checkout Element|Express Checkout Element]] — December 2026 Express Checkout Element guide for checking wallet availability and using Link in eligible webviews where it can complete without a pop-up or the app supports Link pop-ups.
