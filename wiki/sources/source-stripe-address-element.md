---
title: "Stripe Address Element"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/address-element"
raw_files:
  - "stripe-elements-address-element-2026-12-29.md"
  - "stripe-elements-address-element-2026-11-07.md"
  - "stripe-js-elements-object-create-address-element-2026-11-07.md"
  - "stripe-address-element-2025.md"
tags: [stripe, elements, address-element, shipping, billing, autocomplete, link, appearance-api]
---

## December 29, 2026 · Address Element

Customers can reuse an address only when the mounted web Elements and their settings permit it. The December 29 guide explains which form can display the checkbox and when address restrictions hide it.

- Create the participating Elements from the same `Elements` object. With both Address Elements mounted through `stripe.elements()`, `syncAddressCheckbox` defaults to `'billing'` for shipping-to-billing reuse. Set `'shipping'` for the reverse direction or `'none'` to hide both checkboxes. A Payment Element mounted alongside both never shows its own address checkbox.
- The receiving Address Element must accept every country allowed by the source form. If the receiving form blocks PO boxes, the source must block them too. These rules apply in either direction, even when the customer selects a country both forms accept.
- With a shipping Address Element and Payment Element but no billing Address Element, the payment method and collected billing fields determine whether the Payment Element can show a checkbox. A billing-name-only field permits reuse of the shipping name. A standalone Address Element or a Payment Element without a shipping Address Element shows no address checkbox.

On November 7, 2026, the guide described optional shipping-to-billing reuse and automatic field routing without specifying checkbox visibility (lines 34–39, 65–71, 83–88 and 103–124). On December 29, 2026, it retained those instructions and added the mounting combinations, `syncAddressCheckbox` default and overrides, name-only reuse and country and PO box compatibility rules (lines 34–39, 65–71, 83–88 and 103–134). The API comparison, Checkout Sessions collection and appearance links also changed destinations (November 7 lines 22–26 and 207, December 29 lines 22–26 and 217). The edits establish more specific documentation without dating a runtime change.

Evidence — [[raw/stripe-elements-address-element-2026-12-29|Address Element, December 29]] · December 29, 2026, lines 122–130 under “Use the same address for billing and shipping”, with collection and routing at lines 30–119.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The Address Element is a Stripe embeddable UI component for collecting complete billing or shipping addresses. It integrates seamlessly with the Payment Element and Express Checkout Element — when all elements share the same `Elements` instance, Stripe automatically routes address data into the correct PaymentIntent fields.

## Key Takeaways

- **Two modes**: `shipping` (collects shipping address + optional reuse as billing) and `billing` (billing only)
- **Automatic PaymentIntent routing**: shipping mode → `shipping` field; billing mode → `billing_details`
- **Works with both APIs**: Checkout Sessions API and Payment Intents API
- **236 regional address formats** supported, including right-to-left formats
- **Autocomplete**: 26 countries; uses Stripe's Google Maps key when paired with Payment Element; requires your own key standalone
- **Link autofill**: returning Link customers get shipping info autofilled on authentication

## Modes

### Shipping Mode

```js
const addressElement = elements.create('address', { mode: 'shipping' });
```

- Collects shipping address
- Offers customer the option to use it as billing address too
- Shipping address → `PaymentIntent.shipping`; if billing opted in → also `PaymentIntent.payment_method_data.billing_details`

### Billing Mode

```js
const addressElement = elements.create('address', { mode: 'billing' });
```

- Collects billing address only
- → `PaymentIntent.payment_method_data.billing_details`

## Combining with Other Elements

All elements must be created from the **same `Elements` instance** for automatic data combining to work:

```js
const elements = stripe.elements({ clientSecret });
const addressElement = elements.create('address', { mode: 'shipping' });
const paymentElement = elements.create('payment', { layout: 'accordion' });
// Both mount separately; Stripe combines on confirmPayment
```

Options for collecting both shipping and billing:
1. Use two Address Elements (one per mode)
2. Use Address Element in shipping mode + Payment Element (which collects minimal billing details itself)

