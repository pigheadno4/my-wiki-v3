---
title: "Stripe Checkout Elements: Build a Checkout Page (Quickstart)"
type: source
date_ingested: 2026-04-21
date_updated: 2026-12-29
original_format: notes
canonical_url: "https://docs.stripe.com/payments/quickstart"
raw_files:
  - "stripe-payments-quickstart-2026-12-29.md"
  - "stripe-payments-quickstart-2026-11-07.md"
  - "stripe-js-custom-checkout-init-2026-11-07.md"
  - "stripe-changelog-endive-2026-09-30-block-custom-checkout-confirmation-pending-updates-2026-11-07.md"
  - "stripe-checkout-elements-quickstart-2025.md"
tags: [stripe, checkout, elements, checkout-elements, react, useCheckout, CheckoutElementsProvider, adaptive-pricing, payment-element]
---

## December 29, 2026 · Build a customized payment page

Build a payment page on your website by creating a Checkout Session with `ui_mode=elements` on your server and using its client secret to initialize Checkout and confirm payment in HTML or React. On return, retrieve the Session through your server and display the payment status.

- Keep the secret or restricted API key on the server. In production, validate requests and payment-method configuration, enforce access controls and limit repeated Session creation before returning the client secret. Load Stripe.js directly from `js.stripe.com` without bundling or self-hosting it (L177–185, L207–229).
- For delayed payments, check payment status and handle webhooks before granting paid access. Verify signatures before acting on incoming events and fulfill paid orders after payment succeeds (L321–330, L1700–1702).

> [!warning] Contradiction
> The December React return example still displays `Payment succeeded` solely when `data.status` is `complete`, even though the guide says payment can still be processing (L327–330, L1374–1389). The earlier wiki summary also described `useCheckout()` and polling. Both captures show `useCheckoutElements()` and a lookup on mount (November 7, L1280, L1333–1375 and December 29, L1302, L1349–1391).

On November 7, 2026, the guide required server-side Session creation and described `complete` as payment success (L161–165, L301–308). On December 29, 2026, it added production endpoint protections and explained that `complete` can include processing payments, with explicit guidance on delayed access and webhook signature verification (L177–185, L321–330). Both retained client-side confirmation and webhook fulfillment after payment success (November L7, L1681–1683 and December L7, L1700–1702).

Evidence — [[raw/stripe-payments-quickstart-2026-12-29|Build a customized payment page, December 29]] · L177–203 for Session creation and modes, L235–249 and L1302–1338 for client readiness, L319–330 and L1374–1389 for return status, L1666–1672 for optional local webhook forwarding.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · payments/quickstart

The November 7, 2026 web quickstart recommended Checkout Sessions with the Payment Element for most integrations. It illustrated server-created `ui_mode=elements` Sessions with separate HTML and React clients, client-side confirmation, return-page status retrieval and optional customer, tax and currency features.

