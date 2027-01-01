---
title: "Adyen 3D Secure"
type: concept
category: technology
tags: [adyen, 3d-secure, 3ds2, authentication, online-payments]
---

## Adyen 3D Secure

Adyen's merchant-facing online-payments guide describes 3D Secure 2 as an additional verification layer for card-not-present transactions. It recommends 3DS2 in connection with strong-customer-authentication regulations and liability-shift rules, but the guide does not prove compliance, successful authentication, payment authorization, or liability shift for a particular transaction. [[source-adyen-docs-online-payments-3d-secure]]

## Merchant integration routes

The guide presents two implementation shapes: **Native**, where the issuer performs authentication within the merchant website or mobile app, and **Redirect**, where the shopper moves to the issuer's site. Adyen warns that redirect can lower conversion because of technical errors or shopper abandonment.

Server-side routing is separate from that shopper-facing distinction. Sessions has built-in 3D Secure 2 support without additional configuration. Advanced integrations are routed by Web, iOS, or Android and by Drop-in, Components, or API-only integration type. Native integrations using Checkout API v46 or earlier are routed to a separate earlier-version guide.

For a qualifying native transaction, issuer requirements determine whether the flow is frictionless or presents a challenge. The page also navigates to authorization-only, data-only, and standalone-authentication variants; the data-only description is limited to Visa and Mastercard.

## SDK evidence boundary

This concept covers the high-level merchant website guide across web and mobile integration choices. It does not replace [[adyen-3ds2-ios-sdk]] or [[adyen-3ds2-android-sdk]], which retain package-qualified native transaction, challenge, lifecycle, security, privacy, and UI evidence. Do not attribute those SDK-specific behaviors or versions to the unversioned website guide, and do not use SDK availability as proof of merchant enablement or payment outcome.

### Web 6.47.0 source-qualified hardening

In `@adyen/adyen-web@6.47.0`, the challenge handler checks for a missing `result` before inspecting its error fields; challenge/fingerprint preparation gains null-aware guards and fallback keys, and the form submits/reports submission only when its form reference exists. The challenge receives the Core translation module explicitly and a default window size when neither size option is supplied. Optional error callbacks are guarded. These changes retain URL/origin checks and the existing Sessions/Advanced ownership; they do not establish successful authentication, a new merchant-facing passkey API, or universal malformed-token acceptance. Some guards distinguish missing/error objects rather than validating every token property. [[source-github-adyen-web]] and [[changelog-github-adyen-web]] preserve exact source and prior versions; no browser, issuer or payment execution was performed.

### Web 6.48.0 detached-component callback protection

Both Challenge and DeviceFingerprint handlers remove their message listener when the timeout-wrapped promise settles, then suppress completion/error callbacks if `!base?.isConnected`. This protects against a stale callback when raw DOM removal bypasses Preact unmount. The helper uses Node.isConnected so an attached shadow tree is not automatically treated as detached. Normal unmount still cancels the wrapper and removes the listener. This is not immediate listener removal at raw DOM teardown, cancellation of issuer/backend work, universal duplicate-request prevention or evidence of payment success. The retained TwoInstances story illustrates two Drop-ins sharing one Checkout/Session; it was not executed as a regression test. [[source-github-adyen-web]] [[changelog-github-adyen-web]]

## Related

- [[source-adyen-api-explorer-binlookup-latest-post-get3dsavailability]] — 2026-09-15-captured BinLookup API v54 test-server reference for BIN/card-brand 3DS availability and optional 3DS2 card-range/device-key data; lookup does not establish authentication or payment outcome.


- [[source-adyen-api-explorer-payment-latest-post-retrieve3ds2result]] — 2026-09-15-captured Classic Payment API TEST v68 `POST /retrieve3ds2Result` authentication-only result lookup by `/authorise` PSP reference; it is not a payment-authorization or capture result.


- [[source-adyen-api-explorer-payment-latest-post-getauthenticationresult]] — 2026-09-15-captured Classic Payment API v68 POST /getAuthenticationResult reference for transaction-keyed 3DS1/3DS2 authentication-only data; it does not establish payment authorization or later financial outcome.


- [[source-adyen-api-explorer-payment-latest-post-authorise3ds2]] — 2026-12-27 · Adyen’s December 27, 2026 Payment API v68 test reference covers inactive POST /authorise3ds2 for continuing browser-based 3DS2 payments after fingerprinting or a shopper challenge.


