---
title: "Adyen for Platforms: Checkout components"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/online-payments/checkout-components"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/online-payments/checkout-components/2026-12-27.md"
  - "adyen/docs/platforms/online-payments/checkout-components/2026-09-15.md"
tags: [adyen, platforms, online-payments, checkout, web-components]
---

## Overview

The December 27, 2026 Adyen for Platforms guide describes web checkout with payment-method-specific Web Components and the Sessions flow. The platform’s payment server creates a session, its website presents available Components and its webhook server receives the payment outcome. Adyen introduces Web v6 separately from the server libraries (lines 21–87, 136–144, 727–731).

## Key takeaways

WebViews are unsupported during checkout. Adyen discourages iframes and requires the parent’s domain for redirect flows. With server-side rendering, initialize checkout and Components on the client. Strict CSP can block native 3D Secure 2 challenges. Setting authenticationData.threeDSRequestData.nativeThreeDS to disabled at session creation selects redirects (lines 127–130, 502, 573).

POST /sessions requires merchantAccount, amount with currency and minor-unit value, a returnUrl without personal information and a unique reference of at least three characters. Expiry defaults to one hour and cannot exceed 24 hours from creation (lines 487–497).

Use the relevant completion or failure callback to show the shopper the current result. If the shopper never returns from a redirect, skip submitDetails and wait for the webhook. Match the asynchronous AUTHORISATION webhook’s merchantReference to the order and check success. Authorization alone establishes neither capture nor split booking, settlement or payout (lines 892–935, 984–996, 1032).

> [!info] Documentation changes
> The 2026-09-15 guide discouraged WebViews in native apps and recommended native equivalents (line 126). The 2026-12-27 guide explicitly says Adyen does not support WebViews during checkout (line 128). This strengthens the documented limitation without establishing when support changed or whether WebViews previously had support. The iframe redirect restriction and client-side initialization rule remain unchanged (2026-09-15 lines 125–127, 2026-12-27 lines 127–129).
>
> The wiki’s 2026-10-16 summary of the 2026-09-15 capture overstated testing by instructing platforms to test every intended method. Both guides instruct platforms to test the integration before going live and recommend testing each intended method (2026-09-15 line 1066, 2026-12-27 line 1068). Both also require one live endpoint region per session and a matching Component environment (2026-09-15 lines 1084–1096, 2026-12-27 lines 1086–1098).

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 snapshot explains how a platform can build a web checkout page with payment-method-specific Adyen Web Components. It contrasts API-only, Hosted Checkout, Drop-in, and Components, and recommends Components for prebuilt UI with per-method customization. This guide's concrete flow creates a Checkout `/sessions` payment session on the server, then initializes `AdyenCheckout` and mounts available Components on the client. [[adyen]] [[adyen-platforms]] [[adyen-online-payments]]

### Key takeaways · 2026-09-15

- The integration separates a payment server, client website, and webhook server. The client presents the Component and current payment result; an asynchronous `AUTHORISATION` webhook provides the outcome used to update the order management system, matched by `merchantReference`. A UI callback or session-result display alone is not proof of capture, settlement, or payout.
- This Components/Sessions guide does not specify platform split instructions or establish allocation to a user's balance account. For split instructions and platform liable-account booking conditions, see [[source-adyen-docs-platforms-online-payments]] and its pinned raw; neither checkout setup nor an `AUTHORISATION` event alone proves a user split was booked.
- Session creation requires merchant account, amount with currency and minor-unit value, return URL, and unique reference. Shopper country and currency filter available methods. The return URL must exclude personally identifiable information; session expiry defaults to one hour and cannot exceed 24 hours when set.
- `AdyenCheckout` represents one payment and its session/environment/amount; individual Components present payment-method-specific UI. The page introduces Web v6, while server API libraries and Checkout API versions are separate version surfaces. Payment-method-specific configuration and eligibility still depend on the relevant method and account setup.
- Customer Area merchant-admin and API-credential-management roles, an API credential, API key, client key, payment API roles, and a Standard webhook are stated prerequisites. The page also flags iframe/redirect, WebView, client-side SSR initialization, and strict-CSP/3DS2 constraints.
- For redirects, the return URL may carry `sessionId` and `redirectResult`; if the shopper does not return, wait for the webhook. The server-side session-result `status` is a fixed response, not a polling route for later changes. Test each intended method, then complete live account/PCI/account/HTTPS/payment-method/endpoint setup. Keep one live endpoint region for the same session and match the Component environment to it.

### Detail locators · 2026-09-15

- Raw `How it works`, `Integration steps`, and `Payment flow` (lines 52–85): three integration parts and Sessions-flow sequence.
- Raw `Requirements` (lines 111–130): roles, credentials, webhook, browser/embedding/SSR/CSP limitations, and test-account preparation.
- Raw `Install an API library` and `Create a session` (lines 134–510): language-specific server libraries, request fields, minor units, country/method filtering, expiry, and example response.
- Raw `Prepare your front end`, `Create the Component`, and `Localization` (lines 514–869): npm/CDN/SRI delivery, initialization, amount/locale/event configuration, available-method check, and per-method Component mounting.
- Raw `Handle the payment`, `Get the payment outcome`, and `Update your order management system` (lines 870–1063): redirect handling, client events, fixed session-result status, and asynchronous webhook.
- Raw `Test and go live` (lines 1064–1105): test-to-live checklist, endpoint-region consistency, environment mapping, and update guidance.

### Related · 2026-09-15

- [[adyen-platforms]] — platform integration context.
- [[source-adyen-docs-platforms-online-payments]] — platform split-instruction and liable-account booking route.
- [[adyen-online-payments]] — general online-payment architecture and lifecycle.
- [[source-adyen-docs-online-payments-build-your-integration]] — general Sessions and Advanced-flow selection; this page details the Sessions Components route.
- [[source-adyen-docs-online-payments-upgrade-your-integration-upgrade-to-web-v6]] — separate Web v6 migration details.
- [[source-adyen-docs-online-payments-go-live-checklist]] — broader live-readiness route.

## Raw Sources

- [[raw/adyen/docs/platforms/online-payments/checkout-components/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/online-payments/checkout-components/2026-09-15|Adyen Checkout components webpage snapshot (2026-09-15)]]
