---
title: "Stripe Express Checkout Element"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/elements/express-checkout-element"
raw_files:
  - "stripe-js-elements-object-update-express-checkout-element-2026-12-29.md"
  - "stripe-js-custom-checkout-create-express-checkout-element-2026-12-29.md"
  - "stripe-elements-express-checkout-element-2026-12-29.md"
  - "stripe-js-elements-object-update-express-checkout-element-2026-11-07.md"
  - "stripe-js-custom-checkout-create-express-checkout-element-2026-11-07.md"
  - "stripe-elements-express-checkout-element-2026-11-07.md"
  - "stripe-express-checkout-element-2025.md"
tags: [stripe, elements, express-checkout, apple-pay, google-pay, paypal, link, klarna, amazon-pay, one-click-payments, wallet]
---

## December 29, 2026 · Update an Express Checkout Element

The December 29, 2026 Stripe.js reference documents additional cases where billing address collection defaults to off and a one-row default with automatic overflow. Developers use `element.update(options)` to merge supported options into an existing ordinary Express Checkout Element.

- `billingAddressRequired` defaults to `false` if creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`, or if a later update includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. Developers can explicitly override the default. Stripe recommends collecting billing addresses for fraud prevention.
- With the default `layout.overflow` of `auto`, `maxRows: 0` renders one row and moves remaining buttons into the overflow menu. To show every button without a menu, set `overflow: 'never'`. The resulting configuration cannot contain a positive `maxRows`. Because updates merge with existing settings, explicitly set `maxRows: 0` when switching from a positive limit. Omitting it does not establish that the limit is cleared. `maxColumns: 0` remains unlimited.
- Shipping allows all countries by default. Use two-letter country codes to restrict destinations. If `shippingAddressRequired` is `true`, supply valid `shippingRates` at creation or through `click` or `shippingaddresschange`. The `shippingaddresschange` event is unavailable for Elements with Checkout Sessions, where the Session manages shipping address changes.
- `paymentMethodOrder` overrides dynamic ordering by prioritizing listed displayable methods, appending other displayable methods and ignoring unavailable entries. Developers can request email and phone. Even with `phoneNumberRequired` set to `true`, PayPal supplies no phone number and Google Pay provides one only on a best-effort basis.

November 7, 2026 listed seven creation options that made `billingAddressRequired` default to `false` for the ordinary Express Checkout Element. December 29, 2026 adds `shippingRates` to that creation list and explicitly includes later updates with `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Both retain the `true` fallback and explicit override (November lines 18–26, December lines 18–26). November described `maxRows: 0` as unlimited. December documents one row with `overflow: 'auto'` and directs developers to `overflow: 'never'` to display every button without a menu. Both retain unlimited columns at `maxColumns: 0`, prohibit positive `maxRows` with `never` and describe updates as merging into existing settings. Consequently, when switching from a positive row limit to `never`, explicitly reset `maxRows` to `0` (November lines 9–10 and 29–38, December lines 9–10 and 29–38). These edits establish no runtime rollout date or affected Stripe.js package version.

Evidence — [[raw/stripe-js-elements-object-update-express-checkout-element-2026-12-29|Update an Express Checkout Element, December 29]] · Update an Express Checkout Element, lines 7–13 for instance updates, 14–28 for shipping countries and billing and email collection, 29–38 for layout, 39–44 for method ordering and 45–54 for phone and shipping requirements. December 29, 2026 Shippingaddresschange event, lines 9–11 for the Checkout Sessions exclusion.

Related December 29 guidance — [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingaddresschange event|Shippingaddresschange event]] · [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingratechange event|Shippingratechange event]]

## December 29, 2026 · Create an Express Checkout Element

The December 29 Stripe.js Checkout Elements reference documents one row of Express Checkout buttons by default, with remaining buttons in the overflow menu. Developers can use `checkout.createExpressCheckoutElement(options?: object)` to create the Element and configure its layout and payment methods.

