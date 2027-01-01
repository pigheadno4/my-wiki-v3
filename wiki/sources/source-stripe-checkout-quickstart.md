---
title: "Stripe Checkout Quickstart — Hosted & Embedded"
type: source
date_ingested: 2026-11-09
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/checkout/quickstart"
raw_files:
  - "stripe-checkout-embedded-quickstart-2026-12-29.md"
  - "stripe-checkout-quickstart-2026-12-29.md"
  - "stripe-checkout-embedded-quickstart-2026-11-07.md"
  - "stripe-changelog-dahlia-2026-03-25-rename-init-embedded-checkout-to-create-embedded-checkout-page-2026-11-07.md"
  - "stripe-changelog-clover-2025-09-30-remove-redirect-to-checkout-2026-11-07.md"
  - "stripe-checkout-quickstart-2026-11-07.md"
  - "stripe-checkout-quickstart-2025.md"
  - "stripe-checkout-embedded-quickstart-2025.md"
tags: [stripe, checkout, checkout-sessions, quickstart, payment, subscription, react, node]
---

## December 29, 2026 · Embed a checkout page in your site

Merchants can embed a full Checkout page on their website by creating a server-side Checkout Session with `ui_mode=embedded_page` and returning its `client_secret` to the browser. The December 29 guide requires Stripe CLI v1.51.0 or later for its optional local webhook forwarding example and adds `--all-snapshot`.

- Keep the secret or restricted API key, prices and availability on the server. Use predefined Price IDs and select `payment` for one-time payments, `subscription` for recurring payments or `setup` for future payment setup.
- Initialize Stripe.js with a publishable key and load the script directly from `js.stripe.com` without bundling or self-hosting it. The HTML example uses `stripe.createEmbeddedCheckoutPage` with `fetchClientSecret`. React uses `EmbeddedCheckoutProvider` and `EmbeddedCheckout`. Avoid nesting Checkout inside another iframe because some payment methods require redirects.
- In the guide’s redirect flow, include `{CHECKOUT_SESSION_ID}` in the merchant-hosted `return_url`. Stripe replaces it before redirecting. Retrieve Session status on the server, remount Checkout for `open` and show confirmation for `complete`. Use a webhook to fulfill orders after payment succeeds.

On November 7, 2026, the optional development example used `stripe listen --forward-to localhost:3000/api/webhooks` without specifying a CLI minimum (lines 1294–1297). On December 29, 2026, it specifies Stripe CLI v1.51.0 or later and uses `stripe listen --all-snapshot --forward-to localhost:3000/api/webhooks` (lines 1310–1316). The destination and signing-secret startup command remain unchanged (November lines 1296–1302, December lines 1315–1321).

December adds Dashboard API key directions to installation steps, updates the future-payment setup link and rewords the Stripe.js description while retaining direct loading and the prohibition on bundling or self-hosting (November lines 11–155, 183, 199, December lines 11–171, 199, 215). Sample dependencies change from Node `stripe` 23.0.0 to 23.4.0, Python 16.0.0 to 17.2.0 and Go v87.0.0 to v87.3.0. The Go example uses creation-specific shipping and automatic-tax parameter types and changes how it presents `Mode` (November lines 390, 403, 516, 636–650, 678, December lines 406, 419, 532, 652–666, 694). One React project example changes `stripe` from `^8.202.0` to `^23.4.0` and Yarn to npm, while another retains `^8.202.0` and Yarn (November lines 809, 822, 961, 974, December lines 825, 838, 977, 990). These sample changes establish no universal SDK minimum. Server-side Session creation, return handling and fulfillment after payment success remain unchanged (November lines 157–183, 243–252, 1323, December lines 173–199, 259–268, 1342).

Evidence — [[raw/stripe-checkout-embedded-quickstart-2026-12-29|Embed a checkout page in your site, December 29]] · December 29, 2026, lines 173–241 for Session creation and mounting, 243–276 for return handling and signing secrets, 290–300 for testing, 306–351 for customization and customer handling, 745–772, 892–966 and 1043–1109 for HTML, React and Next.js examples, 1310–1323 for local webhook testing and 1340–1342 for fulfillment.

## December 29, 2026 · Full hosted page

The merchant creates a Checkout Session on the server and redirects the customer to Stripe’s hosted payment page using the returned URL. Show confirmation on return and wait for payment success before fulfilling the order.

- Keep prices and availability on the server. Let customers review or edit the order before redirecting them. Later changes require a new Session.
- Supply a publicly accessible `success_url`. The Next.js example uses `{CHECKOUT_SESSION_ID}` to retrieve the Session and display a confirmation for `complete`. Other examples use a static page or a query flag. None of these display choices establishes payment success.

