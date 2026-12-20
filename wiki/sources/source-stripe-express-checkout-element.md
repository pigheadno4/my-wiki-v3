---
title: "Stripe Express Checkout Element"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/express-checkout-element"
raw_files:
  - "stripe-js-elements-object-update-express-checkout-element-2026-11-07.md"
  - "stripe-js-custom-checkout-create-express-checkout-element-2026-11-07.md"
  - "stripe-elements-express-checkout-element-2026-11-07.md"
  - "stripe-express-checkout-element-2025.md"
tags: [stripe, elements, express-checkout, apple-pay, google-pay, paypal, link, klarna, amazon-pay, one-click-payments, wallet]
---

## Overview

The Express Checkout Element presents one-click buttons for six built-in methods: Link, Apple Pay, Google Pay, PayPal, Klarna, and Amazon Pay. The November 7, 2026 product page adds a custom-payment-method button route, a more specific browser/webview matrix, and an `availablepaymentmethodschange` availability example. The April 21 capture remains dated historical evidence for its `ready`/`availablePaymentMethods` example. Neither overview names exact Stripe.js/React package versions for the event change, proves that `ready` was removed, or demonstrates a payment completion.

## Availability and setup

Buttons appear only when a method is active, supported, and set up for the actual customer environment. Dashboard activation, browser and currency support, customer wallet setup, and domain registration in **both sandbox and live mode** still matter. Stripe sorts eligible buttons by relevance; merchant country comes from the publishable key, and changing it requires unmounting the Element, updating the key, then remounting. Shipping collection requires creation options. The demo's displayed buttons are only examples, not merchant or device eligibility proof.

The **November** availability pattern is `availablepaymentmethodschange` with a `paymentMethods` payload, or React `onAvailablePaymentMethodsChange={({ paymentMethods }) => ...}`. Use it to decide whether to show a fallback such as Payment Element when no wallet is available, or whether to hide the ECE container until a method is available. The **April** page instead used `ready`, `availablePaymentMethods`, and React `onReady` for that purpose. Preserve the dated API-shape difference; this page does not establish package-version transition, deprecation of `ready` for every purpose, or successful wallet execution. November raw lines 316–377; April raw lines 301–361.

## Browser and webview matrix

The November browser table (raw lines 63–81) lists Firefox desktop Apple Pay as supported **subject to** `paymentMethods.applePay: 'always'` on non-Safari desktop browsers. April's Firefox row said unsupported and its desktop Chromium footnote additionally said macOS-only. The November footnote omits that operating-system condition; omission does not prove Windows/Linux or every desktop OS is eligible. Other browser distinctions remain: Firefox desktop lacks Link and Klarna; Safari Google Pay requires `always`; Chrome on Android lacks Apple Pay; iOS 16+ Firefox/Edge have narrower PayPal/Amazon/Klarna coverage than Chrome. In an iframe, the Apple Pay origin rule and Safari 17+ `allow="payment"` exception remain at November line 77.

| Method | November in-app webview support |
| --- | --- |
| Apple Pay | Eligible iOS webviews, subject to standard Apple Pay requirements |
| Google Pay | Eligible environment **and** no popup required; Android host app must support Payment Request API |
| Link, PayPal, Klarna, Amazon Pay | Marked unsupported |

Webview support is additional to standard browser and method eligibility. The April blanket limited-webview warning is historical. The November page suggests native iOS/Android SDKs for mobile apps; it does not claim that a table check, an availability event, or a mounted button proves a payment will complete. November raw lines 83–96; April raw line 78.

## Button controls and styling

The default layout is a space-dependent grid with overflow when needed; `layout` controls rows/columns/overflow. `buttonType` differs by wallet: Apple Pay has `plain`, `buy`, `check-out`, `subscribe`, `donate`, and others; Google Pay has `plain`, `buy`, `checkout`, `pay`, `subscribe`, and others; PayPal has `paypal`, `checkout`, `buynow`, `pay`; Klarna has `continue`, `pay`; Link and Amazon Pay each have one type. See November raw lines 98–211 for exact lists and example.

Wallet logos and brand colors are controlled by each method. The supported styling controls are button height, border radius through Appearance, and per-method button themes. Apple Pay offers `black`, `white`, `white-outline`; Google Pay `black`, `white`; PayPal `gold`, `blue`, `silver`, `white`, `black`. Klarna themes and compatible theme selection are described at November raw lines 213–299.

