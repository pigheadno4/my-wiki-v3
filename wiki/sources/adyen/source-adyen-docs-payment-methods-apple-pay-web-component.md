---
title: "Adyen Apple Pay Web Component"
type: source
date_ingested: 2026-10-24
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/apple-pay/web-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/payment-methods/apple-pay/web-component/2026-12-27.md"
  - "adyen/docs/payment-methods/apple-pay/web-component/2026-09-15.md"
tags: [adyen, apple-pay, web-components, online-payments, wallets]
---

## Overview

The December 27, 2026 guide covers Apple Pay for existing Web Components integrations using Sessions `/sessions` or Advanced `/payments`. Add Apple Pay in Customer Area and configure a certificate. With the merchant’s certificate, `onValidateMerchant` is required. The server requests the merchant session using the validation URL. The client handler resolves with that session or rejects on error. Adyen’s certificate requires no extra basic Component configuration. Mount only after `isAvailable()` resolves (lines 23–49, 103–178).

## Key takeaways

Component v6.10.0+ supports code scanning on compatible third-party devices. Safari iframes require payment permission on Safari 17+ and matching origins on earlier versions (lines 55–78). Shopper authorization in Apple Pay does not confirm Adyen authorization (lines 228–234).

Returning shoppers confirm each Apple Pay purchase on their device. Reserve Adyen-stored tokens for merchant-initiated subscriptions and unscheduled card-on-file payments. Recurring tokenization requires v5.39.0+ and `recurringPaymentRequest`. Adyen strongly recommends explicit shopper permission (lines 347–359).

Live processing requires the API Clientside Encryption Payments role. With Adyen’s certificate, host the specified association file on every domain and subdomain. The previous version fails verification. Editing generic Apple Pay domains in the live Adyen Customer Area requires Change payment methods. Scheme-specific variants need no domain configuration. Both certificate paths require firewall setup (lines 445–508).

> [!warning] Contradiction
> Conflict over the association archive for live Apple Pay Web Components using Adyen’s certificate. The 2026-09-15 guide linked the 2026 ZIP (line 443). The 2026-12-27 guide links the 2024 ZIP and says the file was updated on May 16, 2024. It directs merchants hosting the previous version to replace it because verification fails (lines 451–453). Neither capture establishes whether the September archive contained that previous version. The hosting requirements, example association file and generic Apple Pay domain editing procedure in the live Adyen Customer Area remain unchanged (2026-09-15 lines 445–476, 2026-12-27 lines 455–486).
>
> The 2026-09-15 guide described creating and reusing recurring tokens generally (lines 345–351, 423–427). The 2026-12-27 guide explicitly rules out an Adyen-stored token for a returning shopper’s Apple Pay one-click purchase. That payment request lacks a cryptogram and usually encounters scheme refusal. Some issuers and schemes authorize it, but Adyen advises against relying on that exception. Merchants can still create tokens for subscriptions and unscheduled card-on-file payments they initiate (lines 349–359, 431–435). September’s wording did not establish one-click eligibility. The v5.39.0 minimum, required `recurringPaymentRequest` and permission recommendation remain unchanged.
>
> The historical summary incorrectly assigned callback resolution and rejection to the merchant’s server. Both captures show the same division of work for either endpoint when merchants use their own certificate. The server requests the merchant session using the validation URL. The client-side `onValidateMerchant` handler calls `resolve` with the returned session or `reject` on error (2026-09-15 lines 115–131, 145–161, 2026-12-27 lines 117–133, 147–163).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] page, last-modified metadata 2019-09-06 and captured 2026-09-15, describes adding Apple Pay to an existing **Web Components** integration using either Sessions `/sessions` or Advanced `/payments`. It covers component setup, certificate-dependent merchant validation, browser and iframe limits, recurring configuration, testing and live-domain setup. See [[adyen-online-payments]]. It is a historical setup guide, not proof of current method availability or a completed authorization, capture or settlement. See raw lines 15–47 and 437–498.

### Key takeaways · 2026-09-15

