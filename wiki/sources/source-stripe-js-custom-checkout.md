---
title: "Stripe.js Checkout Sessions browser SDK reference"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/js/custom_checkout"
raw_files:
  - "stripe-js-custom-checkout-2026-12-29.md"
  - "stripe-js-custom-checkout-2026-11-07.md"
tags: [stripe, stripe-js, checkout, checkout-sessions, elements, checkout-form]
---

## December 29, 2026 · Elements with the Checkout Sessions API

Build a Stripe.js checkout with individual Elements or a single embedded form backed by a Checkout Session. Choose one source for the customer's phone number to avoid confirmation failure.

- Enable `phone_number_collection.enabled` on the Session for `updatePhoneNumber`, confirm-time `phoneNumber` or an Address Element with `fields.phone` set to `always`. Only one Address Element may collect the number. Its displayed field is required, `auto` and `never` hide it, and you must omit `validation.phone.required`. Clear any previous action value with `updatePhoneNumber(null)` before using the Element's value and omit confirm-time `phoneNumber` when the mounted Element collects it. Express Checkout payments use the wallet's number instead of the update action's value.
- Before `actions.confirm`, read and display either `total.total.amount` or the combination of `total.total.minorUnitsAmount`, `currency` and `minorUnitsAmountDivisor` to avoid an error. Check `canConfirm` separately from input validation. Session `complete` can precede payment completion. If you cancel an order on a component `cancel` event after creating a payment, refund that payment too.

On 2026-11-07 both initializer signatures marked `options` optional, confirm-time `phoneNumber` overrode the action value without a stated Address Element exception, and the Address Element factories omitted phone controls (15, 103, 303–307, 447–450, 1247–1363). On 2026-12-29 both signatures require an options object and phone collection has explicit prerequisites and source restrictions (15, 103, 303–311, 451–456, 1364–1371, 1431–1438). November described Express Checkout `maxRows` zero as unlimited (1398–1402). December specifies one row at zero with automatic overflow (1479–1483). Both captures restrict `checkoutForm.setView` to the private-preview `compact` layout. November required a positive index into the form change event's `views` array with `enabled` true (1823–1833). December permits a nonnegative index into that array with `canNavigate` true (1918–1928). The amount-display requirement and 20-second server-update timeout remain unchanged (November 427, 508 and December 431, 514).

Evidence — [[raw/stripe-js-custom-checkout-2026-12-29|Elements with the Checkout Sessions API, December 29]] · 2026-12-29 lines 13–53, 101–127, 303–311, 409–456, 508–514, 560–561, 592–603, 613–618, 674–697, 722–727, 843–894, 983–994, 1219–1254, 1364–1371, 1431–1438, 1479–1512, 1716–1720, 1827–1849, 1918–1928, 2088–2116.