- The server created the Session using a secret or restricted API key and returned its `client_secret` to the browser. The guide used a Price ID or inline `price_data`, with `payment` for one-time purchases, `subscription` for recurring prices and `setup` for saving details without an initial payment. The merchant hosted the `return_url` containing `{CHECKOUT_SESSION_ID}`, which Checkout replaced before redirecting (L161–183).
- PCI compliance remained a shared responsibility. React Stripe.js or Stripe.js sent payment details directly to Stripe without passing through the merchant server. The guide required loading Stripe.js from `js.stripe.com` and prohibited bundling or self-hosting the script. The browser used a publishable key. The samples warned against putting keys in code or submitting personally identifiable information with public sample test keys (L187–209, L427–431, L1235–1241).
- The HTML example initialized `stripe.initCheckoutElementsSdk` with the Session secret promise, mounted the Payment Element and updated the submit button from `session.canConfirm` and the Session total. It obtained actions through `checkout.loadActions()` and submitted with `actions.confirm()` (L7, L1106–1162).
- The React example called `loadStripe` outside component render, passed the client secret to `CheckoutElementsProvider` from `@stripe/react-stripe-js/checkout` and used `useCheckoutElements()`. It handled loading and initialization errors before calling `checkout.confirm()`. Both clients displayed immediate confirmation errors and otherwise described a redirect, potentially through an intermediate authorization site (L229, L1151–1162, L1229–1310).
- The Contact Details Element collected and validated email and supported Link sign-in. Session creation with `customer_email`, `customer` or a customer-configured Accounts v2 ID in `customer_account` supplied an immutable email and allowed omission of that Element. `defaultValues.email` allowed editing. An already validated email could also be supplied through `updateEmail` or confirmation (L231–249, L352–357).
- Offering payment method saving required `saved_payment_method_options.payment_method_save=enabled` and an existing `customer` or customer-configured `customer_account`, or `customer_creation=always` to create a customer for each completed Session (L383–401).
- Shipping address collection required `allowed_countries` using two-letter ISO codes. `US` and `CA` were examples. The tax walkthrough combined Dashboard activation, `automatic_tax.enabled=true` and address collection. Adaptive Pricing required Dashboard enablement, an eligible settlement currency for the merchant of record, Session enablement and client-side `adaptivePricing.allowed=true`. The Currency Selector offered currency choice and exchange-rate disclosure (L359–381, L403–425).
- On return, the guide called for an immediate server lookup using the Session ID from the URL. The examples used a `/session-status` query parameter or a JSON POST body for `/status.php`. The server expanded `payment_intent` and `subscription` and returned Session and payment statuses plus applicable Intent or Subscription details. The React example performed a lookup on mount and displayed a retry message for non-`complete` results. The prose recommended remounting for `open` (L287–308, L485–496, L758–765, L1166–1184, L1343–1375).
- Server examples covered Node.js, Ruby, Python, PHP, Go, Java and .NET. Ruby, Python and PHP explicitly selected `2026-10-28.endive`. Separate manifests paired `@stripe/react-stripe-js` and `@stripe/stripe-js` at `^3.7.0` and `^7.3.0`, or `^6.0.0` and `^9.0.0`. Repeated line items, URLs and client declarations represented alternatives and did not establish one runnable configuration (L433–476, L522–523, L564, L628, L703, L1107–1118, L1189–1190, L1214–1215, L1242–1255, L1440–1448).
- The test walkthrough paired return-page navigation with a successful payment in the test Dashboard and supplied success, authentication and decline scenarios. The next-step links pointed to separate implementation guides, including webhook fulfillment after payment success (L330–342, L1675–1703).

> [!warning] Contradiction
> The earlier summary described `useCheckout()` and polling. The November example used `useCheckoutElements()` and an initial status request. Its prose equated `complete` with payment success and `open` with failure or cancellation, while its React component selected success messaging solely from Session status (L301–308, L1280, L1355–1375). The Checkout concept distinguishes Session completion from payment success and allows an open Session to remain in progress. For paid orders, verify `payment_status=paid` server-side or await asynchronous success when pending, and handle asynchronous failure separately. The quickstart itself directed fulfillment to a webhook after payment success (L1681–1683).

- [[stripe]]

## Summary

Complete quickstart guide for building a checkout page using Stripe's Checkout Elements integration (`ui_mode: 'elements'`): Checkout Sessions API on the server + React Elements client. Covers full server setup, client wiring, payment confirmation, return page handling, and optional features (Stripe Tax, Adaptive Pricing, address collection).

## Key Takeaways

- **`ui_mode: 'elements'`** on session create — activates Checkout Elements path
- **Client package**: `@stripe/react-stripe-js/checkout` (separate from `@stripe/react-stripe-js`)
- **`CheckoutElementsProvider`**: wraps routes; receives `clientSecret`, `elementsOptions`, `adaptivePricing`
- **`useCheckout()` hook**: central hook; returns `checkoutState.type` (`loading`/`error`/ready) + `checkout` object
- **`checkout.confirm()`**: completes payment; `checkout.canConfirm`: boolean for gating submit button
- **`checkout.total.total.amount`**: live total for display (handles Adaptive Pricing conversions)
- **Return page**: poll `/session-status` → `session.status` = `complete` (success) or `open` (remount)
- **Adaptive Pricing**: `adaptivePricing: { allowed: true }` in provider + `CurrencySelectorElement`

### September 2026 Endive Stripe.js Checkout canConfirm during updates

