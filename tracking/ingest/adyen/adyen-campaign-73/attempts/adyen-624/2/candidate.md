---
title: "Redirect 3DS2 iOS Drop-in integration | Adyen Docs"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/ios-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/ios-drop-in/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/ios-drop-in/2026-09-15.md"
tags: [adyen, ios, drop-in, cards, 3d-secure, 3ds2, redirect, checkout-api]
---

## Overview

Adyen’s December 27, 2026 guide covers redirect 3DS2 card authentication in an existing iOS Drop-in integration. Merchants need a backend, Drop-in on the payment form and the cards they want to accept added in the test Customer Area. Adyen does not support WebViews during checkout (lines 19–38).

## Key takeaways

Adyen strongly recommends collecting cardholder name and billing address in advance and directs merchants to send both to the backend. Enable configuration.card.showsHolderNameField (lines 42–66).

The app sends data.paymentMethod from didSubmit to the merchant server. The Advanced /payments request requires channel iOS, a custom app returnUrl and browserInfo. For Visa and JCB, include paymentMethod.holderName, shopperIP and shopperEmail or a correctly formatted phone number. Adyen drops malformed phone values (lines 73–96).

Without an action, present the /payments resultCode. For action.type redirect, pass the action to the app for Drop-in to handle. On app return, notify Drop-in through RedirectComponent.applicationDidOpen(from:). The server posts didProvide data to /payments/details to retrieve the result after authentication on Checkout API v67 and later or complete the payment with payment data on earlier versions (lines 635–676).

A webhook also reports the outcome. Authorised requires separate capture under manual capture. Keep all live requests for one payment session in the same endpoint region to avoid possible authentication errors (lines 812–829).

> [!info] Documentation changes
> The 2026-09-15 requirements specified backend and Drop-in setup, adding the cards the merchant wants to accept in the test Customer Area and reading the SCA guide if using 3DS for PSD2 compliance (lines 29–35). The 2026-12-27 requirements retain those steps and explicitly state that Adyen does not support WebViews during checkout (lines 31–38). September’s silence establishes neither prior support nor when the limitation took effect. Both guides separately direct merchants to use test card numbers to exercise authentication scenarios (2026-09-15 line 779, 2026-12-27 line 825). Both introductions mention returning to a website, although the detailed iOS procedures specify a custom app URL and app-delegate callback (2026-09-15 lines 25, 83–84 and 617–628, 2026-12-27 lines 27, 86–87 and 663–674). December revises the /payments server-library examples, including Java’s iOS channel enum and placeholder return URL and user agent (2026-09-15 lines 137–181 and 190–587, 2026-12-27 lines 140–191 and 200–633). The app URL and browser information requirements, Checkout API v67 distinction, manual-capture condition and live-region warning remain unchanged (2026-09-15 lines 83–86, 630, 772 and 783, 2026-12-27 lines 86–89, 676, 818 and 829).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen webpage describes redirect 3D Secure 2 card authentication in an existing iOS Drop-in integration. It routes the merchant from card-field configuration and server-side `/payments` parameters through Drop-in's redirect action, app return, server-side `/payments/details`, result presentation, and asynchronous payment webhook. The captured page is a 2026-09-15 snapshot whose own `last_modified` metadata is 2021-05-11; its SDK links and multi-language API examples are versioned examples, not evidence of current SDK behavior.

### Key takeaways · 2026-09-15

- The merchant first needs its iOS Drop-in and backend integration and cards enabled in the test Customer Area. The guide recommends collecting holder name and billing address for authentication performance. Drop-in supplies `data.paymentMethod` in `didSubmit`; the app passes it to the merchant server, which makes `/payments` with the iOS channel, an app return URL, browser information, and other required or conditionally required 3DS fields. Consult the parameter table for scheme-specific conditions, including Visa and JCB.
- If `/payments` has no `action`, this guide describes the transaction as exempt or out of scope for 3DS authentication and routes the `resultCode` to shopper presentation. For `action.type=redirect`, the merchant passes the action to the iOS app; Drop-in handles the redirect. The app informs Drop-in of its custom-URL return through `RedirectComponent.applicationDidOpen(from:)`, then `didProvide` supplies details for the merchant server's `/payments/details` request.
- The page distinguishes Checkout API v67 and later, where it says authorization happens after shopper authentication and `/payments/details` obtains the payment result, from earlier versions where the request containing payment data completes the payment. Use the returned `resultCode` for the shopper-facing result; an asynchronous webhook also reports the outcome. An `Authorised` card result still requires capture when manual capture is configured.
- On live endpoints, all API requests for one payment session must use the same live endpoint region. Mixing regions between `/payments` and `/payments/details` may cause 3DS authentication errors.

### Detail locators · 2026-09-15

- `## Requirements`, `## Collect additional parameters in your payment form`, and `## Show the available cards in your payment form` — existing integration, card setup, holder-name and billing-address guidance, `/paymentMethods`, and iOS configuration.
- `## Make a payment` — client/server handoff, parameter table with unconditional and conditional fields, versioned sample requests, and no-action versus redirect-action response routing.
- `## Handle the redirect result` — iOS app-delegate callback, `didProvide` data, server-side `/payments/details`, and Checkout API version distinction.
- `## Present the payment result` — synchronous result codes, asynchronous webhook, and manual-capture qualification.
- `## Test and go live` — test scenario navigation, go-live route, and same-region live endpoint warning.

### Related · 2026-09-15

- Company: [[adyen]]
- Concept: [[adyen-3d-secure]]
- Related native integration concept: [[adyen-ios-sdk]]
- Web counterpart: [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-drop-in]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/ios-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/ios-drop-in/2026-09-15|2026-09-15 snapshot — iOS Drop-in redirect 3DS2 guide]]
