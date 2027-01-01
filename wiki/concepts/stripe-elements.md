---
title: "Stripe Elements"
type: concept
category: technology
tags: [stripe, elements, payment-element, express-checkout, link, address-element, stripe-js, ui-components, appearance-api]
---

## Stripe Elements

Stripe's prebuilt UI component library for building custom checkout flows. Built on top of Stripe.js — tokenizes sensitive payment details within each Element without ever hitting your server. Works with both Checkout Sessions API and Payment Intents API.

- [[raw/stripe-js-appendix-supported-locales-2026-11-07]] — November 2026 raw reference — Supported locales.

## Documentation Overview: Seven Elements

This table preserves the documentation overview, not an exhaustive package export inventory. The version-qualified beta Link Signup addition is recorded below.

| Element | Purpose | API compatibility |
| --- | --- | --- |
| **Payment Element** | Accept 100+ payment methods including cards | Both APIs |
| **Express Checkout Element** | One-click wallet buttons: Link, Apple Pay, Google Pay, PayPal, Klarna, Amazon Pay | Both APIs |
| **Contact Details Element** (formerly Link Authentication) | Collect email with or without Link. Without Link there is no authentication. With Link, put Contact Details first. Returning customers authenticate there, then Address prefills shipping and Payment prefills the payment method. Payment handles new signups. See [[source-stripe-elements-link#December 29, 2026 · Contact Details Element\|December 29 guide]] and [[stripe-link-authentication-element]]. | Both APIs |
| **Address Element** | Collect billing/shipping + display Link saved addresses; 236 regional formats, autocomplete (26 countries) — see [[stripe-address-element]] | Both APIs |
| **Payment Method Messaging Element** | Show BNPL options (Affirm/Afterpay/Klarna); no clientSecret needed; works on product/cart/payment pages — see [[stripe-payment-method-messaging-element]] | Both APIs |
| **Currency Selector Element** | Local currency choice with Adaptive Pricing; Stripe says to render it when using Adaptive Pricing with Elements, while merchants separately handle applicable price-localization laws — see [[stripe-currency-selector-element]] | Checkout Sessions only |
| **Tax ID Element** | Collect business tax IDs for invoices/VAT refunds; 100+ countries, auto/always visibility, beta — see [[stripe-tax-id-element]] | Both APIs |

- [[source-stripe-payment-element#September 2025 Clover Stripe.js deprecated Element removal|September 2025 Clover Stripe.js deprecated Element removal]] — The September 30, 2025 Clover Stripe.js note removes four legacy bank Elements and two messaging Elements and identifies their separate replacement components.

- [[raw/stripe-js-element-other-element-2026-11-07]] — November 2026 raw reference — Other Elements.

## Compatible APIs

Elements works with two Stripe payment APIs:

| | Checkout Sessions API | Payment Intents API |
| --- | --- | --- |
| Recommendation | ✓ **Recommended for most** | Only for deep custom flows |
| Customer | Built-in | Build yourself |
| Shipping | Built-in | Build yourself |
| Taxes | Built-in (`automatic_tax`) | Build yourself (Tax API) |
| Discounts/coupons | Built-in | Build yourself |
| Payment | Built-in | Core feature |
| Adaptive Pricing | ✓ Available | ✗ Not available |
| Effort | Low coding | Most coding |

> **Mental model** (from Stripe diagram): Checkout Sessions API has 5 branches (Customer → Shipping → Taxes → Discounts → Payment). Payment Intents API has 1 branch (Payment only, dashed line).

- [[raw/stripe-js-custom-checkout-custom-checkout-elements-2026-11-07]] — November 2026 raw reference — Use Elements with the Checkout Sessions API.

## Key Features

- **100+ payment methods**: cards, wallets (Apple Pay, Google Pay), bank transfers, BNPL, and more
- **Link**: auto-fills returning customers' payment and shipping details
- **Saved payment methods**: built-in save/reuse/manage flow
- **Compliance**: globally compliant; Stripe handles mandates and consent notices automatically
- **Localization**: forms auto-localize; Stripe maintains each payment method's requirements
- **Appearance API.** For Payment Intents, customize supported Elements with themes, variables and supported component rules. Each Element keeps its layout. Individual payment method Elements such as `CardElement` use `Style` instead. See the [[source-stripe-elements-appearance-api#December 29, 2026 · Elements Appearance API|Appearance API guide]] for supported selectors and properties.
- **Address collection**: full or partial billing/shipping addresses with any payment method
- **CVC recollection + card brand control**: additional security features

- [[raw/stripe-js-appendix-css-font-source-object-2026-11-07]] — November 2026 raw reference — The CssFontSource object.

- [[raw/stripe-js-appendix-custom-font-source-object-2026-11-07]] — November 2026 raw reference — The CustomFontSource object.

- [[raw/stripe-js-custom-checkout-change-appearance-2026-11-07]] — November 2026 raw reference — Change the visual customization of Elements using the Appearance API.

- [[raw/stripe-js-custom-checkout-load-fonts-2026-11-07]] — November 2026 raw reference — Load additional custom fonts into Elements.

- [[raw/stripe-js-element-the-element-container-2026-11-07]] — November 2026 raw reference — Style the Element container.

## React Integration Patterns

### With Checkout Sessions API (Recommended)

```jsx
// Package: @stripe/react-stripe-js/checkout
import { CheckoutElementsProvider, PaymentElement, useCheckoutElements } from "@stripe/react-stripe-js/checkout";
// In the success state, render checkoutState.checkout.total.total.amount.
// Alternatively read total.total.minorUnitsAmount, currency and minorUnitsAmountDivisor
// and display the resulting total. Otherwise confirmation throws.
// Confirm only after display and customer submission with checkoutState.checkout.confirm().
```

### With Payment Intents API

```jsx
// Package: @stripe/react-stripe-js
import { Elements, PaymentElement, useStripe, useElements } from "@stripe/react-stripe-js";
// confirm: stripe.confirmPayment({ elements, confirmParams: { return_url } })
```

- [[raw/stripe-changelog-clover-2025-09-30-stripe-js-developer-assistant-2026-11-07]] — 2025-09-30.clover Stripe.js release. Dated sandbox Elements with Intents testing assistant.

## Stripe.js Loader Boundary

The `@stripe/stripe-js` npm package is a loader and TypeScript declaration package, not a bundled copy of the Stripe.js runtime. The retained history starts at `@stripe/stripe-js@8.11.0`, includes the transition to `@stripe/stripe-js@9.12.1` and the deltas through `9.16.0`, and continues through `10.5.1`:

- Stripe.js must load from `https://js.stripe.com`; the runtime cannot be bundled or self-hosted.
- The v8 package targets `clover`; v9 targets `dahlia`. Package versions pin declaration trains but do not prove runtime feature availability.
- Importing `@stripe/stripe-js` schedules script loading as a side effect. Importing `@stripe/stripe-js/pure` defers loading until `loadStripe()` is called.
- `loadStripe()` resolves to `null` in a server environment, caches a browser load attempt, and clears the cached promise after a load failure so a later call can retry.
- Only the pure entrypoint exposes `loadStripe.setLoadParameters({advancedFraudSignals})`, and parameters cannot change after the first `loadStripe()` call.
- In v9, `elements.update()` returns `Promise<void>`. Contact Details and beta Terms Element entrypoints are added, Payment Element can emit `availablepaymentmethodschange`, and Tax ID Element can expose verification status.
- In v9.13.0, `paymentElement.update()` is limited to `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `layout`, and `applePay`. The `wallets` creation option is excluded from the typed update surface, so wallet visibility must be set when creating the Element.
- In v9.14.0, `walletOptions` can require wallet-provided email and phone values at Payment Element creation and can be changed through `paymentElement.update()`. This is separate from the creation-only `wallets` visibility option.
- In v9.15.0, the Elements `Appearance.variables` contract adds `buttonBoxShadow?: string`. This establishes a typed styling variable, not independent proof that every Stripe-hosted runtime or account already supports it.

- In v9.16.0, beta `linkSignup` creation and lookup accept default email/name/phone. The Element declares lifecycle/loading events but no `change`, `update`, or `getValue`. It is distinct from Link Authentication; see [[stripe-link]]. `StripeElementType` and `StripeElement` expand, so exhaustive consumer handling may need adjustment. This package does not establish matching React exports or beta eligibility.

- [[source-stripe-api-changelog#March 2026 Dahlia Stripe.js Elements update completion|March 2026 Dahlia Stripe.js Elements update completion]] — The March 25, 2026 hosted Stripe.js changelog documents all-rendered completion for `elements.update()` and continued support for `update-end`.

- [[source-stripe-js|Stripe.js browser reference]] — Hosted initialization, Intent-backed and deferred Elements, group updates and browser compatibility.

- [[source-stripe-js-appendix-update-details|Stripe.js UpdateDetails appendix]] describes the lower-level PaymentRequest shipping callback fields in the dated browser reference.

- [[raw/stripe-js-appendix-cookies-2026-11-07]] — November 2026 raw reference — Cookies.

- [[raw/stripe-js-appendix-cross-origin-isolation-2026-11-07]] — November 2026 raw reference — Cross-Origin Isolation.

- [[raw/stripe-js-appendix-supported-browsers-2026-11-07]] — November 2026 raw reference — Supported browsers.

- [[source-stripe-js-elements-object|Stripe.js Elements object]] documents ordinary browser group creation, deferred inputs, group update completion, Intent refresh, and submission.

- The [[source-stripe-js#November 2026 Elements group update|November 2026 group update reference]] covers hosted Dahlia completion and the ordinary Elements group options and their limits.

- [[raw/stripe-js-initializing-2026-11-07]] — November 2026 raw reference — Initializing Stripe.js.

### Stripe.js 10.0.0 Endive baseline

`@stripe/stripe-js@10.0.0` targets `endive`, retaining the standard/pure entrypoints, server-side null result and hosted-runtime boundary. It removes Payment Request Button creation/lookup/types and the `paymentMethodTypes` / `payment_method_types` fields from mode-based Elements creation and group updates. `allowedPaymentMethodTypes`, `excludedPaymentMethodTypes` and payment-method configuration remain; those controls are not automatic semantic replacements for the removed explicit-method options. This removal does not apply to server Intent parameters or Payment Method Messaging's separate `paymentMethodTypes` option. The lower-level `stripe.paymentRequest()` API remains declared. See [[source-github-stripe-js]] and [[stripe-express-checkout-element]].

The 10.0.0 loader adds one automatic script-load retry, not a payment-confirmation retry. Its shared `stripePromise` is no longer assigned the in-flight load, so do not transfer the v8/v9 shared-load guarantee to v10.0.0, especially `/pure` and cross-entrypoint callers. The standard entrypoint has its own separate cache. This is static source evidence, not a reproduced browser failure.

> [!warning] Contradiction
> In 10.0.0, the loader and `ReleaseTrain` type target Endive, but the README still omits v10 from its version table and shows a manual Dahlia script URL. Existing recognized scripts are reused; the test-key mismatch warning does not force replacement. Use exact-version code evidence rather than copying that stale snippet. See [[source-github-stripe-js]].

### Stripe.js 10.1.0 loader fix and appearance additions

`@stripe/stripe-js@10.1.0` restores the shared in-flight constructor-load cache, including its single automatic retry. Concurrent calls share that load; the cache clears after final failure so a later call can try again. Each `loadStripe()` call still initializes its own Stripe instance with its own arguments. This fixes the 10.0.0 shared-cache limitation above, not payment-operation retry or a guarantee of network recovery.

`Appearance.variables` adds three optional strings: `accordionItemTriggerColor`, `accordionItemTriggerSelectedColor` and `accordionItemTriggerHoverColor`. These configure accordion trigger colors, separate from the existing label variables. The package remains on Endive; no new React component is established by this repository.

> [!warning] Contradiction
> The 10.1.0 README now correctly maps v10 to Endive, but its manual script example still points to Dahlia. The recognized-existing-script behavior and warning-only test-key mismatch remain. The table correction does not fix that snippet. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

See [[source-github-stripe-js]] for package-qualified v8, v9 and v10 implementation evidence.

### Stripe.js 10.5.1 Elements update results

For an ordinary Elements group, `@stripe/stripe-js@10.5.0` typed `elements.update(options)` as `Promise<void>`. In `10.5.1` it returns `Promise<StripeElementsUpdateResult>`. For handled API and session-validation failures, inspect `result.error` in Stripe.js `dahlia` and later. Success resolves to `{}`. The `update-end` event also exposes `event.error`, including in earlier versions where the method returns `undefined`. Invalid options can throw synchronously, and unexpected asynchronous failures can reject the Promise. After a failure, Elements remain mounted and some options may have changed. Verify the displayed amount before accepting payment. See [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling#December 29, 2026 · Adds error results to Elements updates|Elements update error handling]].

The optional error is a `StripeError`, not an Intent status. The separate `elements.fetchUpdates()` refreshes an associated Intent and has its own error shape. Neither operation confirms a payment. The change does not apply to `paymentElement.update()` or Checkout Sessions SDK actions. For the typed wrapper migration, see [[source-github-stripe-js#Elements update migration in 10.5.1|Stripe.js 10.5.1]] and [[changelog-github-stripe-js]].

### Payment Request shipping at d733afe (unreleased)

For `stripe.paymentRequest()`, the unreleased declarations now require `status` in `event.updateWith(...)` for both `shippingaddresschange` and `shippingoptionchange`. In `10.5.1` the field was optional. Report `'success'` to accept a change or `'fail'` to refuse it. Reserve `'invalid_shipping_address'` for the address event. The status describes a shipping decision, not a payment result.

This does not change `elements.update()`, the separate `paymentRequest.update()` or [[stripe-express-checkout-element]] events. See [[source-github-stripe-js#Payment Request shipping at d733afe|the typed migration]] and [[source-stripe-js-appendix-update-details|the browser status rules]].

## Card Element (Legacy)

> **Card Element is legacy** — maintenance only, no new features. Stripe strongly recommends migrating to Payment Element. Same integration effort; adds wallets, bank debits, BNPL, 100+ local PMs. See [[source-stripe-payment-element-vs-card-element]] for full comparison.

- [[raw/stripe-js-appendix-style-2026-11-07]] — November 2026 raw reference — The Style object.

- [[source-stripe-js-appendix-update-details]] — November 2026 Stripe guide — The UpdateDetails object.

- [[raw/stripe-js-element-postal-code-formatting-2026-11-07]] — November 2026 raw reference — Postal code formatting.

## HTML Vanilla Confirm Pattern (Checkout Sessions)

For non-React integrations with `ui_mode: 'elements'`, load the actions and keep the displayed total in sync with the Session. Before confirming a Checkout Session, read and display `total.total.amount` or use all three values `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` to display the total. Otherwise confirmation throws an error. The example assumes a successful load and an existing total display. See [[source-stripe-js#December 29, 2026 · Stripe.js reference|Stripe.js Checkout confirmation]].

```js
const checkout = stripe.initCheckoutElementsSdk({ clientSecret: promise });
const paymentElement = checkout.createPaymentElement();
paymentElement.mount("#payment-element");

// Confirm payment:
const loadActionsResult = await checkout.loadActions();
const actions = loadActionsResult.actions;
document.querySelector("#order-total").textContent = actions.getSession().total.total.amount;

// Call from the submit handler after displaying the current total.
async function confirmCheckout() {
  return actions.confirm();
}
```

## Best Practices Highlights

- **Accordion layout** is recommended for more than four payment methods.
- **Address Element billing mode**: hides billing fields within Payment Element — prevents duplicate entry
- **No iframe nesting**: Payment Element is already an iframe; nesting breaks redirect-based methods
- **Dynamic payment methods** → enables **payment method rules** (custom criteria)
- Always send **metadata** for Dashboard searchability

- [[source-stripe-web-elements-overview#September 2025 Clover Stripe.js Intent state validation|September 2025 Clover Stripe.js Intent state validation]] — From the September 30, 2025 Clover API version, initializing Elements validates the Intent state behind a reused client secret.

## Payment Element — Details

- **Layout.** Use `'auto'` to let Stripe select the layout, or choose `'tabs'` or `'accordion'`. Only accordion supports the `radios` setting. See [[source-stripe-js-elements-object-create-payment-element#December 29, 2026 · Create the Payment Element|December 29 guide]].
- **Appearance API**: themes (`stripe`, `night`, `flat`, `none`) + CSS variables; `@stripe/stripe-js@9.15.0` adds the typed `buttonBoxShadow` variable
- **Creation options**: `layout`, `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `wallets`, `walletOptions`, and `applePay` in the retained v9.14 contract
- **Payment method customization (November 7, 2026 guide)**: The Payment Element auto-hides ineligible methods, lets `paymentMethodOrder` prioritize available types and `layout.visibleAccordionItemsCount` control accordion display, and accepts `disallowedCardBrands` / `disallowedCardFundingTypes` at **Elements-group initialization**. Card entry is checked in the browser, not enforced as server policy; use a separately configured Radar rule or server confirmation with a ConfirmationToken for that policy. Funding can be unknown/unavailable. Apple Pay prepaid and Google Pay debit filtering have stated limits; Elements with Checkout Sessions separately enforces blocked funding types at confirmation. See [[source-stripe-payment-element-customize-payment-methods]].
- **Post-creation update boundary in `@stripe/stripe-js@9.14.0`**: `defaultValues`, `business`, `paymentMethodOrder`, `fields`, `readOnly`, `terms`, `layout`, `applePay`, and `walletOptions` are accepted by the typed `update()` call; `wallets` remains creation-only
- **Layout update boundary in `@stripe/stripe-js@10.2.0`**: set `layout.defaultCollapsed` and `layout.paymentMethodLogoPosition` at creation. They remain in `LayoutObject`, but the narrower typed `update()` layout omits them. Other accordion layout controls remain available to `update()`. See [[source-github-stripe-js]].
- **Beta field state event in `@stripe/stripe-js@10.3.0`**: `fieldchange` reports `fieldId`, transition type, payment-method type and state flags. Read validation errors from `event.state.error`, not `event.error`. It reports state, not the raw field value or payment success. See [[source-github-stripe-js]].
- **Billing name in `@stripe/stripe-js@10.4.0`**: the Payment Element `change` payload adds `event.value.billingDetails?.name`. The optional name is distinct from the Checkout Form payment value and the existing saved PaymentMethod data. See [[source-github-stripe-js]].
- **Combining** — To use saved Link details, place Contact Details before Address and Payment. Once returning customers authenticate, Address and Payment prefill the respective saved details. [[source-stripe-elements-link#December 29, 2026 · Contact Details Element|See the December 29 integration sequence]]. When combined with Express Checkout, wallets only appear in Express Checkout
- **Link legal agreement**: cannot be removed (compliance requirement)
- **17 auto-handled error codes**: card_declined, insufficient_funds, expired_card, etc.

- [[source-stripe-payment-element#March 2026 Dahlia Stripe.js Payment Element radio values|March 2026 Dahlia Stripe.js Payment Element radio values]] — The March 25, 2026 Dahlia Stripe.js release requires enum values for Payment Element `options.layout.radios`.

The [[source-stripe-js-elements-object-create-payment-element|ordinary Stripe.js Payment Element factory reference]] maps billing-field collection and wallet contact to the exact browser options.

- [[raw/stripe-js-element-2026-11-07]] — November 2026 raw reference — The Element.

- [[raw/stripe-js-elements-object-get-payment-element-2026-11-07]] — November 2026 raw reference — Get a Payment Element.

- [[raw/stripe-js-elements-object-update-payment-element-2026-11-07]] — November 2026 browser reference — Payment Element shallow option merge and separate Intent refresh.

## React Stripe.js API

**Install**: `npm install --save @stripe/react-stripe-js @stripe/stripe-js`

**Two integration paths**:

- [[source-stripe-js-react-stripe-js]] — November 2026 React browser reference for provider-specific hooks, the ordinary Elements context, component options and callback qualifications.

- [[raw/stripe-js-react-stripe-js-elements-elements-consumer-2026-11-07]] — November 2026 ordinary React Elements raw reference — elements consumer.

### Checkout Sessions path (from `@stripe/react-stripe-js/checkout`)

- `CheckoutElementsProvider` → wraps app; `clientSecret` from Checkout Session; `stripe` prop immutable
- `useCheckoutElements()` returns loading, error or success. After handling loading and error, use the success state’s `checkout` object. Before confirming a Checkout Session, read and display `total.total.amount` or use all three values `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` to display the total. Otherwise confirmation throws an error. Call `checkout.confirm()` only after displaying the current total. See [[source-stripe-js-react-stripe-js#December 29, 2026 · React Stripe.js reference|React Checkout confirmation]] and [[source-stripe-react-stripejs]].
- `useCheckout()` has been deprecated since v6.3.0; its historical planned v7 removal did not occur in the retained 7.0.0 source. Prefer the provider-specific hook; see the contradiction below.
- `CheckoutFormProvider` + `useCheckoutForm()` expose the narrower Checkout Form SDK, while `CheckoutElementsProvider` + `useCheckoutElements()` expose the Elements SDK.
- Checkout exports include Billing Address, Shipping Address, Currency Selector, Payment, Express Checkout, Tax ID, Contact Details, Checkout Form, and beta-gated Terms components

> [!warning] Contradiction
> The React props still describe Checkout Form as beta, but the [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|unreleased demo]] no longer passes a beta flag. The [[stripe-checkout#React Checkout Form demo at 9bc4341 (unreleased)|compact layout still requires access]].

- [[raw/stripe-js-custom-checkout-element-events-on-blur-2026-11-07]] — November 2026 raw reference — Blur event.

- [[raw/stripe-js-custom-checkout-element-events-on-ready-2026-11-07]] — November 2026 raw reference — Ready event.

- [[raw/stripe-js-react-stripe-js-checkout-2026-11-07]] — November 2026 React Checkout Elements raw reference — js react stripe js checkout.

- [[raw/stripe-js-react-stripe-js-checkout-apply-promotion-code-2026-11-07]] — November 2026 React Checkout Elements raw reference — apply promotion code.

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — billing address element.

- [[raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-11-07]] — November 2026 React Checkout Elements raw reference — checkout provider.

- [[raw/stripe-js-react-stripe-js-checkout-confirm-2026-11-07]] — November 2026 React Checkout Elements raw reference — confirm.

- [[raw/stripe-js-react-stripe-js-checkout-contact-details-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — contact details element.

- [[raw/stripe-js-react-stripe-js-checkout-currency-selector-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — currency selector element.

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — express checkout element.

- [[raw/stripe-js-react-stripe-js-checkout-payment-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — payment element.

- [[raw/stripe-js-react-stripe-js-checkout-remove-promotion-code-2026-11-07]] — November 2026 React Checkout Elements raw reference — remove promotion code.

- [[raw/stripe-js-react-stripe-js-checkout-run-server-update-2026-11-07]] — November 2026 React Checkout Elements raw reference — run server update.

- [[raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — shipping address element.

- [[raw/stripe-js-react-stripe-js-checkout-tax-id-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — tax id element.

- [[raw/stripe-js-react-stripe-js-checkout-update-billing-address-2026-11-07]] — November 2026 React Checkout Elements raw reference — update billing address.

- [[raw/stripe-js-react-stripe-js-checkout-update-business-name-2026-11-07]] — November 2026 React Checkout Elements raw reference — update business name.

- [[raw/stripe-js-react-stripe-js-checkout-update-email-2026-11-07]] — November 2026 React Checkout Elements raw reference — update email.

- [[raw/stripe-js-react-stripe-js-checkout-update-individual-name-2026-11-07]] — November 2026 React Checkout Elements raw reference — update individual name.

- [[raw/stripe-js-react-stripe-js-checkout-update-line-item-quantity-2026-11-07]] — November 2026 React Checkout Elements raw reference — update line item quantity.

- [[raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-11-07]] — November 2026 React Checkout Elements raw reference — update phone number.

- [[raw/stripe-js-react-stripe-js-checkout-update-shipping-address-2026-11-07]] — November 2026 React Checkout Elements raw reference — update shipping address.

- [[raw/stripe-js-react-stripe-js-checkout-update-shipping-option-2026-11-07]] — November 2026 React Checkout Elements raw reference — update shipping option.

- [[raw/stripe-js-react-stripe-js-checkout-update-tax-id-info-2026-11-07]] — November 2026 React Checkout Elements raw reference — update tax id info.

- [[raw/stripe-js-react-stripe-js-checkout-use-checkout-2026-11-07]] — November 2026 React Checkout Elements raw reference — use checkout.

- [[raw/stripe-js-react-stripe-js-checkout-use-checkout-elements-2026-11-07]] — November 2026 React Checkout Elements raw reference — use checkout elements.

- [[raw/stripe-js-react-stripe-js-checkout-validate-elements-2026-11-07]] — November 2026 React Checkout Elements raw reference — validate elements.

### Advanced path (from `@stripe/react-stripe-js`)

- `<Elements stripe={stripePromise} options={{ clientSecret }}>` → wraps app; `clientSecret` and `fonts` are immutable, while other changed options are forwarded to `elements.update()`
- `useStripe()` returns the Stripe object when ready. The [[source-stripe-js-react-stripe-js-elements-elements-provider#December 29, 2026 · Elements|React Elements provider]] accepts a Stripe object, `null` or a promise resolving to either. Children render immediately. Both hooks return `null` until the Stripe object and Elements instance are ready. Check both results before using them.
- `useElements()` returns the Elements instance when ready. Use `elements.getElement(PaymentElement)` for imperative focus. The same immediate rendering and nullable hook results apply to [[source-stripe-js-react-stripe-js-elements-elements-provider-without-intent#December 29, 2026 · Elements without an intent|React Elements without an Intent]].
- `ElementsConsumer` → for class components; render props pattern `({ stripe, elements }) => ...`
- Root exports include Address, Express Checkout, Link Authentication, Payment, Payment Method Messaging, Tax ID, five Issuing display/copy components, and beta-gated Terms components
- The retained `@stripe/react-stripe-js@7.0.0` root exports separately bind `ContactDetailsElement` to `contactDetails` and `LinkAuthenticationElement` to `linkAuthentication`. See [[source-github-react-stripe-js]].

- [[raw/stripe-js-react-stripe-js-elements-2026-11-07]] — November 2026 ordinary React Elements raw reference — js react stripe js elements.

- [[raw/stripe-js-react-stripe-js-elements-address-element-2026-11-07]] — November 2026 ordinary React AddressElement raw reference. Keep ordinary field options separate from Checkout billing and shipping components.

- [[raw/stripe-js-react-stripe-js-elements-contact-details-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — contact details element.

- [[raw/stripe-js-react-stripe-js-elements-elements-consumer-2026-11-07]] — November 2026 ordinary React Elements raw reference — elements consumer.

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-2026-11-07]] — November 2026 ordinary React Elements raw reference — elements provider.

- [[raw/stripe-js-react-stripe-js-elements-elements-provider-without-intent-2026-11-07]] — November 2026 ordinary React Elements raw reference — elements provider without intent.

- [[raw/stripe-js-react-stripe-js-elements-express-checkout-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — express checkout element.

- [[raw/stripe-js-react-stripe-js-elements-other-2026-11-07]] — November 2026 ordinary React Elements raw reference — other.

- [[raw/stripe-js-react-stripe-js-elements-other-au-bank-account-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other au bank account element.

- [[raw/stripe-js-react-stripe-js-elements-other-card-cvc-element-2026-11-07]] — November 2026 ordinary React CardCvcElement raw reference. Archived introductory wording discrepancy; see the separate CardExpiryElement entry.

- [[raw/stripe-js-react-stripe-js-elements-other-card-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other card element.

- [[raw/stripe-js-react-stripe-js-elements-other-card-expiry-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other card expiry element.

- [[raw/stripe-js-react-stripe-js-elements-other-card-number-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other card number element.

- [[raw/stripe-js-react-stripe-js-elements-other-iban-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other iban element.

- [[raw/stripe-js-react-stripe-js-elements-other-payment-method-messaging-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other payment method messaging element.

- [[raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-11-07]] — November 2026 historical React PaymentRequestButtonElement raw reference. Deprecated wrapper props; see the separately dated Endive and React 7 migration references.

- [[raw/stripe-js-react-stripe-js-elements-payment-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — payment element.

- [[raw/stripe-js-react-stripe-js-elements-tax-id-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — tax id element.

- [[raw/stripe-js-react-stripe-js-elements-use-elements-2026-11-07]] — November 2026 ordinary React Elements raw reference — use elements.

- [[raw/stripe-js-react-stripe-js-elements-use-stripe-2026-11-07]] — November 2026 ordinary React Elements raw reference — use stripe.

### Retained React package baseline

`@stripe/react-stripe-js@8.0.1` keeps the `8.0.0` exports and peers: Stripe.js `>=10.3.0 <11.0.0` and React and React DOM `>=16.8.0 <20.0.0`. Meeting the minimum does not provide every later Stripe.js option. See [[source-github-react-stripe-js#Checkout Form compatibility in 8.0.1|the Checkout Form example]].

`@stripe/react-stripe-js@7.1.0` adds the beta `onFieldChange` prop to both the root and `/checkout` Payment Element wrappers. The shared factory subscribes to Stripe.js `fieldchange` and detaches on cleanup. The payload is Stripe.js field state, not raw field values or payment outcome. The wrapper requires `@stripe/stripe-js >=10.3.0 <11.0.0`; React and React DOM peers are unchanged. See [[source-github-react-stripe-js]].

The additive full baseline `@stripe/react-stripe-js@7.0.0` requires `@stripe/stripe-js >=10.0.0 <11.0.0`, while React and React DOM peers remain `>=16.8.0 <20.0.0`. React 19.1 and its types are development dependencies, not a React-19-only consumer requirement. The root `PaymentRequestButtonElement`, its props/component types and React `getElement` overload are removed, along with both demo/story pairs. `ExpressCheckoutElement` remains, but migration requires its own initialization, events and confirmation flow, not just a component rename. Older v6 evidence remains valid for that version. See [[source-github-react-stripe-js]], [[changelog-github-react-stripe-js]] and [[stripe-express-checkout-element]].

The v7 standard `Elements` provider adds a ref guard around context-population calls to `stripe.elements(options)` for React 19 StrictMode; cleanup resets the ref. This is not a global exactly-once guarantee, a change to the existing synchronous state initializer, or permission to replace an established Stripe prop. Provider-specific Checkout hooks now compute their memoized result before checking the successful state's SDK kind; wrong-provider calls still throw.

> [!warning] Contradiction
> The retained 7.0.0 `useCheckout()` JSDoc still promises removal in 7.0.0, but the implementation and `/checkout` export remain present. Earlier removal guidance describes an unfulfilled plan, not an observed API removal. Use `useCheckoutElements()` or `useCheckoutForm()` for accurate provider-specific typing. See [[source-github-react-stripe-js]] and [[stripe-checkout]].

The `@stripe/react-stripe-js@6.11.0` delta separates Checkout SDK context from session state and memoizes checkout hook results. Session-only changes no longer propagate through the SDK-only context, while checkout hooks still refresh with session state. Identical option references now bypass recursive comparison; use immutable option updates. Peer ranges and entrypoints remain unchanged. See [[source-github-react-stripe-js]].

The approved `@stripe/react-stripe-js@6.10.0` delta adds beta `LinkSignupElement` exports to the root and `/checkout` entrypoints and raises the Stripe JS peer floor to `>=9.16.0 <10.0.0`. Use standard `Elements` for the root integration or `CheckoutElementsProvider` for the Checkout integration, not `CheckoutFormProvider`. Props expose readiness, focus/blur, escape and loading callbacks, but no typed `onChange`. `onReady` receives the underlying Element. Existing lifecycle code skips option updates when the Element has no `update` method; a changed options prop does not recreate it. This is separately collected React binding evidence, not proof of beta eligibility or hosted signup behavior. See [[source-github-react-stripe-js]] and [[stripe-link]].

The approved `@stripe/react-stripe-js@6.9.0` delta raises the Stripe JS peer minimum to `>=9.10.0 <10.0.0`; React and React DOM remain `>=16.8.0 <20.0.0`. Its retained component/provider implementation is unchanged from 6.8.2. Consumers resolving Stripe JS 9.5.x through 9.9.x must update that dependency to satisfy the new contract. The 6.8.0 requirements below remain historical. See [[changelog-github-react-stripe-js]].

The cumulative repository baseline is `@stripe/react-stripe-js@6.8.0` at exact commit `a742a10`. It requires React and React DOM `>=16.8.0 <20.0.0` and `@stripe/stripe-js >=9.5.0 <10.0.0`. The root and `/checkout` entrypoints publish separate CommonJS, ESM, and declaration targets.

Provider behavior is intentionally strict:

- the `stripe` prop can start as `null` for server rendering, but cannot be replaced after initialization;
- standard `Elements` treats `clientSecret` and `fonts` as immutable while forwarding other changed options through `elements.update()`;
- Checkout providers initialize their SDK once, publish loading/success/error state, and apply later appearance or font changes through the SDK;
- an app cannot nest standard `Elements` and a Checkout provider around the same consumer; and
- Element wrappers attach and detach event callbacks, mount once, and destroy the underlying Element during cleanup.

The v6.8.0 release note adds `TermsElement`. Both the root and `/checkout` implementations explicitly require beta access, so the export proves a typed integration surface, not account eligibility or general availability. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

**PCI compliance**: always load Stripe.js from js.stripe.com — never bundle or self-host.

## Sources

- [[source-stripe-sdks-stripejs-testing-assistant]] — November 7, 2026 Stripe.js testing assistant guide covering sandbox Elements debugging, inspector limits, Appearance editing and opt-out settings.

- [[source-stripe-payment-element-vs-card-element#November 2026 · payments/payment-card-element-comparison]] — November 7, 2026 comparison of Payment Element and legacy Card Element capabilities, integration complexity and migration guidance.

> [!warning] Contradiction
> The earlier summary claimed equal support for future usage and subscriptions. The comparison listed enhanced Payment Element options for both flows without detailing them. See [[source-stripe-payment-element-vs-card-element#November 2026 · payments/payment-card-element-comparison]].

- [[source-stripe-payment-element#November 2026 · payments/payment-element]] — November 7, 2026 web Payment Element guide covering Checkout initialization and confirmation in React and HTML, payment method activation, localized decline messages and migration choices.

> [!warning] Contradiction
> The earlier source described all eight options, but the November 7, 2026 guide explicitly identified its eight-option list as incomplete. See [[source-stripe-payment-element#November 2026 · payments/payment-element]].

- [[source-stripe-payment-element-best-practices#November 2026 · payments/payment-element/best-practices]] — November 7, 2026 Payment Element best practices guide covering web checkout integration, payment collection timing, method display testing and complementary Elements.

> [!warning] Contradiction
> Both captures listed eight integration checks and recommended accordion for more than four payment methods, despite the earlier summary’s seven checks and four-or-more threshold. For physical goods with shipping address collection and prefilling, November recommended Contact Details where April named Link Authentication. Neither capture established a rename or removal. See [[source-stripe-payment-element-best-practices#November 2026 · payments/payment-element/best-practices]].

- [[source-stripe-payment-element-billing-details#November 2026 · payments/payment-element/control-billing-details-collection]] — November 7, 2026 Payment Element guide to billing name overrides, minimum address collection and supplying hidden fields at confirmation.

> [!warning] Contradiction
> The earlier three-mode summary omitted the billing-name option `always` and overstated the scope of `if_required`, which the November guide limited to billing address fields. See [[source-stripe-payment-element-billing-details#November 2026 · payments/payment-element/control-billing-details-collection]].

- [[source-stripe-payment-element-migration#November 2026 · payments/payment-element/migration-ct]] — November 7, 2026 web Payment Element migration guide covering server-side PaymentIntent confirmation with ConfirmationTokens, parameter precedence and conditional payment method settings.

- [[source-stripe-web-elements-overview#November 2026 · payments/elements]] — November 7, 2026 web Elements overview covering Payment Element API choices and client-side Checkout initialization and confirmation in React and HTML.

> [!warning] Contradiction
> The earlier source describes seven Elements as exhaustive, but the November guide points to additional Elements. April lists Link Authentication and November lists Contact Details without establishing a rename, replacement or removal. See [[source-stripe-web-elements-overview#November 2026 · payments/elements]].

- [[source-stripe-payments-elements-build-a-payment-page]] — November 7, 2026 web guide to mounting Express Checkout, Address and Payment Elements on one Checkout Session and handling wallet or form confirmation.

- [[source-stripe-localization]] — Related guide from November 7, 2026 on self-localizing bank account onboarding labels through supported APIs, distinct from automatic Elements form localization.

> [!warning] Contradiction
> The API and XLIFF examples use different identifiers for the account number label. Their exact mapping remains unresolved. The guide does not specify how to resubmit a translation file version. The linked preview reference and XLIFF download were not independently verified. See [[source-stripe-localization]].


> [!warning] Contradiction
> Preserve the April 21, 2026 notes as historical evidence. Their claims of shared custom payment method and multi-step flow support conflict with the November 7, 2026 Elements matrix. The integration comparison alone does not establish whether a PaymentIntent or SetupIntent accepts the `custom` type. Consult the separate Custom Payment Methods guide and Payment Methods API reference for their respective scopes. See [[source-stripe-elements-advanced-payments]].

- [[source-stripe-payments-card-element]] — November 7, 2026 deprecated Card Element quickstart covering web and mobile PaymentIntent confirmation, Connect account matching, live-mode receipts and off-session card reuse.
- [[source-stripe-checkout-sessions-vs-payment-intents]] — November 7, 2026 Elements comparison of Checkout Sessions and Payment Intents covering API selection, checkout ownership, client confirmation, expiration and webhook scope.


- [[source-stripe-web-elements-overview]] — Elements overview: 7 elements, API comparison table + diagram, features
- [[source-stripe-checkout-elements-quickstart]] — Checkout Elements quickstart (Checkout Sessions + Elements)
- [[source-stripe-checkout-elements-beta-changelog]] — dated beta-to-Basil-to-Clover migration history; the November 2026 capture excludes Clover or later integrations
- [[source-stripe-payment-intents-quickstart]] — Payment Intents quickstart (Payment Intents + Elements)
- [[source-stripe-react-stripejs]] — React Stripe.js reference: CheckoutElementsProvider, useCheckoutElements, Elements provider, useStripe/useElements, ElementsConsumer
- [[source-github-react-stripe-js]] — cumulative React Stripe.js repository history: legacy v6.3.0 context plus package-qualified `@stripe/react-stripe-js@6.8.0`
- [[changelog-github-react-stripe-js]] — package-qualified React Stripe.js release ledger
- [[source-github-stripe-js]] — package-qualified `@stripe/stripe-js@8.11.0` through `9.16.0` loader, runtime boundary, public type surface, and Elements history
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents feature matrix
- [[source-stripe-payment-element]] — Payment Element reference: layout, Appearance API, 8 options, combining elements, 17 error codes
- [[source-stripe-payment-element-customize-payment-methods]] — April 21 and November 7, 2026 guides: enabled methods, ordering, card filters, browser/server enforcement boundary and accordion count
- [[source-stripe-payment-element-best-practices]] — Best practices: LLM instruction, HTML confirm pattern, 7-item checklist, 5-item features checklist
- [[source-stripe-payment-element-vs-card-element]] — Payment Element vs Card Element: 7 comparison tables, Card Element is legacy, migration guide
- [[source-stripe-payment-element-migration]] — Migration guide: CardElement → PaymentElement (PaymentIntent + SetupIntent paths), 11 Elements options, elements.submit() pattern
- [[source-stripe-payment-element-migration-ewcs]] — Migration to Checkout Sessions (recommended): one-time + future payment paths, email collection, save PM, 12 session options

- [[raw/stripe-elements-appearance-api-2026-11-07]] — Dated Stripe Elements Appearance API variant navigation.

## December 2026 documentation

- [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling#December 29, 2026 · Adds error results to Elements updates|Adds error results to Elements updates]] — December 16, 2026 Endive release note on Stripe.js `elements.update()` error results in `dahlia` and later, the earlier-version `update-end` fallback and partial updates.
- [[source-stripe-js#December 29, 2026 · Stripe.js reference|Stripe.js reference]] — December 29, 2026 Stripe.js browser reference for Elements update errors via Promise results from `dahlia` and `update-end` also on earlier versions, Checkout confirmation and React callbacks.
- [[source-stripe-js-appendix-supported-locales#December 29, 2026 · Supported locales|Supported locales]] — December 29, 2026 Stripe.js appendix on choosing locale tags for Elements and Checkout, including product-specific Portuguese display and Arabic and Hebrew support.
- [[source-stripe-js-element#December 29, 2026 · The Element|The Element]] — December 29, 2026 Stripe.js browser reference for individual Elements, Express Checkout billing and overflow defaults, Apple Pay shipping responses and Address Element lookup.
- [[source-stripe-js-elements-object-create-without-intent#December 29, 2026 · Create an Elements instance without an intent|Create an Elements instance without an intent]] — December 29, 2026 Stripe.js browser reference for creating an Elements group without an Intent, including setup-mode amounts and PayPal capture options.
- [[source-stripe-js#December 29, 2026 · Update Elements Options|Update Elements Options]] — December 29, 2026 Stripe.js browser reference for updating an existing Elements group and checking failures through Promise results from `dahlia` onward or `update-end` even on earlier versions.
- [[source-stripe-js-elements-object-update-payment-element#December 29, 2026 · Update a Payment Element|Update a Payment Element]] — December 29, 2026 Stripe.js browser reference for updating an existing Payment Element and letting Stripe select its layout with `layout: 'auto'`.
- [[source-stripe-js-react-stripe-js#December 29, 2026 · React Stripe.js reference|React Stripe.js reference]] — December 29, 2026 React Stripe.js browser reference for Checkout Session phone collection and confirmation, Elements provider readiness, component callbacks and Express Checkout defaults.
- [[source-stripe-js-react-stripe-js-elements-elements-provider#December 29, 2026 · Elements|Elements]] — December 29, 2026 React Stripe.js `Elements` provider reference covering nullable `stripe` inputs, immediate child rendering and hook readiness.
- [[source-stripe-js-react-stripe-js-elements-elements-provider-without-intent#December 29, 2026 · Elements without an intent|Elements without an intent]] — December 29, 2026 React Stripe.js `Elements` provider reference for rendering without an Intent, nullable hooks and mode-specific amounts.
- [[source-stripe-js-react-stripe-js-elements-other-iban-element#December 29, 2026 · IbanElement|IbanElement]] — December 29, 2026 React Stripe.js `IbanElement` reference covering SEPA IBAN collection, placeholder defaults and the `onReady` argument.
- [[source-stripe-js-react-stripe-js-elements-payment-element#December 29, 2026 · PaymentElement|PaymentElement]] — December 29, 2026 React Stripe.js `PaymentElement` reference for the standard `Elements` provider, callback arguments, layout and Apple Pay deferred payment options.

- [[source-stripe-elements-link#December 29, 2026 · Contact Details Element|Contact Details Element]] — December 29, 2026 Web Elements guide to Contact Details email collection, optional Link authentication and checkout field ordering for autofill.
- [[source-stripe-payment-element-design-integration#December 29, 2026 · Design a custom integration|Design a custom integration]] — December 29, 2026 web Payment Element design guide to choosing an API, timing Intent creation and selecting client or server confirmation.

- [[source-stripe-elements-appearance-api#December 29, 2026 · Elements Appearance API|Elements Appearance API]] — December 29, 2026 web guide to styling Stripe Elements with the Payment Intents API using themes, variables and component rules.
- [[source-stripe-collect-addresses#December 29, 2026 · Collect physical addresses and phone numbers|Collect physical addresses and phone numbers]] — December 29, 2026 web guide to collecting billing or shipping addresses and phone numbers with the Address Element in one-time Payment Intents flows.

- [[source-stripe-js-elements-object#December 29, 2026 · The Elements object|The Elements object]] — Stripe.js Elements object reference for choosing deferred creation inputs. The [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling#December 29, 2026 · Adds error results to Elements updates|December 16 change]] documents Promise results from `dahlia` onward and `update-end` error handling in earlier versions too.
- [[source-stripe-js-elements-object-create-payment-element#December 29, 2026 · Create the Payment Element|Create the Payment Element]] — December 29, 2026 Stripe.js browser reference for creating a Payment Element and letting Stripe choose its layout with `layout: 'auto'`.

- [[source-stripe-payments-card-element#December 29, 2026 · Deprecated Card Element quickstart|Deprecated Card Element quickstart]] — December 29, 2026 deprecated Card Element quickstart for web and mobile PaymentIntent confirmation, Connect configuration and off-session card reuse.
- [[source-stripe-web-elements-overview#December 29, 2026 · Stripe Elements|Stripe Elements]] — December 29, 2026 Stripe Elements web guide covering Payment Element API selection, integration-specific guides and client confirmation in React and HTML.
- [[source-stripe-payment-element-customize-payment-methods#December 29, 2026 · Customize payment methods|Customize payment methods]] — December 29, 2026 Payment Element guide to method eligibility, ordering, accordion count and browser card filters with Link, wallet and server enforcement limits
- [[source-stripe-elements-advanced-payments#December 29, 2026 · Build an advanced integration with Elements and the Payment Intents API|Build an advanced integration with Elements and the Payment Intents API]] — December 2026 guide to building a custom checkout with Stripe Elements and the Payment Intents API
- [[source-stripe-payment-element-billing-details#December 29, 2026 · Control billing details collection|Control billing details collection]] — December 29, 2026 Payment Element guide to billing field choices and supplying a hidden address in `stripe.confirmPayment()`.

- [[source-stripe-payment-element-migration#December 29, 2026 · Migrate to Confirmation Tokens|Migrate to Confirmation Tokens]] — December 29, 2026 web Payment Element guide to migrating from PaymentMethods to ConfirmationTokens for server-side PaymentIntent confirmation.