Related — [[stripe]] · [[stripe-checkout]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This dated [[stripe|Stripe]] browser chapter covers composed Checkout Elements and the prebuilt Checkout Form, both backed by [[stripe-checkout|Checkout Sessions]]. See the [[source-stripe-js|full Stripe.js browser reference]] for the separate full embedded Checkout page and Intent-backed Elements. The [[source-stripe-checkout-elements-quickstart|Checkout Elements quickstart]] and [[source-stripe-checkout-form-quickstart|Checkout Form quickstart]] show integration flows. [[source-github-stripe-js|Stripe.js package declarations]] and [[source-stripe-react-stripejs|React bindings]] have their own version and provider evidence. All line numbers below point to the 2026-11-07 chapter.

- [[source-stripe-js-react-stripe-js]] — November 2026 Stripe guide — React Stripe.js reference.

## Initialize the Checkout SDK and load actions

- **Composed Elements.** `stripe.initCheckoutElementsSdk` accepts a Checkout Session client secret or promise. The prefill, appearance and loader options, opt-in Adaptive Pricing, and Clover defaults for saved-payment-method redisplay and saving are in lines 13–99. See [[source-stripe-checkout-elements-quickstart#November 2026 Stripe.js Checkout Elements SDK initialization|the standalone initializer]].
- **Prebuilt Form.** `stripe.initCheckoutFormSdk` also accepts a Checkout Session client secret or promise. Its top-level appearance, loader, fonts and saved payment settings configure the single form. Appearance `rules` are unsupported for this form. See lines 101–173 and the [[raw/stripe-js-custom-checkout-form-init-2026-11-07|Form initializer reference]].
- **Read and update.** After Checkout Elements initialization, `checkout.loadActions()` exposes actions to read and manipulate the Session. `actions.getSession()` reads the current Session data (lines 175–197). See [[raw/stripe-js-custom-checkout-checkout-object-2026-11-07|loadActions]] and [[raw/stripe-js-custom-checkout-session-2026-11-07|getSession]].

## Customer and cart updates

Use the Checkout actions below for controlled updates. For Express Checkout payments, the wallet supplies shipping and billing addresses, email and phone in place of the corresponding values from these update actions. Link for returning users needs `updateEmail` when the email was omitted at Session creation (lines 226–316).

| Chapter lines | Direct method references |
| --- | --- |
| 199–224 | [[raw/stripe-js-custom-checkout-apply-promotion-code-2026-11-07\|applyPromotionCode]] and [[raw/stripe-js-custom-checkout-remove-promotion-code-2026-11-07\|removePromotionCode]] |
| 226–316 | [[source-stripe-collect-addresses#November 2026 Checkout shipping address action\|updateShippingAddress]], [[raw/stripe-js-custom-checkout-update-billing-address-2026-11-07\|updateBillingAddress]], [[raw/stripe-js-custom-checkout-update-email-2026-11-07\|updateEmail]] and [[raw/stripe-js-custom-checkout-update-phone-number-2026-11-07\|updatePhoneNumber]] |
| 318–369 | [[source-stripe-js-custom-checkout-update-business-name\|updateBusinessName]], [[raw/stripe-js-custom-checkout-update-individual-name-2026-11-07\|updateIndividualName]] and [[raw/stripe-js-custom-checkout-update-tax-id-info-2026-11-07\|updateTaxIdInfo]] |
| 371–403 | [[raw/stripe-js-custom-checkout-update-line-item-quantity-2026-11-07\|updateLineItemQuantity]] and [[raw/stripe-js-custom-checkout-update-shipping-option-2026-11-07\|updateShippingOption]] |

With `name_collection.business.enabled`, using `updateBusinessName()` while the mounted Tax ID Element shows the business name field leads to `IntegrationError` at confirm. Set `fields.businessName: 'never'` on that Element to use the action for business-name collection (lines 318–325 and 1463–1482).

- [[raw/stripe-js-react-stripe-js-checkout-remove-promotion-code-2026-11-07]] — November 2026 React Checkout Elements raw reference — remove promotion code.

- [[raw/stripe-js-react-stripe-js-checkout-update-billing-address-2026-11-07]] — November 2026 React Checkout Elements raw reference — update billing address.

- [[raw/stripe-js-react-stripe-js-checkout-update-email-2026-11-07]] — November 2026 React Checkout Elements raw reference — update email.

- [[raw/stripe-js-react-stripe-js-checkout-update-individual-name-2026-11-07]] — November 2026 React Checkout Elements raw reference — update individual name.

- [[raw/stripe-js-react-stripe-js-checkout-update-line-item-quantity-2026-11-07]] — November 2026 React Checkout Elements raw reference — update line item quantity.

- [[raw/stripe-js-react-stripe-js-checkout-update-phone-number-2026-11-07]] — November 2026 React Checkout Elements raw reference — update phone number.

- [[raw/stripe-js-react-stripe-js-checkout-update-tax-id-info-2026-11-07]] — November 2026 React Checkout Elements raw reference — update tax id info.

## Validate Elements

`actions.validateElements()` validates mounted inputs for a step in the flow. Read the Session’s `canConfirm` separately for readiness (lines 405–419). See [[raw/stripe-js-custom-checkout-validate-elements-2026-11-07|validateElements]].

## Confirm the Checkout Session

Before `actions.confirm`, read and display `total.total.amount` or `total.total.minorUnitsAmount` together with `currency` and `minorUnitsAmountDivisor`. The method throws an error when that requirement is missed. The optional pre-collected PaymentMethod overrides Payment Element selection. The return URL can come from Session creation or `returnUrl`. Successful confirmation defaults to redirect, with `if_required` limiting redirection to redirect-based methods. Confirm-time address and contact fields can override earlier update actions. Use the respective `expressCheckoutConfirmEvent` or `formConfirmEvent` argument for the emitted callback (lines 421–500). See [[source-stripe-js-custom-checkout-confirm|the confirm method reference]].

- [[raw/stripe-js-react-stripe-js-checkout-confirm-2026-11-07]] — November 2026 React Checkout Elements raw reference — confirm.

## Run server update

`actions.runServerUpdate` wraps an async function that makes a server request to update the Checkout Session. The wrapper returns an error if the function has not resolved within 20 seconds. Use that result as the client timeout signal. The archive leaves server completion and rollback unspecified (lines 502–517). See [[raw/stripe-js-custom-checkout-run-server-update-2026-11-07|runServerUpdate]].

- [[raw/stripe-js-react-stripe-js-checkout-run-server-update-2026-11-07]] — November 2026 React Checkout Elements raw reference — run server update.

## The Session object

Use `getSession()` or subscribe to the Checkout Session `change` event for a current client view. `canConfirm` is false for missing or invalid required data. Endive and later also set it false while confirmation is in progress or an asynchronous update is pending. Session `complete` may precede completed payment processing. For sub-cent unit pricing, use `unitAmountDecimal` (lines 519–555, 639–650 and 918–929). The [[source-stripe-js-custom-checkout-session-object|Session object reference]] locates currency/divisor, line items, discounts, totals, shipping, tax, saved methods and status. The separate [[raw/stripe-js-custom-checkout-change-event-2026-11-07|Checkout Session change event]] delivers the Session object (lines 1034–1059).

## Checkout Elements factories and readback

- **Payment Element.** Fields set to `never` need to be supplied separately when required. Address fields omitted under `if_required` need no confirm-time replacement. Wallet field options are independent (lines 1069–1245). See [[source-stripe-js-custom-checkout-create-payment-element|createPaymentElement]]. The archive's payment-method ordering text mentions Checkout Session and then PaymentIntent in the same rule (lines 1183–1189).
- **Address Elements.** See [[raw/stripe-js-custom-checkout-create-billing-address-element-2026-11-07|createBillingAddressElement]] and [[raw/stripe-js-custom-checkout-create-shipping-address-element-2026-11-07|createShippingAddressElement]] (lines 1247–1363). Element-level readback validates fields and can select the returned address `state` format independently of the Session change event or the Intent-backed Address Element result. With no explicit format, Clover and below use a browser-language heuristic and Dahlia and above default to `latin` (lines 1552–1608). See the [[raw/stripe-js-custom-checkout-get-value-billing-address-element-2026-11-07|Billing Address Element getValue reference]] and [[source-stripe-collect-addresses#November 2026 Checkout Shipping Address Element readback|Shipping Address Element getValue reference]].
- **Express Checkout, Currency Selector and Tax ID.** See [[source-stripe-express-checkout-element#November 2026 Checkout Sessions Express Checkout factory|createExpressCheckoutElement]], [[raw/stripe-js-custom-checkout-create-currency-selector-element-2026-11-07|Checkout Elements createCurrencySelectorElement]] and [[source-stripe-tax-id-element#November 2026 Checkout Tax ID Element options|createTaxIdElement]] (lines 1365–1502). Real-time Tax ID verification requires Tax Complete or Tax Custom. The Tax ID Element emits `loaderror` if the account is ineligible (lines 1488–1496).
- **Other Controls.** Contact Details and its getter appear in lines 1504–1538. Use [[raw/stripe-js-custom-checkout-change-appearance-2026-11-07|changeAppearance]] and [[raw/stripe-js-custom-checkout-load-fonts-2026-11-07|loadFonts]] for the visual options after initialization (lines 1634–1667).

- [[raw/stripe-js-react-stripe-js-checkout-billing-address-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — billing address element.

## Create an embedded form

Call `checkoutFormSdk.createForm` on the initialized Form SDK. Its options cover layout, saved-address contacts, amount summary, promotion codes and Express Checkout. The `compact` multi-step layout is private preview (lines 1669–1760). See [[raw/stripe-js-custom-checkout-create-form-2026-11-07|createForm]].

| Chapter lines | Direct Form references |
| --- | --- |
| 1762–1785, 1811–1821 | [[source-stripe-currency-selector-element#November 2026 Checkout Form Currency Selector creation\|Form createCurrencySelectorElement]], [[raw/stripe-js-custom-checkout-form-get-currency-selector-element-2026-11-07\|Form getCurrencySelectorElement]] and [[raw/stripe-js-custom-checkout-get-form-2026-11-07\|getForm]] |
| 1786–1809 | [[raw/stripe-js-custom-checkout-checkout-form-get-value-2026-11-07\|Form getValue]] validates mounted form input. Use `options.address.format` for both returned address state fields. The same Clover-to-Dahlia default change applies. |
| 1823–1839 | [[raw/stripe-js-custom-checkout-checkout-form-set-view-2026-11-07\|Form setView]] applies only to compact private-preview layouts. The referenced index must be enabled in the Form change payload. |

- [[raw/stripe-js-react-stripe-js-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — 2026 11 07.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form.

- [[raw/stripe-js-react-stripe-js-checkout-form-checkout-form-provider-2026-11-07]] — November 2026 React Checkout Form raw reference — checkout form provider.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout.

- [[raw/stripe-js-react-stripe-js-checkout-form-use-checkout-form-2026-11-07]] — November 2026 React Checkout Form raw reference — use checkout form.

## Component events and confirmation sequencing

Element events identify their emitting `elementType`. The [[raw/stripe-js-custom-checkout-element-events-on-change-2026-11-07|component change event]] has Element-specific fields, separate from the Checkout Session change payload. The event chapter locates ready, focus, blur, escape, load error and loader start (lines 1841–1991).

- [[raw/stripe-js-react-stripe-js-checkout-express-checkout-element-2026-11-07]] — November 2026 React Checkout Elements raw reference — express checkout element.

### Confirm event

For Checkout Express Checkout Element and Checkout Form, the event triggers the integration's confirmation call. Pass the event via the matching argument documented on `actions.confirm` (lines 491–494 and 1993–2001). See [[raw/stripe-js-custom-checkout-element-events-on-confirm-2026-11-07|component confirm event]].

### Cancel event

For those two components, dismissal can send `cancel` after `confirm` in some browsers. When the integration uses this hook to cancel an order and a payment was just created, the documentation also directs it to refund that payment. Dismissal by itself establishes no payment outcome (lines 2003–2014). See [[raw/stripe-js-custom-checkout-element-events-on-cancel-2026-11-07|component cancel event]].

## Raw Sources

- [[raw/stripe-js-custom-checkout-2026-12-29|December 29, 2026 · Elements with the Checkout Sessions API]]

- [[raw/stripe-js-custom-checkout-2026-11-07|Stripe.js Checkout Sessions browser SDK chapter (2026-11-07)]]

## Related raw API references

- [[raw/stripe-payments-advanced-dynamically-update-discounts-2026-11-07|payments/advanced/dynamically-update-discounts · 2026-11-07]]
