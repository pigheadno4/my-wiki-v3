---
title: "Stripe.js browser reference"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js"
raw_files:
  - "stripe-js-payment-intents-confirm-customer-balance-payment-2026-12-29.md"
  - "stripe-js-elements-object-update-2026-12-29.md"
  - "stripe-js-2026-12-29.md"
  - "stripe-js-tokens-2026-11-07.md"
  - "stripe-js-payment-request-can-make-payment-2026-11-07.md"
  - "stripe-js-payment-request-create-2026-11-07.md"
  - "stripe-js-elements-object-update-2026-11-07.md"
  - "stripe-js-payment-intents-confirm-customer-balance-payment-2026-11-07.md"
  - "stripe-js-2026-11-07.md"
tags: [stripe, stripe-js, elements, checkout-sessions, payment-intents, setup-intents]
---

## December 29, 2026 · Confirm a Customer Balance payment

When the customer submits the payment form, the browser integration calls `stripe.confirmCustomerBalancePayment` with the PaymentIntent’s client secret. If the customer’s cash balance is insufficient, omitting `funding_type` produces a decline error, while specifying bank transfer funding returns instructions for the integration to display.

- Always send `options.handleActions` set to `false`. Stripe.js does not display bank transfer details automatically. When supplying collected payment method data, set `data.payment_method.customer_balance` to `{}` (lines 25–42, 48–51).
- A balance covering the amount yields `succeeded` and ignores `funding_type`. With insufficient funds and no funding type, check `decline_code` for `payment_intent_customer_balance_insufficient_funds` and `error.payment_intent.status` for `requires_payment_method`. With insufficient funds and bank transfer funding configured, `requires_action` provides `paymentIntent.next_action.display_bank_transfer_instructions`. The payment still needs funding (lines 13–19).
- While confirmation is pending, Stripe recommends preventing resubmission and showing a waiting indicator. On error, show the customer the error, re-enable the form and hide the indicator (lines 21–23).
- Configure `funding_type` as `bank_transfer` and supply the `bank_transfer` settings under `data.payment_method_options.customer_balance` for bank transfer funding. For `eu_bank_transfer`, supply `bank_transfer.eu_bank_transfer.country` using `DE`, `ES`, `FR`, `IE` or `NL` (lines 53–67).

> [!warning] Contradiction
> The December reference lists five `bank_transfer.type` values and omits `id_bank_account`, yet still requires `id_bank_account` details with bank `bca` or `bni` if that type is used. Indonesian type support remains unresolved (lines 61–72).

On November 7, 2026, Stripe described insufficient balance without `funding_type` as a PaymentIntent response with `requires_payment_method`. On December 29, 2026, the reference locates that same status in `error.payment_intent` and identifies the decline code. The sufficient-balance and bank-funded shortfall outcomes remain unchanged, as does the requirement to send `handleActions` set to `false` (both captures, lines 16–19, 38–42).

November placed `funding_type` and `bank_transfer` directly under `data.payment_method_options` and listed six `_bank_account` types. December nests both fields under `data.payment_method_options.customer_balance`, lists five `_bank_transfer` types and changes the EU country field from `eu_bank_account.country` to `eu_bank_transfer.country` with the same country choices. The Indonesian subsection remains despite the omission from the type list. These edits clarify the documented request and error handling without establishing runtime removal or a rollout date (November lines 53–72, December lines 53–74).

Evidence — [[raw/stripe-js-payment-intents-confirm-customer-balance-payment-2026-12-29|Confirm a Customer Balance payment, December 29]] · Confirm a Customer Balance payment, lines 7–23 for confirmation outcomes and error handling, 25–42 for arguments and manual next actions, and 48–74 for collected data, funding types, regional requirements and requested address formats.

## December 29, 2026 · Update Elements Options

Browser integrations can check the resolved `elements.update(options)` result from Stripe.js `dahlia` onward or inspect `update-end` even on earlier versions for handled API and session-validation errors. Failed updates leave existing Elements mounted and may have applied some changes.

- Only supported options on an existing Elements group can change. From `dahlia`, success resolves to `{}` and handled failures resolve with `error`. Earlier versions return `undefined` from the method and support `event.error` through `update-end`. Invalid options can throw synchronously and unexpected asynchronous failures can reject the Promise. Check the displayed amount before proceeding because failure does not guarantee rollback (lines 7–14 and December 16, 2026 Elements update error-handling changelog, lines 9–17).
- For Payment and Express Checkout Elements, `captureMethod` should match the confirming PaymentIntent. Match the business-of-record account in `onBehalfOf` to the confirming Intent. You cannot update `onBehalfOf` with the Card Element (lines 48–55).
- For groups initialized without an Intent, enabling `paymentMethodOptions.card.installments.enabled` requires `mode='payment'` and explicit `allowedPaymentMethodTypes`. Missing either returns an error. Manual PaymentMethod creation is incompatible. Outside Dashboard payment-method management, the plan selector depends on issuer and country support (lines 60–63, 151–156).
- `customerSessionClientSecret` applies to Payment and Address Elements. Updating it clears the previous session’s saved methods from the Payment Element display and rerenders it with any methods associated with the new secret (lines 384–387).

On November 7, 2026, Stripe described the `dahlia` Promise as resolving after all rendered Elements applied the update. On December 29, 2026, the guide describes a result object on completion and warns that failure can leave partial changes. Both captures offer `update-end` as an alternative (November lines 7–12, December lines 7–14). The December 16, 2026 changelog confirms that earlier versions also report handled API and session-validation failures through `update-end` while the method returns `undefined`. Invalid options can throw synchronously and unexpected asynchronous failures can reject the Promise (changelog lines 9–17).

December narrows the `captureMethod` matching guidance from PaymentIntent or SetupIntent to PaymentIntent and corrects the CustomerSession receiver from `element.update()` to `elements.update()`. The described clearing and rerendering remain unchanged (November lines 46–49, 402–405, December lines 48–51, 384–387). The deferred `paymentMethodOptions` list omits `alma`, `billie`, `netbanking` and `paypal.capture_method` while retaining PayPal’s `setup_future_usage`. These omissions do not establish runtime removal (November lines 58–61, 92–98, 134–140, 251–257, 275–284, December lines 60–63, 86–95, 122–131, 235–242, 259–266).

