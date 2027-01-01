---
title: "Stripe — The Element"
type: source
date_ingested: 2027-01-01
original_format: webpage
tags: [stripe, stripe-elements]
canonical_url: "https://docs.stripe.com/js/element"
raw_files:
  - "stripe-js-element-2026-12-29.md"
  - "stripe-js-element-2026-11-07.md"
---

## December 29, 2026 · The Element

Stripe.js developers can explicitly require a billing address in Express Checkout and control whether additional payment buttons move into an overflow menu. The December 29, 2026 browser reference also documents Payment Element layout selection, Apple Pay shipping event responses, Address Element lookup and the lifecycle of individual Elements.

- Express Checkout `billingAddressRequired` defaults to `false` when creation includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired`, `shippingRates`, `emailRequired`, `applePay`, `lineItems` or `business`, or a later update includes `allowedShippingCountries`, `phoneNumberRequired`, `shippingAddressRequired` or `emailRequired`. Otherwise it defaults to `true`. An explicit boolean overrides the default. Stripe recommends collection for address verification and fraud prevention. The deprecated `click` payload describes collection by default and directs developers to the creation option (lines 759–767, 920–928, 1038–1043).
- Express Checkout `layout.maxRows` defaults to `0`, which shows one row with the default `overflow` of `'auto'`. Use `'never'` to show every button without an overflow menu. It cannot accompany a positive `maxRows`. `maxColumns` still defaults to unlimited (lines 797–806, 931–940).
- If shipping is required, supply valid `shippingRates` at creation, on `click` or on `shippingaddresschange`. PayPal displays only the first 10 rates. For valid address or rate changes, `resolve` can include `applePay.deferredPaymentRequest`. Supply `freeCancellationDate` and `freeCancellationDateTimeZone` together if either is set. Both shipping change events exclude Elements with Checkout Sessions, which manages changes through the Session. Browsers may redact the interim address (lines 856–863, 1257–1312, 1352–1362, 1374–1429).
- An Express Checkout `click` handler must resolve or reject within one second. Use `confirm` to initiate payment confirmation. A browser can emit `cancel` after authorization and `confirm`. If the integration then cancels the order, refund the payment it created (lines 964–984, 1101–1102, 1110–1139, 1198–1206).
- Payment Element `element.update()` shallow-merges options. Use `elements.fetchUpdates()` to reflect associated PaymentIntent or SetupIntent changes. Creation and updates accept `'auto'`, `'accordion'` or `'tabs'`. Radio inputs, spacing and visible item count apply only to accordion. Supply billing data disabled with `never` to `stripe.confirmPayment()` or Stripe rejects the payment. Optional address fields omitted with `if_required` need no replacement. Disabling address collection can affect authorization rates and network fees under network cost plus pricing (lines 26–54, 109–139, 386–421, 476–506, 641–647).
- An Elements group can contain one Address Element per mode. Omit lookup options for a single instance or include `mode` whenever supplying options. Address `getValue()` validates input and returns `state` using a browser-language heuristic through Clover and Latin characters by default from Dahlia onward. Real-time Tax ID verification defaults to `never`. Enabling `if_supported` requires Tax Complete or Tax Custom pricing and an ineligible account triggers `loaderror` (lines 1561–1570, 1674–1687, 1726–1741, 1790–1798).
- Mount each Element in its own empty container and wait for `ready` before common instance methods. `unmount()` permits remounting. `destroy()` permanently ends the instance. The reference flags `focus()` as unavailable on iOS 13+. For Express Checkout button availability, use `availablepaymentmethodschange.paymentMethods` in place of the deprecated `ready.availablePaymentMethods` field (lines 1221–1237, 1920–1942, 1968–2000, 2023–2042).

On November 7, 2026, Express Checkout listed seven creation options that defaulted `billingAddressRequired` to `false` and described `maxRows` of `0` as unlimited. On December 29, 2026, both creation and update sections add `shippingRates` at creation and four later update options to the billing rule. They describe one row at `0` with automatic overflow. Explicit billing overrides and the ban on positive `maxRows` with `'never'` remain (November lines 757–765, 795–804, 918–926, 929–938, December lines 759–767, 797–806, 920–928, 931–940).

November listed recurring and automatic reload Apple Pay requests in both shipping change responses. December also lists deferred requests there, retaining the Checkout Sessions exclusion. Payment Element creation now gives time zone examples for the already paired cancellation fields. Other Apple Pay request descriptions were shortened (November lines 257–272, 586–624, 712–749, 991–1028, 1255–1303, 1356–1404, December lines 257–274, 588–626, 714–751, 993–1030, 1257–1321, 1374–1438).

November named accordion and tabs for Payment Element creation and updates and required Address lookup `mode` with multiple instances. December explicitly adds automatic layout selection and requires `mode` whenever lookup options are supplied, allowing omission of the object for one instance (November lines 26–50, 397–419, 1640–1654, December lines 26–50, 399–421, 1674–1687). The heading changed from LoadStart to LoaderStart and the card brand choice link changed. The `loaderstart` event name and `networkschange` loading sequence stayed the same (November lines 2111–2117, 2136–2143, December lines 2144–2150, 2169–2176). These edits establish documented behavior without dating a runtime rollout.

Evidence — [[raw/stripe-js-element-2026-12-29|The Element, December 29]] · December 29, 2026 lines 15–235 and 371–689 cover Payment Element creation, retrieval, updates, refresh, collapse and availability. Lines 692–956 and 964–1499 cover Express Checkout configuration and callbacks. Lines 1501–1542 cover Contact Details, 1545–1741 Address, 1749–1826 Tax ID, 1834–1918 Issuing and individual payment method Elements, and 1920–2176 mounting, methods and events.

## Related

[[stripe]] · [[stripe-elements]]

## Raw Sources

- [[raw/stripe-js-element-2026-12-29|December 29, 2026 · The Element]]

- [[raw/stripe-js-element-2026-11-07|Previous November 7 capture for comparison]]