Validation runs automatically on PaymentIntent/SetupIntent confirmation; field errors display inline.

## Autocomplete

Supported countries (26): AU, BE, BR, CA, CH, DE, ES, FR, GB, IE, IN, IT, JP, MX, MY, NL, NO, NZ, PH, PL, RU, SE, SG, TR, US, ZA

- **With Payment Element**: autocomplete enabled automatically via Stripe's Google Maps API key (no config)
- **Standalone**: must pass your own Google Maps Places Library key via `autocomplete.apiKey` option
- Usage requires compliance with Google Maps Platform Acceptable Use Policy

## Link Autofill

When `linkAuthentication`, `address`, and `payment` elements all share the same `Elements` instance, returning Link customers get shipping info autofilled on authentication.

![Address Element with Link autofill](../raw/assets/stripe-address-element-link-with-elements.png)

## Options Reference

| Option | Description |
| --- | --- |
| `mode` | `'shipping'` or `'billing'` — required |
| `fields.phone` | Enable phone number collection |
| `autocomplete` | Enable address autocomplete; `autocomplete.apiKey` for standalone use |
| `contacts` | Enable saved contacts for address selection |

- [[raw/stripe-js-elements-object-update-address-element-2026-11-07]] — November 2026 raw reference — Update an Address Element.

### November 2026 ordinary Elements Address factory

The November 7 browser reference documents `elements.create('address', options)` in an ordinary [[source-stripe-js-elements-object|Elements group]]. A group can have one Address Element per mode. Configure the shipping/billing synchronization checkbox on the group when using both modes. The archive describes automatic address passing during PaymentIntent or SetupIntent confirmation with the Payment Element and Contact Details Element for shipping mode, and with the Payment Element for billing mode. The [[source-stripe-js-custom-checkout#Checkout Elements factories and readback|Checkout SDK billing and shipping factories and readback]] are separate entry points. See raw lines 5–25.

- **Autocomplete.** In supported countries, the default `automatic` mode can use Stripe's Google Maps key when the Payment Element is mounted in the same group in a single-page application or when the Address Element is in an active Link session. Set `autocomplete.mode: 'disabled'` to turn it off. Set `'google_maps_api'` with `autocomplete.apiKey` to supply a fallback key used only when Stripe's key is unavailable. The capture conditions use on Google's Acceptable Use Policy. See raw lines 26–45.
- **Countries, contacts and defaults.** A single allowed country hides the country selector. PO boxes are valid by default and can be disallowed. The first supplied contact is selected by default. A CustomerSession supplies saved billing addresses instead of the `contacts` array. See raw lines 46–60.
- **Field prerequisites.** Supplying a contact phone number, prefilling a phone number, or explicitly supplying `validation.phone.required` requires `fields.phone: 'always'`. Supplying either split-name default requires `display.name: 'split'`. See raw lines 75–121.

- [[raw/stripe-js-react-stripe-js-elements-address-element-2026-11-07]] — November 2026 ordinary React AddressElement raw reference. Keep ordinary field options separate from Checkout billing and shipping components.

## Appearance

Uses the Appearance API for theming. Example — flat theme with custom text color:

```js
const appearance = { theme: 'flat', variables: { colorPrimaryText: '#262626' } };
const elements = stripe.elements({ clientSecret, appearance });
```

![Address Element appearance example](../raw/assets/stripe-address-element-appearance-example.png)

Full theme/variable list in Appearance API docs (Checkout Sessions or Advanced integration).

## Related Pages

- [[stripe-address-element]] — concept page
- [[stripe-elements]] — parent Elements framework
- [[stripe-express-checkout-element]] — works with Address Element automatically
- [[stripe]] — company page

## Raw Sources

- [[raw/stripe-elements-address-element-2026-12-29|December 29, 2026 · Address Element]]

- [[raw/stripe-elements-address-element-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-js-elements-object-create-address-element-2026-11-07|Ordinary Elements Address factory (2026-11-07)]]
- [[stripe-address-element-2025]] — verbatim Stripe docs webpage