- The prerequisite is an existing Web Components flow: Sessions for `/sessions`, Advanced for `/payments`. The page calls for Apple Pay added in Customer Area, Apple Pay set up with Adyen's or the merchant's own certificate, and the **Change payment methods** Customer Area role. The **API Clientside Encryption Payments role** is specifically for live Apple Pay processing. The two requirements tabs differ: the Sessions tab calls for allowing Apple Pay IP addresses on the server; the Advanced tab additionally specifies Apple test cards and a Sandbox tester Apple ID for Adyen TEST, an Apple Developer account even with Adyen's certificate, and domain verification for each domain when using the merchant's own certificate. See raw lines 21–47.
- On Component **v6.10.0+**, the page says Apple Pay can be offered on supported third-party browsers/devices, including Windows and Chromebooks, with code-scanning completion. Earlier-version compatibility differs: macOS Safari; iOS/iPadOS all browsers including web views; no non-Apple devices. For Safari iframe embedding, Safari 17+ needs `allow="payment"`; Safari 16 or earlier requires matching iframe and top-level origin, including specified protocol, full host and port. These are browser/version conditions, not universal device eligibility. See raw lines 49–76.
- With **Adyen's certificate**, this Component page says neither Sessions nor Advanced needs extra Apple Pay Component configuration. With the **merchant's own certificate**, `onValidateMerchant` is required to display the payment sheet; the merchant's server uses the validation URL to request an Apple Pay session and resolves or rejects the callback. The guide directs mounting only after `isAvailable()` resolves. Certificate setup and availability checks precede payment execution. See raw lines 101–176.
- Optional component request data covers button properties, contacts, shipping, `merchantCapabilities`, `supportedCountries`, and `recurringPaymentRequest`; the last is required for this page's recurring setup. `shippingContactEditingMode` is marked v6.13.0+. `onAuthorized` is called after shopper authorization in Apple Pay and can continue/stop the flow; it is **not** Adyen payment authorization or settlement. `onApplePayCodeClose` only signals code-window closure. See raw lines 178–232.
- Wallet Order Tracking is marked **v6.0.0+**. The guide says its callback fires after payment completion in Sessions but after `onSubmit` resolves in Advanced; order-detail failure closes the overlay while payment can still complete without a Wallet order. Its prose names `onOrderTracking` while the sample uses `onOrderTrackingRequest`, and that JavaScript-shaped sample is fenced as `swift`; treat it as illustrative, not a verified copy-ready implementation. `applePayCapabilities` is marked **v6.10.0+** and is recommended here only for product-page display decisions. See raw lines 271–343.
- Apple Pay recurring tokenization is described for **v5.39.0+**. The page strongly recommends explicit shopper permission and transparency about schedule/amount, requires `recurringPaymentRequest` in Apple Pay configuration, then sends token creation and later payment handling to [[adyen-tokenization]]. Its v6 example omits a comma in `new ApplePay(checkout {`; sample dates and URLs are illustrative. A recurring request does not prove token creation or future charges. See raw lines 345–427.
- For live setup with **Adyen's certificate**, the page calls for an accessible, unprotected, unredirected domain-association file with `Content-Type: text/plain` at the specified `/.well-known/` path on every domain including subdomains, live Customer Area setup, and generic Apple Pay domain configuration. Domain edits require the Change payment methods role; scheme-specific Apple Pay variants are outside that domain-edit flow. Both certificate paths call for Apple IP access and `out.adyen.com`; the guide warns DNS-resolved IP allow lists can become stale. The own-certificate path points to a separate Apple Developer merchant-identifier setup. These are steps, not evidence of completed verification or live payments. See raw lines 437–498.

### Detail locators · 2026-09-15

- **Flow-specific requirement tables and Safari/device compatibility:** raw lines 21–76.
- **Sessions/Advanced certificate callback, mounting, optional request fields and events:** raw lines 78–269. The v6 and v5 mount examples use `applepay` despite naming the instance `applepayComponent` at raw lines 241–269.
- **Order tracking, capabilities and versioned recurring configuration:** raw lines 271–427.
- **Test and live certificate/domain/firewall setup:** raw lines 429–498.

### Related · 2026-09-15

- [[adyen-online-payments]]
- [[adyen-tokenization]]
- [[source-adyen-docs-payment-methods-apple-pay]]
- [[source-adyen-docs-payment-methods-apple-pay-apple-pay-certificate]]
- [[source-adyen-docs-payment-methods-apple-pay-handle-apple-pay-errors]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/apple-pay/web-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/payment-methods/apple-pay/web-component/2026-09-15|Apple Pay Web Component — captured 2026-09-15]]
