---
title: "Stripe Docs — Link with Web Elements"
type: source
date_ingested: 2026-05-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/link/elements-link"
raw_files:
  - "stripe-payments-elements-contact-details-element-2026-12-29.md"
  - "stripe-payments-elements-contact-details-element-2026-11-07.md"
  - "stripe-payments-link-elements-link-2026-11-07.md"
  - "stripe-elements-link-2025.md"
tags: [stripe, link, link-authentication-element, elements, payment-element, react, email, autofill]
---

## December 29, 2026 · Contact Details Element

The Contact Details Element can collect email without Link authentication. For businesses that accept Link, Stripe recommends this field to add Link to a Payment Element integration and places it before the Address and Payment Elements for authenticated autofill.

- Register your domain before starting. The Stripe.js and React examples use standard Elements with a client secret and the skeleton loader enabled (L28–85).
- When you accept Link and combine Elements, Contact Details handles authentication for existing Link customers. After authentication, the Payment and Address Elements prefill the saved payment method and shipping address. New customers can sign up and save their information through the Payment Element (L87–92, L159–164).
- Read `event.value.email` on `change` after an edit or saved email autofill. With Link, passing `defaultValues.email` to Contact Details starts authentication on page arrival. It does not establish successful authentication (L94–114).
- For additional prefill, the prose mentions shipping addresses, but both examples put the postal code and country under the Payment Element’s `defaultValues.billingDetails.address` alongside billing name and phone. Neither shows a separate shipping address field (L116–157).

On November 7, 2026, Stripe described one field for email and Link authentication and said it interacted only with the Payment Element, although the layout also showed the Address Element (L7–11, L152–157). On December 29, 2026, Stripe explicitly documents email collection without Link, recommends Contact Details for Payment Element integrations that accept Link, and directs developers to place it before both downstream Elements for autofill after authentication. It also assigns signup to the Payment Element (L7–11, L87–92, L159–164). The email retrieval prose switches from React’s `onChange` to the `change` event already shown in November. The triggers and JavaScript example remain the same (November L87–95, December L94–102). These edits clarify integration guidance without establishing a rollout date or removal of `onChange`.

Evidence — [[raw/stripe-payments-elements-contact-details-element-2026-12-29|Contact Details Element, December 29]] · December 29, 2026, L7–11, Before you begin and Create the Contact Details Element L28–85, Link authentication and signup L87–92, Retrieve the email address L94–102, Prefill customer data L104–157, Combine Elements L159–164.