Evidence — [[raw/stripe-js-elements-object-update-2026-12-29|Update Elements Options, December 29]] · Update Elements Options, lines 7–14 for completion and failure, 18–59 for locale, amount and Intent settings, 60–374 for deferred payment-method options, 375–387 for appearance, fonts and CustomerSession replacement, and 388–414 for allowed, excluded and custom methods. See also the December 16, 2026 Elements update error-handling changelog, lines 9–17.

Related December 29 guidance — [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling#December 29, 2026 · Adds error results to Elements updates|Adds error results to Elements updates]]

## December 29, 2026 · Stripe.js reference

Browser developers can check `elements.update()` Promise results from Stripe.js `dahlia` onward and use `update-end` even on earlier versions to detect handled API and session-validation failures. The December 29, 2026 reference also clarifies Checkout confirmation, React callbacks, payment-specific inputs and legacy SDK limits.

- Load Stripe.js directly from `https://js.stripe.com`, wait for asynchronous execution and initialize with a publishable key. Only Connect integrations acting for a connected account use `stripeAccount`. Only v3 permits an `apiVersion` override (lines 19–80).
- For Payment and Express Checkout Elements created without an Intent, supply `mode` and `currency`. Supply `amount` in payment or subscription mode and omit it in setup mode. Use minor currency units, at most eight digits and a minimum of USD 0.50 or equivalent. Subscriptions also allow zero for coupons or trials. Await `elements.submit()` before proceeding (lines 224–239, 1152–1158).
- Check the resolved result or `update-end` event for `error`. Success gives an empty object. Earlier versions return `undefined` from the method. Invalid options can throw synchronously and unexpected asynchronous failures can reject the Promise. Failure leaves Elements mounted but can leave partial changes. Verify the displayed amount before proceeding (lines 713–722, 1130–1144 and December 16 Elements update error-handling changelog, lines 9–17).
- Replacing `customerSessionClientSecret` through `elements.update()` clears the previous session’s displayed saved methods and rerenders the Payment Element. Individual Payment Element updates shallow-merge options. Use `elements.fetchUpdates()` for associated Intent changes (lines 1092–1095, 1547–1556, 1802–1808).
- Payment Element creation and updates accept `auto` for Stripe-selected layout alongside `accordion` and `tabs`. Only accordion supports `radios`. Express Checkout’s default `maxRows` of zero renders one row with automatic overflow. Use `overflow: 'never'` without positive `maxRows` for all buttons. Ordinary Express Checkout billing address defaults depend on creation and update options and allow explicit overrides (lines 1187–1203, 1560–1574, 1920–1928, 1961–1967, 2081–2101, 4632–4648, 4890–4896).
- For embedded Checkout pages, supply exactly one of `fetchClientSecret` or deprecated `clientSecret`. `onComplete` covers `redirect_on_completion` values `if_required` and `never`. The separate Checkout Elements and embedded form SDK initializers take options with the Session secret or its Promise. Only the private-preview compact form supports `setView()`, using a nonnegative index from the change event’s `views` array with `canNavigate` true (lines 3345–3364, 3426–3436, 3514–3527, 5181–5193, 5331–5341).
- Checkout phone updates, confirmation phone inputs and Address Element phone collection require `phone_number_collection.enabled` set to true. Only one Checkout Address Element can collect the number. `fields.phone` set to `always` displays a required field. `auto` and `never` hide it. Omit `validation.phone.required`. Clear any previous `updatePhoneNumber` value with `null` before using the mounted Element’s number or confirmation fails. Omit `confirm`’s `phoneNumber` in that case. Express Checkout uses the wallet’s number (lines 3720–3724, 3867–3869, 4777–4784, 4844–4851).
- Before Checkout Session confirmation in JavaScript or React, read and display `total.total.amount` or all three of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` or confirmation throws. `validateElements()` alone does not establish readiness. From `endive`, `canConfirm` is also false during confirmation and pending asynchronous updates. A complete Session can still be unpaid. If a late `cancel` causes you to cancel an order after creating a payment, refund it (lines 3822–3845, 3973–3974, 4396–4407, 5501–5529, 6979–6986).
- React `Elements` renders children immediately. Guard against `null` from `useStripe` and `useElements` while loading. React `onReady` receives the instance except for `ExpressCheckoutElement`, which receives the ready event payload. Documented `onLoaderStart` callbacks receive an event containing `elementType` (lines 7280–7295, 7396–7398, 9244–9245, 9764–9765, 10106–10121, 10346–10348).
- Always send `handleActions: false` to `stripe.confirmCustomerBalancePayment`. Sufficient balance produces `succeeded` regardless of funding. Insufficient balance without `funding_type` gives `decline_code` of `payment_intent_customer_balance_insufficient_funds` and `error.payment_intent.status` of `requires_payment_method`. With insufficient balance and funding configured, display the bank instructions returned in `requires_action`. Funding options sit under `data.payment_method_options.customer_balance` (lines 12186–12255).

> [!warning] Contradiction
> The December Customer Balance reference lists `us_bank_transfer`, `eu_bank_transfer`, `gb_bank_transfer`, `jp_bank_transfer` and `mx_bank_transfer` for `bank_transfer.type`, yet retains an `id_bank_account` subsection requiring a bank for that unlisted type. Indonesian type support remains unresolved (lines 12240–12253).

- Verify microdeposits only when the matching Intent is in `requires_action` with `next_action.type` equal to `verify_with_microdeposits`. Failures can be immediate or arrive through `payment_intent.payment_failed` for payments and `setup_intent.setup_failed` for setups (lines 14439–14459, 15858–15877).
- From `dahlia`, `handleCardPayment`, `confirmPaymentIntent`, `handleCardSetup`, `confirmSetupIntent` and `handleFpxPayment` throw. Use `confirmCardPayment`, `confirmCardSetup` or `confirmFpxPayment` as appropriate. For manual card next actions, pass `handleActions: false` in the third argument. Migrate `PaymentRequestButtonElement` to Express Checkout for Stripe.js `endive` or later or React Stripe.js 7.0.0 or later. The lower-level `PaymentRequest` has separate documentation (lines 15959–15977, 17049, 17104, 17160, 17214, 17271, 17308, 17348, 17383, 17424, 17451).

November 7, 2026 described all-rendered completion and a parameterless `update-end` handler. December 29 documents result and event objects, including partial failure (November 719–722, 1150–1161, December 717–722, 1130–1144). December also clarifies Address Element retrieval by requiring `mode` whenever options are supplied, adds billing-name-only prefill examples, and replaces the compact form’s positive `enabled` index with a nonnegative `canNavigate` index (November 2842–2846, 3460, 3534, 5237–5240, December 2845–2848, 3466, 3540, 5338–5341). Boleto changes from private-beta manual handling to automatic voucher display by default. Customer Balance gains explicit error and funding paths. Setup verification now names the setup failure webhook (November 11745–11749, 11826–11882, 15522–15526, December 12115–12120, 12197–12255, 15864–15868). These edits document contracts without establishing deployment dates.

Evidence — [[raw/stripe-js-2026-12-29|Stripe.js reference, December 29]] · December 29, 2026 `/js` lines 9–80, 203–239, 713–722, 1092–1158, 1187–1203, 1920–1967, 2845–2848, 3345–3540, 3716–3974, 4396–4407, 4777–4896, 5331–5341, 5501–5529, 6979–7010, 7280–7398, 9244–9245, 9764–9765, 11182–11243, 12115–12255, 14439–14459, 14608–14653, 15858–15877, 17042–17451. See also the December 16, 2026 Elements update error-handling changelog, lines 9–17.

Related December 29 guidance — [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling#December 29, 2026 · Adds error results to Elements updates|Adds error results to Elements updates]]

Related — [[stripe]] · [[stripe-elements]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 · js/tokens

The November 7, 2026 Stripe.js overview explains how tokens protect sensitive client information during collection. When using the Payment Intents API, the client handles tokenization, so developers do not need to create tokens explicitly.

- **Payment Intents API.** The client handles tokenization when an integration uses this API. Developers need no separate token creation step (Tokens, line 7).
- **Explicit token creation.** The overview mentions a Stripe.js method for creating Tokens. The capture ends before giving its name, signature or usage instructions (Tokens, line 9).

See [[stripe-api-tokens]].

## Overview

The 2026-11-07 `/js` capture maps [[stripe|Stripe]]’s browser library across [[stripe-elements|Elements]], [[stripe-checkout|Checkout]], [[stripe-payment-intents|PaymentIntents]] and [[stripe-setup-intents|SetupIntents]]. The locators below refer to the dated capture in Raw Sources. Hosted release behavior, npm loading and declarations, React bindings, and server REST endpoints have distinct scopes. The capture documents interfaces, version qualifiers and examples as archived. It establishes neither current entitlement nor a payment outcome.

## Hosted loader and initialization

Load Stripe.js directly from `js.stripe.com`. Use a publishable key to initialize Stripe, wait for async/deferred script execution before calls, and set `stripeAccount` only for Connect acting on a connected account. The initialization `apiVersion` override is available only in Stripe.js v3. Later releases pin the API version to the Stripe.js release. The capture describes the sandbox assistant as enabled by default for Elements with Checkout Sessions, and for Elements with Payment Intents on Clover or later. The npm module facilitates asynchronous hosted loading. See raw lines 9–80 and [[source-github-stripe-js|Stripe.js npm package evidence]].

- [[raw/stripe-js-including-2026-11-07]] — November 2026 raw reference — Including Stripe.js.

- [[raw/stripe-js-initializing-2026-11-07]] — November 2026 raw reference — Initializing Stripe.js.

## Ordinary Elements

| Surface | Browser behavior and archive locator |
| --- | --- |
| With an Intent | `stripe.elements` uses the PaymentIntent or SetupIntent client secret where specified. See lines 88–195. |
| Without an Intent | Deferred Payment and Express Checkout require `mode` and `currency`, and `amount` in payment or subscription mode. Match relevant options such as future use and capture method to the eventual Intent. Await `elements.submit()` for validation and wallet data before proceeding. Card brand and funding exclusions act as client validation. Amazon Pay and Klarna in Express Checkout use `createConfirmationToken` in place of `createPaymentMethod`, with installments separately constrained. See lines 203–707 and 1183–1189. |
| Group update and server refresh | Starting in Dahlia, `elements.update()` returns a Promise that resolves once the update applies to all rendered Elements. Listening for `update-end` is an alternative. `fetchUpdates()` reflects associated Intent updates in the Payment Element. The Payment Element’s own `update()` shallow-merges its options. See lines 715–723, 1150–1175 and 1576–1585. See also the [[source-stripe-js#November 2026 Elements group update\|November 2026 group update reference]]. |
| Input, wallet and lifecycle events | The Payment Element requires application-supplied billing details when required fields are disabled with `never`. Availability events can fire on initial render and later changes. For ordinary Express Checkout, a registered click handler resolves or rejects within one second. A cancel can follow confirmation. The documented shipping-address and rate change events exclude Checkout Sessions integrations. The contact component was formerly Link Authentication. For Element instances, await `ready` before common instance calls. Unmount allows remounting and destroy ends the instance’s lifecycle. See lines 1294–1377, 1857–1875, 2154–2176, 2291–2329, 2388–2453, 2548–2554, 2659–2668 and 3079–3201. |
| Address, Tax ID and specialized Elements | Ordinary Address Element `getValue()` validates and retrieves values, with the versioned `state` format below. Real-time Tax ID verification requires Tax Complete or Tax Custom and can emit `loaderror` for ineligible accounts. Issuing and other individual Elements have their own factories. See lines 2703–3066. |

- [[raw/stripe-js-element-2026-11-07]] — November 2026 ordinary Element chapter. See lines 1196–1204 for the conditional refund when a cancel handler cancels an order after a payment was created

- [[raw/stripe-js-element-events-2026-11-07]] — November 2026 raw reference — Element events.

- [[raw/stripe-js-element-events-on-blur-2026-11-07]] — November 2026 raw reference — Blur event.

- [[raw/stripe-js-element-events-on-change-2026-11-07]] — November 2026 raw reference — Change event.

- [[raw/stripe-js-element-events-on-click-2026-11-07]] — November 2026 raw reference — Click event.

- [[raw/stripe-js-element-events-on-escape-2026-11-07]] — November 2026 raw reference — Escape event.

- [[raw/stripe-js-element-events-on-focus-2026-11-07]] — November 2026 raw reference — Focus event.

- [[raw/stripe-js-element-events-on-loaderror-2026-11-07]] — November 2026 raw reference — LoadError event.

- [[raw/stripe-js-element-events-on-loaderstart-2026-11-07]] — November 2026 raw reference — LoadStart event.

- [[raw/stripe-js-element-events-on-networkschange-2026-11-07]] — November 2026 raw reference — NetworksChange event.

- [[raw/stripe-js-element-events-on-ready-2026-11-07]] — November 2026 raw reference — Ready event.

- [[raw/stripe-js-element-events-on-update-end-2026-11-07]] — November 2026 raw reference — Update-end event.

- [[raw/stripe-js-element-input-validation-2026-11-07]] — November 2026 raw reference — Input validation.

- [[raw/stripe-js-element-mount-2026-11-07]] — November 2026 raw reference — Mount an Element.

- [[raw/stripe-js-element-other-methods-2026-11-07]] — November 2026 raw reference — Element methods.

- [[raw/stripe-js-element-other-methods-blur-2026-11-07]] — November 2026 raw reference — Blur an Element.

- [[raw/stripe-js-element-other-methods-clear-2026-11-07]] — November 2026 raw reference — Clear an Element's values.

- [[raw/stripe-js-element-other-methods-destroy-2026-11-07]] — November 2026 raw reference — Destroy an Element.

- [[raw/stripe-js-element-other-methods-focus-2026-11-07]] — November 2026 raw reference — Focus an Element.

- [[raw/stripe-js-element-other-methods-unmount-2026-11-07]] — November 2026 raw reference — Unmount an Element.

- [[raw/stripe-js-element-other-methods-update-2026-11-07]] — November 2026 raw reference — Update an Element.

- [[raw/stripe-js-elements-submit-2026-11-07]] — November 2026 raw reference — Submit.

- [[source-stripe-js-elements-object]] — November 2026 Stripe guide — The Elements object.

- [[raw/stripe-js-elements-object-collapse-payment-element-2026-11-07]] — November 2026 raw reference — Collapse a Payment Element.

- [[raw/stripe-js-elements-object-create-2026-11-07]] — November 2026 raw reference — Create an Elements instance.

- [[raw/stripe-js-elements-object-create-contact-details-element-2026-11-07]] — November 2026 raw reference — Create the Contact Details Element.

- [[raw/stripe-js-elements-object-create-element-2026-11-07]] — November 2026 raw reference — Create an Element.

- [[source-stripe-js-elements-object-create-payment-element]] — November 2026 Stripe guide — Create the Payment Element.

- [[raw/stripe-js-elements-object-create-tax-id-element-2026-11-07]] — November 2026 raw reference — Create a Tax ID Element.

- [[raw/stripe-js-elements-object-create-without-intent-2026-11-07]] — November 2026 raw reference — Create an Elements instance without an intent.

- [[raw/stripe-js-elements-object-express-checkout-element-availablepaymentmethodschange-event-2026-11-07]] — November 2026 raw reference — Available payment methods change event.

- [[raw/stripe-js-elements-object-express-checkout-element-cancel-event-2026-11-07]] — November 2026 ordinary Elements cancel event. May follow confirmation. This archived callback guide describes refunding an already-created payment when cancel is used to cancel the order.

- [[raw/stripe-js-elements-object-express-checkout-element-click-event-2026-11-07]] — November 2026 standard Express Checkout click handler. Resolve or reject within one second when handling the event.

- [[raw/stripe-js-elements-object-express-checkout-element-confirm-event-2026-11-07]] — November 2026 raw reference — Confirm event.

- [[source-stripe-express-checkout-element-accept-payment#November 2026 standard Elements shipping address event]] — November 2026 Stripe guide — Shippingaddresschange event.

- [[raw/stripe-js-elements-object-fetch-updates-2026-11-07]] — November 2026 raw reference — Fetch Server Updates.

- [[raw/stripe-js-elements-object-get-contact-details-element-2026-11-07]] — November 2026 raw reference — Get a Contact Details Element.

- [[raw/stripe-js-elements-object-get-element-2026-11-07]] — November 2026 raw reference — Get an Element.

- [[raw/stripe-js-elements-object-get-express-checkout-element-2026-11-07]] — November 2026 raw reference — Get an Express Checkout Element.

- [[raw/stripe-js-elements-object-get-payment-element-2026-11-07]] — November 2026 raw reference — Get a Payment Element.

- [[raw/stripe-js-elements-object-get-value-tax-id-element-2026-11-07]] — November 2026 raw reference — Get value from a Tax ID Element.

- [[raw/stripe-js-elements-object-payment-element-availablepaymentmethodschange-event-2026-11-07]] — November 2026 raw reference — Available payment methods change event.

- [[source-stripe-express-checkout-element#November 2026 ordinary Express Checkout Element update]] — November 2026 Stripe guide — Update an Express Checkout Element.

- [[raw/stripe-js-elements-object-update-payment-element-2026-11-07]] — November 2026 browser reference — Payment Element shallow option merge and separate Intent refresh.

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

- [[raw/stripe-js-embedded-checkout-2026-11-07]] — November 2026 raw reference — Checkout.

- [[raw/stripe-js-embedded-checkout-create-2026-11-07]] — November 2026 raw reference — Create an embedded Checkout instance.

- [[raw/stripe-js-embedded-checkout-destroy-2026-11-07]] — November 2026 raw reference — Destroy embedded Checkout.

- [[raw/stripe-js-embedded-checkout-mount-2026-11-07]] — November 2026 raw reference — Mount embedded Checkout.

- [[raw/stripe-js-embedded-checkout-unmount-2026-11-07]] — November 2026 raw reference — Unmount embedded Checkout.

### Returned address state format

For ordinary Address Element `getValue({format})`, Checkout Billing and Shipping Address Element `getValue({format})`, and Form `getValue({address: {format}})`, `latin` returns `state` in Latin characters and `localized` uses the locale’s native script. When omitted, Clover and earlier use a browser-language heuristic. Dahlia and later default to `latin`. This applies to the returned state field. The Form read applies to billing and shipping addresses after mounting. See lines 2885–2900, 4959–4974, 4994–5009 and 5193–5210.

- [[raw/stripe-js-elements-object-get-value-address-element-2026-11-07]] — November 2026 raw reference — Get value from an Address Element.

## React provider selection

The Checkout module pairs `CheckoutElementsProvider` with `useCheckoutElements` and `CheckoutFormProvider` with `useCheckoutForm`. Those hooks describe loading, error and success, with a Session view and actions upon success. The older `useCheckout` is deprecated in the capture. The ordinary module uses `Elements` with an Intent or its deferred configuration. `useStripe` and `useElements` can return null while loading. `ElementsConsumer` exposes the same instances via a render prop. See lines 5423–5503, 6018–6028, 7543–7599, 8639–8661, 8758–8942 and 9407–9459. See [[source-stripe-react-stripejs|React Stripe.js reference]].

- [[source-stripe-js-react-stripe-js]] — November 2026 Stripe guide — React Stripe.js reference.

- [[raw/stripe-js-react-stripe-js-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — 2026 11 07.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form provider.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout form.

## Direct PaymentIntent and SetupIntent browser methods

| Intent | Browser method family and archive locator |
| --- | --- |
| PaymentIntent | `stripe.confirmPayment` uses Element or manual confirmation data, handles required actions and by default redirects after success. The deferred path requires both the Elements instance and client secret. A previously collected ConfirmationToken ID or PaymentMethod ID in the documented parameters is exclusive with Elements. With `if_required` a successful non-redirect method resolves with `{paymentIntent}`. Method-specific confirmation can involve redirects, vouchers, QR codes, mandates, or polling. Locate the applicable requirement by method. The Customer Balance example distinguishes sufficiency, insufficient balance without funding, and insufficient balance with bank instructions. See lines 10805–14074, including 10812–10875 and 11815–11882. |
| SetupIntent | `stripe.confirmSetup` handles required actions for payment-method setup. The deferred path requires both Elements and the SetupIntent client secret. A previously collected ConfirmationToken is exclusive with Elements. With `if_required` a successful non-redirect method resolves with `{setupIntent}`. Method-specific setup includes card, bank debits and other methods with their own authorization surfaces. See lines 14233–15499, including 14240–14285. |
| Retrieval, next actions and bank accounts | Browser retrieval uses the matching Intent’s client secret. `handleNextAction` for a server-first flow requires `requires_action`, as does `handleCardAction` for PaymentIntent manual card confirmation. Separate collect-bank-account methods attach a PaymentMethod to the relevant Intent. Only use the corresponding microdeposit verification method in `requires_action` with `next_action.type` equal to `verify_with_microdeposits`. See lines 14076–14231 and 15501–15615. |

- [[source-stripe-js-payment-intents]] — November 2026 Stripe guide — Payment Intents.

- [[raw/stripe-js-payment-intents-collect-bank-account-for-payment-2026-11-07]] — November 2026 raw reference — Collect bank account details for payment.

- [[raw/stripe-js-payment-intents-confirm-acss-debit-payment-2026-11-07]] — November 2026 raw reference — Confirm a Canadian pre-authorized debit payment.

- [[raw/stripe-js-payment-intents-confirm-bancontact-payment-2026-11-07]] — November 2026 raw reference — Confirm a Bancontact payment.

- [[source-stripe-boleto-accept-payment#November 2026 Stripe.js Boleto browser confirmation]] — November 2026 Stripe guide — Confirm a Boleto payment.

- [[raw/stripe-js-payment-intents-confirm-card-payment-2026-11-07]] — November 2026 raw reference — Confirm a card payment.

- [[raw/stripe-js-payment-intents-confirm-fpx-payment-2026-11-07]] — November 2026 raw reference — Confirm an FPX payment.

- [[raw/stripe-js-payment-intents-confirm-giropay-payment-2026-11-07]] — November 2026 raw reference — Confirm a giropay payment.

- [[raw/stripe-js-payment-intents-confirm-ideal-payment-2026-11-07]] — November 2026 raw reference — Confirm an iDEAL payment.

- [[raw/stripe-js-payment-intents-confirm-mobilepay-payment-2026-11-07]] — November 2026 raw reference — Confirm a MobilePay payment.

- [[raw/stripe-js-payment-intents-confirm-multibanco-payment-2026-11-07]] — November 2026 raw reference — Confirm a Multibanco payment.

- [[raw/stripe-js-payment-intents-confirm-oxxo-payment-2026-11-07]] — November 2026 raw reference — Confirm an Oxxo payment.

- [[raw/stripe-js-payment-intents-confirm-p24-payment-2026-11-07]] — November 2026 raw reference — Confirm a Przelewy24 payment.

- [[raw/stripe-js-payment-intents-confirm-pay-by-bank-payment-2026-11-07]] — November 2026 raw reference — Confirm a Pay by Bank payment.

- [[raw/stripe-js-payment-intents-confirm-payment-2026-11-07]] — November 2026 raw reference — Confirm a payment.

- [[raw/stripe-js-payment-intents-confirm-paynow-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayNow payment.

- [[raw/stripe-js-payment-intents-confirm-paypal-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayPal payment.

- [[raw/stripe-js-payment-intents-confirm-payto-payment-2026-11-07]] — November 2026 raw reference — Confirm a PayTo payment.

- [[raw/stripe-js-payment-intents-confirm-pix-payment-2026-11-07]] — November 2026 raw reference — Confirm a Pix payment.

- [[raw/stripe-js-payment-intents-confirm-promptpay-payment-2026-11-07]] — November 2026 raw reference — Confirm a PromptPay payment.

- [[raw/stripe-js-payment-intents-confirm-sepa-debit-payment-2026-11-07]] — November 2026 raw reference — Confirm a SEPA Debit payment.

- [[raw/stripe-js-payment-intents-confirm-sofort-payment-2026-11-07]] — November 2026 raw reference — Confirm a Sofort payment.

- [[raw/stripe-js-payment-intents-confirm-sunbit-payment-2026-11-07]] — November 2026 raw reference — Confirm a Sunbit payment.

- [[raw/stripe-js-payment-intents-confirm-twint-payment-2026-11-07]] — November 2026 raw reference — Confirm a TWINT payment.

- [[raw/stripe-js-payment-intents-confirm-upi-payment-2026-11-07]] — November 2026 raw reference — Confirm a UPI payment.

- [[raw/stripe-js-payment-intents-confirm-us-bank-account-payment-2026-11-07]] — November 2026 raw reference — Confirm an ACH Direct Debit payment.

- [[raw/stripe-js-payment-intents-confirm-wechat-pay-payment-2026-11-07]] — November 2026 raw reference — Confirm a WeChat Pay payment.

- [[raw/stripe-js-payment-intents-confirm-zip-payment-2026-11-07]] — November 2026 raw reference — Confirm an Zip payment.

- [[raw/stripe-js-payment-intents-create-radar-session-2026-11-07]] — November 2026 raw reference — Create a Radar session.

- [[raw/stripe-js-payment-intents-handle-card-action-2026-11-07]] — November 2026 raw reference — Handle a card action.

- [[raw/stripe-js-payment-intents-handle-next-action-2026-11-07]] — November 2026 raw reference — Handle a next action.

- [[raw/stripe-js-payment-intents-payment-method-2026-11-07]] — November 2026 raw reference — Confirm a PaymentIntent by payment method.

- [[raw/stripe-js-payment-intents-retrieve-payment-intent-2026-11-07]] — November 2026 raw reference — Retrieve a PaymentIntent.

- [[raw/stripe-js-payment-intents-verify-microdeposits-for-payment-2026-11-07]] — November 2026 raw reference — Verify with micro-deposits for payment.

- [[source-stripe-js-setup-intents]] — November 2026 Stripe guide — Setup Intents.

- [[raw/stripe-js-setup-intents-collect-bank-account-for-setup-2026-11-07]] — November 2026 raw reference — Collect bank account details for setup.

- [[raw/stripe-js-setup-intents-confirm-acss-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm a Canadian pre-authorized debit setup.

- [[raw/stripe-js-setup-intents-confirm-au-becs-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm BECS Debit setup.

- [[raw/stripe-js-setup-intents-confirm-bacs-debit-setup-2026-11-07]] — November 2026 raw reference — Confirm Bacs Debit setup.

- [[raw/stripe-js-setup-intents-confirm-blik-setup-2026-11-07]] — November 2026 raw reference — Confirm BLIK setup.

- [[raw/stripe-js-setup-intents-confirm-card-setup-2026-11-07]] — November 2026 raw reference — Confirm card setup.

### November 2026 Customer Balance browser confirmation

`stripe.confirmCustomerBalancePayment(clientSecret, data, options)` confirms a PaymentIntent against [[stripe-customer-balance#Cash Balance|Customer cash balance]]. Use the Intent's client secret. When supplying payment method data, the archive specifies an empty `payment_method.customer_balance` object. Always send `options.handleActions: false` in the documented browser flow. The calling integration displays bank transfer details for a returned next action. See the exact browser leaf, raw lines 7–14 and 25–42.

| Balance and funding at confirmation | PaymentIntent status |
| --- | --- |
| Sufficient balance, with any funding setting | `succeeded`. The funding type is ignored. |
| Insufficient balance, no funding type supplied | `requires_payment_method` |
| Insufficient balance, funding type supplied | `requires_action` with bank transfer details in `next_action.display_bank_transfer_instructions`. |

The status branches are in raw lines 16–19. An instruction payload describes how to fund the balance. Use the separate [[source-stripe-bank-transfers-accept-payment#May 5 integration detail|bank-transfer integration guide]] for server reconciliation and fulfillment.

Under `data.payment_method_options`, the browser leaf lists `funding_type: 'bank_transfer'` and `bank_transfer`. The nested `bank_transfer.type` values are `us_bank_account`, `eu_bank_account`, `id_bank_account`, `gb_bank_account`, `jp_bank_account`, and `mx_bank_account`. The EU type requires `eu_bank_account.country` (`DE`, `ES`, `FR`, `IE`, or `NL`), and the Indonesian type requires `id_bank_account.bank` (`bca` or `bni`). Optional `requested_address_types` limits the formats returned in `financial_addresses` to requested valid types. The list includes `aba`, `swift`, `sort_code`, `zengin`, `iban`, `spei`, `id_bban` and `sepa`. Without the option the leaf says all valid address types are returned. Its archived browser `_bank_account` literals are scoped separately from the May server examples' `_bank_transfer` literals. See raw lines 44–72.

## PaymentRequest and supporting browser APIs

- **Browser PaymentRequest.** `stripe.paymentRequest()` uses Apple Pay in Safari and the Payment Request browser standard elsewhere as described in the capture. `canMakePayment()` describes wallet readiness or returns null under the documented platform and wallet conditions. `show()` requires a user interaction. `update()` applies while the interface is hidden. If subscribed, each shipping address or option callback must call `updateWith` within 30 seconds. `PaymentResponse.complete` also has a 30-second deadline. The interim address can be redacted, and cancel can arrive after an authorized response. See lines 15617–16030 and 16329–16439, and `UpdateDetails` at 16529–16584.
- **ConfirmationTokens.** `stripe.createConfirmationToken` transports Payment or Express Checkout Element data for server confirmation of a PaymentIntent or SetupIntent, or for confirmation on a later page. Shipping is unavailable for Elements in setup mode. Attached metadata is saved for server retrieval and omitted from the browser response. See lines 16032–16074 and [[source-stripe-js-confirmation-tokens-create-confirmation-token|Create a ConfirmationToken with Elements]]. See also the [[source-stripe-js-confirmation-tokens|Confirmation Tokens chapter]].
- **PaymentMethod, Token and Radar.** The type-specific and Elements `createPaymentMethod` forms produce a PaymentMethod for later use. Confirmation often creates a PaymentMethod automatically. `createToken` is listed separately. `createRadarSession` associates browser information and is documented as non-blocking on error. See lines 16076–16154 and 14119–14134.
- **Identity, Issuing and Financial Connections.** Identity opens a verification modal using a VerificationSession client secret. Issuing uses a card-scoped nonce and matching ephemeral-key card for the documented beta retrieval method, with display through Elements. Financial Connections distinguishes external-account linking from collecting a bank-account token for US Custom Connect payouts. For co-badged cards, custom raw-card network lookup requires raw-card API access. See lines 16156–16289.

- [[raw/stripe-js-financial-connections-2026-11-07]] — November 2026 raw reference — Financial Connections.

- [[raw/stripe-js-identity-modal-2026-11-07]] — November 2026 raw reference — Show verification modal.

- [[raw/stripe-js-payment-intents-create-radar-session-2026-11-07]] — November 2026 raw reference — Create a Radar session.

- [[raw/stripe-js-payment-methods-2026-11-07]] — November 2026 raw reference — Payment Methods.

- [[raw/stripe-js-payment-methods-create-payment-method-2026-11-07]] — November 2026 raw reference — Create a PaymentMethod.

- [[raw/stripe-js-payment-methods-create-payment-method-elements-2026-11-07]] — November 2026 raw reference — Create a PaymentMethod with Elements.

- [[raw/stripe-js-payment-request-2026-11-07]] — November 2026 lower-level PaymentRequest chapter, including the conditional refund when a cancel event is used to cancel the corresponding order after a payment was created (lines 324–332).

- [[raw/stripe-js-payment-request-events-2026-11-07]] — November 2026 raw reference — PaymentRequest events.

- [[raw/stripe-js-payment-request-events-on-cancel-2026-11-07]] — November 2026 raw reference — Cancel event.

- [[raw/stripe-js-payment-request-events-on-paymentmethod-2026-11-07]] — November 2026 raw reference — PaymentMethod event.

- [[raw/stripe-js-payment-request-events-on-shipping-address-change-2026-11-07]] — November 2026 raw reference — Shipping address change event.

- [[raw/stripe-js-payment-request-events-on-shipping-option-change-2026-11-07]] — November 2026 raw reference — Shipping option change event.

- [[raw/stripe-js-payment-request-events-on-source-2026-11-07]] — November 2026 raw reference — Source event.

- [[raw/stripe-js-payment-request-events-on-token-2026-11-07]] — November 2026 raw reference — Token event.

- [[raw/stripe-js-payment-request-show-2026-11-07]] — November 2026 raw reference — Show the payment request interface.

- [[raw/stripe-js-payment-request-update-2026-11-07]] — November 2026 raw reference — Update a PaymentRequest object.

- [[raw/stripe-js-retrieve-card-networks-2026-11-07]] — November 2026 raw reference — Retrieve card networks.

- [[raw/stripe-js-retrieve-card-networks-intro-2026-11-07]] — November 2026 raw reference — Retrieve card networks.

### November 2026 PaymentRequest readiness and custom buttons

The 2026-11-07 `paymentRequest.canMakePayment()` reference describes a Promise resolving to an object identifying enabled wallets ready to pay, or `null` when no wallet is available. Inspect the returned properties when choosing custom-button branding. The archive lists the following supported browser cases, outside which the method resolves to `null` (raw lines 7–24).

- Safari 10.1+ on desktop or mobile, with a saved Apple Pay card, in a Private Browsing window, or when the preference “Allow websites to check if Apple Pay is set up” is disabled.
- Chrome 61+ on desktop or mobile, with a saved Google Pay card or a card saved in browser autofill.

The return object uses `applePay`, `googlePay` and `link` flags for the corresponding wallet's readiness. The Apple Pay custom button must follow Apple's [Human Interface Guidelines](https://developer.apple.com/apple-pay/web-human-interface-guidelines/) and the Google Pay button Google's [Brand Guidelines](https://developers.google.com/pay/api/web/guides/brand-guidelines). The `link` readiness flag may be true even though the archive explicitly excludes Link from custom button configurations (raw lines 26–38).

These are dated browser and wallet readiness conditions. A readiness result establishes no payment outcome. The lower-level PaymentRequest API has a separate scope from the Web Elements Payment Request Button cutoff and React wrapper removal described in [[stripe-express-checkout-element#Migrating from Payment Request Button Element]] and [[source-stripe-payment-request-button-link#Version and migration]]. The retained Stripe.js and React package evidence has its own version boundaries.

### November 2026 PaymentRequest creation options

The 2026-11-07 `stripe.paymentRequest(options)` method creates a lower-level browser PaymentRequest object. It uses Apple Pay in Safari and otherwise the browser Payment Request standard. Stripe sets `supportedNetworks` dynamically to its most permissive setting for the country and platform. The documented method does not allow a more restrictive override (creation raw lines 7–19).

- `country` is the two-letter country code of the Stripe account, and `currency` is a three-character currency code. `total` is a PaymentItem shown in the browser sheet. `displayItems` are individually displayed and their amounts need not sum to `total` (raw lines 21–34).
- `requestPayerName: true` collects the customer's name. The guide recommends it because Apple Pay then also collects the billing address for address verification. Other payment methods automatically collect the billing address when available. Email and phone have their corresponding request flags (raw lines 35–46).
- `requestShipping: true` requires valid `shippingOptions`, either at creation or via the `shippingaddresschange` event's `updateWith` callback. The first shipping option is the default displayed in the browser (raw lines 47–55).
- `disableWallets` accepts one or more of `applePay`, `googlePay`, `link` and `browserCard` (raw lines 56–59).

The `applePay` configuration passes through recurring, deferred and automatic reload requests. The deferred request pairs `freeCancellationDate` and `freeCancellationDateTimeZone`: supplying either requires the other. `cardFunding` defaults to both credit and debit and accepts `supportsDebit` or `supportsCredit` to restrict the Apple Pay funding type (raw lines 60–110). The business-of-record `onBehalfOf` Stripe account should match the confirming Intent's `on_behalf_of` (raw lines 111–112).

These options describe creation of the underlying object and presentation of the browser sheet. See [[stripe-express-checkout-element#Migrating from Payment Request Button Element]] for the separate Element runtime cutoff and React wrapper migration. The lower-level object lifecycle and callbacks are described above. The creation archive does not specify server-side enforcement of the displayed amount or network choice.

## Browser appendix and legacy boundaries

- Font sources use HTTPS and individual Element styling has named variants and a CSS property list. See lines 16291–16327 and 16441–16527.
- The browser table records dated desktop and mobile versions. For unlisted browsers it describes TLS 1.2 and Promises as requirements for limited support. Cross-origin isolation is described as unsupported. See lines 16586–16615.
- The locale table has distinct Elements and Checkout columns. The viewport advice for mobile 3DS specifies `width=device-width`. See lines 16617–16665 and 16676–16684.
- The historical client aliases and deprecated Sources entries remain in the capture at lines 16686–17091 and 17174–17241. The dated [[source-stripe-legacy-apis#March 2026 Dahlia Stripe.js legacy method removals|March 25, 2026 Dahlia release]] separately records removal of `handleCardPayment`, `confirmPaymentIntent`, `handleFpxPayment`, `handleCardSetup`, `confirmSetupIntent`, `createSource` and `retrieveSource` on that train, where calling them throws. The Sources API deprecation is a separate historical API scope.
- The React `PaymentRequestButtonElement` entry is deprecated in the capture and directs readers to Express Checkout (lines 17093–17100). The separately dated Endive changelog scopes removal to the Button Element. The lower-level `PaymentRequest` object has its own section above. See [[source-stripe-legacy-apis#Integration Upgrade Map|Payment Request Button timeline]].

- [[raw/stripe-js-deprecated-sources-create-source-data-2026-11-07]] — November 2026 raw reference — Create source.

- [[raw/stripe-js-deprecated-sources-retrieve-source-2026-11-07]] — November 2026 raw reference — Retrieve a Source.

- [[raw/stripe-js-react-stripe-js-elements-other-payment-request-button-element-2026-11-07]] — November 2026 historical React PaymentRequestButtonElement raw reference. Deprecated wrapper props; see the separately dated Endive and React 7 migration references.

## Archive wording to verify at the method level

- The embedded Checkout creation section gives the signature `stripe.createEmbeddedCheckoutPage(options: object)` (lines 3343–3345). The Destroy section uses `checkout.createEmbeddedCheckoutPage` in its prose about creating a new instance (lines 3403–3404). The two receivers are captured as written.
- In the React `CardCvcElement` introduction, the prose says expiration even though the section describes `cardCvc` options and the next section separately defines `CardExpiryElement`. See lines 10454–10469 and 10520–10535. The payment-confirmation CVC input is identified as `cardCvc` at lines 10937–10942.
- Checkout Payment Element `paymentMethodOrder` starts with the associated Checkout Session, then switches to PaymentIntent wording in the sentence about ignored values. The option belongs to the Checkout SDK method and its Checkout React component in these sections. See lines 4476–4480, 4590–4596 and 6987–6993.
- `verifyMicrodepositsForSetup` specifies a SetupIntent condition but names `payment_intent.payment_failed` in its asynchronous failure note and links the payment guide there. Read that as captured wording and use the [[stripe-setup-intents#Lifecycle and confirmation|SetupIntent lifecycle route]] for setup status. See lines 15516–15529.

- [[raw/stripe-js-react-stripe-js-elements-other-card-cvc-element-2026-11-07]] — November 2026 ordinary React CardCvcElement raw reference. Archived introductory wording discrepancy; see the separate CardExpiryElement entry.

- [[raw/stripe-js-react-stripe-js-elements-other-card-expiry-element-2026-11-07]] — November 2026 ordinary React Elements raw reference — other card expiry element.

## Related raw API references
- [[raw/stripe-js-tokens-create-token-2026-11-07|js/tokens/create_token · 2026-11-07]]

- [[raw/stripe-js-appendix-supported-browsers-2026-11-07|Supported browsers appendix]]
- [[raw/stripe-js-appendix-supported-locales-2026-11-07|Supported locales appendix]]
- [[raw/stripe-js-appendix-viewport-meta-requirements-2026-11-07|Viewport requirements appendix]]

- [[raw/stripe-js-element-2026-11-07]] — November 2026 ordinary Element chapter. See lines 1196–1204 for the conditional refund when a cancel handler cancels an order after a payment was created

- [[raw/stripe-js-element-address-element-2026-11-07]] — November 2026 raw reference — The Address Element.

- [[raw/stripe-js-element-events-on-blur-2026-11-07]] — November 2026 raw reference — Blur event.

- [[raw/stripe-js-element-events-on-escape-2026-11-07]] — November 2026 raw reference — Escape event.

- [[raw/stripe-js-element-other-element-2026-11-07]] — November 2026 raw reference — Other Elements.

- [[raw/stripe-js-element-other-methods-destroy-2026-11-07]] — November 2026 raw reference — Destroy an Element.

- [[raw/stripe-js-elements-object-create-element-2026-11-07]] — November 2026 raw reference — Create an Element.

- [[raw/stripe-js-elements-object-create-express-checkout-element-2026-11-07]] — November 2026 raw reference — Create the Express Checkout Element.

- [[raw/stripe-js-elements-object-get-element-2026-11-07]] — November 2026 raw reference — Get an Element.

- [[raw/stripe-js-financial-connections-collect-bank-account-token-2026-11-07]] — November 2026 raw reference — Use Financial Connections to collect a bank account Token for payouts.

- [[raw/stripe-js-initializing-2026-11-07]] — November 2026 raw reference — Initializing Stripe.js.

## Raw Sources

- [[raw/stripe-js-payment-intents-confirm-customer-balance-payment-2026-12-29|December 29, 2026 · Confirm a Customer Balance payment]]

- [[raw/stripe-js-elements-object-update-2026-12-29|December 29, 2026 · Update Elements Options]]

- [[raw/stripe-js-2026-12-29|December 29, 2026 · Stripe.js reference]]

- [[raw/stripe-js-tokens-2026-11-07|js/tokens · 2026-11-07]]

- [[raw/stripe-js-payment-request-can-make-payment-2026-11-07|PaymentRequest readiness and custom buttons (2026-11-07)]]
- [[raw/stripe-js-payment-request-create-2026-11-07|PaymentRequest creation options (2026-11-07)]]
- [[raw/stripe-js-elements-object-update-2026-11-07|Elements group options update (2026-11-07)]]
- [[raw/stripe-js-payment-intents-confirm-customer-balance-payment-2026-11-07|Stripe.js Customer Balance browser confirmation (2026-11-07)]]
- [[raw/stripe-js-2026-11-07|Stripe.js browser reference, 2026-11-07]]
