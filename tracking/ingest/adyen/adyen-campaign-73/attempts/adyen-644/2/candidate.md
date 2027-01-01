---
title: "Adyen Advanced flow integration guide"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/build-your-integration/advanced-flow"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/build-your-integration/advanced-flow/2026-12-27.md"
  - "adyen/docs/online-payments/build-your-integration/advanced-flow/2026-09-15.md"
tags: [adyen, online-payments, advanced-flow, checkout, drop-in, components, api-only]
---

## Overview

Adyen’s December 27, 2026 Advanced flow guide covers Drop-in, Components and API-only integrations for Web, iOS, Android, React Native and Flutter. The merchant server requests available methods through /paymentMethods, submits /payments and sends /payments/details when required. The client collects payment data and handles actions. API-only merchants build their own UI and client logic (lines 21–29, 2102–2110, 4113–4160).

## Key takeaways

In Web Drop-in and Components, the merchant’s onSubmit and onAdditionalDetails handlers call actions.resolve with available response fields after successful API requests, even for unsuccessful payments. Request failures and unexpected errors require actions.reject (889–890, 2937–2938, 2968–3031).

If a redirected shopper never returns, wait for the webhook. Use resultCode for current shopper status and match the AUTHORISATION webhook to the order by merchantReference (1784–1793, 1960–2002).

API-only raw card collection requires the most extensive PCI self-assessment and Account Manager eligibility confirmation. Adyen recommends the encrypted Custom Card Component. Keep requests for one payment session in the same live endpoint region (4897–4902, 6346–6360).

See iOS delegates at 7576–7641, Android services and callbacks at 13048–13089 and 14752–14785, React Native dismissal at 18804 and 20550, and Flutter PaymentEvent and submission results at 24654–24662 and 24846–24867. A shopper redirected to a third-party app can still complete payment after the merchant dismisses Flutter Drop-in (24377–24385).

> [!warning] Contradiction
> Conflict persists between some mobile /paymentMethods examples and their platform instructions. On 2026-09-15, iOS Drop-in and Components specified iOS but showed Android in curl (6230, 6249, 7942, 7961). On 2026-12-27, both show iOS in those places (6843, 6862, 8628, 8647). The iOS API-only table and curl already used iOS on 2026-09-15 (9754, 9773) and retain it on 2026-12-27 (10513, 10534). Android Drop-in and Components specified Android and showed Android in curl on 2026-09-15 (11079, 11098, 12757, 12776). On 2026-12-27, their tables still specify Android, but curl and the accompanying language examples use iOS (12617, 12636–12923, 14338, 14357–14644). Android API-only retains Android (2026-09-15 lines 14436, 14455 and 2026-12-27 lines 16084, 16105). The changed examples do not establish a change in platform requirements.
>
> The Flutter API-only tab still repeats Web channel and HTTP or HTTPS returnUrl guidance (2026-09-15 lines 22950, 23377, 23640–23643 and 2026-12-27 lines 26586, 27013, 27509–27512). These passages do not establish native Flutter settings. The API-only 3D Secure 2 redirect examples still use PaReq in action.data and the outbound POST, while the outbound tables specify PaRes. The return carries MD and PaRes (2026-09-15 lines 5201–5275 and 2026-12-27 lines 5652–5726).
>
> The 2026-09-15 Web Drop-in and Components sections included optional Checkout API v72 or later amount updates for an existing session through beforeSubmit and PATCH /sessions/{sessionId} (1074–1173, 3074–3173). The corresponding 2026-12-27 sections describe optional per-method disclaimers (1082–1154, 3096–3166). The earlier session instructions no longer appear there. This establishes neither withdrawal of session updates nor an Advanced flow requirement to patch a session. The Web and Android introductions now focus on native 3D Secure 2 where September described the general flow (2026-09-15 lines 70–109, 2139–2176, 10675–10694, 12342–12359 and 2026-12-27 lines 70–78, 2153–2159, 12245–12254, 13951–13960). The broader payment flow remains documented.
>
> React Native Drop-in and Components installation guidance adds iOS linking precautions, Android release-build compatibility steps and Expo configuration (2026-09-15 lines 16048–16146, 17706–17804 and 2026-12-27 lines 18576–18706, 20340–20482). The standalone Android redirect handler now appears under Components only (2026-09-15 lines 16119–16130, 17777–17788 and 2026-12-27 lines 18636–18675, 20439–20450). Its absence from Drop-in does not establish withdrawal of redirect support. Server library examples also changed, including separate latest and earlier Web API-only examples (2026-09-15 lines 4790–5095, 5442–5607 and 2026-12-27 lines 5049–5549, 5893–6221). The example versions do not establish a universal upgrade requirement.

