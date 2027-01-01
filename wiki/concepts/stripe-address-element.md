---
title: "Stripe Address Element"
type: concept
category: technology
tags: [stripe, elements, address-element, shipping, billing, autocomplete, link, appearance-api]
---

## Definition

- [[source-stripe-address-element#December 29, 2026 · Address Element|Address Element]] — December 29, 2026 web Address Element guide on address reuse, checkbox placement and suppression with `stripe.elements()`.

The Address Element is a Stripe UI component for collecting complete billing or shipping addresses. It supports 236 regional address formats (including right-to-left), built-in address autocomplete for 26 countries, and automatic data routing into PaymentIntent fields when combined with other Elements.

- [[raw/stripe-js-element-address-element-2026-11-07]] — November 2026 raw reference — The Address Element.

## Modes

| Mode | What it collects | PaymentIntent field |
| --- | --- | --- |
| `shipping` | Shipping address, with reuse for billing when eligible and selected | `shipping` and, on address reuse, `billing_details` |
| `billing` | Billing address, with optional reuse for shipping when enabled on the shipping form | `billing_details` |

```js
// Shipping mode
elements.create('address', { mode: 'shipping' });

// Billing mode
elements.create('address', { mode: 'billing' });
```

Use a single `Elements` object. With both Address Elements, `syncAddressCheckbox` defaults to `billing` so the billing form can reuse shipping details. Set it to `shipping` to reverse the direction or `none` to hide both checkboxes. The receiving form must allow every country the source allows. If the receiving form blocks PO boxes, the source must also block them. With both forms mounted, the Payment Element never shows its own checkbox.

With a shipping Address Element and a Payment Element alone, the payment method and billing fields determine whether the Payment Element shows a checkbox. If it collects only a billing name, reuse covers just the shipping name. A standalone Address Element or a Payment Element without a shipping Address Element has no checkbox. See the [[source-stripe-address-element#December 29, 2026 · Address Element|December 29 guide]].

## Automatic PaymentIntent Routing

When Address Element, Payment Element, and/or Express Checkout Element all share the **same `Elements` instance**, Stripe automatically combines the address with the payment method into the correct PaymentIntent fields on confirmation. No manual data extraction needed.

```js
const elements = stripe.elements({ clientSecret });
const addressElement = elements.create('address', { mode: 'shipping' });
const paymentElement = elements.create('payment', { layout: 'accordion' });
// confirmPayment combines both automatically
```

Validation runs on confirmation — inline field errors display automatically.

## Collecting Both Shipping and Billing

Two options:
1. **Two Address Elements**: one in `shipping` mode + one in `billing` mode
2. **One Address Element + Payment Element**: use shipping mode for the Address Element; Payment Element handles the minimal billing details it needs

- [[raw/stripe-js-elements-object-get-address-element-2026-11-07]] — November 2026 raw reference — Get an Address Element.

## Autocomplete

Built-in address autocomplete for 26 countries: AU, BE, BR, CA, CH, DE, ES, FR, GB, IE, IN, IT, JP, MX, MY, NL, NO, NZ, PH, PL, RU, SE, SG, TR, US, ZA

- **Checkout Address Elements** — In supported countries, Stripe supplies a Google Maps key when the Payment Element is mounted in the same Elements group in a single-page application or the Address Element is in an active Link session. See [[source-stripe-js-custom-checkout-create-billing-address-element#December 29, 2026 · Create a Billing Address Element|Checkout billing address options]] and [[source-stripe-js-react-stripe-js-checkout-shipping-address-element#December 29, 2026 · ShippingAddressElement|Checkout shipping address options]].
- **Standalone Checkout** — An active Link session can still provide autocomplete. Where Stripe’s key is unavailable, use `autocomplete.mode: 'google_maps_api'` with your own `autocomplete.apiKey`.
- Must comply with Google Maps Platform Acceptable Use Policy

## Link Autofill

When `linkAuthentication`, `address`, and `payment` elements all share the same `Elements` instance, returning Link customers get their saved shipping info autofilled on authentication.

## API Path Differences

The Address Element API differs between the Checkout Sessions and Payment Intents paths:

| | Checkout Sessions | Payment Intents |
| --- | --- | --- |
| Create billing | `checkout.createBillingAddressElement()` | `elements.create('address', { mode: 'billing' })` |
| Create shipping | `checkout.createShippingAddressElement()` | `elements.create('address', { mode: 'shipping' })` |
| React billing | `<BillingAddressElement>` from `@stripe/react-stripe-js/checkout` | `<AddressElement options={{mode:'billing'}}>` |
| React shipping | `<ShippingAddressElement>` from `@stripe/react-stripe-js/checkout` | `<AddressElement options={{mode:'shipping'}}>` |

The May 8 and November 7, 2026 captures of [[source-stripe-add-link-elements-integration]] name `ShippingAddressElement` in React setup prose. Their standard Elements and PaymentIntent shipping examples import `AddressElement` from `@stripe/react-stripe-js` and set `mode: 'shipping'`. The `ShippingAddressElement` name in the table is the separate Checkout Sessions React component.

- [[source-stripe-collect-addresses#November 2026 Checkout Shipping Address Element readback|Checkout Shipping Address Element readback]] documents the Checkout Sessions shipping Element’s `getValue`, field-level validation errors and versioned `state` formatting.

- [[raw/stripe-js-custom-checkout-create-billing-address-element-2026-11-07]] — November 2026 raw reference — Create a Billing Address Element.

- [[raw/stripe-js-custom-checkout-create-shipping-address-element-2026-11-07]] — November 2026 raw reference — Create a Shipping Address Element.

- [[raw/stripe-js-custom-checkout-get-billing-address-element-2026-11-07]] — November 2026 raw reference — Get the Billing Address Element.

- [[raw/stripe-js-custom-checkout-get-shipping-address-element-2026-11-07]] — November 2026 raw reference — Get the Shipping Address Element.

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — billing address element.

- [[raw/stripe-js-react-stripe-js-elements-address-element-2026-11-07]] — November 2026 ordinary React AddressElement raw reference. Keep ordinary field options separate from Checkout billing and shipping components.

### Checkout Sessions: Sync Address Checkbox

When using both billing and shipping Address Elements, enable a checkbox to let customers sync them:

```js
elementsOptions: { syncAddressCheckbox: 'shipping' } // 'billing'(default) | 'shipping' | 'none'
```

### Checkout Sessions: Programmatic Prefill

```js
actions.updateBillingAddress({ name: 'Jane Doe', address: { line1: '...', country: 'US' } });
actions.updateShippingAddress({ ... });
```

## Retrieving Address Value (Payment Intents Path)

- [[source-stripe-collect-addresses#March 2026 Dahlia Stripe.js address value formats|March 2026 Dahlia Stripe.js address value formats]] — March 2026 Dahlia Stripe.js changes the Address Element `state` default and documents the explicit localized `getValue` read.

- [[raw/stripe-js-elements-object-get-value-address-element-2026-11-07]] — November 2026 raw reference — Get value from an Address Element.

### Imperative: `getValue()`

```js
const { complete, value } = await addressElement.getValue();
if (complete) { /* use value.address */ }
```

For **multi-page flows**: retrieve address before moving to the next step, then manually update the PaymentIntent or Customer object with the address details.

## Key Options

| Option | Description |
| --- | --- |
| `mode` | `'shipping'` or `'billing'` — required (Payment Intents path) |
| `fields.phone` | With Checkout Sessions on `2026-12-16.endive`, enable `phone_number_collection.enabled` at Session creation in `payment` or `subscription` mode. Set `fields.phone` to `always` on one Address Element at a time, either billing or shipping. Customers must supply a number when the field appears. See [[source-stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout#December 29, 2026 · Adds phone number collection to the Address Element in Checkout Sessions\|Checkout phone collection]]. |
| `autocomplete` / `autocomplete.apiKey` | Enable autocomplete; own key with `mode: 'google_maps_api'` |
| `contacts` | Allow customer to pick from saved contacts |
| `allowedCountries` | Restrict to specific countries |
| `blockPoBox` | Reject PO box addresses (`true`/`false`) |
| `validation.phone.required` | Ordinary Elements phone validation (`'always'`, `'never'` or `'auto'`). In Checkout Sessions on `2026-12-16.endive`, a displayed phone field always requires input. |

For ordinary `elements.create('address', options)`, see the [[source-stripe-address-element#November 2026 ordinary Elements Address factory|November 2026 browser factory reference]].

- [[raw/stripe-js-elements-object-update-address-element-2026-11-07]] — November 2026 raw reference — Update an Address Element.

## Autocomplete Details

- **Automatic mode** — Checkout uses Stripe’s key in supported countries if the Address Element is in an active Link session or shares an Elements group with a mounted Payment Element in a single-page application.
- **Fallback** — When Stripe’s key is unavailable, supply `autocomplete: { mode: 'google_maps_api', apiKey: '...' }` for Checkout. See [[source-stripe-address-element#November 2026 ordinary Elements Address factory|ordinary Elements Address factory]] for the separate Payment Intents path.
- **CSP requirement** when using own key: add `https://maps.googleapis.com` to `connect-src` and `script-src`

## Validation

- **Single-page + PaymentIntent**: `stripe.confirmPayment()` triggers automatic validation + inline errors
- **Multi-page**: call `addressElement.getValue()` to trigger inline field validation before moving to next step

## API Compatibility

Works with both the Checkout Sessions API and the Payment Intents API (Advanced integration).

## Appearance

Uses the Appearance API — same theming system as Payment Element and Express Checkout Element. Example: flat theme with custom primary text color.

## Key Players

- [[stripe]] — the sole provider of this element

## Sources

- [[source-stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout#December 29, 2026 · Adds phone number collection to the Address Element in Checkout Sessions|Adds phone number collection to the Address Element in Checkout Sessions]] — Stripe `2026-12-16.endive` release note on collecting a required phone number through one billing or shipping Address Element with the Checkout Sessions API.
- [[source-stripe-js-elements-object-get-address-element#December 29, 2026 · Get an Address Element|Get an Address Element]] — December 29, 2026 Stripe.js reference for retrieving an existing Address Element with `elements.getElement` and selecting its `mode`.

- [[source-stripe-address-element]] — primary reference: modes, autocomplete, Link autofill, combining with other elements
- [[source-stripe-collect-addresses]] — full integration guide: Checkout Sessions vs Payment Intents API differences, syncAddressCheckbox, getValue(), blockPoBox, multi-page flow, CSP for own Maps key
- [[source-stripe-inapp-collect-addresses]] — mobile integration: iOS UIKit (AddressViewController), iOS SwiftUI, Android (AddressLauncher + Google Places), React Native (AddressSheet); distinct APIs from web variant
- [[source-stripe-inapp-address-element]] — April 2026 mobile overview and November platform index. The April mobile implementation uses platform-specific shipping configuration for optional prefill and documents `PaymentIntent.shipping` on confirmation with populated details. The shared Stripe.js Elements instance rule above is for web.
