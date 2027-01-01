---
title: "Adyen Apple Pay Web Component express checkout"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/apple-pay/web-component/express-checkout"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/apple-pay/web-component/express-checkout/2026-12-27.md"
  - "adyen/docs/payment-methods/apple-pay/web-component/express-checkout/2026-09-15.md"
tags: [adyen, apple-pay, web-component, express-checkout]
---

## Overview

Adyen’s Apple Pay Web Component supports express checkout with Advanced flow or, from v6.31.0, Sessions flow. Add Apple Pay in Customer Area, configure your own or Adyen’s certificate and set up the base Component. Check shopper availability before mounting on supported browsers and devices (lines 21–40, 217–232).

## Key takeaways

Set `isExpress` to true. Billing accepts only `postalAddress`. Configure shipping contact fields (lines 76–96).

For an accepted address, update shipping options, line items and total. For a rejected address, the example resolves with the existing total and a `shippingContactInvalid` error, then returns without recalculating. `BR` is illustrative. The table says `newShippingMethod`, while the code uses `newShippingMethods`. Shipping-method changes update line items and total (lines 100–186).

Validate revised totals and send them separately to Adyen. After shopper authorization, check shopper information and resolve or reject `onAuthorized`. Advanced flow passes the updated amount through `onSubmit` for `/payments` (lines 188–212).

Sessions amount updates require Checkout API v72 or later. Create the session with `payable` false. Before submission, use `beforeSubmit` to have your server PATCH `/sessions/{sessionId}` with callback `sessionData`, the server-calculated final amount and `payable` true. This prevents further updates. Resolve with returned `sessionData`. The example rejects on error (lines 236–279).

Use Apple sandbox cards and check test status in Customer Area. Live processing requires the API Clientside Encryption Payments role and certificate go-live steps (lines 283–295).

> [!info] Documentation changes
> On 2026-09-15, the guide specified Advanced flow Web Components v6, showed client-side total updates and placed `onAuthorized` before `onSubmit` (lines 31–35, 126–138, 163–198). On 2026-12-27, it retains Advanced flow and adds Sessions flow from v6.31.0, with `onAuthorized` before `beforeSubmit` for Sessions (lines 21–40, 199–201). December explicitly requires validation and separate transmission of revised amounts to Adyen. Advanced flow uses `onSubmit` for `/payments`. Sessions amount updates require Checkout API v72 or later, creation with `payable` false and a server PATCH before submission using callback `sessionData`, the server-calculated final amount and `payable` true. This prevents further updates. The integration passes the returned `sessionData` to `actions.resolve` (lines 188–193, 236–259). The earlier warning about missing payment-request instructions applies to September’s examples. December supplies those instructions, although the wallet total and shopper authorization alone still do not establish payment success. September specified v6.10.0 or later for all supported third-party browsers and restricted earlier versions (line 33). December refers to supported browsers and devices (line 38), leaving earlier-version compatibility unresolved. Both examples recalculate for accepted addresses but resolve with the existing total and an error for a rejected address before returning (September lines 112–138, December lines 119–145). Both retain inconsistent shipping-method field and mount variable names (September lines 104, 135, 261, 331–334, December lines 111, 142, 322, 392–395). Contact configuration, availability checks, sandbox testing and live credential and certificate requirements remain (September lines 69–89, 201–234, December lines 76–96, 217–232, 283–295).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide adds an **Apple Pay express checkout** option to an existing **Advanced-flow Web Components v6** integration. The button can request shopper billing/shipping contact details to prefill checkout, while callbacks adjust displayed shipping choices and totals. It presumes Apple Pay is added in Customer Area, an Apple Pay certificate is set up with Adyen or the merchant, and the base Apple Pay Web Component integration exists. The page is an add-on, not a complete server payment or outcome flow. [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The guide says **v6.10.0+** of the Component can offer Apple Pay on supported third-party browsers; earlier versions have device/browser compatibility limits delegated to another guide. It requires the **API Clientside Encryption Payments role for live processing** and separately routes live certificate/domain setup to the Apple Pay Web Component guide. The page does not establish availability for a particular browser, shopper, merchant, or certificate. See raw lines 27–35 and 230–234.
- Express configuration sets `isExpress: true`; `requiredBillingContactFields` allows only `postalAddress` here, while the example asks for shipping postal address, name, phonetic name, phone, and email. Its `countryCode: 'US'` is an example value, not a universal country restriction. The flow says to check `isAvailable()` before mounting, which is a client availability check, not authorization or live-account proof. See raw lines 39–89 and 201–218.
- For **shipping-address changes**, the callback receives the selected contact and should return updated line items, shipping methods and total, or an error for a rejected address. For **shipping-method changes**, it returns updated line items and total. The examples write a new total to `ApplePayAmountHelper` client application state. They do **not** show recalculating and authorizing a matching amount on the merchant server or updating the eventual payment request, so the examples alone cannot establish charged-amount consistency. See raw lines 91–179 and 272–319.
- `onAuthorized` receives Apple Pay shopper information **before** `onSubmit`; the handler must resolve or reject to continue. Its name describes a wallet event here, not final Adyen payment authorization. The sample logs raw/preformatted data and immediately resolves, but the prose calls for checks before continuing. Do not treat that log line or automatic resolution as a privacy-reviewed validation implementation. The page contains no final payment-status or webhook/capture/settlement procedure. See raw lines 181–199 and 321–327.
- The examples are schematic and internally inconsistent: the shipping-contact update table says `newShippingMethod` (singular) while code sends `newShippingMethods` (plural); the mount fragments alternate `applePay`, `applepay`, and `applePayComponent`, though only `applepay` is defined in the combined sample. Helpers such as `fetchNewShippingMethods` and `createApplePayTotal` are placeholders. Verify actual API names and implement validation/amount synchronization in the base integration before use. See raw lines 99–105, 110–140, 203–218, and 260–338.
- Testing uses Apple's sandbox test cards and Adyen Customer Area test status; live use has the separate API-role and Apple Pay certificate go-live steps. Test-card display or `isAvailable()` is not proof of a successful live authorization or capture. See raw lines 220–234.

### Detail locators · 2026-09-15

- Required integration, browser-version and certificate prerequisites: raw lines 25–35.
- Express contact fields and client event/update examples: raw lines 67–199.
- Availability/mount and test/live gate: raw lines 201–234.
- Consolidated HTML/JavaScript example with name mismatches: raw lines 236–339.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[source-adyen-docs-payment-methods-apple-pay-web-component]]
- [[adyen]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/apple-pay/web-component/express-checkout/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/apple-pay/web-component/express-checkout/2026-09-15|Adyen Apple Pay Web express checkout snapshot]]
