---
title: "Adyen native 3D Secure 2 authentication"
type: source
date_ingested: 2026-10-30
original_format: webpage
canonical_url: "https://docs.adyen.com/online-payments/3d-secure/native-3ds2"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/online-payments/3d-secure/native-3ds2/2026-12-27.md"
  - "adyen/docs/online-payments/3d-secure/native-3ds2/2026-09-15.md"
tags: [adyen, 3d-secure, 3ds2, authentication, web, ios, android, flutter, react-native]
---

## Overview

Adyen’s December 27, 2026 guide covers native 3D Secure 2 card authentication with Web, iOS, Android and Flutter Drop-in or Components, plus React Native Drop-in. Advanced integrations use the merchant server for POST /payments and POST /payments/details and the client for authentication. Flutter and React Native Advanced integrations require Checkout API v71 or later (35–48, 5425–5439, 6206–6219, 6996–7009).

## Key takeaways

For Web Drop-in and both Web Components forms, the merchant server must validate every browserInfo field and match origin to the checkout page. Missing or invalid browserInfo or origin prevents authentication from starting. Authorization may proceed without liability shift. Strict CSP can block challenges. Redirect is an alternative (37, 119–124, 752, 825–830, 850–855).

iOS and Android Drop-in and Components exclude checkout WebViews and require redirect handling. Both iOS variants require the complete client paymentMethod, including sdkData, and the current SDK version in the payment request (1790–1794, 1849–1851, 1865–1874, 2660–2664, 2708–2710, 2724–2733, 3697–3701, 4566–4570).

Both Flutter tables specify Android despite describing iOS returns. Flutter Components on Android requires a returnUrl path and matching manifest intent filter, although its curl example omits the path (5518–5521, 6289–6293, 6337).

On Web, iOS and Android, no initial /payments action indicates exemption or exclusion from 3DS2 scope. On iOS with Checkout API v66 or earlier, no further /payments/details action indicates completed authentication. Present the payment resultCode, expect a webhook and capture separately after Authorised when using manual capture. Keep one live endpoint region per payment session (602–608, 698–717, 2586–2591, 3588–3595, 4267–4269).

> [!warning] Contradiction
> Conflict between request tables and examples persists. On 2026-09-15, Web Drop-in and both Web Components form tables already required all browserInfo subfields, origin and returnUrl and warned that an absent or incorrect origin impaired action handling (118–123, 994–999, 1019–1024). On 2026-12-27, those tables explicitly require the merchant server to validate browserInfo and match origin to the checkout page. Missing or invalid browserInfo or origin prevents authentication from starting, and payment authorization may proceed without liability shift (119–124, 825–830, 850–855).
>
> September Web examples showed empty returnUrl values (250, 335, 424, 486, 1149). December’s revised Web Java examples omit browserInfo, origin and returnUrl and leave threeDSRequestData empty (213–235, 942–964). December Web Python and Ruby place nativeThreeDS beside threeDSRequestData (504–508, 542–546, 1233–1237, 1271–1275), contrary to the tables and curl examples (120, 159–163, 826, 851, 888–892). These examples do not relax the requirements. Both dates require the complete iOS client paymentMethod with sdkData and the current SDK version (September 2108–2110, 2124–2133, 2966–2968, 2982–2991 and December 1849–1851, 1865–1874, 2708–2710, 2724–2733), despite December Java examples omitting paymentMethod (1954–1964, 2813–2823).
>
> The 2026-12-27 iOS and Android Drop-in and Components requirements explicitly exclude WebViews during checkout (1790–1794, 2660–2664, 3697–3701, 4566–4570). The corresponding 2026-09-15 requirements were silent on WebViews (2050–2053, 2919–2922, 3955–3958, 4823–4826). Neither capture establishes prior support or an operational change date. Both retain the merchant’s Web Drop-in test Customer Area card setup step (September 36, December 38).
>
> Both captures specify Android in the Flutter channel tables while describing iOS returns. Neither establishes that Android is the appropriate iOS channel. Flutter Components on Android requires a returnUrl path and matching manifest intent filter, although the repeated curl example shows only the scheme and package name (September 5774–5777, 6545–6549, 6593 and December 5518–5521, 6289–6293, 6337). The React Native Drop-in onSubmit link still points to Flutter (September 7333, December 7077).
>
> The historical no-action statement applies to initial /payments responses in the Web, iOS and Android action tables (September 774–776, 1673–1675, 2630–2632, 3488–3490, 4524–4526, 5381–5383 and December 606–608, 1335–1337, 2371–2373, 3230–3232, 4267–4269, 5125–5127). Flutter describes an action-bearing response and React Native describes the authentication-required case (September 6280–6290, 7052–7062, 7850–7852 and December 6024–6034, 6796–6806, 7594–7596). For iOS Drop-in and Components on Checkout API v66 or earlier, no further action after /payments/details means authentication has finished (September 2846–2850, 3846–3853 and December 2586–2591, 3588–3595). Neither absence of an action nor completed authentication alone establishes payment authorization.
>
> Both Android Drop-in tables direct the merchant to store action.paymentData on its server for threeDS2Fingerprint and redirect on Checkout API v66 or earlier before returning DropInServiceResult.Action with the action object. Neither v67 or later table prescribes that storage step (September 4522–4526, 4551–4555 and December 4261–4269, 4290–4298).

