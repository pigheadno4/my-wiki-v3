---
title: "Stripe.js browser reference"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/js"
raw_files:
  - "stripe-js-elements-object-update-2026-11-07.md"
  - "stripe-js-2026-11-07.md"
tags: [stripe, stripe-js, elements, checkout-sessions, payment-intents, setup-intents]
---

## Overview

The 2026-11-07 `/js` capture maps [[stripe|Stripe]]’s browser library across [[stripe-elements|Elements]], [[stripe-checkout|Checkout]], [[stripe-payment-intents|PaymentIntents]] and [[stripe-setup-intents|SetupIntents]]. The locators below refer to the dated capture in Raw Sources. Hosted release behavior, npm loading and declarations, React bindings, and server REST endpoints have distinct scopes. The capture documents interfaces, version qualifiers and examples as archived. It establishes neither current entitlement nor a payment outcome.

## Hosted loader and initialization

Load Stripe.js directly from `js.stripe.com`. Use a publishable key to initialize Stripe, wait for async/deferred script execution before calls, and set `stripeAccount` only for Connect acting on a connected account. The initialization `apiVersion` override is available only in Stripe.js v3. Later releases pin the API version to the Stripe.js release. The capture describes the sandbox assistant as enabled by default for Elements with Checkout Sessions, and for Elements with Payment Intents on Clover or later. The npm module facilitates asynchronous hosted loading. See raw lines 9–80 and [[source-github-stripe-js|Stripe.js npm package evidence]].

## Ordinary Elements

