---
title: "Stripe Docs — React Stripe.js reference"
type: source
date_ingested: 2026-05-08
date_updated: 2026-11-24
original_format: webpage
canonical_url: "https://docs.stripe.com/sdks/stripejs-react"
raw_files:
  - "stripe-react-stripejs-2025.md"
tags: [stripe, react, stripe-elements, checkout-elements-provider, elements-provider, usestripe, useelements, elementsconsumer]
---

## Summary

The 2026-05-08 React Stripe.js reference contains both integration paths: Checkout Sessions (`CheckoutElementsProvider`) and advanced integration with Payment Intents (the standard `Elements` provider). It documents loading Stripe.js asynchronously with a publishable key via `loadStripe`, then passing the resulting promise to the provider. See the raw for the prop tables, hooks, and class component examples.

## Two Integration Paths

- [[source-stripe-js-react-stripe-js]] — November 2026 Stripe guide — React Stripe.js reference.

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — billing address element.

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — express checkout element.

- [[raw/stripe-js-react-stripe-js-checkout-payment-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — payment element.

- [[raw/stripe-js-react-stripe-js-checkout-tax-id-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — tax id element.

- [[raw/stripe-js-react-stripe-js-checkout-update-individual-name-2026-11-07]] — November 2026 React Checkout Elements raw reference — update individual name.

- [[raw/stripe-js-react-stripe-js-checkout-use-checkout-elements-2026-11-07]] — November 2026 React Checkout Elements raw reference — use checkout elements.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout.

- [[raw/stripe-js-react-stripe-js-elements-address-element-2026-11-07]] — November 2026 ordinary React AddressElement raw reference. Keep ordinary field options separate from Checkout billing and shipping components.

- [[raw/stripe-js-react-stripe-js-elements-elements-consumer-2026-11-07]] — November 2026 ordinary React Elements raw reference — elements consumer.

- [[raw/stripe-js-react-stripe-js-elements-other-iban-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other iban element.

- [[raw/stripe-js-react-stripe-js-elements-other-payment-method-messaging-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other payment method messaging element.

### Checkout Sessions (`@stripe/react-stripe-js/checkout`)

| API | Purpose |
| --- | --- |
| `CheckoutElementsProvider` | Root provider that accepts `stripe`. Pass the created Checkout Session's client secret in the provider's `options.clientSecret`. |
| `useCheckoutElements()` | Returns a loading, error, or success state. Only success supplies `checkout`. |
| `checkout.confirm()` | Confirms the Checkout Session in the successful hook branch after loading and error handling. |
| `onReady`, `onChange`, etc. | Element event props. |

Available elements: BillingAddressElement, CurrencySelectorElement, ExpressCheckoutElement, PaymentElement, PaymentMethodMessagingElement, ShippingAddressElement, TaxIdElement.

Use `useCheckoutForm()` inside `CheckoutFormProvider`. The 2026-05-08 reference directs pre-v6 users to `useCheckout()`. The retained package history identifies it as an alias deprecated since 6.3.0 and still implemented and exported from `/checkout` in the pinned 7.0.0 snapshot. See [[source-github-react-stripe-js]].

- [[source-github-stripe-js#March 2026 Dahlia Stripe.js Checkout initialization migration]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements and Form initialization and React providers.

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

- [[raw/stripe-js-react-stripe-js-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — 2026 11 07.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form provider.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout form.

### Payment Intents (`@stripe/react-stripe-js`)

| API | Purpose |
| --- | --- |
| `Elements` | Root provider. When rendering the Payment Element, supply the Intent's `clientSecret` unless rendering before creating the Intent. |
| `useStripe()` | Stripe instance, initially null if a Stripe promise is unresolved. |
| `useElements()` | Elements instance, initially null if a Stripe promise is unresolved. Use `elements.getElement(Component)` for imperative access in this path. |
| `ElementsConsumer` | Class component alternative with `({ stripe, elements }) => ...` render props. |

Available elements: AddressElement, ExpressCheckoutElement, LinkAuthenticationElement, PaymentElement, PaymentMethodMessagingElement, TaxIdElement.

The advanced confirmation example waits for both `stripe` and `elements` before calling `stripe.confirmPayment`.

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

## Key Rules

- Both providers document setting the `stripe` prop once. Initial server-side rendering or static generation can pass `null` or a promise resolving to `null`.
- The 2026-05-08 advanced reference describes the standard `Elements` provider's `options` prop as immutable after setup and directs appearance changes through `elements.update()`.
- The UMD instructions require Stripe.js to load directly from `js.stripe.com` and prohibit self-hosting or bundling the script.
- The Checkout path's imperative example captures an Element through `onReady`. The advanced path's example retrieves it through `elements.getElement(...)`.
- Mount at most one of each Element type per provider.

> [!warning] 2026-05-08 website reference and retained 6.8.0 implementation
> The 2026-05-08 advanced website reference describes blanket `Elements.options` immutability. The retained `@stripe/react-stripe-js@6.8.0` implementation in [[source-github-react-stripe-js]] treats `clientSecret` and `fonts` as immutable and forwards other changed provider options through `elements.update()`.

- [[raw/stripe-js-react-stripe-js-checkout-payment-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — payment element.

## Related Pages

- [[stripe-elements]] — Stripe Elements concept page
- [[stripe]] — Stripe company page

## Raw Sources

- [[stripe-react-stripejs-2025]] — 2026-05-08 complete two-variant website capture (673 lines with prop tables reformatted by linter)

## Related raw API references

- [[raw/stripe-sdks-stripejs-react-2026-11-07|2026-11-07 React Stripe.js reference index]] — navigation to [Elements](https://docs.stripe.com/sdks/stripejs-react.md?ui=embedded-components) and [Advanced integration](https://docs.stripe.com/sdks/stripejs-react.md?ui=elements). The capture contains the index only.

- [[raw/stripe-js-react-stripe-js-checkout-2026-11-07]] — November 2026 React Checkout Elements raw reference — js react stripe js checkout.

- [[raw/stripe-js-react-stripe-js-checkout-checkout-provider-2026-11-07]] — November 2026 React Checkout Elements raw reference — checkout provider.

- [[raw/stripe-js-react-stripe-js-checkout-run-server-update-2026-11-07]] — November 2026 React Checkout Elements raw reference — run server update.

- [[raw/stripe-js-react-stripe-js-checkout-shipping-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — shipping address element.

- [[raw/stripe-js-react-stripe-js-checkout-update-line-item-quantity-2026-11-07]] — November 2026 React Checkout Elements raw reference — update line item quantity.

- [[raw/stripe-js-react-stripe-js-checkout-update-tax-id-info-2026-11-07]] — November 2026 React Checkout Elements raw reference — update tax id info.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form provider.

- [[raw/stripe-js-react-stripe-js-elements-other-card-cvc-element-2026-11-07]] — November 2026 ordinary React CardCvcElement raw reference. Archived introductory wording discrepancy; see the separate CardExpiryElement entry.

- [[raw/stripe-js-react-stripe-js-elements-other-card-number-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other card number element.