For built-in methods, Dashboard activation, `paymentMethodOrder`, layout, and Apple/Google Pay `paymentMethods.*` `never`/`always` can affect display. `always` does **not** override unsupported platform or currency conditions. The page notes Finland and Sweden debit-before-credit presentation rules. November raw lines 301–314.

The November overview says `customPaymentMethods` on `stripe.elements()` can add custom method buttons to the row. A button does not appear if the ID is not a valid Dashboard-configured `cpmt_` ID or `handleRender` throws. The April overview's “can't specify which methods” sentence predates that support. Separately, a versioned `@stripe/stripe-js@9.14.0` beta declaration in [[source-github-stripe-js]] identifies a typed embedded custom-method surface; neither the product page nor that type declaration proves a given account's cohort, production rollout, or successful rendering. November raw lines 55 and 301–312; April raw line 289.

- [[raw/stripe-js-elements-object-create-express-checkout-element-2026-11-07]] — November 2026 raw reference — Create the Express Checkout Element.

### November 2026 Checkout Sessions Express Checkout factory

The standalone browser reference documents `checkout.createExpressCheckoutElement(options?: object)` on the Checkout Elements SDK, within the [[source-stripe-js-custom-checkout|Checkout Sessions browser chapter]]. The [[source-stripe-express-checkout-element-accept-payment|April acceptance guide]] covers mounting and confirmation, with a separate PaymentIntent-backed `elements.create` integration (2026-11-07 factory raw lines 5–12).

- The button height defaults to 44 px, with a 40–55 px override. When omitted, button themes derive from Appearance. The default button types shown are Apple Pay `plain`, Google Pay `buy`, PayPal `paypal` and Klarna `pay`. Styling options describe presentation (factory raw lines 13–32).
- The grid adapts to available space and button count. A zero row or column limit means unlimited, and overflow defaults to `auto`. A positive `maxRows` cannot be combined with `overflow: 'never'`. The archive leaves the exception type unspecified (factory raw lines 33–42).
- The default method order is dynamic. An explicit `paymentMethodOrder` puts the listed renderable methods first, appends other renderable methods, and ignores choices that cannot display. `paymentMethods` merges with availability logic based on Dashboard and Checkout Session settings. Apple Pay and Google Pay `always` still require a supported platform. Non-Safari desktop Apple Pay also requires `paymentMethods.applePay: 'always'` (factory raw lines 43–70).

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — express checkout element.

### November 2026 ordinary Express Checkout Element update

`element.update(options)` merges supported options into an existing ordinary Express Checkout Element configuration. This instance method has its own option list. See the separate [[source-stripe-js#November 2026 Elements group update|Elements group update]] for group settings and the [[source-stripe-express-checkout-element#November 2026 Checkout Sessions Express Checkout factory|Checkout SDK factory]] for its construction options. See update-reference lines 5–17.

- `allowedShippingCountries` limits shipping with two-letter country codes. If `shippingAddressRequired` is true, supply valid `shippingRates` through the creation options, the `click` event, or the [[source-stripe-express-checkout-element-accept-payment#November 2026 standard Elements shipping address event|ordinary shipping address event]]. See lines 14–17 and 51–54.
- `billingAddressRequired` defaults to false if `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `emailRequired`, `applePay`, `lineItems`, or `business` was supplied at creation. Otherwise it defaults to true. It can be overridden. The instance can request email or phone. PayPal supplies no phone and Google Pay provides phone on a best-effort basis. See lines 18–28 and 45–50.
- In `layout`, row and column limits of zero mean unlimited. Overflow defaults to `auto` and `overflow: 'never'` cannot be combined with a positive `maxRows`. `paymentMethodOrder` gives listed displayable methods priority, appends other displayable methods, and ignores entries that will not display. See lines 29–44.

## Related

- [[stripe-express-checkout-element]] — concept, integration routes, and version-qualified notes.
- [[source-stripe-express-checkout-element-accept-payment]] — Checkout Sessions and Payment Intents integration, confirmation and collection details.
- [[source-stripe-express-checkout-element-migration]] — Payment Request Button migration.

## Raw Sources

- [[raw/stripe-js-elements-object-update-express-checkout-element-2026-11-07|Ordinary Express Checkout Element update (2026-11-07)]]
- [[raw/stripe-js-custom-checkout-create-express-checkout-element-2026-11-07|Checkout Sessions Express Checkout factory (2026-11-07)]]
- [[raw/stripe-elements-express-checkout-element-2026-11-07|November 7, 2026 Express Checkout Element overview]]
- [[raw/stripe-express-checkout-element-2025|April 21, 2026 Express Checkout Element overview]]