- [[source-adyen-api-explorer-payment-latest-post-authorise3d]] — 2026-12-27 · The December 27, 2026 Classic Payment API v68 test reference covers inactive POST /authorise3d for continuing a 3DS1 payment after authentication.


- [[source-adyen-docs-online-payments-3d-secure-native-3ds2]] — 2026-12-27 · Adyen’s December 27, 2026 Checkout guide covers native 3DS2 card authentication with Web, iOS, Android and Flutter Drop-in or Components, plus React Native Drop-in.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-3d-secure-1-custom-3d-secure-implementation]] — 2019-modified Classic custom 3DS1 chooser for external versus acquirer-hosted/non-standard MPI SOAP routes; new Classic integrations no longer accepted (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-3d-secure-1-custom-3d-secure-implementation-custom-3d-secure-using-an-external-mpi]] — 2026-09-15 Classic SOAP `/authorise` guide for external-MPI 3DS1 data and acquirer/MID matching; new Classic integrations no longer accepted.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-3d-secure-1-custom-3d-secure-implementation-custom-3d-secure-using-a-hosted-mpi]] — 2020-modified Classic API hosted-MPI 3DS1 SOAP redirect and `/authorise3d` guide; new Classic integrations no longer accepted (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-3d-secure-1]] — 2023-modified, 2026-09-15-captured Classic `/authorise` 3DS1/2 redirect and `/authorise3d` guide; new Classic integrations not accepted, historical scheme lists and redirect steps do not prove current support or payment outcome.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-ios]] — 2019-modified, 2026-09-15-captured iOS redirect 3D Secure landing page routing to Drop-in or Components guides; navigation only, with no SDK or payment behavior specified.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android]] — Android redirect 3DS landing page choosing Drop-in or Components; navigation only (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web]] — 2026-09-15 snapshot of a 2019-modified Web redirect 3DS landing page that routes to Drop-in and Components implementation guides; navigation only.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2]] — 2026-09-15 Adyen redirect 3DS2 route page describing the shopper authentication URL and API-only Web, iOS, and Android Component navigation; implementation belongs to the linked platform guides.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-other-3ds-flows]] — 2019-modified, 2026-09-15-captured Classic `/authorise` navigation for third-party MPI data plus Adyen authorization and Brazil/Mastercard-only data-only requests; new Classic integrations are not accepted.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-other-3ds-flows-data-only]] — dated Classic `/authorise` data-only guide, restricted to Mastercard in its 2019-modified snapshot, with no shopper challenge or liability shift; see the separate Checkout-era Visa/Mastercard guide for its own scope.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-raw-3d-secure-responses]] — 2021-modified Classic Customer Area raw 3DS1/3DS2 status lookup, separated by requested versus challenged stage and `ChallengeShopper` condition (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2]] — 2026-09-15 snapshot of the legacy Classic `/authorise` native 3DS2 overview, web/mobile implementation routes, frictionless/challenge and redirect fallback, and full-payment versus authentication-only boundaries (metadata last modified 2020).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication]] — 2019-modified Classic API 3DS overview (captured 2026-09-15): inactive endpoint, Checkout API migration route and historical redirect/native 3DS2 plus 3DS1 navigation; no current 3DS1 support inference.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-android-sdk-integration]] — legacy Classic Payment API `/authorise` Android native 3DS2 guide for server/SDK fingerprint and challenge handoff, version-qualified App Link return, and transaction cleanup (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-browser-based-integration]] — Classic `/authorise` browser-based native 3DS2 full-payment guide, including fingerprint and challenge paths; Adyen no longer accepts new Classic API integrations (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-other-3ds-flows-authorize-mpidata]] — dated Classic `/authorise` guide for payment authorization with third-party 3DS data, scheme-qualified fields and co-badged-card selection (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-browser-based-integration-3d-secure-2-helper-functions]] — 2026-09-15 snapshot of inactive Classic `/authorise` browser 3DS2 helper functions, fingerprint and challenge handoffs, and required Checkout API migration for the newer route.


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-ios-sdk-integration]] — legacy Classic API native iOS 3DS2 guide for merchant-server fingerprint/challenge handoff, conditional payment outcomes, and its conflicting SDK setup minima (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-api-reference-3d-secure-2]] — Classic API `/authorise` native 3DS2 parameter and result reference for existing integrations, with v40+ endpoint scope and migration warning (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-native-3ds2-authentication-only-integration]] — dated Classic Payment API authentication-only 3DS2 guide for web and native SDK channels, separate later authorization, and legacy-route prerequisites (2026-09-15 snapshot).


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-component]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers redirect 3DS2 for API-only Android card integrations using Redirect Component v5.0.0 with the Advanced flow.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-component-earlier-versions]] — 2026-12-27 · Adyen’s December 27, 2026 earlier-version Android Redirect Component guide covers card payment authentication and the Checkout API v66/v67 handoff.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-ios-component]] — iOS Components redirect 3DS2 guide for merchant-server Checkout API, app return and `didProvide` handoff, v67 result boundary, and live endpoint region consistency (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-ios-drop-in]] — 2026-12-27 · Adyen’s December 27, 2026 iOS Drop-in guide covers redirect 3DS2 card authentication and the Advanced flow for handling the shopper’s return to the app.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-drop-in]] — 2026-12-27 · Adyen’s December 27, 2026 guide covers redirect 3D Secure 2 card authentication and payment result handling with Android Drop-in v4.0.0 or later.


- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-component]] — 2026-12-27 · Adyen’s December 27, 2026 Web Card Component guide covers redirect 3D Secure in the Checkout API v49+ Advanced flow, including server validation and version-specific return handling.


- [[source-adyen-docs-online-payments-3d-secure-api-reference]] — Checkout API v41+ 3DS2 request-object, status, challenge, and third-party MPI parameter reference (webpage snapshot, 2026-09-15)


- [[source-adyen-docs-online-payments-3d-secure-authorize-mpidata]] — Checkout `/payments` v46+ guide for using third-party 3DS2 authentication data in a separate Adyen authorization request, including scheme-specific mapping and co-badged-card consistency warnings (webpage snapshot, 2026-09-15)

- [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-drop-in]] — 2026-12-27 · Adyen’s December 27, 2026 Web Drop-in guide covers redirect 3DS2 for card payments in the Checkout API v49+ Advanced flow.

- [[source-adyen-docs-online-payments-3d-secure-standalone-authentication]] — 2026-12-27 · Adyen’s December 27, 2026 Advanced-flow guide covers standalone 3DS2 authentication and separate payment authorization, including conditional cross-PSP retries.

- [[source-adyen-docs-online-payments-3d-secure]] — unversioned website guide for purpose, routing, flow shapes, and material qualifications
- [[adyen-3ds2-ios-sdk]] — separately versioned native iOS runtime
- [[adyen-3ds2-android-sdk]] — separately versioned native Android runtime
- [[adyen]]


## Regulation and liability boundaries

Adyen's regulation-compliance overview is region-, actor-, scheme-, period-, transaction-, issuer-, and flow-dependent. It says many surveyed regulations apply to issuers rather than directly to merchants, although issuer evaluation of non-compliance can reduce authorization rates. The page states a general fraud-liability shift after a successfully completed 3DS2 challenge and says some regions may also grant it after a successful frictionless flow, but its scheme tables contain material exceptions; for example, a rare US domestic Visa CAVV-validation failure can prevent liability shift even when ECI 05 is returned. Treat the regional rules and dated changes as snapshot guidance rather than universal current legal requirements or a guarantee for a transaction. [[source-adyen-docs-online-payments-3d-secure-for-regulation-compliance]]


## December 2026 documentation changes

> [!warning] Contradiction
> For the covered Australian card-not-present transactions, the December 27 AusPayNet guide places Adyen’s quarterly merchant fraud-rate calculation at company account level. The September guide used merchant account level. The change in documentation does not establish when the calculation changed operationally. [[source-adyen-docs-online-payments-auspaynet-compliance-guide]]

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Japan acquiring, one-off CardOnFile payments.** Both dated guides call payments using tokens created before April 1, 2025 out of scope and describe SCA as preference-based for them. They also require SCA for positive-value one-off transactions, payments with previously unauthenticated tokens and high-risk transactions. Neither guide explains which instruction prevails in an overlap. Verify the case before relying on the default routing that skips 3DS for out-of-scope payments. Subscription and UnscheduledCardOnFile have separate rules requiring SCA initially and on subsequent payments only when the agreement terms change. [[source-adyen-docs-industries-markets-japan-credit-card-security-guidelines-compliance-guide]]

