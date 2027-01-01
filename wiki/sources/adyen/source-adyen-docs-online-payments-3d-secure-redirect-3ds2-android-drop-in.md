---
title: "Adyen Redirect 3DS Android Drop-in Integration"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/android-drop-in"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-drop-in/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-drop-in/2026-09-15.md"
tags: [adyen, android, drop-in, 3d-secure, 3ds2, redirect, checkout-api]
---

## Overview

The December 27, 2026 guide covers redirect 3D Secure 2 for card payments in an existing Android Drop-in v4.0.0 or later integration. Merchants must set up the backend and payment form and add the cards they want to accept in the test Customer Area. Adyen does not support WebViews during checkout (lines 19–40).

## Key takeaways

Configure Drop-in to collect the cardholder name. Pass paymentComponentData.paymentMethod to the server for /payments. Use channel Android, the Drop-in returnUrl and browserInfo with acceptHeader and userAgent. The Java example incorrectly specifies IOS. Visa and JCB require the holder name, shopper IP and email or a qualifying phone number (lines 52–96, 179–192).

Without an action, return DropInServiceResult.Finished with resultCode. For action.type redirect, return DropInServiceResult.Action with the action. On app return, forward actionComponentData.details to the server for POST /payments/details. On Checkout API v67+, this retrieves the result after authentication. On v66 and earlier, include paymentData to complete payment. The guide conflicts over server versus app storage (lines 635–710).

Present resultCode and expect an asynchronous webhook. Merchants using manual capture must capture an Authorised payment. Keep all live requests for one payment session in the same endpoint region to avoid possible authentication errors (lines 844–863).

> [!warning] Contradiction
> Conflict between the Android request instructions and the Java examples persists in a different form. Both captures require channel Android. The 2026-09-15 Java example left the channel enum incomplete (lines 82–86, 169–182). The 2026-12-27 example specifies IOS and substitutes placeholders for userAgent and returnUrl (lines 85–89, 179–192). December revises the server-library example versions and code without changing the Android Drop-in v4.0.0 minimum (September lines 27, 134–587, December lines 29, 137–633).
>
> The 2026-09-15 prerequisites did not mention WebViews (lines 27–37). The 2026-12-27 requirements explicitly exclude WebViews during checkout (lines 29–40). Neither capture establishes earlier support or when the limitation took effect. Both instruct merchants to add the cards they want to accept in the test Customer Area. Using test card numbers to exercise authentication scenarios is a separate step (September lines 35–36, 813, December lines 37–39, 859).
>
> Both introductions mention a website return, but the detailed procedures describe return to the Android app. Both retain the Checkout API v67 result-retrieval boundary and conflicting server and app storage instructions for paymentData on v66 and earlier (September lines 25, 623, 655–664, December lines 27, 669, 701–710).
>
> The historical summary understated the capture obligation. Under manual capture, merchants must capture an Authorised payment. Both guides require this step and retain the same live endpoint region for all requests in a payment session (2026-09-15 lines 806, 817, 2026-12-27 lines 852, 863).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] guide describes adding redirect 3D Secure 2 card authentication to an existing Android Drop-in integration, for Android Drop-in v4.0.0 or later. It covers client configuration, server `/payments` parameters, redirect action handling, the shopper's return to the app, `/payments/details`, result presentation, and live endpoint routing. It is an integration guide for [[adyen-3d-secure]], not evidence of a particular payment outcome.

### Key takeaways · 2026-09-15

- The merchant configures Android Drop-in to collect the cardholder name, passes `paymentComponentData.paymentMethod` from the app to the server, and sends a `/payments` request with `channel=Android`, a Drop-in return URL, and the documented 3DS2 data. The guide's request table marks `browserInfo` with `acceptHeader` and `userAgent` as required here; it conditionally requires Visa/JCB cardholder name, shopper IP, and email or a qualifying phone number. See the raw table for precise conditions and formats.
- On `/payments`, no `action` means the guide treats the transaction as exempt or out of scope for 3DS2 and has Drop-in finish with the returned `resultCode`. With `action.type=redirect`, return `DropInServiceResult.Action` and the action so Drop-in redirects the shopper. After return to the app, send `actionComponentData.details` to the server for `/payments/details`. Do not infer authorization from the presence or absence of a redirect; use the result and asynchronous webhook outcome.
- Checkout API v67+ and v66-or-earlier have different completion steps. The guide says v67+ authorizes after shopper authentication and calls `/payments/details` to obtain the payment result; earlier versions need `paymentData` in `/payments/details` to complete payment. For v66 or earlier, its response table says to store `action.paymentData` on the server, while its later details instruction describes that value as stored locally in the client app. The snapshot therefore leaves the storage location internally inconsistent; verify the applicable version-specific integration before implementing that older handoff.
- The examples use test endpoints and test environment. For live traffic, the guide warns that `/payments` and `/payments/details` for the same payment session must use the same live endpoint region, or 3DS authentication errors may result. An `Authorised` result may still require capture when manual capture is configured.

### Detail locators · 2026-09-15

- **Scope, prerequisites, and Drop-in card configuration:** raw lines 15–66.
- **Payment request conditions and return URL:** raw lines 68–93. Multi-language request examples, with test values and library versions, occupy raw lines 95–587.
- **`/payments` action handling by Checkout API version:** raw lines 589–651.
- **Return to app and `/payments/details` version split:** raw lines 653–664. Request/response examples occupy raw lines 666–794.
- **Result codes, webhook outcome, testing, and live region warning:** raw lines 798–817.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-3d-secure]]
- [[source-adyen-docs-online-payments-3d-secure]]
- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-drop-in]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-drop-in/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-drop-in/2026-09-15|Adyen Redirect 3DS Android Drop-in — collected 2026-09-15]]