The September 30, 2026 Stripe.js notice for Elements with Checkout Sessions says `canConfirm` is `false` while any Custom Checkout server update is queued or in progress. Previously, pending updates did not change that flag. After all updates finish, the flag reflects ordinary readiness and can still be `false` (changelog raw lines 5–13).

Allow confirmation only while `canConfirm` is `true`. Update the confirmation control when the flag changes and use the refreshed information when requests resolve. The notice covers the hosted client readiness signal and gives no direct REST version header, package minimum, behavior after an update failure, or server-side rejection contract (raw lines 9–17). See [[stripe-checkout#Checkout Sessions vs Payment Intents (for Elements)|Checkout integration scopes]] and [[stripe-index#Stripe API changelog navigation|API changelog navigation]].

- [[raw/stripe-js-custom-checkout-run-server-update-2026-11-07]] — November 2026 raw reference — Run server update.

- [[source-stripe-js-custom-checkout-session-object]] — November 2026 Stripe guide — The Session object.

- [[raw/stripe-js-custom-checkout-validate-elements-2026-11-07]] — November 2026 raw reference. Validate all mounted inputs without confirming, then check the separate Session canConfirm for required-input readiness.

## Integration Architecture

```
Server                           Client
──────                           ──────
POST /create-checkout-session    CheckoutElementsProvider
  → stripe.checkout.sessions       clientSecret (Promise)
    .create({                       adaptivePricing.allowed: true
      ui_mode: 'elements',        
      return_url: '...{CHECKOUT_SESSION_ID}',
      automatic_tax: {enabled:true},
    })                           useCheckout() hook
  ← { clientSecret }               checkout.confirm()
                                   checkout.canConfirm
GET /session-status              Complete.jsx
  → sessions.retrieve(id,          fetch /session-status
      {expand:['payment_intent']})  status: complete → success
  ← { status, payment_status,       status: open → remount
      payment_intent_id,
      payment_intent_status }
```

- [[source-github-stripe-js#March 2026 Dahlia Stripe.js Checkout initialization migration]] — 2026-03-25.dahlia Stripe.js release. Dated hosted Elements and Form initialization and React providers.

- [[source-stripe-js-custom-checkout]] — November 2026 Stripe guide — Elements with the Checkout Sessions API.

### November 2026 Stripe.js Checkout Elements SDK initialization

For composed Checkout Elements, `stripe.initCheckoutElementsSdk(options?: object)` accepts a Checkout Session `clientSecret` or a promise that resolves to it. This is the hosted browser method for the Checkout Elements path. The React provider and exact package declarations above have their own scope. See the [[source-stripe-js-custom-checkout#Initialize the Checkout SDK and load actions|Checkout Sessions browser chapter]] for the separate Form initializer and subsequent actions (2026-11-07 initializer raw lines 5–16).

- `elementsOptions` controls appearance, fonts, the skeleton loader, saved-payment-method display and consent, and the address sync checkbox. The loader defaults to `auto`. When both Billing and Shipping Address Elements share an Elements instance, `syncAddressCheckbox` chooses the Element showing the sync option and defaults to `billing` (initializer raw lines 17–38).
- `savedPaymentMethod.enableRedisplay` controls redisplay of the customer's saved methods, while `enableSave` controls collection of consent to save a method. Both default to `auto` in the captured method and previously defaulted to `never` before Clover. See [[source-stripe-save-during-payment-elements#September 2025 Clover Stripe.js saved payment method defaults|the Clover saved-payment-method release note]] for the dated default change (initializer raw lines 25–30).
- `adaptivePricing.allowed` defaults to `false` and additional Adaptive Pricing setup is required. `defaultValues` can prefill billing and shipping addresses, email and phone in the Session and related Elements (initializer raw lines 39–85).

## Elements Used

| Element | Purpose |
| --- | --- |
| `PaymentElement` | Main payment form (40+ methods) |
| `BillingAddressElement` | Billing address collection |
| `ShippingAddressElement` | Shipping address collection |
| `CurrencySelectorElement` | Adaptive Pricing currency chooser |

- [[raw/stripe-js-custom-checkout-element-events-2026-11-07]] — November 2026 raw reference — Listen to Elements events.

- [[raw/stripe-js-custom-checkout-element-events-on-change-2026-11-07]] — November 2026 raw reference — Change event.

- [[raw/stripe-js-custom-checkout-element-events-on-escape-2026-11-07]] — November 2026 raw reference — Escape event.

- [[raw/stripe-js-custom-checkout-element-events-on-focus-2026-11-07]] — November 2026 raw reference — Focus event.

- [[raw/stripe-js-custom-checkout-element-events-on-loaderror-2026-11-07]] — November 2026 raw reference — LoadError event.

- [[raw/stripe-js-custom-checkout-element-events-on-loaderstart-2026-11-07]] — November 2026 raw reference — LoaderStart event.

- [[raw/stripe-js-custom-checkout-get-payment-element-2026-11-07]] — November 2026 raw reference — Get the Payment Element.

- [[raw/stripe-js-custom-checkout-get-shipping-address-element-2026-11-07]] — November 2026 raw reference — Get the Shipping Address Element.

## Key Imports

```js
// All from @stripe/react-stripe-js/checkout (NOT @stripe/react-stripe-js)
import { CheckoutElementsProvider } from "@stripe/react-stripe-js/checkout";
import {
  PaymentElement,
  BillingAddressElement,
  ShippingAddressElement,
  CurrencySelectorElement,
  useCheckout,
} from "@stripe/react-stripe-js/checkout";
```

## Session Status Handling

`/session-status` returns `payment_intent_id` and `payment_intent_status` (via `expand: ['payment_intent']`) in addition to `session.status` and `session.payment_status`.

- [[source-stripe-js-custom-checkout-confirm]] — November 2026 Stripe guide — Confirm the Checkout Session.

## Optional Features

| Feature | Server param | Client |
| --- | --- | --- |
| Tax | `automatic_tax: { enabled: true }` | `BillingAddressElement` |
| Billing address | `billing_address_collection: 'auto'` | `BillingAddressElement` |
| Shipping address | `shipping_address_collection.allowed_countries` | `ShippingAddressElement` |
| Adaptive Pricing | Dashboard setting | `adaptivePricing: { allowed: true }` + `CurrencySelectorElement` |
| Prefill email | `customer_email` or `customer` | Remove `updateEmail` if using `customer` |

- [[raw/stripe-js-custom-checkout-update-email-2026-11-07]] — November 2026 raw reference — Update the Customer's email address.

## Test Cards

| Scenario | Card |
| --- | --- |
| Success | `4242 4242 4242 4242` |
| 3DS required | `4000 0025 0000 3155` |
| Declined | `4000 0000 0000 9995` |

## Related Pages

- [[stripe-checkout]] — Stripe Checkout concept page (Checkout Elements = ui_mode: 'elements')
- [[source-stripe-elements-advanced-payments]] — Checkout Sessions vs Payment Intents comparison for Elements
- [[source-stripe-checkout-sessions]] — Checkout Sessions API deep dive

- [[raw/stripe-js-custom-checkout-custom-checkout-elements-2026-11-07]] — November 2026 raw reference — Use Elements with the Checkout Sessions API.

- [[raw/stripe-js-custom-checkout-element-events-on-focus-2026-11-07]] — November 2026 raw reference — Focus event.

- [[raw/stripe-js-custom-checkout-events-2026-11-07]] — November 2026 raw reference — Checkout events.

## Raw Sources

- [[raw/stripe-payments-quickstart-2026-12-29|December 29, 2026 · Build a customized payment page]]

- [[raw/stripe-payments-quickstart-2026-11-07|payments/quickstart · 2026-11-07]]

- [[raw/stripe-js-custom-checkout-init-2026-11-07|Stripe.js Checkout Elements SDK initialization (2026-11-07)]]
- [[raw/stripe-changelog-endive-2026-09-30-block-custom-checkout-confirmation-pending-updates-2026-11-07|September 2026 Endive Stripe.js Checkout canConfirm during updates]]
- [[stripe-checkout-elements-quickstart-2025]] — Full Checkout Elements quickstart: server setup, CheckoutElementsProvider, useCheckout hook, all 4 elements, return page, Adaptive Pricing, Stripe Tax, address collection, test cards
