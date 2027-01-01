---
title: "Adyen Docs: Android Redirect 3DS2 Component — earlier versions"
type: source
date_ingested: 2026-10-12
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/redirect-3ds2/android-component/earlier-versions"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/earlier-versions/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/earlier-versions/2026-09-15.md"
tags: [adyen, 3d-secure, android, redirect, components, earlier-versions]
---

## Overview

The December 27 guide covers redirect 3DS2 for Android card payments using the Redirect Component. It labels the integration Android Drop-in v4.x.x despite its Components title and instructions. Merchants need the Card Component or their own card collection UI. Adyen does not support WebViews during checkout (lines 17–37).

## Key takeaways

Adyen strongly recommends collecting holder name, billing address and email in advance. Card Component users must set holderNameRequired to true and pass paymentComponentState.data.paymentMethod. The request table requires channel Android, returnUrl and browserInfo. It specifies Visa and JCB conditions and a phone fallback when email is absent. The Java example conflicts with the Android requirement by setting IOS (lines 39–76, 161–172).

Without an action, use the /payments resultCode. For a redirect action, pass it to the app’s Redirect Component. After the shopper returns, the server posts actionComponentData.details as details to /payments/details. On Checkout API v67+, this retrieves the result after authentication. On v66 and earlier, paymentData is also required to complete payment. The guide conflicts over server versus client storage (lines 615–649, 679–688).

Present the resultCode and expect an asynchronous webhook. An Authorised payment still needs capture if manual capture is configured (lines 820–831).

> [!warning] Contradiction
> Conflict within the 2026-12-27 guide affects the Android request example. The 2026-09-15 table required Android and its Java example left the channel enum incomplete (lines 62, 157). The 2026-12-27 table still requires Android, but the revised Java example specifies IOS and uses placeholders for userAgent and returnUrl (lines 65–69, 161–172). The Android requirement remains in force for this guide. The December requirements explicitly exclude WebViews during checkout, a limitation absent from the September requirements (2026-09-15 lines 29–34, 2026-12-27 lines 31–37). Neither capture establishes when that limitation took effect. The Card Component paymentMethod handoff is unchanged (2026-09-15 line 60, 2026-12-27 line 63). Both retain the Drop-in v4.x.x label alongside Components instructions, the v67 versus v66 payment completion distinction and conflicting server and client storage instructions for older paymentData (2026-09-15 lines 15–27, 603, 635–642, 2026-12-27 lines 17–29, 649, 681–688).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This earlier-version Adyen guide explains redirect 3D Secure 2 for card payments in an Android app using the Redirect Component: collect additional shopper data, send a server-side `/payments` request with Android 3DS parameters, hand a redirect `action` to the app, and submit returned details from the server. It routes to [[adyen-3d-secure]]. The page says it describes **Android Drop-in v4.x.x** even though its title and steps refer to Components; keep that wording distinction when selecting integration guidance.

### Key takeaways · 2026-09-15

- A Card Component or merchant-built card UI is a prerequisite. The page strongly recommends collecting holder name, billing address, and email in advance for authentication performance; its field table distinguishes generally required fields from conditional Visa/JCB fields. In the Card Component path it instructs `holderNameRequired=true`. See raw lines 29–72 for the specific conditions, phone-number fallback and format, `returnUrl` constraints, and browser-information fields.
- If `/payments` has no `action`, this guide calls the transaction exempt or out of scope for 3DS2 and routes to `resultCode`; this is not itself proof of authorization. A `redirect` action goes to the client Redirect Component, which returns `actionComponentData.details` after the shopper comes back.
- **Checkout API version changes the server step.** For v67+, the guide says authentication completion authorizes the payment, and the server calls `/payments/details` to obtain the result. For v66 and earlier, the server must include `paymentData` in `/payments/details` to complete the payment. The v66 action table says to store `action.paymentData` on the server, but the later details bullet describes a value stored in the client app; the snapshot is internally inconsistent about storage location. Resolve that version-specific handoff before implementing an old integration.
- Present the `resultCode` from `/payments` or `/payments/details` and handle the asynchronous payment webhook separately. If the result is `Authorised` and manual capture is configured, capture is still required. The test examples and library snippets in this older guide do not establish current SDK compatibility, live environment configuration, or a completed payment.

### Detail locators · 2026-09-15

- **Introduction and Requirements, raw lines 17–34** — Android redirect purpose, v4.x.x label, Card Component or own-UI prerequisite, and PSD2 guide route.
- **Collect additional parameters / Make a payment, raw lines 36–72** — recommended shopper data, Card Component setting, Android channel, return URL, browser info, conditional Visa/JCB fields, and phone-number handling.
- **Payment examples, raw lines 75–568** — test endpoint and version-labeled curl, Java, PHP, C#, Node, Go, Python, Ruby, and TypeScript snippets; examples are not version-independent contracts.
- **Checkout API v67+ and v66-earlier response tabs, raw lines 569–632** — no-action versus redirect branches and the older `action.paymentData` handoff.
- **Handle the redirect, raw lines 633–773** — client return, server `/payments/details`, version-dependent completion/result behavior, and response examples.
- **Present the payment result / Test and go live, raw lines 774–789** — result codes, asynchronous webhook, manual-capture follow-up, and test-card route.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-3d-secure]]
- [[adyen-android-sdk]]
- [[adyen-3ds2-android-sdk]]

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/earlier-versions/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/redirect-3ds2/android-component/earlier-versions/2026-09-15|Adyen Docs — Redirect 3DS Components integration, earlier versions (2026-09-15)]]