Related — [[stripe]] · [[stripe-elements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/elements/contact-details-element

The November 7, 2026 Web Elements guide describes how the Contact Details Element, formerly the Link Authentication Element, combines email collection and Link authentication in one field. Its Stripe.js and React examples use a standard Elements setup with a client secret.

- Register the payment domain before starting. The Stripe.js example creates `contactDetails` and mounts it alongside the Payment Element. React renders `<ContactDetailsElement>` and `<PaymentElement>` inside `<Elements>`. Both examples enable the skeleton loader with `loader: 'auto'` (L28–85).
- Read `event.value.email` when the customer updates the email field or a saved email is autofilled. The guide describes React’s `onChange` prop and shows a Stripe.js `change` listener (L87–95).
- Optionally supply `defaultValues.email` when creating the Contact Details Element to start Link authentication as soon as the customer arrives on the payment page. Starting the flow does not establish successful authentication (L97–107).
- For additional customer data, the guide directs developers to the Payment Element’s `defaultValues.billingDetails`. The prose mentions shipping addresses, while both code examples supply a billing address with postal code and country alongside name and phone. Neither example demonstrates a separate shipping address field (L109–150).
- The Contact Details Element interacts directly only with the Payment Element to prefill payment information for returning Link users. Other Elements can appear alongside them, as illustrated by the Address Element layout (L152–157).

## Summary

The November 7, 2026 overview describes one-click Link checkout on a custom payment page using Web Elements. New Link customers can save payment details and shipping information for later checkouts. The same URL contained the May 8, 2026 standalone Link Authentication Element implementation, preserved below.

## Web Elements Routes (November 7, 2026)

- [[source-stripe-payment-element-link|Payment Element]] — Recommended. Starts the Link flow when the customer selects a supported payment method.
- [[source-stripe-express-checkout-link|Express Checkout Element]] — Recommended. Displays Link alongside Apple Pay, Google Pay and PayPal.
- [[stripe-link-authentication-element|Contact Details Element]] — Collects email and authenticates Link customers in the same field.
- [[source-stripe-payment-request-button-link|Payment Request Button]] — Deprecated. Stripe directs existing Link integrations to migrate to Express Checkout Element.
- [[source-stripe-card-element-link|Card Element]] — Supports saving and autofilling payment information. The separate Card Element guide recommends other Web Elements for new integrations.

The overview routes readers to [[source-stripe-link-payment-integrations]] for integration-specific behavior. The listed routes leave per-customer eligibility and payment outcomes to their respective integrations and runtime results.

## Link Authentication Element (May 8, 2026 PaymentIntent Guide)

The May guide uses one field for email collection and Link authentication. When the customer’s email is already known, Stripe recommends [passing it directly to the Payment Element](https://docs.stripe.com/payments/link/payment-element-link.md?elements=pass-email). A customer without a Link account can be offered sign-up after selecting a supported credit card, debit card or US bank account. When an email matches an existing Link account, Stripe sends a one-time code to the customer’s phone. Stripe displays their Link-saved addresses and payment methods after successful authentication.

Register the payment domain. In standard Elements with a PaymentIntent, initialize the Elements instance with the PaymentIntent client secret and optionally use the skeleton loader (`loader: 'auto'`). The May guide renders the authentication field early, followed by an optional Address Element and the Payment Element. The components can be placed on different pages, with one rendering of the authentication field per flow.

### Stripe.js

```js
const elements = stripe.elements({ clientSecret, loader: 'auto' });
const linkAuthElement = elements.create('linkAuthentication', {
  defaultValues: { email: 'customer@example.com' }
});
linkAuthElement.mount('#link-authentication-element');
```

The email default is optional. The distinct Payment Element can receive prefilled billing details such as name and phone.

### React and Email Changes

The May example wraps the form with a standard `<Elements>` provider using the PaymentIntent client secret and optional loader. It prints lowercase `<linkAuthenticationElement>` for JSX. That is a discrepancy in the legacy example. In the retained `@stripe/react-stripe-js@7.0.0` root entrypoint, use `<LinkAuthenticationElement>` for `linkAuthentication` or `<ContactDetailsElement>` for `contactDetails`. Both names are standard Elements exports in that snapshot. The separate `LinkSignupElement` export requires beta access and creates `linkSignup`. See [[source-github-react-stripe-js]].

For the documented email event, the handler reads `event.value.email` through the React `onChange` prop. It fires after the customer changes the email or Link autofills a saved email. Pass `options.defaultValues.email` only if prefilling is appropriate. The November dedicated Contact Details guide retains this behavior, domain registration and the one-field layout.

## Contact Details Rename and API Scope

The May 27, 2026 Dahlia rename keeps the same standard Elements contact collection and Link sign-in behavior. Stripe continues to support both `elements.create('linkAuthentication')` and `elements.create('contactDetails')`, with no change required for an existing integration. The November overview uses the name Contact Details Element. The Payment Request Button migration applies to the deprecated button.

A separate May 27 Dahlia change adds Contact Details email collection, validation and Link sign-in in Elements integrations using Checkout Sessions at the linked `2026-05-27.dahlia` API version. Checkout Sessions previously required a custom email input and `updateEmail`. The standard PaymentIntent client-secret setup and root React wrapper above are scoped to their own integration. The retained 7.0.0 React Checkout entrypoint exports its own `ContactDetailsElement`. See the two dated changelog captures below and the [[stripe-link-authentication-element]] concept.

Email collection, Link authentication and autofill precede or support the checkout flow. Payment confirmation, capture and settlement require separate evidence.

- [[raw/stripe-js-custom-checkout-create-contact-details-element-2026-11-07]] — November 2026 raw reference — Create a Contact Details Element.

## CDN Assets

- `raw/assets/stripe-link-authentication-element.png` — May checkout page illustration (639 KB)

## Related Pages

- [[stripe-link]] — Link concept and integration routes
- [[stripe-link-authentication-element]] — Contact Details and Link Authentication Element behavior
- [[source-stripe-link-authentication-element]] — earlier source on the field, loader, onChange and prefill
- [[source-github-react-stripe-js]] — dated React root and Checkout entrypoint declarations
- [[stripe]] — company page

## Related raw API references

- [[raw/stripe-payments-link-contact-details-element-2026-11-07|November 7 Contact Details guide]] — dedicated implementation guide
- [[raw/stripe-changelog-dahlia-2026-05-27-link-authentication-element-rename-2026-11-07|May 27 Dahlia rename]] — preserves standard creation strings and behavior
- [[raw/stripe-changelog-dahlia-2026-05-27-add-contact-details-element-to-checkout-2026-11-07|May 27 Dahlia Checkout Sessions addition]] — version-linked email collection, validation and Link sign-in

## Raw Sources

- [[raw/stripe-payments-elements-contact-details-element-2026-12-29|December 29, 2026 · Contact Details Element]]

- [[raw/stripe-payments-elements-contact-details-element-2026-11-07|payments/elements/contact-details-element · 2026-11-07]]

- [[raw/stripe-payments-link-elements-link-2026-11-07|November 7, 2026 Link with Web Elements overview]] — full capture including per-surface integration guidance
- [[raw/stripe-elements-link-2025|May 8, 2026 Link Authentication Element guide]] — verbatim webpage content (134 lines)
