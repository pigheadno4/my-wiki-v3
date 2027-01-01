---
title: "Collect Physical Addresses and Phone Numbers"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/advanced/collect-addresses"
raw_files:
  - "stripe-payments-advanced-collect-addresses-2026-12-29.md"
  - "stripe-payments-advanced-collect-addresses-2026-11-07.md"
  - "stripe-js-custom-checkout-get-value-shipping-address-element-2026-11-07.md"
  - "stripe-js-custom-checkout-update-shipping-address-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-skip-format-validation-empty-optional-address-fields-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-address-element-getvalue-and-change-event-formatting-2026-11-07.md"
  - "stripe-collect-addresses-2025.md"
tags: [stripe, address-element, address-collection, checkout-sessions, payment-intents, autocomplete, billing, shipping, phone, sync]
---

## December 29, 2026 · Collect physical addresses and phone numbers

Developers can use the web Address Element to collect complete billing or shipping addresses and customer phone numbers during one-time payments. In a single-page checkout with the Payment Element, the Address Element automatically passes address details when the developer confirms the PaymentIntent or SetupIntent.

- Create the Address Element in `billing` or `shipping` mode using an existing or new Elements instance. Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it. The HTML example uses Endive (lines 45–52, 79–120).
- Read `event.value.address` when `event.complete` is true or call `getValue()`. In a multi-page flow, developers may update the PaymentIntent or Customer before advancing. `getValue()` can display incomplete-field errors. Intent confirmation uses `stripe.confirmPayment()` or `stripe.confirmSetup()` respectively (lines 205–248, 373–379).
- Stripe supplies the default autocomplete key when the Payment Element is mounted in the same Elements group in a single-page checkout or when the Address Element is used in an active Link session. Otherwise, developers can configure `google_maps_api` with their own Places-enabled key. Stripe uses that key only when its own is unavailable. With a CSP, allow `https://maps.googleapis.com` in both `connect-src` and `script-src` for this configuration (lines 254–263).
- `defaultValues` prefills the form. The shipping examples display the phone field with `fields.phone` set to `always` while making entry optional with `validation.phone.required` set to `never` (lines 289–329, 331–371).

November 7, 2026 described one-time payments and listed separate Checkout Sessions API and Payment Intents API variants without implementation instructions (lines 5–14). December 29, 2026 retains that scope and supplies the web Elements implementation, including address retrieval, optional multi-page updates, autocomplete conditions and validation (lines 5–17, 39–203, 205–263, 373–379). The earlier wiki chapter overstated the need for manual updates and abbreviated the autocomplete conditions. The December capture clarifies both points without establishing a product rollout or removal of the Checkout Sessions variant.

Evidence — [[raw/stripe-payments-advanced-collect-addresses-2026-12-29|Collect physical addresses and phone numbers, December 29]] · December 29, 2026, lines 7–17, 45–120, 123–203, 205–248, 254–263, 289–371 and 373–379.