> [!warning] Contradiction
> **Web authentication.** For the covered Advanced Web Drop-in and Components payment requests, the December Native and Redirect guides require the merchant server to validate all `browserInfo` fields and match `origin` to the checkout page. Missing or invalid `browserInfo` or `origin` prevents 3DS2 from starting. Authorization may still proceed without liability shift. The separate standalone Web authentication table excepts `javaScriptEnabled`. [[source-adyen-docs-online-payments-3d-secure-standalone-authentication]] Use the request tables where examples omit required fields. [[source-adyen-docs-online-payments-3d-secure-native-3ds2]] [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-component]] [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-web-drop-in]]
>
> **Mobile redirects.** The December Android tables require channel `Android` even though the revised Java examples specify `IOS`. The earlier-versions page labels its steps Android Drop-in v4.x.x, but the prerequisites specify the Card Component or a merchant-built card collection UI. Check the integration-specific instructions. The iOS Drop-in guide now explicitly excludes WebViews during checkout. [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-component]] [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-component-earlier-versions]] [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-android-drop-in]] [[source-adyen-docs-online-payments-3d-secure-redirect-3ds2-ios-drop-in]]
>
> **Standalone authentication.** September prohibited reuse across PSPs. December permits retrying a failed authorization through another PSP with the same unexpired authentication data unless the initial `refusalReasonRaw` was `04`, `07`, `12`, `14`, `15`, `41`, `43`, `46`, `57`, `R0`, `R1` or `R3`. Check scheme-specific expiry and use the authorization refusal code for this decision. [[source-adyen-docs-online-payments-3d-secure-standalone-authentication]]
>
> **Visa DCAP.** September’s Canadian eligibility statements disagreed. December lists US and Canadian merchants for the data-only incentives on customer-initiated card-not-present transactions. Merchant-initiated payments are excluded from the incentive. Check the required fields by country before relying on a discount. [[source-adyen-docs-online-payments-3d-secure-data-only]]

> [!warning] Contradiction
> **Classic Payment API v68.** The October 30 wiki summaries repeated September’s general web `browserInfo` condition without distinguishing request stages. That wording did not establish a requirement to resend the object on continuation. The December 27 references put the complete object on the initial browser-based 3DS2 `/authorise` request. Neither continuation needs it. `/authorise3d` continues 3DS1. The retained authentication-only flags do not establish that it starts 3DS2. [[source-adyen-api-explorer-payment-latest-post-authorise3d]]
>
> On `/authorise3ds2`, send the original token with `threeDS2RequestData.threeDSCompInd` after fingerprinting or with `threeDS2Result` from the final CRes after a completed challenge. The wiki flags a tension between the general token-and-result instruction, the optional table markers and the fingerprint example without a result. Both continuation endpoints are inactive and unsupported for new integrations. Adyen directs new integrations to Checkout `/payments/details`. [[source-adyen-api-explorer-payment-latest-post-authorise3ds2]]

## Sources

- [[source-adyen-docs-online-payments-classic-integrations-classic-api-integration-3d-secure-authentication-3d-secure-1-3d-secure-1-authentication-only]] — 2026-09-15-captured legacy Classic Payment API 3DS1 authentication-only guide with issuer redirect, separate later authorization and Checkout migration warning; sample request snippets have gaps.


- [[source-adyen-docs-industries-markets-japan-credit-card-security-guidelines-compliance-guide]] — 2026-12-27 · Adyen’s December 27, 2026 guide to Japan’s Credit Card Security Guidelines 5.0 covers 3DS2 for online credit card payments over Japan acquiring connections and the applicable exclusions.


- [[source-adyen-docs-online-payments-auspaynet-compliance-guide]] — 2026-12-27 · Adyen’s 2026-12-27 AusPayNet CNP compliance guide describes quarterly fraud calculations at company account level and requires SCA after two consecutive threshold breaches for all non-exempt CNP transactions within the framework’s scope.


- [[source-adyen-docs-risk-management-dynamic-3d-secure]] — Adyen default and conditional 3DS2 authentication/challenge preferences, payment-request precedence, and Protect premium risk-based paths (webpage snapshot, 2026-09-15).


- [[source-adyen-docs-online-payments-3d-secure-data-only]] — 2026-12-27 · Adyen’s December 27, 2026 Checkout guide covers the Visa and Mastercard 3DS2 data-only flow and Visa DCAP discount eligibility.
