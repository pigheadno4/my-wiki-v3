---
title: "Adyen Redirect 3DS2 Android Component Integration"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/android-component"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/2026-09-15.md"
tags: [adyen, 3d-secure, 3ds2, android, redirect, components, advanced-flow]
---

## Overview

The December 27, 2026 guide covers redirect 3DS2 for API-only Android card integrations using Redirect Component v5.0.0 with the Advanced flow. Merchants build their own card-entry UI and import the Redirect Component. Adyen does not support WebViews during checkout. Existing Card Component integrations can handle the redirect without additional integration or a separate 3DS2 Component. Versions v4.13.3 and earlier have a separate guide (lines 19–33, 39–47).

## Key takeaways

For /payments, supply paymentMethod, set channel to Android and obtain returnUrl from RedirectComponent.getReturnUrl(context). Include browserInfo.acceptHeader and browserInfo.userAgent. The Java example conflicts with the Android requirement by specifying IOS and uses placeholders for the user agent and return URL (lines 57–63, 153–166).

Adyen strongly recommends collecting billing address and email and describes both as scheme requirements. For Visa and JCB, the table requires paymentMethod.holderName and shopperIP, with telephoneNumber required if shopperEmail is omitted. Adyen drops incorrectly formatted phone numbers from authentication (lines 37, 58, 64–66).

If /payments returns no action, proceed to the payment outcome. For action.type redirect, pass the action to the Component for separate-page authentication, then obtain the outcome after app return. Keep all live API requests for one payment session in the same endpoint region to avoid authentication errors (lines 609–636, 644).

> [!warning] Contradiction
> Conflict within the 2026-12-27 guide. Both request tables require Android (2026-09-15 line 54 and 2026-12-27 line 59). The September Java example left the channel enum incomplete and showed an Android user agent and app return URL (lines 141–153). The December Java example specifies IOS and substitutes String placeholders for the user agent and return URL (lines 153–166). The Android field instructions still apply (December lines 59–63). September required a merchant-built card UI without addressing WebViews (lines 26–28). December retains that prerequisite and explicitly excludes WebViews during checkout (lines 28–33). The captures do not establish when that limitation took effect. Server library examples now carry updated version ranges and revised code (September lines 106–559 and December lines 111–607), without changing the Android Redirect Component v5.0.0 Advanced-flow scope, Card Component exception, response branches or live-region warning (September lines 19–24, 561–596 and December lines 21–26, 609–644).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen Docs snapshot describes redirect 3D Secure 2 for cards in an Android app, specifically an API-only card integration using Redirect Component v5.0.0 with the Advanced flow. It directs v4.13.3 and earlier users to a separate guide. In a Components integration already using the Card Component, the page says that Component can handle redirect 3DS2 without extra integration; the separate 3DS2 Component is not needed for that case. See [[adyen]] and [[adyen-3d-secure]].

This merchant integration guide is distinct from the version-qualified [[adyen-android-sdk]] checkout implementation and [[adyen-3ds2-android-sdk]] native challenge runtime. The snapshot does not establish account enablement, successful authentication, authorization, or completed payment for a transaction.

### Key takeaways · 2026-09-15

- The API-only path assumes the merchant builds its own card-entry UI and imports `com.adyen.checkout:redirect`. The merchant sends card and 3DS2 parameters to its server for `/payments`, including `channel: "Android"`, browser information, and the `returnUrl` obtained from `RedirectComponent.getReturnUrl(context)`. The field table marks holder name, shopper IP, and email or phone conditionally required for Visa and JCB; the page also recommends collecting billing address and email and says the schemes require those parameters.
- The merchant checks the `/payments` response. With no `action`, this guide describes the transaction as exempt or outside 3DS2 scope and routes it to the payment-outcome step. With `action.type: redirect`, the merchant passes the action to the Redirect Component, which sends the shopper to a separate authentication page and returns them to the app.
- This page links to the Android Advanced-flow guide for the detailed redirect handler and payment-outcome steps; it does not itself spell out the app-return callback or `/payments/details` request sequence. A redirect action or return to the app is not a successful payment result.
- For live payment sessions, Adyen warns that `/payments` and `/payments/details` requests must use the same live endpoint region; mixing regions can cause 3DS authentication errors.

### Detail locators · 2026-09-15

- Opening and `## Requirements`, raw lines 15–28 — API-only versus Card Component paths, Redirect Component v5.0.0 and Advanced-flow scope, earlier-version route, and merchant card UI.
- `## Collect additional parameters in your payment form` and `## Import the Redirect Component`, raw lines 30–43 — billing/email guidance and library import.
- `## Make a payment`, raw lines 44–583 — request field requirements, Android return URL, test/API-library examples, and response routing by `action`.
- `## Handle the redirect`, raw lines 584–589 — action handoff, shopper return, and links to detailed Advanced-flow outcome handling.
- `## Test and go live`, raw lines 590–597 — test/go-live routes and live-region consistency warning.

### Related · 2026-09-15

- [[adyen]] — provider page.
- [[adyen-3d-secure]] — merchant-facing 3DS2 routes.
- [[adyen-android-sdk]] — separate package-qualified checkout SDK architecture.
- [[adyen-3ds2-android-sdk]] — separate native 3DS2 runtime evidence.
- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-ios-component]] — iOS Components redirect guide with different app-return handling.

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/2026-09-15|Adyen Docs — Redirect 3DS2 Android Component (2026-09-15 snapshot)]]