Related — [[stripe]] · [[stripe-elements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

Full integration guide for the Address Element across both API paths. The Checkout Sessions path uses separate `createBillingAddressElement()` / `createShippingAddressElement()` methods on the checkout instance. The Payment Intents path uses a single `elements.create('address', { mode })`. Both paths support autocomplete, prefill, and validation.

## API Path Differences

| | Checkout Sessions | Payment Intents |
| --- | --- | --- |
| Create billing element | `checkout.createBillingAddressElement()` | `elements.create('address', { mode: 'billing' })` |
| Create shipping element | `checkout.createShippingAddressElement()` | `elements.create('address', { mode: 'shipping' })` |
| React billing | `<BillingAddressElement>` from `@stripe/react-stripe-js/checkout` | `<AddressElement options={{mode: 'billing'}}>` |
| React shipping | `<ShippingAddressElement>` from `@stripe/react-stripe-js/checkout` | `<AddressElement options={{mode: 'shipping'}}>` |
| Sync checkbox | `syncAddressCheckbox` option | N/A |
| Programmatic prefill | `actions.updateBillingAddress()` / `actions.updateShippingAddress()` | `defaultValues` option on create |
| Retrieve value | `checkout.on('change', event)` | `addressElement.on('change')` + `addressElement.getValue()` |

- [[source-stripe-payment-element-billing-details#September 2026 Endive Stripe.js required billing details]] — 2026-09-30.endive Stripe.js release. Dated hosted Checkout confirmation billing-details validation.

### March 2026 Dahlia Stripe.js address value formats

The March 25, 2026 Dahlia Stripe.js changelog changes the Address Element `state` output. Previously, `getValue()` and the billing or shipping address change event returned `state` in a format matching the user’s browser locale. `getValue()` now defaults to Latin characters, and the address change event always returns Latin-formatted `state` (changelog raw lines 9–13).

To request browser-localized `state`, call `getValue({format: 'localized'})`. You can call it from an address change callback to read the localized value while the event itself still carries Latin-formatted `state`. The note covers `state` and supplies no npm version or backend address-format contract. See [[stripe-address-element#Retrieving Address Value (Payment Intents Path)|Address Element value retrieval]] (changelog raw lines 13–19).

### November 2026 Checkout Shipping Address Element readback

The [[source-stripe-js-custom-checkout#Checkout Elements factories and readback|Checkout Elements SDK]] Shipping Address Element supports `element.getValue(options?: object)` to validate and retrieve its current form values. Validation errors appear beside the corresponding fields. This is an individual Element read, separate from receiving a Checkout Session object through the change event. See the 2026-11-07 Checkout Shipping Address Element method, raw lines 5–13.

The optional `format` governs only the returned address `state`. Use `latin` for Latin characters or `localized` for the locale's native script. With no explicit format, Clover and earlier use a browser-language heuristic and Dahlia and later default to `latin` (shipping method raw lines 14–20). See the existing [[source-stripe-collect-addresses#March 2026 Dahlia Stripe.js address value formats|Dahlia address formatting note]] for the dated changelog.

## Checkout Sessions-Specific Features

- [[raw/stripe-js-custom-checkout-change-event-2026-11-07]] — November 2026 raw reference — Change event.

- [[raw/stripe-js-custom-checkout-get-value-billing-address-element-2026-11-07]] — November 2026 raw reference — Get value from a Billing Address Element.

### Sync Address Checkbox

When using both billing and shipping elements, show a checkbox to let customers sync them:

```js
checkout = stripe.initCheckoutElementsSdk({
  clientSecret,
  elementsOptions: { syncAddressCheckbox: 'shipping' } // 'billing' | 'shipping' | 'none'
});
```

Default is `'billing'` (checkbox appears on billing element). Set `'shipping'` to show on shipping element. Set `'none'` to hide.

### Programmatic Prefill

```js
actions.updateBillingAddress({ name: 'Jenny Rosen', address: { line1: '27 Fredrick Ave', city: 'Brothers', state: 'OR', postal_code: '97712', country: 'US' } });
```

- [[raw/stripe-js-custom-checkout-update-billing-address-2026-11-07]] — November 2026 raw reference — Update the Customer's billing address.

#### November 2026 Checkout shipping address action

The [[source-stripe-js-custom-checkout#Customer and cart updates|Checkout Elements SDK]] exposes `actions.updateShippingAddress(shippingAddress: nullable object)` to update the customer's shipping address. The object lists `name` and nested `address` fields for two-letter `country`, `line1`, `line2`, `city`, `postal_code`, and `state`. The browser reference leaves the effect of null and the response shape unspecified (2026-11-07 shipping action raw lines 5–28).

For payments through the [[stripe-express-checkout-element|Express Checkout Element]], Stripe takes the shipping address directly from the wallet and ignores the value supplied by this action. The rule is specific to Express Checkout payments in this [[stripe-checkout#3 Hosting Modes|Checkout Sessions integration]] (shipping action raw lines 5–9).

- [[raw/stripe-js-react-stripe-js-checkout-update-shipping-address-2026-11-07]] — November 2026 React Checkout Elements raw reference — update shipping address.

### Validation

Confirmed automatically when the Checkout Session is confirmed.

### September 2026 Endive Stripe.js optional Checkout address validation

The September 30, 2026 Endive Stripe.js change skips format validation for an empty address field that is optional for the customer's country in Elements with Checkout Sessions. For example, a blank postal code no longer blocks confirmation where a postal code is optional. Stripe.js still checks the format of a value the customer supplies. Earlier Stripe.js major versions retain the stricter empty-field behavior (changelog raw lines 9–17).

When your integration requires a value that Stripe treats as optional, Stripe directs you to collect and validate it in your own form before confirming the Checkout Session. The capture gives no complete country matrix or whitespace rule. The change is scoped to the Checkout browser integration. Required checkout data, the standalone Payment Intents path, and server REST validation have separate contracts (changelog raw lines 9–17).

## Payment Intents-Specific Features

### Retrieve Address with `getValue()`

```js
const { complete, value } = await addressElement.getValue();
if (complete) { /* use value.address */ }
```

Useful for multi-page flows: retrieve address before navigating to next step, then manually update PaymentIntent or Customer object.

### Multi-Page Flow

In multi-page flows, manually update the PaymentIntent or Customer with address details from `change` event or `getValue()` before moving to the next step.

### Additional Options

```js
elements.create('address', {
  mode: 'shipping',
  allowedCountries: ['US'],
  blockPoBox: true,          // reject PO boxes
  fields: { phone: 'always' },
  validation: { phone: { required: 'never' } },
});
```

### Autocomplete with Own Google Maps Key

When Stripe's auto-provided key isn't available (not paired with Payment Element or Link session):

```js
elements.create('address', {
  mode: 'shipping',
  autocomplete: { mode: 'google_maps_api', apiKey: 'YOUR_KEY' },
});
```

CSP requirement: add `https://maps.googleapis.com` to `connect-src` and `script-src` directives.

### Validation

`stripe.confirmPayment()` / `stripe.confirmSetup()` automatically validates Address Element. For multi-page: call `getValue()` to trigger inline field validation errors.

## Related Pages

- [[stripe-address-element]] — concept page
- [[source-stripe-address-element]] — Address Element overview source

## Raw Sources

- [[raw/stripe-payments-advanced-collect-addresses-2026-12-29|December 29, 2026 · Collect physical addresses and phone numbers]]

- [[raw/stripe-payments-advanced-collect-addresses-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-js-custom-checkout-get-value-shipping-address-element-2026-11-07|Checkout Shipping Address Element getValue (2026-11-07)]]
- [[raw/stripe-js-custom-checkout-update-shipping-address-2026-11-07|Checkout updateShippingAddress (2026-11-07)]]
- [[raw/stripe-changelog-endive-2026-09-30-skip-format-validation-empty-optional-address-fields-2026-11-07|September 30, 2026 Endive Stripe.js optional Checkout address validation changelog]]
- [[raw/stripe-changelog-dahlia-2026-03-25-address-element-getvalue-and-change-event-formatting-2026-11-07|March 25, 2026 Dahlia Stripe.js Address Element state formatting changelog]]
- [[stripe-collect-addresses-2025]] — verbatim integration guide (both API paths)

## Related raw API references

- [[raw/stripe-payments-advanced-collect-additional-info-2026-11-07|payments/advanced/collect-additional-info · 2026-11-07]]