## Related

- [[adyen]] · [[adyen-online-payments]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15-captured Advanced flow guide spans Web, iOS, Android, React Native and Flutter, each with Drop-in, Components and API-only variants. In the Advanced flow, the merchant server obtains available methods with `/paymentMethods`, creates payments with `/payments`, and supplies further details through `/payments/details` when needed. The client presents the chosen UI or an API-only merchant UI, submits payment data, and handles returned actions. A webhook server receives the asynchronous payment outcome. This is a base integration guide; payment-method-specific fields and behavior remain in individual method guides.

### Key takeaways · 2026-09-15

- Drop-in and Components supply client UI and action handling but delegate Advanced server requests to merchant code. API-only requires the merchant to build the client UI and handle actions. Web callback handling uses `onSubmit` and `onAdditionalDetails` with `actions.resolve` or `actions.reject`; mobile frameworks use their own delegate/callback/result contracts. Follow the variant's own section, rather than transferring a callback rule across platforms.
- A `/payments` response without `action` can proceed to current-status display. With `action`, handle the named action and submit details when available. Redirects can return to the merchant client with `redirectResult` or `MD`/`PaRes`; when the shopper does not return, details may be unavailable and the merchant must wait for the webhook. API-only redirect handling differs from Drop-in/Components handoff.
- Synchronous `resultCode` supports shopper-facing current status; the `AUTHORISATION` webhook supplies the final outcome for the order management system, matched by `merchantReference`. HTTP 200 with `Refused` or `Error` is a payment result, while a non-200 API response is an API error.
- Raw card collection in API-only variants is conditioned on PCI assessment and Adyen Account Manager eligibility confirmation; the guide recommends an encrypted Custom Card Component for card collection. Method, risk, 3DS, tokenization and recurring cases can require additional request fields. Go-live steps include live-account and payment-method setup, PCI assessment, live endpoint selection, and keeping `/payments` and `/payments/details` in the same live region for a payment.
- Source caveats: Web Drop-in and Components contain embedded Sessions-specific amount-update blocks; these are not a blanket Advanced-flow step. Several mobile `/paymentMethods` code examples use an iOS or Android `channel` that conflicts with adjacent platform prose. The tab headed **Flutter API only** gives `channel: Web` in its `/paymentMethods` table and curl sample, and requires an `http://` or `https://` `/payments` `returnUrl`; these are Web-shaped instructions under a Flutter heading, not verified native Flutter settings. Check the relevant platform-specific guide before applying them. API-only 3DS redirect examples use `PaReq` in `action.data` and POST samples while nearby field tables say `PaRes`; retain the discrepancy rather than copying a single normalized field rule.

### Detail locators · 2026-09-15

- Web Drop-in: raw lines 19-2087; Web Components: 2088-4086; Web API-only: 4087-5765. Web callback and action details are at 1175-1937; API-only redirects and details at 5148-5442.
- iOS Drop-in: 5766-7485; iOS Components: 7486-9326; iOS API-only: 9327-10655. Android Drop-in: 10656-12335; Android Components: 12336-14008; Android API-only: 14009-15339. Native return handling, callback/delegate contracts and API-only PCI conditions are in their respective sections.
- React Native Drop-in: 15340-17001; Components: 17002-18628; API-only: 18629-19959. React Native `component.hide(result)` callback obligation: 16243 and 17871. Flutter Drop-in: 19960-21442; Components: 21443-22949; API-only: 22950-24629. Flutter `AdvancedCheckout`, `PaymentEvent` and `PaymentAdvancedFinished` are at 20770-20820, 21091-21100 and 21290-21304.
- Outcome and live-region examples recur by variant; Web Drop-in lines 1939-2059 give a compact starting point. Web API-only PCI and redirect example conflicts are at 4100-4115, 4638-4643, 5197-5275. The Flutter API-only heading is at 22950, its Web `channel` table/curl at 23364-23400, and web-protocol `returnUrl` rule at 23623-23643; its PCI and redirect passages are at 23501-23506 and 24064-24138.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-online-payments]]
- [[adyen-ios-sdk]]
- [[adyen-android-sdk]]
- [[adyen-react-native-sdk]]

## Raw Sources

- [[raw/adyen/docs/online-payments/build-your-integration/advanced-flow/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/build-your-integration/advanced-flow/2026-09-15|Adyen Advanced flow integration guide (captured 2026-09-15)]]