## Related

- [[adyen]] · [[adyen-3d-secure]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

Adyen's 2026-09-15 webpage snapshot (metadata last modified 2023-05-10) guides native 3D Secure 2 for existing Web, iOS, Android, Flutter, and React Native checkout integrations. It covers Web/iOS/Android Drop-in and Components, Flutter Drop-in and Components, and React Native Drop-in. These are Checkout `/payments` and `/payments/details` merchant integration routes, not standalone authentication or the separately versioned native 3DS2 SDK runtime. [[adyen]] [[adyen-3d-secure]]

### Key takeaways · 2026-09-15

- For the Advanced flow, the merchant server sends the `/payments` request with the channel-specific 3DS2 data; the client handles a returned authentication `action` through Drop-in or a Component, then passes authentication details for a server `/payments/details` request. Sessions-flow sections say no additional 3DS2 configuration is needed. Flutter and React Native Advanced-flow sections specify Checkout API v71 or later. See the respective integration and action sections below.
- Checkout API v69 or later tables set `authenticationData.threeDSRequestData.nativeThreeDS` to `preferred`; v68 or earlier tables use `additionalData.allow3DS2`. iOS and Android sections distinguish `threeDS2` actions for v67+ from `threeDS2Fingerprint`/`threeDS2Challenge` for v66 and earlier, including the older `paymentData` handoff. Follow the exact platform and API-version section.
- A returned `action` can be native 3DS2 or redirect. A response with no `action` is described as exempted or outside 3DS2 scope; use its `resultCode` for the payment result. Authentication and challenge completion do not by themselves establish an authorized payment. The guide also directs readers to the asynchronous payment webhook.
- Web native challenges can be blocked by a strict Content Security Policy; Adyen says it does not maintain a complete list of challenge URLs and offers redirect as an alternative. Mobile return and redirect handling is platform-specific. All requests for one live payment session should use the same live endpoint region.
- The tables distinguish required fields from Visa/JCB conditional fields and recommendations. For example, `shopperEmail` can be replaced by a phone-number path in the stated Visa/JCB case; mobile `shopperIP` is conditional for redirect fallback. Do not generalize Web `browserInfo` requirements to native mobile.

### Detail locators · 2026-09-15

- **Web Drop-in:** raw lines 19-903; requirements and CSP 27-36, `/payments` table 102-130, action cases 770-795, details and result 797-885. **Web Components:** lines 904-2035; Card Component versus own-form tabs 935-978, request variants 980-1030, action/component handling 1696-1790, details and result 1790-2027.
- **iOS Drop-in:** lines 2036-2904; requirements 2044-2053, request fields and SDK version 2097-2135, v67+/v66- action tables 2622-2682, details transition 2684-2850. **iOS Components:** lines 2905-3940; requirements 2913-2922, request fields 2958-2993, action/version handling 3480-3540, Action Component, details, and redirect 3542-3880.
- **Android Drop-in:** lines 3941-4808; requirements 3949-3958, request fields 4005-4032, action and details 4515-4770. **Android Components:** lines 4809-5670; requirements 4817-4826, request fields 4862-4890, action/component and redirect 5372-5632.
- **Flutter Drop-in and Components:** lines 5671-6451 and 6452-7241 respectively; both Advanced-flow prerequisites and return handling 5675-5785 and 6456-6557; action/details/result 6280-6444 and 7052-7234. **React Native Drop-in:** lines 7242-8060; v71+ prerequisite 7246-7255, request and platform-select values 7331-7355 and 7854-7874, details/result 7876-8054.
- The request examples are language-specific illustrations (curl, Java, PHP, C#, JavaScript, Go, Python, Ruby, TypeScript) and must be read within their surrounding platform/API-version tables. Web request examples show empty `returnUrl` in several SDK snippets although the adjacent tables mark it required and describe a usable return URL (for example raw lines 123, 250, 335, 424, 486). Flutter request tables say `channel` Android while also documenting iOS return handling (lines 5774-5776 and 6545-6549); do not infer that Android applies to iOS. The React Native narrative's `onSubmit` link points to Flutter (line 7333), while its own section describes React Native.

### Related · 2026-09-15

- [[source-adyen-docs-online-payments-3d-secure]] — high-level 3DS2 purpose and route selection.
- [[source-adyen-docs-online-payments-3d-secure-api-reference]] — detailed 3DS2 request parameter reference.
- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2]] — redirect route.
- [[source-adyen-docs-online-payments-3d-secure-standalone-authentication]] — separate authentication and authorization flow.
- [[adyen-3ds2-ios-sdk]] and [[adyen-3ds2-android-sdk]] — separately versioned SDK implementation evidence.

## Raw Sources

- [[raw/adyen/docs/online-payments/3d-secure/native-3ds2/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/online-payments/3d-secure/native-3ds2/2026-09-15|Native 3D Secure 2 authentication (2026-09-15 snapshot)]]