| Surface | Browser behavior and archive locator |
| --- | --- |
| With an Intent | `stripe.elements` uses the PaymentIntent or SetupIntent client secret where specified. See lines 88–195. |
| Without an Intent | Deferred Payment and Express Checkout require `mode` and `currency`, and `amount` in payment or subscription mode. Match relevant options such as future use and capture method to the eventual Intent. Await `elements.submit()` for validation and wallet data before proceeding. Card brand and funding exclusions act as client validation. Amazon Pay and Klarna in Express Checkout use `createConfirmationToken` in place of `createPaymentMethod`, with installments separately constrained. See lines 203–707 and 1183–1189. |
| Group update and server refresh | Starting in Dahlia, `elements.update()` returns a Promise that resolves once the update applies to all rendered Elements. Listening for `update-end` is an alternative. `fetchUpdates()` reflects associated Intent updates in the Payment Element. The Payment Element’s own `update()` shallow-merges its options. See lines 715–723, 1150–1175 and 1576–1585. See also the [[source-stripe-js#November 2026 Elements group update\|November 2026 group update reference]]. |
| Input, wallet and lifecycle events | The Payment Element requires application-supplied billing details when required fields are disabled with `never`. Availability events can fire on initial render and later changes. For ordinary Express Checkout, a registered click handler resolves or rejects within one second. A cancel can follow confirmation. The documented shipping-address and rate change events exclude Checkout Sessions integrations. The contact component was formerly Link Authentication. For Element instances, await `ready` before common instance calls. Unmount allows remounting and destroy ends the instance’s lifecycle. See lines 1294–1377, 1857–1875, 2154–2176, 2291–2329, 2388–2453, 2548–2554, 2659–2668 and 3079–3201. |
| Address, Tax ID and specialized Elements | Ordinary Address Element `getValue()` validates and retrieves values, with the versioned `state` format below. Real-time Tax ID verification requires Tax Complete or Tax Custom and can emit `loaderror` for ineligible accounts. Issuing and other individual Elements have their own factories. See lines 2703–3066. |

### November 2026 Elements group update

`elements.update(options)` updates supported options on an existing ordinary [[source-stripe-js-elements-object|Elements group]]. In hosted Stripe.js Dahlia onward, the Promise resolves once all rendered Elements have applied the update. `update-end` is the alternative completion signal. This is separate from shallow updates on a Payment Element instance, fetching associated Intent updates with `elements.fetchUpdates()`, and deferred form and wallet collection with `elements.submit()`. See update-reference lines 5–15 and the group locator above.

- **Locale and Intent-related options.** Locale applies to Stripe text. Wallet and browser sheets and merchant labels follow their own language, and postal validation still follows the card's billing country. Use an ancestor's `dir="rtl"` for direction. Match `setupFutureUsage`, `captureMethod` and `onBehalfOf` to their corresponding Intent values where applicable. The update leaf covers `onBehalfOf` for Payment and Express Checkout and bars an update when used with the Card Element. See lines 16–61.
- **Deferred card installments.** Outside Dashboard payment-method management, `paymentMethodOptions.card.installments.enabled` needs `mode: 'payment'` and explicit `allowedPaymentMethodTypes`. Missing these settings causes an error, manual PaymentMethod creation is incompatible, and the selection UI depends on issuer and country support. See lines 58–61 and 156–166.
- **Appearance and methods.** Already loaded fonts are ignored. The allowed and excluded lists are separate. Custom methods must be registered in the Dashboard and accept one of `options` or the alias `payment`. See lines 393–401 and 406–432.
- **CustomerSession replacement wording.** The group reference lists `customerSessionClientSecret` for Payment and Address Elements. Its option prose spells the receiver `element.update()` when describing the removal of previous saved methods and rerendering of the Payment Element. The surrounding group method uses `elements.update(options)`; the spelling difference is part of this archived description. See lines 7–9 and 402–405.

## Checkout browser entry points

| Checkout UI | Browser entry point and archive locator |
| --- | --- |
| Full embedded Checkout page | `stripe.createEmbeddedCheckoutPage` exposes mount, unmount and destroy. The capture favors `fetchClientSecret` over the deprecated direct `clientSecret` option. `onComplete` applies to Sessions using `redirect_on_completion: if_required`. See lines 3337–3410. |
| Composable Checkout Elements | `stripe.initCheckoutElementsSdk` uses a Checkout Session client secret or Promise. The SDK exposes `loadActions` and separate Payment, Billing and Shipping Address, Express Checkout, Contact Details, Tax ID and Currency Selector factories. The save and redisplay options default to `auto` as documented from Clover, following `never` defaults before Clover. See lines 3412–3506, 3582–3604 and 4468–5074. |
| Single embedded Form | `stripe.initCheckoutFormSdk` uses a Checkout Session client secret or Promise. The SDK’s `createForm` combines payment, address and other UI. The Form lacks Appearance `rules`. Expanded is single-step. Compact is multi-step and labeled private preview. `setView` is compact-only and requires a view with `enabled: true` from the Form change payload. See lines 3508–3580 and 5076–5240. |

The Checkout Session view changes over time. Retrieve it via `getSession` or subscribe to Checkout’s `change` event. `validateElements` checks mounted input without establishing whether the Session can confirm. `canConfirm` is false for missing or invalid required data. On Endive and later it is also false during confirmation or while an asynchronous update is pending. A Checkout Session marked complete can still have payment processing in progress. See lines 3812–3820, 3926–3962, 4325–4336 and 4441–4460.

`actions.confirm` requires reading and displaying `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor`. The capture documents an error when that requirement is missed, default redirects after successful confirmation, the `if_required` alternative and distinct Express Checkout and Form confirmation input events. `actions.runServerUpdate` wraps an async server update and returns an error if the function fails to resolve within 20 seconds. Shipping, billing, email and phone are collected from the wallet for Express Checkout payments, independently of those Checkout update actions. See lines 3633–3714 and 3828–3918. See also [[source-stripe-js-custom-checkout|Stripe.js Checkout chapter]].

### Returned address state format

For ordinary Address Element `getValue({format})`, Checkout Billing and Shipping Address Element `getValue({format})`, and Form `getValue({address: {format}})`, `latin` returns `state` in Latin characters and `localized` uses the locale’s native script. When omitted, Clover and earlier use a browser-language heuristic. Dahlia and later default to `latin`. This applies to the returned state field. The Form read applies to billing and shipping addresses after mounting. See lines 2885–2900, 4959–4974, 4994–5009 and 5193–5210.

## React provider selection

The Checkout module pairs `CheckoutElementsProvider` with `useCheckoutElements` and `CheckoutFormProvider` with `useCheckoutForm`. Those hooks describe loading, error and success, with a Session view and actions upon success. The older `useCheckout` is deprecated in the capture. The ordinary module uses `Elements` with an Intent or its deferred configuration. `useStripe` and `useElements` can return null while loading. `ElementsConsumer` exposes the same instances via a render prop. See lines 5423–5503, 6018–6028, 7543–7599, 8639–8661, 8758–8942 and 9407–9459. See [[source-stripe-react-stripejs|React Stripe.js reference]].

## Direct PaymentIntent and SetupIntent browser methods

| Intent | Browser method family and archive locator |
| --- | --- |
| PaymentIntent | `stripe.confirmPayment` uses Element or manual confirmation data, handles required actions and by default redirects after success. The deferred path requires both the Elements instance and client secret. A previously collected ConfirmationToken ID or PaymentMethod ID in the documented parameters is exclusive with Elements. With `if_required` a successful non-redirect method resolves with `{paymentIntent}`. Method-specific confirmation can involve redirects, vouchers, QR codes, mandates, or polling. Locate the applicable requirement by method. The Customer Balance example distinguishes sufficiency, insufficient balance without funding, and insufficient balance with bank instructions. See lines 10805–14074, including 10812–10875 and 11815–11882. |
| SetupIntent | `stripe.confirmSetup` handles required actions for payment-method setup. The deferred path requires both Elements and the SetupIntent client secret. A previously collected ConfirmationToken is exclusive with Elements. With `if_required` a successful non-redirect method resolves with `{setupIntent}`. Method-specific setup includes card, bank debits and other methods with their own authorization surfaces. See lines 14233–15499, including 14240–14285. |
| Retrieval, next actions and bank accounts | Browser retrieval uses the matching Intent’s client secret. `handleNextAction` for a server-first flow requires `requires_action`, as does `handleCardAction` for PaymentIntent manual card confirmation. Separate collect-bank-account methods attach a PaymentMethod to the relevant Intent. Only use the corresponding microdeposit verification method in `requires_action` with `next_action.type` equal to `verify_with_microdeposits`. See lines 14076–14231 and 15501–15615. |

## PaymentRequest and supporting browser APIs

- **Browser PaymentRequest.** `stripe.paymentRequest()` uses Apple Pay in Safari and the Payment Request browser standard elsewhere as described in the capture. `canMakePayment()` describes wallet readiness or returns null under the documented platform and wallet conditions. `show()` requires a user interaction. `update()` applies while the interface is hidden. If subscribed, each shipping address or option callback must call `updateWith` within 30 seconds. `PaymentResponse.complete` also has a 30-second deadline. The interim address can be redacted, and cancel can arrive after an authorized response. See lines 15617–16030 and 16329–16439, and `UpdateDetails` at 16529–16584.
- **ConfirmationTokens.** `stripe.createConfirmationToken` transports Payment or Express Checkout Element data for server confirmation of a PaymentIntent or SetupIntent, or for confirmation on a later page. Shipping is unavailable for Elements in setup mode. Attached metadata is saved for server retrieval and omitted from the browser response. See lines 16032–16074 and [[source-stripe-js-confirmation-tokens-create-confirmation-token|Create a ConfirmationToken with Elements]]. See also the [[source-stripe-js-confirmation-tokens|Confirmation Tokens chapter]].
- **PaymentMethod, Token and Radar.** The type-specific and Elements `createPaymentMethod` forms produce a PaymentMethod for later use. Confirmation often creates a PaymentMethod automatically. `createToken` is listed separately. `createRadarSession` associates browser information and is documented as non-blocking on error. See lines 16076–16154 and 14119–14134.
- **Identity, Issuing and Financial Connections.** Identity opens a verification modal using a VerificationSession client secret. Issuing uses a card-scoped nonce and matching ephemeral-key card for the documented beta retrieval method, with display through Elements. Financial Connections distinguishes external-account linking from collecting a bank-account token for US Custom Connect payouts. For co-badged cards, custom raw-card network lookup requires raw-card API access. See lines 16156–16289.

## Browser appendix and legacy boundaries

- Font sources use HTTPS and individual Element styling has named variants and a CSS property list. See lines 16291–16327 and 16441–16527.
- The browser table records dated desktop and mobile versions. For unlisted browsers it describes TLS 1.2 and Promises as requirements for limited support. Cross-origin isolation is described as unsupported. See lines 16586–16615.
- The locale table has distinct Elements and Checkout columns. The viewport advice for mobile 3DS specifies `width=device-width`. See lines 16617–16665 and 16676–16684.
- The historical client aliases and deprecated Sources entries remain in the capture at lines 16686–17091 and 17174–17241. The dated [[source-stripe-legacy-apis#March 2026 Dahlia Stripe.js legacy method removals|March 25, 2026 Dahlia release]] separately records removal of `handleCardPayment`, `confirmPaymentIntent`, `handleFpxPayment`, `handleCardSetup`, `confirmSetupIntent`, `createSource` and `retrieveSource` on that train, where calling them throws. The Sources API deprecation is a separate historical API scope.
- The React `PaymentRequestButtonElement` entry is deprecated in the capture and directs readers to Express Checkout (lines 17093–17100). The separately dated Endive changelog scopes removal to the Button Element. The lower-level `PaymentRequest` object has its own section above. See [[source-stripe-legacy-apis#Integration Upgrade Map|Payment Request Button timeline]].

## Archive wording to verify at the method level

- The embedded Checkout creation section gives the signature `stripe.createEmbeddedCheckoutPage(options: object)` (lines 3343–3345). The Destroy section uses `checkout.createEmbeddedCheckoutPage` in its prose about creating a new instance (lines 3403–3404). The two receivers are captured as written.
- In the React `CardCvcElement` introduction, the prose says expiration even though the section describes `cardCvc` options and the next section separately defines `CardExpiryElement`. See lines 10454–10469 and 10520–10535. The payment-confirmation CVC input is identified as `cardCvc` at lines 10937–10942.
- Checkout Payment Element `paymentMethodOrder` starts with the associated Checkout Session, then switches to PaymentIntent wording in the sentence about ignored values. The option belongs to the Checkout SDK method and its Checkout React component in these sections. See lines 4476–4480, 4590–4596 and 6987–6993.
- `verifyMicrodepositsForSetup` specifies a SetupIntent condition but names `payment_intent.payment_failed` in its asynchronous failure note and links the payment guide there. Read that as captured wording and use the [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle route]] for setup status. See lines 15516–15529.

## Related raw API references

- [[raw/stripe-js-appendix-supported-browsers-2026-11-07|Supported browsers appendix]]
- [[raw/stripe-js-appendix-supported-locales-2026-11-07|Supported locales appendix]]
- [[raw/stripe-js-appendix-viewport-meta-requirements-2026-11-07|Viewport requirements appendix]]

## Raw Sources

- [[raw/stripe-js-elements-object-update-2026-11-07|Elements group options update (2026-11-07)]]
- [[raw/stripe-js-2026-11-07|Stripe.js browser reference, 2026-11-07]]