- With `layout.overflow` set to its default `auto`, the default `maxRows` of `0` renders one row. To show every eligible button without a menu, set `overflow: 'never'` and omit `maxRows` or leave it at `0`. The default `maxColumns` of `0` still means unlimited.
- `paymentMethods` now lists `klarna`. Stripe merges these options with availability rules based on Dashboard and Checkout Session settings. Apple Pay and Google Pay `always` still require a supported platform. Non-Safari desktop Apple Pay requires `paymentMethods.applePay` set to `always`.

November 7, 2026 described `maxRows: 0` as unlimited. December 29, 2026 documents one row with the default `overflow: 'auto'` and directs developers to `overflow: 'never'` to show every button without a menu. Both prohibit a positive `maxRows` with `never` and retain unlimited columns at `maxColumns: 0` (both captures, lines 36–42). December adds `klarna` under `paymentMethods` (November lines 49–70, December lines 49–71). Both already listed Klarna theme and button type options (lines 17–32). The edits establish neither a runtime change date nor new Klarna eligibility.

Evidence — [[raw/stripe-js-custom-checkout-create-express-checkout-element-2026-12-29|Create an Express Checkout Element, December 29]] · Create an Express Checkout Element, lines 7–12 for creation, 13–32 for button styling, 33–42 for layout, 43–48 for ordering and 49–71 for payment method settings.

Related — [[stripe]] · [[stripe-checkout]]

## December 29, 2026 · Express Checkout Element

Stripe documents conditional Link support in Express Checkout Element in-app webviews. Link must be able to complete without a pop-up, or the host app must support Link pop-ups. Standard browser and payment method eligibility still apply.

- Register the domain in both sandbox and live mode. Check Dashboard activation where required, browser and currency support, and customer setup. Apple Pay and Google Pay `always` settings can relax wallet setup requirements but cannot override unsupported platforms or currencies.
- Use `availablepaymentmethodschange` to check display availability and provide another payment option when no wallets are available. The event does not establish payment completion.

On 2026-11-07, Link was listed as unsupported in webviews. On 2026-12-29, the table permits Link when it can complete without a pop-up or the app supports Link pop-ups. Both captures retain standard eligibility requirements and the same availability check (both lines 89–96 and 316–377). The Checkout Sessions guide moved to `/payments/checkout/express-checkout-element.md`, and the Payment Intents guide dropped `?payment-ui=elements` from `/elements/express-checkout-element/accept-a-payment.md` (both lines 38–40). The Payment Element HTML example removes a duplicate creation call, and the coding-agent CLI instructions switch from global npm installation to an operating-system installation script and a new terminal (both lines 9–11). These edits establish no new Express Checkout integration requirement or rollout date.

Evidence — [[raw/stripe-elements-express-checkout-element-2026-12-29|Express Checkout Element, December 29]] · Payment methods, lines 44–55. Supported browsers and In-app webview support, lines 63–96. Customize payment methods and Check available payment methods, lines 301–377.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-js-elements-object-update-express-checkout-element-2026-12-29|December 29, 2026 · Update an Express Checkout Element]]

- [[raw/stripe-js-custom-checkout-create-express-checkout-element-2026-12-29|December 29, 2026 · Create an Express Checkout Element]]

- [[raw/stripe-elements-express-checkout-element-2026-12-29|December 29, 2026 · Express Checkout Element]]

- [[raw/stripe-js-elements-object-update-express-checkout-element-2026-11-07|Ordinary Express Checkout Element update (2026-11-07)]]
- [[raw/stripe-js-custom-checkout-create-express-checkout-element-2026-11-07|Checkout Sessions Express Checkout factory (2026-11-07)]]
- [[raw/stripe-elements-express-checkout-element-2026-11-07|November 7, 2026 Express Checkout Element overview]]
- [[raw/stripe-express-checkout-element-2025|April 21, 2026 Express Checkout Element overview]]