On November 7, 2026, the optional local webhook example used `stripe listen --forward-to localhost:3000/api/webhooks` without a stated CLI minimum (lines 1094–1097). On December 29, 2026, it requires Stripe CLI v1.51.0 or later and adds `--all-snapshot` for the same destination (lines 1110–1116). The hosted redirect and payment-success condition for fulfillment remain unchanged (November lines 185–217, 1123 and December lines 201–233, 1142).

Evidence — [[raw/stripe-checkout-quickstart-2026-12-29|Full hosted page, December 29]] · December 29, 2026, lines 175–233 for Session creation and return, 338–348 and 857–909 for success-page variants, 1110–1121 for local webhook testing and 1140–1142 for fulfillment.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This entry routes two Stripe Checkout quickstarts: the **Stripe-hosted redirect** guide captured at this canonical URL on 2026-04-20 and 2026-11-07, and a separately captured **embedded page** guide from 2026-04-20. The hosted flow creates a Checkout Session on the server and redirects the customer to `session.url` for Stripe's prebuilt payment page. The November hosted capture adds explicit server-side inventory protection, an `integration_identifier` suggestion for comparing implementations, and the instruction to wait for payment success before fulfillment. It does not replace the separate embedded source.

> [!warning] Return-page boundary
> Hosted return-page URL parameters and success-page messaging are for customer display; a redirect or `?success=true` query string is not payment proof or authorization to ship. The November guide says to wait until payment succeeds before fulfilling. The older hosted Node/React URL-query example is a dated UI sample, not a verification flow; consult [[source-stripe-checkout-fulfillment]] for payment-status and delayed-method handling.

## Hosted quickstart

- **Session and server data:** Create the Checkout Session on the server. The Session controls line items, order amount and currency, and eligible payment methods. Keep sensitive inventory information such as price and availability on the server; use predefined Price IDs or server-defined `price_data`. The November guide suggests `integration_identifier` for comparing conversion between Checkout implementations or user segments, not as a required payment field (November lines 159–173).
- **Mode and redirect:** `mode='payment'` is for one-time payments, `subscription` for recurring payments, and `setup` for future payment setup. Supply a publicly accessible `success_url`; after creating the Session, redirect to its `url` (November lines 175–189; April lines 19–27, 59–66).
- **Order preview:** Let customers review or change the order before redirect. The guide says the order is then final and modifications require a new Session (November lines 191–209; April line 76).
- **Return and fulfillment:** The April React example checks `?success=true` and `?canceled=true` to choose display messages, with a local `package.json` proxy to `http://localhost:4242` (April lines 78–133). The November guide explicitly separates that return message from fulfillment until payment succeeds (November lines 215–217, 1121–1123). Its next-step event-destination guidance is not a claim that every `checkout.session.completed` event has paid funds.
- **Testing and customers:** Both captures include test-card examples for success, 3DS, and decline (April lines 135–141; November lines 239–247). Checkout creates a Customer when required, such as subscriptions, and otherwise uses guest customers unless configured with `customer_creation='always'`. An existing Customers v1 identity uses `customer`; when the merchant represents customers as customer-configured Accounts v2, the November guide says an Account ID can be passed as `customer_account` to prefill its associated email (April lines 143–148; November lines 288–298). This is conditional on that identity model, not a universal replacement for Customer IDs.
- **Options:** The hosted guide locates email prefill, submit text, address collection, automatic tax, appearance settings, payouts, refunds, customer management, and Adaptive Pricing in its customization and next-step sections (November lines 253–286, 1125–1139). Checkout studio is an optional build, preview, Dashboard configuration and monitoring route without writing code first (November lines 9–11, 1141–1143); the capture does not establish account-specific access or deployment outcomes.

### September 2025 Clover Stripe.js Checkout redirect removal

The September 30, 2025 Clover note removes Stripe.js support for `stripe.redirectToCheckout` in both client-only and client/server Checkout integrations. Stripe directs client-only integrations to [[source-stripe-payment-links|Payment Links]] and Buy Buttons. For a client redirect to an existing Checkout Session, it recommends a standard navigation method such as `window.location.href = session.url` or an equivalent for the environment.

The note gives no Stripe.js package threshold, REST version header, error payload, or observed redirect or payment result. The hosted quickstart above supplies the separate server-side Session creation and payment verification context.

## Embedded quickstart — separate 2026-04-20 capture

The embedded source is a distinct `?ui=embedded-form` page. Its dated sample uses `ui_mode='embedded_page'` and `return_url` with `{CHECKOUT_SESSION_ID}`, returns a Session `client_secret` from the server, then mounts `EmbeddedCheckoutProvider` and `EmbeddedCheckout` with `fetchClientSecret`. Its sample return page retrieves Session status and remounts an open Session. This embedded example is not evidence for the November hosted guide's implementation or current runtime behavior. See the embedded raw lines 11–19, 29–75, 80–120, 170–179.

### March 2026 Dahlia Stripe.js Embedded Checkout initialization

The March 25, 2026 Dahlia hosted Stripe.js changelog renames `stripe.initEmbeddedCheckout()` to `stripe.createEmbeddedCheckoutPage()` with the same options and return type. In this release the old method throws `IntegrationError`. Stripe illustrates `await stripe.createEmbeddedCheckoutPage({fetchClientSecret})` for the client-side Embedded Checkout initialization call.

This dated announcement covers the JavaScript method. The separate April embedded quickstart above documents its React example. The release leaves package minimums, affected React wrappers, and rollout timing unspecified. See [[stripe-checkout#Historical Stripe.js v9 API Transition and Delta|the separate Stripe.js package transition]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

## Embedded quickstart — separate 2026-11-07 capture

The November 7 embedded quickstart documents a full embedded Checkout page. Create the Checkout Session on the server with `ui_mode=embedded_page` using a secret or restricted key held on the server. Return the Session's `client_secret` to mount Checkout and keep inventory details such as price and availability on the server. Use predefined Price IDs for the products shown. `payment`, `subscription`, and `setup` select one-time payments, recurring payments, and future-payment setup, respectively. The guide's `return_url` points to a merchant-hosted page and contains `{CHECKOUT_SESSION_ID}`, which Stripe substitutes before redirecting (raw lines 157–183). See [[source-stripe-api-checkout-sessions-create#UI and URLs]] for the Create API's conditional URL requirements and [[stripe-checkout#3 Hosting Modes]] for the related integration routes.

The HTML example loads `https://js.stripe.com/endive/stripe.js` directly from Stripe, initializes it with a publishable key, calls `stripe.createEmbeddedCheckoutPage({fetchClientSecret})`, and mounts Checkout into a placeholder. The iframe sends payment information directly to Stripe over HTTPS. Avoid nesting it inside another iframe because some payment methods redirect. The React example uses `loadStripe`, `EmbeddedCheckoutProvider`, and `EmbeddedCheckout`, while the Next.js example passes its server action as `fetchClientSecret` to the provider (lines 185–225, 729–756, 876–906, 1027–1093). The raw stream flattens alternate backend, return URL, and client samples. Interpret the Endive loader and differing dependency manifests in their respective examples (lines 337–403, 729–809), with no universal package minimum established here.

The return page uses the Session ID to retrieve Session status server-side. In the example, `open` sends the customer back to retry and `complete` renders a success view (lines 227–252, 775–797, 907–948, 1067–1088). The separate fulfillment guidance calls for a webhook after payment succeeds (lines 1319–1323). Use [[source-stripe-api-checkout-sessions-object#Session status and payment status]] and [[source-stripe-checkout-fulfillment#Key Takeaways]] for payment-state and fulfillment authority.

- [[raw/stripe-js-embedded-checkout-mount-2026-11-07]] — November 2026 raw reference — Mount embedded Checkout.

## Detail locators

- The April hosted capture has a coherent Node/React sample and local proxy choice (lines 36–70, 78–133). The November capture flattens alternative backend/frontend examples into one text stream, with repeated headings, ports, `YOUR_DOMAIN` and `success_url` assignments, package versions, and placeholder values (lines 159–169, 219–237, 300–893). These fragments are variant-specific presentation, not one runnable program or a new universal Checkout API requirement.

## Related

- [[stripe-checkout]] — Checkout modes, payment status and fulfillment context.
- [[stripe]] — Stripe provider.
- [[source-stripe-checkout-sessions]] — Checkout Sessions API reference route.
- [[source-stripe-accept-a-payment]] — broader integration guide.

- [[source-stripe-checkout-form-quickstart#November 2026 Checkout Form quickstart]] — Checkout Form quickstart for the Elements Checkout Session mode.

## Raw Sources

- [[raw/stripe-checkout-embedded-quickstart-2026-12-29|December 29, 2026 · Embed a checkout page in your site]]

- [[raw/stripe-checkout-quickstart-2026-12-29|December 29, 2026 · Full hosted page]]

- [[raw/stripe-checkout-embedded-quickstart-2026-11-07|Embedded Checkout quickstart, 2026-11-07]]
- [[raw/stripe-changelog-dahlia-2026-03-25-rename-init-embedded-checkout-to-create-embedded-checkout-page-2026-11-07|March 2026 Dahlia Stripe.js Embedded Checkout initialization changelog]]
- [[raw/stripe-changelog-clover-2025-09-30-remove-redirect-to-checkout-2026-11-07|September 30, 2025 Clover Stripe.js Checkout redirect removal changelog]]
- [[raw/stripe-checkout-quickstart-2026-11-07|Stripe-hosted Checkout quickstart, 2026-11-07]] — expanded hosted guide with explicit server and fulfillment cautions.
- [[raw/stripe-checkout-quickstart-2025|Stripe-hosted Checkout quickstart, 2026-04-20]] — earlier Node/React example.
- [[raw/stripe-checkout-embedded-quickstart-2025|Embedded Checkout quickstart, 2026-04-20]] — separately captured embedded example.
