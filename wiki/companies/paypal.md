---
title: "PayPal"
type: company
tags: [paypal, payment-gateway, checkout, venmo, javascript-sdk, orders-api, vault, recurring-payments, payouts, disputes, reporting, agentic-commerce]
source_count: 443
---

## PayPal

PayPal is one of the world's largest online payment platforms, offering consumer wallets, merchant payment processing, and developer APIs. It owns Venmo and operates the PayPal Checkout product for e-commerce integrations.

## Key Products

Unreleased SDK assembly `811d1b3` changes only the SDK Client pin from `4.0.205` to `4.0.206` relative to `546918e`. Checkout Components stays at `5.0.442`. The tagged assembly remains `@paypal/sdk-release@5.0.588`; neither branch snapshot proves a hosted rollout. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

The independent `@paypal/sdk-client@4.0.206` baseline explains how v5 can expose an existing v6 reference at `paypal.v6` and how script helpers distinguish user ID, SDK and client tokens. A decoded customer ID is not a stored payment credential. See [[source-github-paypal-sdk-client]], [[changelog-github-paypal-sdk-client]], [[paypal-checkout]] and [[paypal-vault]].

Unreleased SDK assembly `main` at `546918e` pins Checkout Components `5.0.442` in its manifest. Tagged `@paypal/sdk-release@5.0.588` still pins `5.0.440`; the newer branch pin is not proof of shipment or rollout. See [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.588` (November 19, 2026 delta ingest): Checkout Components advances from `5.0.439` to exactly `5.0.440`; the other 11 direct pins are unchanged. The independently ingested component tag reverts the temporary buyer-IP masking signal and retains the protected Hosted Buttons fix. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.587` (November 19, 2026 delta ingest): Checkout Components advances from `5.0.438` to `5.0.439`; the other 11 direct pins are unchanged. The independently ingested component tag contains the protected Hosted Buttons helper fix and the temporary buyer-IP masking signal. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.586` (November 19, 2026 delta ingest): Version-only retained change; all 12 direct dependency pins are unchanged, including Checkout Components `5.0.438`. Sources: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Checkout Components `5.0.440` (ingested November 19, 2026): Reverts the 5.0.439 masking signal and interaction relay while retaining the protected Hosted Buttons export. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]; earlier entries below are historical.

Checkout Components `5.0.439` (ingested November 19, 2026): Tagged release carries the protected Hosted Buttons helper and pre-interaction masking metadata across checkout components. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]; earlier entries below are historical.

### PayPal Checkout

Standard e-commerce integration that renders PayPal, Venmo, and Debit/Credit Card buttons on merchant websites via the JavaScript SDK. Supports both pop-up-based checkout and inline card fields.

### PayPal JS SDK

React `10.6.1` (October 23 release, November 2 ingest) raises its core dependency from `^11.2.1` to `^11.3.0`. Retained React implementation, exports and peer ranges are unchanged; core remains the independently ingested `11.3.0`. This guarantees a higher allowed minimum, not an exact installed version or new behavior for installations already resolving core `11.3.0`. It adds no automatic refresh or React saved-payment editing wrapper. All prior package-qualified knowledge remains in [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

Core `11.3.0` (October 20 release, October 24 ingest) adds the v6 `updateClientToken(): void` declaration for same-client/merchant token replacement without recreating the instance, raises per-attempt loader timeout to 60 seconds and excludes non-v6 namespaces from successful-load detection. Token propagation/validation is hosted-runtime contract evidence, not implementation in this repo or automatic refresh. React stays `10.6.0`; its core range permits this minor release but installed resolution must be checked. No new React saved-payment editing wrapper. All earlier knowledge remains in [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

Core `11.2.2` (release record October 9 UTC) resolves loading at timeout if the requested namespace is available despite a missing load event. This does not add payment APIs or independently verify namespace version/authenticity. React remains `10.6.0`; its core `^11.2.1` range allows this patch, but installed resolution requires lockfile evidence. Ingested 2026-10-12 after the shared-SHA update below; see [[source-github-paypal-js]] and [[changelog-github-paypal-js]].

The October 5 releases, core `11.2.1` and React `10.6.0`, replace timeout retries with a 30-second per-attempt wait while preserving explicit-error retries. React adds Venmo save-with-purchase forwarding and a save-only button/hook using lazy or eager setup tokens. These are direct v6 wrapper contracts, not permanent-token persistence, native support or a PayPal saved-method editing wrapper; product/account eligibility still requires separate verification. Ingested 2026-10-12; earlier history preserved in [[source-github-paypal-js]] and [[changelog-github-paypal-js]]. See [[paypal-vault]] for token and rejection-handling boundaries.

The September 28 releases, `@paypal/paypal-js@11.2.0` and `@paypal/react-paypal-js@10.5.2`, add bounded v6 script-load retries and selected React own-property guards. The release-note retry limits conflict with the code: pure errors allow two retries, pure timeouts one, with 15 seconds per attempt. This is SDK-loading/configuration behavior, not payment-request retries or a new saved-payment editing wrapper; see [[source-github-paypal-js]], [[changelog-github-paypal-js]], and [[paypal-checkout]]. The release-note security claim has not been independently reproduced.

The separate Braintree v6 sample at `default-branch@06bc2de` (October 1, 2026) adds a static View/Edit Saved Payment path using Braintree Web `3.146.0`, server-side preferred-token GraphQL generation, and nonce-or-vault-token transaction submission. Its React entry remains on Braintree `3.142.0`; this is not a new PayPal JS React wrapper. Browser-supplied identity/amount and unchecked "captured" output remain demo limitations, not production or payment proof. See [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration]].

The September 23 patches, `@paypal/paypal-js@11.1.1` and `@paypal/react-paypal-js@10.5.1`, harden selected loader option reads and align session-field forwarding for 11 local methods. The 50 generated/reworked Storybook wrappers illustrate existing methods, not new merchant eligibility. The unchanged Pix README example does not match the new prop-selection list; see [[source-github-paypal-js]], [[changelog-github-paypal-js]], and [[paypal-apm]] for the version-specific warning and preserved history.

The unreleased Checkout Components checkpoint `default-branch@f2c422a` (2026-11-09 delta ingest) repairs a missing `allowIframe` export for Hosted Buttons-only loading. It reuses the unchanged PayPal-domain-protected helper, not a new merchant iframe API, arbitrary-origin embedding permission, React/v6 feature or hosted-rollout guarantee. Package metadata is unchanged; accepted release remains `5.0.438`, and the earlier `dcd6abf` checkpoint remains below. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

The unreleased Checkout Components checkpoint `default-branch@dcd6abf` (2026-11-03 full additive ingest) adds pre-interaction `{ maskIP: true }` logger metadata and flush-before-interaction state relay across 13 component factories. Buttons, Card Fields and Saved Payment Methods supply the notification callback; this is internal logging plumbing, not a merchant consent API, new React/payment feature or saved-method editing flow. The flag does not prove server-side masking, privacy compliance or hosted rollout; external logger/child behavior remains unverified. Package metadata is unchanged, so the accepted release remains `5.0.438`, with its distinct history preserved below. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

The latest ingested Checkout Components release is `@paypal/checkout-components@5.0.438` (2026-10-24 ingest). Authored Buttons code conditionally appends `tools *` to iframe permission for internal `isWebMCPEnabled`, while absent/false keeps prior attributes. Adds Webpack `^4.47.0` for development, not an exact pin; runtime dependency ranges are unchanged. The changelog omits the experiment change and the generated bundle does not independently corroborate it. This is not proof of deployed WebMCP tools, browser support, new React/payment APIs or merchant eligibility. Details and preserved history: [[source-github-paypal-checkout-components]], [[changelog-github-paypal-checkout-components]].

The prior Checkout Components checkpoint is `@paypal/checkout-components@5.0.437` (2026-10-15 ingest). Buttons and Checkout iframe configuration explicitly delegates the payment feature to the domain returned by `getPayPalDomain()`; comments identify PaymentRequest in iframe fallback as the intent. Existing popup selection, callback contracts and dependency ranges remain. This is not a new payment method, React API, eligibility grant or proof of browser-policy bypass/hosted deployment. Generated-bundle checks are not full semantic equivalence; no browser/payment test was performed. See [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

The preserved `@paypal/checkout-components@5.0.436` history changes the eligible Canadian Pay Later product's French label to `Payer plus tard`, subject to later independent Pay in 4/France overrides. This is presentation, not product eligibility or financing-term evidence. Earlier `5.0.435` adds regression tests for existing iframe titles without authored runtime changes. The `5.0.434` checkout-child window-name monitoring remains: it is not a blocking or authentication control, and logged values are truncated, not redacted. The `5.0.433` iframe aria-label revert also remains. No merchant API migration or independently tested browser/screen-reader outcome is established; earlier history is preserved in [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]].

The v6 sample repository at `default-branch@bb23e7c` (September 17, 2026) adds [[paypal-ach|ACH Wallet]] HTML orchestration, optional cardholder-name fields in HTML/React, and auto presentation for 46 local-method HTML examples. It declares React wrapper `^10.5.0` and Server SDK `^2.5.0`. Consent storage is logging-only, ACH eligibility/order amounts differ, and the React save-card example omits the final payment-token exchange. These sample limitations and earlier history remain in [[source-github-v6-web-sdk-sample-integration]] and [[changelog-github-v6-web-sdk-sample-integration]].

At `a318bcf` (September 29), the direct-PayPal sample adds saved-method preview/edit HTML with customer-aware client tokens and separate edit/approve/capture versus direct vault submission. No new React flow; ownership, persistence and payment-state gaps remain. Details: [[source-github-v6-web-sdk-sample-integration]].

The subsequent `c4333b4` sample checkpoint (October 30; full additive ingest November 3, 2026) adds Fastlane 3DS before order creation and 24 local-method HTML implementations, growing that catalog from 46 to 70. Extra phone, tax, identification, address and BIC values are method-specific session data. Ineligible Fastlane cards continue without 3DS; server-side verification remains necessary for production adaptation. New LPM success labels do not inspect payment status, and popup/name-only README guidance remains incomplete. Existing React, server, saved-payment and dependency manifests are unchanged; no merchant enablement, hosted behavior or new loader/React feature is inferred. Earlier history: [[source-github-v6-web-sdk-sample-integration]], [[changelog-github-v6-web-sdk-sample-integration]].

The [[source-github-v6-web-sdk-sample-integration|direct v6 sample at 54e132e]] (ingested December 30, 2026) adds setup and go-live guidance. The guide calls for server-side capture checks and a status-only response after storing a payment token. The unchanged demo still exposes test IDs and does not persist tokens. Credit remains in one-time checkout; its omission from the save guide is not evidence of SDK removal. The returning-buyer flow is unchanged.

The September 15 releases, `@paypal/paypal-js@11.1.0` and `@paypal/react-paypal-js@10.5.0`, add required funding-source approval data, React wrappers for 50 v6 local methods, an optional v6 card name field, and a temporary Venmo sandbox-testing flag. Existing typed approval mocks may need updates. LPM eligibility and payment finalization remain explicit integration responsibilities; these package changes do not prove merchant enablement. See [[source-github-paypal-js]] for implementation and React examples, and [[changelog-github-paypal-js]] for preserved version history.

The September 10 patches, core `11.0.1` and React `10.4.1`, refine environment validation, optional one-time approval callback types, async-finalization documentation, and scoped v6 ESM packaging. React's release-note claim that the callback is required conflicts with the inherited optional type; this is recorded in [[source-github-paypal-js]], not treated as permission to omit payment finalization.

Client-side SDK injected via `<script>` tag. Renders payment buttons on the page and manages the checkout pop-up lifecycle. Accessed globally via `window.paypal`. Handles:

- Button rendering (PayPal, Venmo, Debit/Credit Card)
- `createOrder` / `onApprove` / `onShippingAddressChange` / `onShippingOptionsChange` callbacks
- Checkout pop-up launch and management

The package-qualified v6 surface in `@paypal/paypal-js@9.8.0` supports direct instance creation with client ID or client token, conditional components for PayPal, Venmo, guest payments, messages, subscriptions, Card Fields, Apple Pay, and Google Pay, plus eligibility hydration. `@paypal/react-paypal-js@9.3.0` exposes this integration through the `/sdk-v6` subpath. In the coordinated `10.0.0` releases, both the core v6 loader and React `PayPalProvider` require an explicit `production` or `sandbox` environment; the client ID does not choose the endpoint. Core `10.0.1` adds typed v6 DOM custom elements and legacy Buttons Venmo vault-without-purchase setup-token approval data, while React `10.1.0` requires the same environment choice for server eligibility. Core `10.0.2` corrects `/sdk-v6` resolution for condition-sensitive bundlers; React `10.1.1` only relocates v5 Storybook tooling. Core `10.0.3` adds v6 Venmo save-payment types that conflict with older product availability guidance; React `10.1.2` removes the ineffective Apple Pay disabled prop and types the Messages `TEXT` logo. Core `10.1.0` rejects inherited loader environment values and changes Messages failures to empty content, while React `10.2.0` adds Braintree Messages and corrects server eligibility naming and hydration reuse. React `10.2.1` coordinates server hydration with the client eligibility hook so no-payload SSR consumers do not issue a competing fetch. React `10.3.0` types `merchant_info.merchant_origin` for server eligibility requests. Core `11.0.0` removes PayPal's conflicting `ApplePaySession` global declaration, formalizes the Google Pay 3DS payer-action promise and liability-shift types, and adds component-narrowed v6 TypeScript sessions for 50 local methods. React `10.4.0` adopts core 11, delays Google Pay approval until required 3DS resolves, routes 3DS failure to `onError`, and migrates its Apple Pay hook to the native browser global; these sources still do not establish merchant or regional availability.

The runnable `paypal-examples/v6-web-sdk-sample-integration` history now extends from the full `b5f2df2` baseline to the contained `de90a89` delta. The baseline combines static JavaScript, React 19/TypeScript, and a Node server across standard and advanced PayPal presentation, Venmo, cards, guest checkout, Fastlane, subscriptions, vaulting, Apple Pay, Google Pay with 3DS, and 46 local methods. The delta adds a Basic Apple Pay path where a client-token-initialized PayPal session drives the Apple sheet lifecycle without Apple's separate JavaScript SDK; the recommended merchant-driven flow remains. It also moves the React sample from `@paypal/react-paypal-js ^10.1.0` to `^10.4.0` and native Apple Pay typings. Sample presence proves integration contracts, not merchant or regional eligibility; its local-method README also conflicts with six implementations that explicitly capture after approval.

The separate `paypal-examples/paypal-sdk-server-side-integration` baseline at `5409a3b` preserves a September 2023 JS SDK 5.1.x client/server example. Its durable patterns keep credentials, OAuth tokens, catalog prices, order creation, and capture on the merchant server; add partner attribution and connected-merchant headers; reuse a capture idempotency key for one 5xx retry; and demonstrate Hosted Fields plus subscription create, activate, and revise orchestration. It is historical sample evidence with documented API-base, order-retrieval, shipping arithmetic, subscription-validation, retry-header, and TypeScript defects, not current production guidance.

The full additive `paypal-android@3.2.0` ingest (2026-11-15, including exact-SHA Venmo/environment supplements) adds a separate VenmoClient. It launches an order through a Chrome Custom Tab, parses typed return results and leaves server capture separate. Return-origin/order correlation is not locally enforced by that finish method, and its NoResult behavior is narrower than release-note wording. PayPal telemetry now records launch/return URLs; artifact resolution, merchant eligibility, hosted behavior and payment execution are unverified. Earlier no-native-Venmo findings remain scoped to v2/3.0/3.1, with all history preserved in [[source-github-paypal-android]] and [[changelog-github-paypal-android]]. This does not update independent iOS/React or sample-repository histories.

The approved `paypal-android@3.0.0` GitHub baseline adds `paypal-payments` / `PayPalClient`, mandatory shopper-session prewarming before ID-based checkout or vault, and server/device-gated PayPal app-switch routing. `CoreConfig` requires both client and merchant IDs. The subsequent `3.1.0` delta fixes restricted `TokenType` and the card-vault demo's missing client initialization, forwards BN code into session eligibility and changes Magnes imports for the release-noted collision fix. Merchant-server capture and payment-token exchange remain required. Release-note/API discrepancies, binary/variant evidence limits and unchanged request-header caution are recorded in [[source-github-paypal-android]] and [[changelog-github-paypal-android]]; no native Venmo API or production execution is established. Older v1/v2 knowledge remains preserved.

The independent `paypal-examples/paypal-android-sdk-demo-app` baseline at `d1137d5` provides a Jetpack Compose reference using PayPal Android SDK `2.3.0`. It separates direct PayPal and card checkout from a hosted Payment Link path. The sample restores PayPal SDK browser state and captures through a merchant server, but its card path omits 3DS completion and its Payment Link path trusts the return URI without verifying settlement; neither the sample nor its explicit `PAYPAL` funding source demonstrates native Venmo.

The full additive `paypal-ios@3.2.0` ingest (2026-11-15, including ten exact-SHA supplemental files) adds a separate VenmoPayments module with callback/async start and return-URL handling. Unlike Android's launch result, iOS approval awaits a return; dismissal without returning has no automatic callback/timeout. Merchant URL/order validation and separate server capture remain required. Unused request routing options conflict with their comments; no Venmo vault API, account eligibility or tested payment outcome is established. iOS 16 remains, and all earlier histories are preserved in [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]].

The unreleased iOS main update `ad5a8a8` adds a dedicated one-time Venmo guide and refactored embedded SwiftUI sample, without changing the SDK API. It clarifies server order setup, app return handling and separate server capture; it does not show Venmo vault support or verify merchant eligibility. See [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]] for the guide's limits and the preserved `3.2.0` release baseline.

The full `paypal-ios@3.0.0` baseline adds `PayPalPayments` / `PayPalClient`, required merchant ID, session prewarming and ID-based checkout/vault. It preserves iOS 14+ at this version and uses app-switch with browser fallback; server finalization remains separate. The selected user action is not forwarded to the session request at `3.0.0`; return routing, funding-selector removal and source/runtime boundaries are recorded in [[source-github-paypal-ios]] and [[changelog-github-paypal-ios]]. No native Venmo API is added, and older v1/v2 knowledge remains.

Full `3.1.0` raises the iOS minimum to 16 and moves FraudProtection to external `PayPalRisk 5.6.0`. It fixes action forwarding and removes local installed-app detection, sending an optimistic installed flag while preserving server eligibility and OS-open/browser-fallback routing. The documented invalid-action error remains absent; external dependency internals and payment execution remain unverified.

Delta `3.1.1` forwards optional BN code into shopper-session experimentation context and adds demo BN input/persistence. It adds no payment method. Its cumulative changelog marks `3.0.0` unsupported and points to `3.1.0`; original release history remains preserved. Attribution credit and payment outcomes are not runtime-verified.

The independent `paypal-examples/paypal-ios-sdk-demo-app` baseline at `047a50e` provides a SwiftUI reference compatible with PayPal iOS SDK `>=2.0.0,<3.0.0`; no lockfile establishes the exact patch. Its direct PayPal and card paths complete through a merchant server and pass device data, while its separate Payment Link return trusts only `/success` and `amt`. The sample implements no native Venmo, subscription, or webhook callback flow despite broader README language, and its iOS 15+ claim conflicts with the project's iOS 17.2 target.

The independent `paypal/paypal-checkout-components` history begins with `@paypal/checkout-components@4.1.47` and includes the following history through `5.0.431` (later releases are summarized above). The v4 runtime implemented Zoid-based Buttons and Checkout with mobile-only secondary Venmo. The accumulated v5 runtime adds separate Card Fields, Payment Fields, Hosted Buttons, Wallet, Saved Payment Methods, Venmo, and QR component boundaries; its Venmo vault-without-purchase path is experiment-gated. The `5.0.426` delta raises the declared development baseline to Node 22/npm 10, upgrades Prettier 3, and moves Zoid to `^10.6.0`; `5.0.427` adds Austria to the eligible Pay Later `Später Bezahlen` label and compact sizing branches and renames rebranded CSS fonts to `PayPalOpen-Regular`; `5.0.428` gives the no-funding-source Buttons iframe the distinct `PayPal Payment Buttons` title, but `5.0.429` reverts that accessibility fix and restores plain `PayPal`; `5.0.430` and `5.0.431` are release-only with no authored source change. None has a detected public export change, and these package-qualified facts do not replace current availability guidance.

The separate `paypal/paypal-sdk-release` baseline records how the combined browser SDK is assembled and promoted. `@paypal/sdk-release@5.0.569` pins twelve direct components, including Checkout Components `5.0.428`, Messaging Components `1.94.0`, Apple Pay Components `1.8.2`, Google Pay Components `1.3.5`, and SDK Client `4.0.204`. This is component bill-of-materials evidence, not merchant eligibility or component behavior; its checkout version contains the short-lived title fix whereas the separately ingested `5.0.429` reverts that title change.

Assembly `@paypal/sdk-release@5.0.570` advances Checkout Components to `5.0.431` and Messaging Components to `1.95.1`, leaving the other ten direct pins and retained release tooling unchanged. Earlier assembly history is retained; see [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]] for exact version/SHA evidence, not proof of merchant eligibility or deployed traffic.

Assembly `@paypal/sdk-release@5.0.585` (serial delta ingested November 3, 2026 after `5.0.584`) changes only the retained package version. All twelve direct pins, other package fields and ten other retained files remain unchanged; Messaging stays `1.101.0`, Checkout `5.0.438`. This is not proof of unchanged excluded lockfile/CDN contents, hosted traffic or inclusion of untagged Checkout `dcd6abf` code. Prior assembly history remains in [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.584` (delta ingested November 3, 2026) advances only the Messaging direct pin `1.99.1` -> `1.101.0`, alongside its package version. Other eleven direct pins and ten other retained files remain unchanged. Checkout stays `5.0.438`; this does not establish inclusion of unreleased Checkout `dcd6abf` code, a new React/payment API or hosted rollout. Excluded transitive/CDN contents remain unverified. History: [[source-github-paypal-sdk-release]], [[changelog-github-paypal-sdk-release]].

Assembly `@paypal/sdk-release@5.0.583` (released October 19, delta ingested October 25, 2026) advances Checkout `5.0.437` -> `5.0.438`, Common `1.0.62` -> `1.0.63`, Messaging `1.99.0` -> `1.99.1`, and SDK Client `4.0.204` -> `4.0.205`. Eight other direct pins and ten other retained files are unchanged. This establishes assembly composition, not new merchant APIs, migration or hosted rollout; independent component evidence is needed for behavior. Earlier assembly sections remain in [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

At the ingested assembly `@paypal/sdk-release@5.0.581`, the manifest pins Checkout Components `5.0.436`, Messaging Components `1.98.0`, Common Components `1.0.62`. Relative to `5.0.580`, only the retained package version changes; all twelve direct pins remain unchanged. Other nine direct pins and the retained wrapper/workflows remain at the baseline contents. The intervening releases are recorded separately; Common Components implementation changes and excluded transitive/CDN artifacts remain outside the evidence. These assembly versions do not version the independently published PayPal JS loader or React wrapper.

The subsequent ingested assembly `@paypal/sdk-release@5.0.582` pins Checkout `5.0.437` and Messaging `1.99.0`; the other ten direct pins (including Common `1.0.62`) and ten other retained files are unchanged from `5.0.581`. This establishes manifest inclusion, not hosted rollout. Checkout implementation is independently ingested; Messaging `1.99.0` behavior still requires separate collection/ingest. Earlier assembly knowledge remains in [[source-github-paypal-sdk-release]] and [[changelog-github-paypal-sdk-release]].

The independently released `@paypal/messaging-components@1.95.1` baseline implements web Pay Later and PayPal Credit promotional messages, responsive text/flex rendering, dynamic `data-pp-*` updates, and PayPal-hosted offer modals. Its `1.95.1` fixes filter qualifying offers before numeric term sorting, apply explicit country-specific order, preserve APR disclaimer fallback, and guard null modal targets. It is newer than the `1.94.0` component pinned by the collected SDK-release baseline; neither repository alone proves current merchant or buyer eligibility, and v2 Venmo logo rendering is not Venmo checkout evidence.

The `1.96.0` delta adds calculator error/loading accessibility semantics, financing-plan headings and a logo text alternative. Its US Apple Wallet-named modal content describes single-use virtual-card financing, not a new merchant Apple Pay API. V2 message fixtures and demo guidance remain development evidence; no live eligibility or runtime accessibility proof is inferred. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

The `1.97.0` full additive ingest records the `view-edit-fi` to `view-edit-funding-instrument` page-type migration, inline disclosure iframe/Back behavior for flagged modal content, native callback URLs, ES/IT borrowing-cost warnings and layout changes, and a v2 default text size of 12px instead of 14px. Two approved exact-SHA supplemental files support disclosure implementation details. Earlier releases remain preserved; no merchant Apple Pay, eligibility, legal-compliance or runtime-QA conclusion follows. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

The `1.98.0` Messaging Components release (September 28, 2026) expands Canadian English/French long-term message and modal presentment, adds FR/AT/DE credit-warning copy/layouts, refines Canadian currency formatting and corrects a modal forward-Tab guard. Canadian localization existed previously; these are presentation changes, not new checkout/React contracts or proven eligibility, financing terms, legal compliance or runtime accessibility. Earlier release knowledge remains intact in [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

Messaging `@paypal/messaging-components@1.99.0` (October 8, 2026; ingested October 15) forwards xprops amount context for the existing short-/long-term prequalification redirect and revises calculator labeling, offer heading levels and legacy disclaimer deduplication. No merchant API/dependency migration, new qualification rule, checkout/React feature or tested VoiceOver outcome is established. This independent ingest closes the earlier `5.0.582` assembly checkpoint's Messaging-reading gap; manifest inclusion still does not prove hosted rollout. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

The separate `@paypal/sdk-logos` package provides inline and external-image rendering for PayPal, Venmo, card brands, wallets, and local-payment-method artwork. The retained history preserves 117 generated `2.3.3` CDN SVGs and the complete policy-selected `2.3.7` public source. Logo presence is asset evidence only: it does not establish merchant eligibility, regional availability, payment enablement, or permission to use protected marks.

For `@paypal/sdk-logos` external images, the `2.3.7` and `2.3.8` default bundles use CDN `2.3.6` and `2.3.7` respectively, one patch behind their source constants. The `2.3.8` bundle now selects the tighter PP monogram; inline rendering is unchanged. See [[source-github-paypal-sdk-logos]] and [[changelog-github-paypal-sdk-logos]].

The independent `paypal-messages-ios@1.2.0` package renders Pay Later and PayPal Credit promotion for UIKit and SwiftUI. It uses merchant and transaction context to fetch a message and web-backed learn-more/application modal, but does not execute checkout payments. Buyer-country override requires PayPal approval, and public offer enums are not eligibility evidence. A later untagged `develop` README commit, `fdd1868`, states that native iOS Messages requires a Braintree account and Braintree SDK integration and does not support PPCP SDK integrations; that documentation-only boundary was not tied to a collected package release at the August ingest.

The newly ingested `paypal-messages-ios@2.0.0` release (September 10, 2026) includes the Braintree-only README policy and raises the minimum from iOS 14 to iOS 15 in retained SPM/CocoaPods configuration. The messaging/configuration/modal implementation is unchanged, including incomplete environment and partner-identity replacement through `setConfig`; no new runtime account-validation check or payment API is established. Version metadata and equivalent Swift pattern-binding syntax account for the remaining retained changes. This package is independently versioned from PayPal's checkout SDK; the `1.2.0` history remains available in [[source-github-paypal-messages-ios]] and [[changelog-github-paypal-messages-ios]].

The Android counterpart, `paypal-messages-android@1.3.0`, provides a native message view and a Compose wrapper, but its README still recommends sandbox use and its development guide says the Jetpack view does not currently work. The exact source also preserves modal callback, environment-update, and shared-state risks. A parallel untagged `develop` README commit, `0424354`, requires a Braintree account and Braintree SDK integration and excludes PPCP SDK integrations; it descends from historical SHA `1d2238c`, not the `1.3.0` release tree, and changes no implementation file. GitHub, Gradle, POM, and license metadata conflict, so package installation and licensing require live verification.

The subsequent untagged Android `develop@aede075` commit enlarges demo containers for CCD2 disclaimers: Compose 40dp to 100dp, XML 80dp to 100dp. Only demos change; library implementation and documentation remain unchanged from `0424354`, with no new release or demonstrated Compose compatibility fix. See [[source-github-paypal-messages-android]] and [[changelog-github-paypal-messages-android]].

The separate unreleased web Messaging checkpoint `default-branch@b0a201e` (delta ingested November 3, 2026) forwards server-provided `payerId` as `payer_id` in existing prequalification redirects, omits empty ShortTerm schedule rows and removes both FR schedule arrays while retaining payment instructions. US Credit content changes its new-account date and terms-link host. Package metadata/changelog remain at `1.101.0`; this is not a released feature, financing-rule change, new merchant/React API or hosted-rollout proof. All earlier web Messaging history remains in [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

The later unreleased web Messaging checkpoint `default-branch@8ebcac2` forwards existing `integrationType` on message refresh, adjusts four UK compact/wrapping layouts, and switches the modal PayPal logo to an image with alt text. It does not change the `1.101.0` release baseline, public checkout APIs or demonstrated buyer eligibility. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

Unreleased web Messaging `default-branch@0fc759a` adds per-offer mixed-APR disclosure fallback and an inline Spending Power card in non-checkout prequalification views. US wording changes are branch evidence, not live financing eligibility. Tagged `1.101.0` is unchanged. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

Unreleased web Messaging `default-branch@95a481d` relabels the net credit amount in Germany's long-term offers and fixes Backspace when the caret is in a Canadian currency suffix. These presentation changes require no merchant API migration. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]].

### Braintree PayPal v6

Braintree merchants use a separate React provider backed by Braintree's `paypalCheckoutV6` module and a server-generated Braintree client token. React 9.3.0 provides one-time, billing-agreement, and checkout-with-vault flows; React 10.1.0 adds eligibility-gated Pay Later with a prebuilt button and custom hook; React 10.2.0 adds promotional and BNPL Messages with asynchronous instance creation and content fetching. Approval flows are tokenized into a Braintree payment-method nonce and completed with a Braintree server SDK, not PayPal's Orders API. See [[paypal-braintree-integration]].

The independent `paypal-examples/v6-web-sdk-with-braintree-sdk-sample-integration` baseline at `f1c7123` makes that handoff runnable with Braintree Web `3.142.0`, React `@paypal/react-paypal-js@^10.1.0`, and a Node/Braintree server. It covers one-time capture, shipping updates, checkout plus vault, vault-only billing agreements with recurring/subscription/unscheduled metadata, PayPal Messages, and eligibility-gated Pay Later/Credit. Its server trusts browser-provided amounts, creates a new customer for each vault request, and is sandbox-only; the README's PayPal/Venmo feature-setting instruction does not establish an implemented Venmo session.

At `cd61bc4` the Braintree sample moves to `@paypal/react-paypal-js@^11.0.0` and root imports. Its three React flows still tokenize approval into a nonce for a Braintree sale or save. The separate direct PayPal sample (`a8cdccf`) instead supplies order or setup-token creation callbacks. See [[paypal-braintree-integration#Direct PayPal vs Braintree v6 callbacks|the callback comparison]] for the server operations and the demo's unchecked save confirmation.

### PayPal Orders REST API

The limited-release methods use different completion steps.

- [[paypal-klarna|Klarna]] requires capture by authorization ID after automatic or manual authorization. See the [[source-paypal-portal-klarna-overview|Klarna flow]].
- [[paypal-afterpay|Afterpay]] captures automatically on approval. Wait for the verified capture webhook before fulfillment. See the [[source-paypal-portal-afterpay-orders-api|Afterpay integration]].
- [[paypal-zip|Zip]] captures automatically on approval. T+3 describes settlement to the merchant’s account. See the [[source-paypal-portal-zip-overview|Zip overview]].

Server-side API for order lifecycle management:

- `POST /v2/checkout/orders` — create order
- `POST /v2/checkout/orders/{orderID}/capture` — capture payment after buyer approval
- Also supports retrieve, update, and authorize operations

The exact `paypal/paypal-rest-api-specifications` baseline at `90e8041` supplies the machine-readable contracts for 13 API families. Orders 2.32 and Payments 2.12 declare OpenAPI 3.0.4; the other retained files declare 3.0.3. Schema branches establish request/response contracts, not merchant enablement, geography, or buyer eligibility.

For current REST specifications and reference docs, start with the [PayPal Developer Portal](https://developer.paypal.com/api/rest/). PayPal's [[source-github-paypal-rest-api-specifications#Evidence Boundary|December 10 README update]] warns that GitHub can lag by several versions. Commit `1d6f9b9` changed the guidance, not the 13 specifications.

### PayPal Server SDK

Official server-side SDKs wrapping the REST API. Available for Node.js (`@paypal/paypal-server-sdk`), Java, PHP, Python, Ruby, and .Net.

The exact TypeScript package baseline `@paypal/paypal-server-sdk@2.3.0` at `b37cec5` covers Orders, Payments, Vault, Transaction Search, and Subscriptions. The reviewed `2.4.0` delta at `dbdbdd0` adds typed `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` order processing and explicit default-base selection for OAuth token requests. It defaults to Sandbox with automatic retries disabled, and generated model presence is not merchant-eligibility evidence.

### Venmo

PayPal-owned peer-to-peer payment network; surfaced as a payment button option in PayPal Checkout for US buyers. Two checkout flows: mobile (app switch) and desktop (QR code scan). US merchants + US buyers only, USD only. Buyers must have the Venmo app installed. Supported features: one-time payments, auth+capture, save during purchase, shipping module. Not supported: multi-seller payments, contact module, buy-now-pay-later.

> [!warning] Contradiction across Venmo guides
> Older Checkout guidance excluded saving without purchase. The [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6|December 26, 2026 v6 Platforms guide]] documents this US flow for platforms and marketplaces using a seller-owned vault and server-side exchange. Live use requires seller onboarding and PayPal vetting. The `@paypal/paypal-js@10.0.3` session type alone cannot confirm a deployed runtime or merchant eligibility. See [[paypal-vault]] for the other routes.

## Developer Experience

[[paypal-ai-toolkit|PayPal AI Toolkit]] provides coding-agent skills, diagnostic commands and a sandbox MCP connection. It is separate from the [[source-paypal-agent-toolkit|application-level Agent Toolkit]]. See [[source-github-ai-toolkit]] for the v5/v6 checkout checks and their limitations.

[[paypal-ruleshub|RulesHub]] supplies seven checkout and migration rule packs referenced by the toolkit. Check [[source-github-ruleshub]] before using the v6 examples: the save-payment callback, returning-buyer token, Fastlane request and React availability guidance differ from the retained package or sample.

[[paypal-developer-cli|PayPal Developer CLI]] documents a pinned v6 sample and sandbox tooling. At `2124108` the README says the CLI is not yet public, but developers can use the [[source-github-developer-cli|Express listener and local webhook inbox]] separately. Its event templates distinguish order approval, capture and payment-token creation.

The TypeScript Server SDK `@paypal/paypal-server-sdk@2.5.0` adds subscription response lifecycle typing and merchant-managed billing metadata frequency. Its LIFETIME enum does not extend the separate subscription-plan interval type. Runtime dependency/build metadata changes and missing release notes are recorded with the exact source comparison. [[source-github-paypal-typescript-server-sdk]] [[changelog-github-paypal-typescript-server-sdk]]

- **Auth**: Client ID + Client Secret from Developer Dashboard. Access token for REST API calls.
- **Sandbox**: Full sandbox environment with personal and business test accounts creatable from Developer Dashboard.
- **Button placement**: Recommended on product detail pages, cart pages, and checkout pages.
- **Checkout flow**: Two-step — create order on server, capture order after buyer approves.

The exact `paypal/postman-collections` baseline at `7f7240a` contains 204 requests across Checkout Flows, Public APIs, and Partner APIs, plus reusable Postman authentication and diagnostics helpers. It is runnable example evidence: the repository is a backup of PayPal's Postman workspace, direct JSON imports do not receive updates, and neither request nor stored-response presence proves merchant enablement or current product availability.

## Checkout Integration Flow

1. Load PayPal JS SDK via `<script>` tag
2. SDK renders buttons → buyer clicks → `createOrder` callback fires
3. Merchant server: `POST /v2/checkout/orders` → get Order ID
4. SDK launches checkout pop-up with Order ID
5. Buyer logs in, reviews order (default shipping address + shipping options from Orders API)
6. Buyer approves → `onApprove` callback fires
7. Merchant server: `POST /v2/checkout/orders/{orderID}/capture` (Pay Now; for Continue, wait for final buyer confirmation)
8. Check the capture status. Mark paid only for `COMPLETED`; keep `PENDING` open for reconciliation. See [[paypal-checkout]] and the [[source-github-v6-web-sdk-sample-integration|v6 go-live guidance]].

## PayPal Vault (Payment Method Tokens)

Tokenization system for storing buyer payment methods for future merchant-initiated charges. Used for subscriptions and recurring billing.

- **Setup token**: created during buyer consent flow; expires in 3 days; holds billing plan details
- **Payment token** (vault ID): persistent stored credential; used as `vault_id` in Orders API for subsequent charges
- **APIs**: Payment Method Tokens v3 API (`VaultController` in server SDK)
- **`stored_credential`**: required on recurring card charge orders — includes `payment_initiator: "MERCHANT"`, `payment_type: "RECURRING"`, and `usage: "SUBSEQUENT"`; wallet `usage_pattern` belongs to the Vault token contract
- US buyers and merchants only (for the recurring payments module)

### Save during purchase (vault at checkout)

Supported for cards, PayPal Wallets, and Venmo via `payment_source.*.attributes.vault.store_in_vault: ON_SUCCESS` in the Create Order call. Available across JS SDK, Android SDK, and iOS SDK. 35-country support for cards; Venmo is US-only.

| Integration | Returning payer identification |
| --- | --- |
| JS SDK (cards/PayPal) | `target_customer_id` in user ID token request |
| Android SDK (cards) | `customer.id` in Create Order body |
| iOS SDK (cards) | `customer.id` in Create Order body |

APPROVED vs VAULTED: if `vault.status: APPROVED`, subscribe to `VAULT.PAYMENT-TOKEN.CREATED` webhook.

See [[paypal-vault]] and [[paypal-subscriptions]].

## PayPal Subscriptions & Recurring Payments

Two paths for merchant-initiated recurring charges:

- **Orders API + Vault**: flexible; Vault models recurring/unscheduled/subscription/installment usage patterns and Orders models each subsequent charge with `stored_credential.payment_type`; payment-source availability remains product- and merchant-dependent
- **Subscriptions API**: structured lifecycle (create product → plan → subscribe → charge automatically); up to 3 billing cycles per plan; 4 pricing models (fixed, quantity, volume, tiered); dashboard or REST API

See [[paypal-subscriptions]] and [[paypal-vault]].

## PayPal Payouts

Mass disbursement product for sending money to multiple recipients. Two tiers:

- **Standard** offers API, Large Batch SFTP and Payouts Web options after approval. The [[paypal-payouts-standard|November 2025 guide]] describes 96 countries and 24 currencies. Check [[paypal-payouts|country permissions]] separately for sending and receiving.
- **Advanced (Hyperwallet)**: 240+ countries, 50+ currencies, enterprise onboarding, additional rails (prepaid card, check, cash)

Key constraints: max 15,000 items per API call; $20,000 individual payout limit; funded from PayPal balance; Venmo US+USD only. Cancel only works on UNCLAIMED items (30-day auto-return). API rate limit: 400 POST/minute.

See [[paypal-payouts]] and [[source-paypal-payouts-overview]].

## Disputes

For [[paypal-klarna|Klarna via PayPal]], Klarna or the payment processor decides the dispute. The merchant has 5 calendar days for unauthorized claims and 10 for other disputes. The general PayPal lifecycle below has a different scope. See [[source-paypal-portal-klarna-handle-disputes|Klarna evidence requirements]].

Two resolution paths for buyer-initiated transaction challenges:

- **Resolution Center**: no-code web UI; 9 manual actions (view, message, offer, escalate, accept, evidence, appeal, etc.)
- **Disputes API**: programmatic; base path `/v1/customer/disputes`; the exact 1.11 contract contains 15 operations including list/get/patch and 12 response actions; HATEOAS-driven

Lifecycle: INQUIRY (20 days) → CHARGEBACK → PRE_ARBITRATION → ARBITRATION → RESOLVED. Key window: buyer has 180 days to file; PayPal adjudicates within 10 days of escalation. Pre-chargeback alert: 20-hour window to refund and avoid fees.

> [!warning] `CHARGEBACK` stage ≠ card chargeback — it's PayPal's internal label for an escalated claim. Check `dispute_channel` (INTERNAL vs EXTERNAL).

See [[disputes]] and [[source-paypal-disputes-api]].

## Reports & Analytics

Business data access across two tracks:

- **No-code**: Dashboard Downloads (CSV/PDF/TAB/IIF/QIF), Scheduled Reports via SFTP (Transaction Detail Report available by 12 PM daily), Basic Analytics
- **Pro-code**: Transaction Search API (`GET /v1/reporting/transactions`, 3-hour latency, 3-year history), Reporting APIs (DAILY/WEEKLY/MONTHLY schedules), Webhooks

**Activity Download Report**: 87 fields, 7-year retention, 12-month max per request, 50k row limit per CSV/TAB file (ZIP for larger).

See [[payment-reconciliation-reporting]] and [[source-paypal-reports-analytics]].

## Agentic Commerce

AI-powered shopping infrastructure enabling conversational purchasing. Access is gated (requires PayPal AI team approval).

- **Store Sync**: opens store to AI shopping assistants — product catalog integration + cart/order operations; partners: Wix, Cymbio, BigCommerce, Feedonomics, Shopware
- **Agent Ready**: accept payments via AI assistants (e.g. ChatGPT bots) using existing PayPal tools; PayPal handles cross-platform security and compatibility

See [[agentic-commerce]] and [[source-paypal-agentic-commerce]].

## App Switch (Mobile)

PayPal supports deep-linking into the native PayPal app on mobile ("App Switch"). Configuration:

- **Client**: `appSwitchWhenAvailable: true` in Buttons config; call `buttons.resume()` if `buttons.hasReturned()`
- **Server**: `appSwitchPreference.launchPaypalApp: true` + matching `returnUrl`/`cancelUrl` in `experienceContext`

## Error Handling Patterns

- `INSTRUMENT_DECLINED` (funding failure) → call `actions.restart()` to let buyer pick another payment method
- `onError` callback → catch-all; redirect to error page
- `onCancel` callback → buyer cancelled; return to cart

## Refunds

Via `PaymentsController.refundCapturedPayment({ captureId })` — server-side only, using `@paypal/paypal-server-sdk`.

## Sources

### Limited-release payment methods · January 1, 2027

- [[source-paypal-portal-klarna-overview]] — Klarna through PayPal covers deferred payment choices, merchant eligibility, capture and the refund window.
- [[source-paypal-portal-klarna-supported-countries-payment-options]] — Klarna merchant locations, buyer options and transaction limits are separate checks.
- [[source-paypal-portal-klarna-legal-privacy-requirements]] — Klarna disclosures cover checkout data and both order and shipping emails.
- [[source-paypal-portal-klarna-set-up]] — Klarna setup covers Expanded Checkout, dashboard activation and Partner Referrals v2.
- [[source-paypal-portal-klarna-create-order]] — Klarna order creation combines the choice of authorization timing with the timing of payment-source submission.
- [[source-paypal-portal-klarna-create-order-auto-authorization]] — Klarna automatic authorization on approval still needs a separate capture by authorization ID.
- [[source-paypal-portal-klarna-create-order-manual-authorization]] — Klarna manual authorization separates buyer approval, the authorize call and capture.
- [[source-paypal-portal-klarna-redirect-buyer]] — Klarna buyer redirects distinguish approval, cancellation and the next authorization step.
- [[source-paypal-portal-klarna-authorize-payment]] — Klarna manual authorization returns an order ID and a distinct authorization for capture.
- [[source-paypal-portal-klarna-capture-payment]] — Klarna capture supports partial shipments within the authorization amount and a 28-day window.
- [[source-paypal-portal-klarna-track-payment-status]] — Klarna payment reconciliation uses verified capture webhooks and a fallback order lookup.
- [[source-paypal-portal-klarna-handle-errors]] — Klarna errors distinguish order declines, capture denials and approval reversals.
- [[source-paypal-portal-klarna-reauthorize-order]] — Klarna renewal resets the default 28-day clock and issues a fresh authorization ID.
- [[source-paypal-portal-klarna-manage-refunds]] — Klarna full and partial refunds use the capture ID and a per-capture ceiling.
- [[source-paypal-portal-klarna-handle-disputes]] — Klarna disputes have five- or ten-calendar-day response periods depending on the claim.
- [[source-paypal-portal-afterpay]] — Afterpay covers UK and US installment payments, automatic capture and a 120-day refund window.
- [[source-paypal-portal-afterpay-orders-api]] — Afterpay Orders v2 requires an invoice ID, automatic capture settings and verified, deduplicated webhooks.
- [[source-paypal-portal-afterpay-js-sdk]] — Afterpay SDK v6 hosts the name field, opens a popup and leaves capture to PayPal.
- [[source-paypal-portal-zip-overview]] — Zip through PayPal covers US and Australian buyers, capture on approval and T+3 settlement.
- [[source-paypal-portal-zip-supported-countries-payment-options]] — Zip product tables distinguish US transaction limits from Australian credit limits and category restrictions.
- [[source-paypal-portal-zip-set-up]] — Zip activation covers merchant eligibility, sandbox and live webhooks and Partner Referrals v2.
- [[source-paypal-portal-zip-create-order]] — Zip order creation requires a phone number, invoice ID and explicit capture-on-approval setting.
- [[source-paypal-portal-zip-redirect-buyer]] — Zip buyer sessions expire after 10 minutes in the US and 168 hours in Australia.
- [[source-paypal-portal-zip-track-payment-status]] — Zip reconciliation distinguishes order completion, capture success and capture denial.
- [[source-paypal-portal-zip-handle-errors]] — Zip errors separate capture denial from order decline and session expiry.
- [[source-paypal-portal-zip-error-codes]] — Zip cancellation codes identify missing fields, seller setup, amount limits and session timeout.
- [[source-paypal-portal-zip-manage-refunds]] — Zip supports full and multiple partial refunds without a stated time limit and confirms each by webhook.

### Developer portal updates from December 26, 2026 (P04)

- [[source-paypal-portal-agent-ready-universal-commerce-protocol-with-paypal]] - 2026-12-26 · Google Pay UCP checkout in Google AI Mode (Gemini) through PayPal Orders v2 for direct, connected or embedded merchants with Google Pay enabled and Google UCP registration complete — Base64-encode the original ECv2 string for PayPal to decrypt, then capture immediately or authorize for later capture
- [[source-paypal-portal-api-rest-integration]] - 2026-12-26 · PayPal server-side REST integration guide for agent-initiated Commerce Cart and buyer-initiated Orders v2 checkout, with Orders v1 migration to Orders v2 and deprecated Payments v1 migration to both Orders v2 and Payments v2
- [[source-paypal-portal-api-rest-integration-commerce-cart-api]] - 2026-12-26 · PayPal Commerce Cart REST API guide for agent-initiated server-to-server checkout, covering five cart states and conditional customer approval, with access limited to approved scopes and supported regions
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-integrate]] - 2026-12-26 · PayPal Commerce Cart REST v1 integration for enabled partners in supported regions with seller-specific multi-item support, explicit wallet or guest card funding for `CREATED` carts and optional payment method omission for `APPROVED` wallet carts
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-quick-start]] - 2026-12-26 · Commerce Cart API REST v1 sandbox quick start for partners with API access and a connected seller storefront in supported regions, including when to verify `APPROVED` before `/complete` and how to confirm payment
- [[source-paypal-portal-api-rest-integration-commerce-cart-api-reference]] - 2026-12-26 · PayPal Commerce Cart API v1 reference for supported regions covering wallet and vaulted-card guest checkout, payment source requirements by cart status, full item replacement and separate vault outcomes. Select shipping through `/update` and use the specific pickup types in place of deprecated `PICKUP`
- [[source-paypal-portal-api-rest-integration-orders-api-v1-v2-migration]] - 2026-12-26 · PayPal Orders REST API v1 to v2 migration guide covering intent-based capture or authorization, cancellation redesign, verified webhooks replacing IPN and PayPal Complete Payments Platform approval for platform fees and disbursement mode
- [[source-paypal-portal-api-rest-integration-payments-api-v1-v2-migration]] - 2026-12-26 · Server-side migration from deprecated PayPal Payments v1 to Orders v2 and Payments v2, including Transaction Search for List Payments and mandatory Account Manager enablement for limited-release AS2 order intent
- [[source-paypal-portal-guides-low-code-buy-button]] - 2026-12-26 · Low-code PayPal Buy Button for Business accounts with JavaScript SDK v5 stacked buttons or a script-free HTML button, customer payment methods subject to country and eligibility, unique button IDs and one currency per page
- [[source-paypal-portal-guides-nextjs-checkout]] - 2026-12-26 · One-time PayPal Checkout guide for Next.js 16 App Router and JavaScript SDK v6 using Server Actions to create orders and capture after buyer approval, with an API route needed for Pages Router
- [[source-paypal-portal-guides-node-express]] - 2026-12-26 · PayPal Checkout one-time Sandbox guide for Node.js and Express with JavaScript SDK v6 and the PayPal Server SDK, covering server-side pricing, capture after buyer approval and safeguards before production
- [[source-paypal-portal-guides-node-hono]] - 2026-12-26 · One-time PayPal Checkout Sandbox guide for Node.js and Hono with JavaScript SDK v6, server-side pricing and capture after buyer approval, with conflicting demo currency and Pay Later setup guidance
- [[source-paypal-portal-sdk-js-save-with-purchase-cards]] - 2026-12-26 · JavaScript SDK v6 Card Fields guide to opt-in card saving with a one-time Orders v2 purchase in listed markets, requiring an existing card integration, PayPal approval for advanced card processing and a `VAULT.PAYMENT-TOKEN.CREATED` subscription to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-sdk-js-save-with-purchase-paypal]] - 2026-12-26 · JavaScript SDK v6 guide to saving a PayPal Wallet with a one-time purchase, enabling Save payment methods and checking server-side capture success before retrieving the Orders v2 vault token
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-apple-pay]] - 2026-12-26 · Apple Pay save-with-purchase guide for JavaScript SDK v5 and Orders v2 covering merchant-initiated recurring charges, live eligibility review, the required `VAULT.PAYMENT-TOKEN.CREATED` subscription for `APPROVED` vault status and conflicting returning-buyer checkout guidance
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-venmo]] - 2026-12-26 · JavaScript SDK v5 guide to saving Venmo during US checkout, with merchant eligibility review, live testing and a required `VAULT.PAYMENT-TOKEN.CREATED` subscription to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-v4-v6]] - 2026-12-26 · PayPal checkout.js migration from deprecated JavaScript SDK v4 to Web SDK v6, with eligibility checks before rendering and a required server migration to Orders v2 for Payments v1 callback users
- [[source-paypal-portal-v5-expanded-integrate]] - 2026-12-26 · Expanded Checkout CardFields troubleshooting for existing JavaScript SDK v5 HTML and React integrations, including payment eligibility and server-side Orders v2 capture. Use v6 for new integrations and separate guidance for HostedFields
- [[source-paypal-portal-sdk-android-add-payment-methods-card]] - 2026-12-26 · Android Mobile SDK v3 Advanced Credit and Debit Card checkout and card saving with or without purchase, with app-managed 3D Secure, server-side order capture and PayPal account team enablement for production ACDC
- [[source-paypal-portal-sdk-android-add-payment-methods-payment-buttons]] - 2026-12-26 · Android Mobile SDK v3 guide to adding and customizing PayPal, Pay Later, and PayPal Credit buttons, with English-only module strings and a developer-supplied content description for `PayLaterButton`
- [[source-paypal-portal-sdk-android-add-payment-methods-paypal-checkout]] - 2026-12-26 · Android Mobile SDK v3 PayPal Checkout guide covering server-side capture after approval, US merchant and buyer eligibility for App Switch with production enablement through PayPal, and Pay Later and PayPal Credit for one-time checkout and saving with purchase only
- [[source-paypal-portal-sdk-android-install-and-setup]] - 2026-12-26 · Android Mobile SDK v3 installation and `CoreConfig` setup for PayPal Checkout and Card (ACDC), with at least one nonblank return or fallback URL required for App Switch and no App Link required for cards
- [[source-paypal-portal-sdk-android-overview]] - 2026-12-26 · PayPal Mobile SDK v3.0.0 for Android overview covering required PayPal sessions before checkout or vaulting, the card exception and server-side Orders v2 capture after buyer approval
- [[source-paypal-portal-sdk-android-troubleshooting]] - 2026-12-26 · PayPal Mobile SDK v3.0.0 for Android troubleshooting guide covering checkout launch versus return outcomes, separate handling for `null` and `NoResult`, App Switch eligibility and card 3D Secure recovery
- [[source-paypal-portal-sdk-android-update-android]] - 2026-12-26 · PayPal Checkout migration from Android SDK v2.x to v3.0.0, requiring `merchantId`, a session before `start()` or `vault()`, and SDK-managed return URLs for session-based checkout
- [[source-paypal-portal-sdk-android-update-android-v2]] - 2026-12-26 · PayPal Android SDK v1-to-v2 migration guide for card and PayPal web checkout and vaulting, with explicit 3D Secure and redirect handling and required migration from discontinued Native Payments to web checkout for affected apps
- [[source-paypal-portal-sdk-ios-add-payment-methods-card]] - 2026-12-26 · PayPal Mobile SDK v3 for iOS Advanced Credit and Debit Card payments and optional vaulting, with merchant-built input validation, SDK-managed 3D Secure, server-side Orders v2 capture and PayPal account team enablement for production
- [[source-paypal-portal-sdk-ios-add-payment-methods-payment-buttons]] - 2026-12-26 · PayPal Mobile SDK v3.0.0 for iOS guide to PayPal, Pay Later and PayPal Credit buttons, rendering without an order or session and starting checkout on tap in SwiftUI or UIKit, without establishing financing eligibility
- [[source-paypal-portal-sdk-ios-add-payment-methods-paypal-checkout]] - 2026-12-26 · iOS Mobile SDK v3 PayPal Checkout guide covering US App Switch eligibility, browser fallback, server capture and vaulting, with Pay Later and PayPal Credit limited to one-time checkout and saving with purchase for eligible buyers
- [[source-paypal-portal-sdk-ios-install-and-setup]] - 2026-12-26 · PayPal Mobile SDK v3 for iOS setup, including the recommended PayPal Checkout fallback when Universal Links fail and the Card (ACDC) exemption from Associated Domains and custom-scheme registration
- [[source-paypal-portal-sdk-ios-overview]] - 2026-12-26 · PayPal Mobile SDK v3 for iOS checkout and vaulting — start a PayPal session first, skip it for cards, and capture approved orders on the server through Orders v2
- [[source-paypal-portal-sdk-ios-troubleshooting]] - 2026-12-26 · PayPal Mobile SDK v3.0.0 for iOS troubleshooting covers PayPal checkout and vault session setup, app-switch eligibility and return handling, cancellation checks, and weaker Card 3D Secure URL validation for `vault()` than for `approveOrder()`
- [[source-paypal-portal-sdk-ios-update-ios]] - 2026-12-26 · PayPal iOS SDK v2 to v3.0.0 migration guide covering the required merchant ID, session creation before PayPal Checkout starts and mandatory Universal Links for App Switch with an optional fallback scheme
- [[source-paypal-portal-sdk-ios-update-ios-v2]] - 2026-12-26 · PayPal iOS SDK v1 to v2.0.0 GA migration guide for card payments and PayPal web checkout, covering country availability checks, the web checkout method rename, cancellation errors and when to avoid async/await
- [[source-paypal-portal-v5-pay-later-magento-2-paypal-gb]] - 2026-12-26 · UK Pay Later Messaging for Magento 2.4.3 or later with PayPal Express Checkout, covering GBP one-time payments, vaulted payment and billing agreement exclusions, the US-only Pay Later button and UK financial promotion restrictions
- [[source-paypal-portal-v5-pay-later-magento-2-paypal-fr]] - 2026-12-26 · Magento PayPal Express Checkout in France · Pay Later Messaging for merchants meeting French eligibility criteria on Magento 2.4.3 or higher, enabled for new merchants and requiring manual activation for existing merchants
- [[source-paypal-portal-payment-links-buttons-cross-sells]] - 2026-12-26 · Payment Links and Buttons v1 REST API guide to cross-sells for up to five active links from the same seller in the same currency, requiring LINK mode on both sides and warning that omitting cross_sells on PUT clears the set
- [[source-paypal-portal-payment-links-buttons-stacked-buttons]] - 2026-12-26 · PayPal Payment Links and Buttons v1 REST API guide to stacked buttons in `BUTTON` mode, HTML and React embeds, and label clearing on full replacement, with conflicting links-only guidance and no production availability established by the sandbox examples
- [[source-paypal-portal-payment-links-buttons-webhooks]] - 2026-12-26 · Payment Links and Buttons v1 webhook guide for sellers and partners, excluding dashboard-created and pre-release resources, with capture polling to confirm completion after a hold is released
- [[source-paypal-portal-subscriptions-choose-solution]] - 2026-12-26 · PayPal Subscriptions comparison of manual, no-code Business dashboard management and REST API automation requiring backend development and OAuth 2.0 authentication
- [[source-paypal-portal-subscriptions-dashboard-add-subscriptions]] - 2026-12-26 · PayPal Subscriptions dashboard guide for embedding a customized button, testing checkout with a sandbox buyer account and verifying active subscription status in the merchant’s PayPal account
- [[source-paypal-portal-subscriptions-dashboard-customize-subscription-button]] - 2026-12-26 · PayPal Subscriptions dashboard guide for merchants with a PayPal business account to turn on a plan, customize its checkout button and copy the code
- [[source-paypal-portal-subscriptions-dashboard-use-dashboard]] - 2026-12-26 · PayPal Subscriptions no-code dashboard guide for business owners and account admins with a PayPal Business account to save a draft or publish a plan for subscriber signup
- [[source-paypal-portal-subscriptions-integrate-v5]] - 2026-12-26 · PayPal Subscriptions JavaScript SDK v5 guide for maintaining or troubleshooting existing integrations only, with v6 recommended for new integrations
- [[source-paypal-portal-subscriptions-integrate-v6]] - 2026-12-26 · PayPal Subscriptions JavaScript SDK v6 integration guide covering recurring-payment eligibility before button display, `paypal-subscriptions` in place of deprecated `paypal-billing-agreements`, server-side creation and `ACTIVE` verification before fulfillment
- [[source-paypal-portal-api-payouts]] - 2026-12-26 · PayPal Payouts API v1 guide for creating and tracking batches, checking individual outcomes and retrying server errors with the same `sender_batch_id` within 30 days, with conflicting recipient type guidance for US-only Venmo payouts
- [[source-paypal-portal-api-payouts-customize]] - 2026-12-26 · PayPal Payouts API customization guide covering supported-currency conversion with fees, REST v1 batch detail filters, 30-day duplicate batch rejection and reuse of the original `sender_batch_id` and `PayPal-Request-Id` on HTTP `5xx` retries
- [[source-paypal-portal-api-payouts-test-go-live]] - 2026-12-26 · PayPal Payouts API v1 sandbox simulations and live deployment, including case-sensitive test values, item failures within successful batches and GET requests to investigate payout failures after receiving a webhook
- [[source-paypal-portal-payouts-use-payouts-cancel-reverse-payouts]] - 2026-12-26 · PayPal Payouts cancellation through the Business dashboard or v1 API for `UNCLAIMED` items only, with cancellation and reissue for incorrect recipient details because PayPal cannot reverse payments sent to the wrong email address or phone number
- [[source-paypal-portal-payouts-use-payouts-customize-customize-web-ui]] - 2026-12-26 · PayPal Payouts Web UI guide to uploading one file per supported payout currency and enabling Business account approvals that prevent creators from approving their own payouts
- [[source-paypal-portal-payouts-use-payouts-overview]] - 2026-12-26 · PayPal Payouts overview covering sender access, sandbox testing during review, balance and fee requirements, and recipient claims through PayPal or Venmo, with Venmo limited to US payouts in USD and mobile-only notifications requiring a US mobile number
- [[source-paypal-portal-payouts-use-payouts-plan-your-integration]] - 2026-12-26 · PayPal Payouts integration guide comparing manual Web UI uploads, large-batch SFTP transfers to DropZone and REST API automation by payout volume and technical needs, with PayPal and Venmo payout methods
- [[source-paypal-portal-payouts-use-payouts-send-money-use-large-batch-file-transfer]] - 2026-12-26 · PayPal Payouts large-batch DropZone SFTP guide for funded Business accounts covering sandbox and live uploads, conflicting PayPal and Venmo file validation rules, deprecated Venmo Holler URL, acknowledgment and payment status reports
- [[source-paypal-portal-payouts-use-payouts-send-money-use-web-ui]] - 2026-12-26 · PayPal Payouts Web UI guide for funded Business accounts covering single-currency CSV uploads of up to 5,000 payments, Venmo identifier and note rules, the deprecated Holler URL and required approval when a payout approval flow is configured
- [[source-paypal-portal-payouts-use-payouts-set-up]] - 2026-12-26 · PayPal Payouts setup for Web UI uploads, DropZone SFTP and API sandbox testing, with Business account verification, a separate live activation request and balance funding
- [[source-paypal-portal-payouts-use-payouts-venmo]] - 2026-12-26 · US-only Venmo payouts in USD through the Payouts API, Payouts Web and DropZone, with channel-specific recipient identifiers and a PayPal default for blank Web wallet cells
- [[source-paypal-portal-payouts-use-payouts-view-transactions]] - 2026-12-26 · PayPal Payouts reports and transaction logs for Business accounts, including large-batch SFTP stage reports and the settlements and transaction details reports that require PayPal enablement and exclude declined payments
- [[source-paypal-portal-platforms-checkout-apm-reference-lifecycle]] - 2026-12-26 · Platforms APM payment lifecycle for JavaScript SDK and Orders API-only checkout, with automatic or manual capture, three-hour reversal of uncaptured approved orders and fulfillment only after Capture `COMPLETED`
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo]] - 2026-12-26 · Venmo for purchase later with JavaScript SDK v5 · US only, approved business accounts and onboarded platform sellers, server-side token exchange after payer consent without a purchase, required risk data for later charges
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-js-sdk-venmo-v6]] - 2026-12-26 · JavaScript SDK v6 guide for platforms saving US Venmo accounts in a seller’s vault without a purchase, with seller onboarding and PayPal vetting for live use, a client-token-only optional eligibility check and no sandbox support for subsequent purchases
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later-payment-tokens-api-venmo]] - 2026-12-26 · US-only Venmo saving without a purchase through Payment Method Tokens v3 and later charges through Orders v2, with live vault approval, required risk data and live-only testing of subsequent purchases
- [[source-paypal-portal-platforms-checkout-standard-customize-card-form-submit-button]] - 2026-12-26 · PayPal Checkout JavaScript SDK v5 custom credit and debit card submit button worldwide, excluding Advanced Credit and Debit Card Payments, with required form expansion and separate approval and server capture checks
- [[source-paypal-portal-platforms-overview]] - 2026-12-26 · PayPal Complete Payments platform overview comparing PayPal Checkout and Expanded Checkout, with approval required to go live, no platform fees for first-party integrations and PayPal enablement required for partner fee refunds

### Developer portal updates from December 26, 2026 (P03)

- [[source-paypal-portal-blik]] - 2026-12-26 · BLIK overview for Orders v2 and JavaScript SDK checkout in PLN for payers in Poland, with advance onboarding in 33 seller countries, automatic capture on approval, fulfillment after webhook confirmation of capture and refunds within 13 months of capture
- [[source-paypal-portal-blik-js-sdk]] - 2026-12-26 · BLIK JavaScript SDK v6 guide for pre-onboarded sellers accepting one-time PLN payments from payers in Poland, with automatic capture on approval and fulfillment after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-blik-orders-api]] - 2026-12-26 · BLIK Orders v2 server integration for PLN payments by payers in Poland, with upfront seller onboarding, automatic PayPal capture on approval and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-alfamart]] - 2026-12-26 · Alfamart cash voucher overview for Indonesian buyers and sellers in Australia, Canada, Mexico or the United States, covering Orders v2 and JavaScript SDK options, IDR payments without refunds and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-alfamart-js-sdk]] - 2026-12-26 · Alfamart JavaScript SDK v6 guide for PayPal’s button with seller approval and eligibility checks by seller account, buyer country and currency. Partners must have sellers complete onboarding before accepting payments. When `processing_instruction` is set to `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` in Orders v2, PayPal completes the order on buyer approval. Skip manual capture in this flow and fulfill only after confirmed capture success
- [[source-paypal-portal-alfamart-orders-v2-api]] - 2026-12-26 · Alfamart Orders v2 guide for onboarded sellers offering IDR cash payments to buyers in Indonesia through merchant-built checkout, with automatic capture and fulfillment after verified capture success
- [[source-paypal-portal-bizum]] - 2026-12-26 · Bizum overview for Orders v2 and the JavaScript SDK covering EUR payments by payers in Spain to pre-onboarded sellers in 29 countries, automatic capture on payer approval and authoritative webhook confirmation
- [[source-paypal-portal-bizum-js-sdk]] - 2026-12-26 · Bizum JavaScript SDK v6 guide for onboarded sellers accepting EUR payments from eligible payers in Spain, with pre-render eligibility checks, automatic PayPal capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED` webhooks
- [[source-paypal-portal-bizum-orders-api]] - 2026-12-26 · Bizum Orders v2 server guide for EUR payments by payers in Spain, requiring prior account manager contact and seller onboarding, with automatic PayPal capture on approval and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku]] - 2026-12-26 · DOKU Orders v2 and JavaScript SDK overview for listed seller countries and Indonesian buyers, covering IDR push payments, no refunds, automatic PayPal capture and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku-js-sdk]] - 2026-12-26 · DOKU JavaScript SDK v6 and Orders v2 one-time checkout guide for approved sellers, with seller, buyer country and currency checks before rendering, automatic PayPal capture on approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-doku-orders-v2-api]] - 2026-12-26 · DOKU Orders v2 API guide for custom checkout with Indonesian buyers and IDR presentment and processing, seller onboarding before payment for partners, automatic PayPal capture on approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-dragonpay]] - 2026-12-26 · Dragonpay overview for Orders v2 and the JavaScript SDK (version unspecified) covering Philippine buyers, eligible sellers outside the Philippines, PHP payments without refunds and fulfillment on `PAYMENT.CAPTURE.COMPLETED` even if the buyer never returns
- [[source-paypal-portal-dragonpay-js-sdk]] - 2026-12-26 · Dragonpay JavaScript SDK v6 and Orders v2 guide for eligible sellers and Philippine buyers paying in PHP, with automatic order completion on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-dragonpay-orders-v2-api]] - 2026-12-26 · Dragonpay Orders v2 custom checkout guide for buyers in the Philippines with PHP presentment and processing, enablement approval, partners onboarding their sellers before those sellers accept payments, automatic capture on approval and fulfillment after verified capture success
- [[source-paypal-portal-estonia-banks]] - 2026-12-26 · Estonia Banks overview for Orders v2 and JavaScript SDK integrations, covering eligible seller countries, EUR push transfers from buyers in Estonia, automatic capture and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`, with no refunds, disputes or vaulting
- [[source-paypal-portal-estonia-banks-js-sdk]] - 2026-12-26 · Estonia Banks one-time payments with JavaScript SDK v6 and Orders v2 for pre-onboarded sellers, with eligibility checks before rendering, automatic completion on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-estonia-banks-orders-v2-api]] - 2026-12-26 · Estonia Banks Orders v2 server integration for sellers onboarded in advance and buyers in Estonia, with EUR presentment and processing, automatic capture on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-fiuu-cash]] - 2026-12-26 · Fiuu Cash overview for Orders v2 and JavaScript SDK checkout with Malaysian buyers and Australian, Canadian, Mexican or US sellers, MYR cash payments, automatic capture on approval, webhook-confirmed fulfillment and no refunds
- [[source-paypal-portal-fiuu-cash-js-sdk]] - 2026-12-26 · Fiuu Cash JavaScript SDK v6 and Orders v2 guide for eligible sellers accepting MYR payments from buyers in Malaysia, with automatic order completion on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-fiuu-cash-orders-v2-api]] - 2026-12-26 · Fiuu Cash Orders v2 custom checkout for sellers approved to accept Fiuu Cash from buyers in Malaysia, with MYR presentment and processing, automatic PayPal capture and fulfillment on verified capture success even if the buyer closes checkout
- [[source-paypal-portal-floa]] - 2026-12-26 · Floa pay later overview for Orders v2 API and JavaScript SDK, covering EUR capture-only ecommerce in seven payer and 33 seller countries, automatic capture on payer approval, fulfillment after webhook confirmation of payment and no refunds or vaulting
- [[source-paypal-portal-floa-js-sdk]] - 2026-12-26 · Floa JavaScript SDK v6 guide for eligible seller accounts and payers located in one of seven supported European countries, with EUR orders, automatic PayPal capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-floa-orders-api]] - 2026-12-26 · Floa server-side Orders v2 guide for approved sellers accepting EUR from payers in Belgium, France, Germany, Italy, the Netherlands, Portugal or Spain, with automatic PayPal capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-gopay]] - 2026-12-26 · GoPay wallet overview for eligible sellers accepting IDR from Indonesian payers through Orders v2 or the JavaScript SDK, with automatic PayPal capture, asynchronous webhook confirmation and no vaulting or subscriptions
- [[source-paypal-portal-gopay-js-sdk]] - 2026-12-26 · GoPay JavaScript SDK v6 guide for onboarded sellers accepting one-time IDR payments from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-gopay-orders-v2-api]] - 2026-12-26 · GoPay Orders v2 API guide for pre-onboarded sellers accepting IDR from payers in Indonesia, with automatic capture after approval, verified completion webhooks and fallback capture checks for missed or delayed events
- [[source-paypal-portal-indomaret]] - 2026-12-26 · Indomaret cash payments overview for Orders v2 API and JavaScript SDK, covering Indonesian payers, AU/CA/MX/US sellers, IDR payments with USD settlement, webhook confirmation of PayPal capture and no refunds through PayPal
- [[source-paypal-portal-indomaret-js-sdk]] - 2026-12-26 · Indomaret JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting IDR from payers in Indonesia, with automatic capture on in-store payment and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-indomaret-orders-v2-api]] - 2026-12-26 · Indomaret Orders v2 server checkout without the JavaScript SDK for approved sellers accepting IDR cash payments from payers in Indonesia, with automatic capture, verified completion before fulfillment and no refunds
- [[source-paypal-portal-indonesia-banks]] - 2026-12-26 · Indonesia Banks overview for Orders v2 and the JavaScript SDK covering IDR push payments by Indonesian payers to sellers in listed countries, automatic capture, authoritative asynchronous webhooks and no PayPal refunds or disputes
- [[source-paypal-portal-indonesia-banks-js-sdk]] - 2026-12-26 · Indonesia Banks JavaScript SDK v6 and Orders v2 guide for approved sellers accepting IDR from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-indonesia-banks-orders-v2-api]] - 2026-12-26 · Indonesia Banks Orders v2 server integration without the JavaScript SDK for IDR payments by payers in Indonesia, with prior seller onboarding, automatic capture and capture verification before fulfillment
- [[source-paypal-portal-jenius-pay]] - 2026-12-26 · Jenius Pay overview for Indonesian buyers and listed seller countries outside Indonesia, covering IDR push payments, Orders v2 redirects, automatic capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no refunds
- [[source-paypal-portal-jenius-pay-js-sdk]] - 2026-12-26 · Jenius Pay JavaScript SDK v6 and Orders v2 guide for onboarded sellers, with buyer country and currency eligibility checks, automatic order completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-jenius-pay-orders-v2-api]] - 2026-12-26 · Jenius Pay Orders v2 custom checkout for pre-onboarded sellers and buyers in Indonesia paying in IDR, with automatic capture on approval and fulfillment based on confirmed capture, not order status alone
- [[source-paypal-portal-kredivo]] - 2026-12-26 · Kredivo buy now, pay later overview for Orders v2 API and JavaScript SDK integrations, covering eligible seller countries, capture-only IDR payments for Indonesian payers, automatic PayPal capture on approval, webhook confirmation and no refunds through PayPal
- [[source-paypal-portal-kredivo-js-sdk]] - 2026-12-26 · Kredivo JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting IDR from payers in Indonesia, with automatic PayPal capture and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-kredivo-orders-v2-api]] - 2026-12-26 · Kredivo Orders v2 server integration for onboarded sellers accepting IDR from payers in Indonesia, with automatic capture after approval, verified capture completion before fulfillment and no refunds
- [[source-paypal-portal-latvia-banks]] - 2026-12-26 · Latvia Banks overview and Orders v2 and JavaScript SDK integration options for eligible sellers accepting EUR bank transfers from buyers in Latvia, with no refunds, disputes or vaulting and fulfillment only after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-latvia-banks-js-sdk]] - 2026-12-26 · Latvia Banks JavaScript SDK v6 and Orders v2 guide for one-time pop-up payments, with seller, buyer country and currency eligibility checks, automatic order completion on approval and fulfillment only after confirmed capture
- [[source-paypal-portal-latvia-banks-orders-v2-api]] - 2026-12-26 · Latvia Banks Orders v2 guide for merchant-built checkouts serving buyers in Latvia in EUR, covering seller enablement, automatic capture and how to verify capture status and amount when webhooks are late or missing
- [[source-paypal-portal-linkaja]] - 2026-12-26 · LinkAja payment overview for Indonesian buyers and sellers in listed countries, covering IDR wallet redirects, Orders v2 and JavaScript SDK options, automatic capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no seller-initiated refunds
- [[source-paypal-portal-linkaja-js-sdk]] - 2026-12-26 · LinkAja JavaScript SDK v6 one-time checkout guide covering enablement approval, seller and buyer eligibility checks, automatic Orders v2 completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED` events
- [[source-paypal-portal-linkaja-orders-v2-api]] - 2026-12-26 · LinkAja Orders v2 custom checkout guide for approved sellers serving buyers in Indonesia in IDR, with automatic PayPal capture on approval and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-lithuania-banks]] - 2026-12-26 · Lithuania Banks overview for eligible ecommerce sellers accepting EUR push transfers from buyers in Lithuania via Orders v2 or the JavaScript SDK (version unspecified), with automatic PayPal capture, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and no refunds, disputes or vaulting
- [[source-paypal-portal-lithuania-banks-js-sdk]] - 2026-12-26 · Lithuania Banks JavaScript SDK v6 guide for approved, onboarded sellers covering buyer country and currency eligibility, Orders v2 automatic completion without manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-lithuania-banks-orders-v2-api]] - 2026-12-26 · Lithuania Banks Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Lithuania, with EUR presentment and processing, automatic capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-ovo]] - 2026-12-26 · OVO wallet overview for Orders v2 and the JavaScript SDK covering Indonesian payers, eligible seller countries, capture-only IDR payments, USD settlement at T+3, automatic capture with webhook confirmation and no PayPal refunds or vaulting
- [[source-paypal-portal-ovo-js-sdk]] - 2026-12-26 · OVO JavaScript SDK v6 guide for approved sellers accepting IDR from payers in Indonesia, with eligibility checks before rendering, automatic PayPal capture and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-ovo-orders-v2-api]] - 2026-12-26 · OVO Orders v2 guide for merchant-controlled checkout without the JavaScript SDK, seller enablement, IDR payments by payers in Indonesia, automatic capture on approval, verified capture confirmation before fulfillment and no refunds
- [[source-paypal-portal-oxxopay]] - 2026-12-26 · OxxoPay overview for Orders v2 API and JavaScript SDK cash vouchers for Mexican payers and pre-onboarded AU, CA, MX or US sellers, MXN 1.00–10,000.00, capture only, with a five-day default and webhook confirmation after in-store payment
- [[source-paypal-portal-oxxopay-js-sdk]] - 2026-12-26 · OxxoPay JavaScript SDK v6 and Orders v2 guide for onboarded sellers accepting payments from payers in Mexico, MXN 1.00–10,000.00, with fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-oxxopay-orders-api]] - 2026-12-26 · OxxoPay Orders v2 server guide for onboarded sellers accepting MXN 1.00–10,000.00 cash vouchers from payers in Mexico, with up to five days to pay and fulfillment only after verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-pay-upon-invoice]] - 2026-12-26 · Pay Upon Invoice with Ratepay overview for approved German B2C merchants and German buyers, with 30-day SME terms and 14-day terms requiring PayPal coordination for large enterprises from 20 November 2026
- [[source-paypal-portal-pay-upon-invoice-integrate]] - 2026-12-26 · Pay Upon Invoice with Ratepay integration guide for JavaScript SDK v5 and Orders v2 covering merchant approval, physical goods only, required FraudNet and legal notices, and capture confirmation after `PENDING_APPROVAL`
- [[source-paypal-portal-pay-upon-invoice-fraudnet]] - 2026-12-26 · Pay Upon Invoice FraudNet integration guide for merchants using JavaScript and `noscript` at checkout and passing the same session ID in the Orders v2 Create order `PAYPAL-CLIENT-METADATA-ID` header
- [[source-paypal-portal-paysafecard]] - 2026-12-26 · PaysafeCard prepaid PIN overview for Orders v2 and JavaScript SDK integrations in Australia, Canada, Mexico and the United States as seller markets, with 37 payer countries and capture-only payments requiring webhook confirmation before fulfillment
- [[source-paypal-portal-paysafecard-js-sdk]] - 2026-12-26 · PaysafeCard JavaScript SDK v6 one-time pop-up guide covering seller account and payer country eligibility before rendering, Orders v2 auto-capture on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-paysafecard-orders-api]] - 2026-12-26 · PaysafeCard Orders v2 server integration for approved sellers, eligible payer countries and supported currencies, with partners required to onboard sellers before they accept payments, automatic capture on payer approval and verified capture success required before fulfillment
- [[source-paypal-portal-paysera]] - 2026-12-26 · Paysera wallet overview for Orders v2 and JavaScript SDK covering EUR capture-only payments for Estonian, Latvian and Lithuanian payers and sellers in 33 listed countries, webhook-confirmed fulfillment and no vaulting, refunds or disputes
- [[source-paypal-portal-paysera-js-sdk]] - 2026-12-26 · Paysera JavaScript SDK v6 guide for onboarded sellers accepting EUR from payers in EE, LV or LT, with Orders v2 auto-capture, capture checks in `onApprove` and idempotent fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-paysera-orders-api]] - 2026-12-26 · Paysera Orders v2 server-side guide for pre-onboarded sellers accepting EUR from payers in EE, LV or LT, with automatic capture on approval, verified `PAYMENT.CAPTURE.COMPLETED` before fulfillment and no refunds
- [[source-paypal-portal-payu]] - 2026-12-26 · PayU bank redirect overview for Orders v2 and JavaScript SDK checkout in CZK and PLN for Czech and Polish payers, with 33 eligible seller countries, upfront onboarding, capture only and webhook-confirmed fulfillment
- [[source-paypal-portal-payu-js-sdk]] - 2026-12-26 · PayU JavaScript SDK v6 one-time checkout guide for sellers onboarded before payment and payers in Poland or Czechia using PLN or CZK, with Orders v2 automatic capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-payu-orders-api]] - 2026-12-26 · PayU Orders v2 server integration for pre-onboarded sellers and payers in Poland or Czechia using PLN or CZK, with automatic PayPal capture on approval and verified capture confirmation before fulfillment
- [[source-paypal-portal-pix-international]] - 2026-12-26 · Pix International overview for Orders v2 and the JavaScript SDK covering listed seller countries, BRL push payments from buyers in Brazil, automatic PayPal capture, fulfillment only after `PAYMENT.CAPTURE.COMPLETED` and no refunds or vaulting
- [[source-paypal-portal-pix-international-js-sdk]] - 2026-12-26 · Pix International JavaScript SDK v6 and Orders v2 one-time payment guide covering prior seller onboarding, buyer country and currency eligibility, automatic PayPal capture and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-pix-international-orders-v2-api]] - 2026-12-26 · Pix International Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Brazil, with BRL presentment and processing, automatic capture on approval and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay]] - 2026-12-26 · Scalapay overview for Orders v2 and JavaScript SDK checkout in EUR, with nine European buyer markets, separate seller eligibility and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay-js-sdk]] - 2026-12-26 · Scalapay JavaScript SDK v6 one-time popup payments with Orders v2 for onboarded sellers and eligible buyer countries and currencies, automatic completion on approval, no manual capture and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-scalapay-orders-v2-api]] - 2026-12-26 · Scalapay Orders v2 custom checkout guide for pre-onboarded sellers and buyers in nine European countries, with EUR-only payments, automatic capture on approval, no separate capture call and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-skrill]] - 2026-12-26 · Skrill payment overview for worldwide buyers and sellers in listed countries, covering Orders v2 redirects, automatic capture after buyer approval, fulfillment on `PAYMENT.CAPTURE.COMPLETED` and the JavaScript SDK option
- [[source-paypal-portal-skrill-js-sdk]] - 2026-12-26 · Skrill JavaScript SDK v6 and Orders v2 guide for approved, onboarded sellers covering buyer country and currency eligibility, automatic order completion, reading the order in `onApprove` and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-skrill-orders-v2-api]] - 2026-12-26 · Skrill Orders v2 guide for custom checkout in EUR, GBP and USD with prior seller onboarding, automatic capture on buyer approval and fulfillment on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-thailand-banks]] - 2026-12-26 · Thailand Banks overview for Orders v2 and JavaScript SDK checkout in THB for buyers in Thailand and sellers in listed countries, with automatic capture on approval, fulfillment after webhook confirmation of capture and no refunds or vaulting
- [[source-paypal-portal-thailand-banks-js-sdk]] - 2026-12-26 · Thailand Banks JavaScript SDK v6 and Orders v2 guide for one-time THB checkout with prior seller onboarding and eligibility checks, automatic completion on approval, no manual capture and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-thailand-banks-orders-v2-api]] - 2026-12-26 · Thailand Banks Orders v2 custom checkout guide for pre-onboarded sellers and buyers in Thailand, with THB presentment and processing, automatic capture on approval, no separate capture call and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-verkkopankki]] - 2026-12-26 · Verkkopankki overview for Orders v2 and the JavaScript SDK covering EUR bank redirects for Finnish payers and sellers in 33 eligible countries, automatic capture on bank approval, fulfillment after `PAYMENT.CAPTURE.COMPLETED` and refunds within 14 days of capture
- [[source-paypal-portal-verkkopankki-js-sdk]] - 2026-12-26 · Verkkopankki JavaScript SDK v6 one-time checkout guide for onboarded sellers accepting EUR from payers in Finland, with automatic PayPal capture on approval and fulfillment on verified `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-verkkopankki-orders-api]] - 2026-12-26 · Verkkopankki server-side Orders v2 guide for pre-onboarded sellers accepting EUR from payers in Finland, with automatic PayPal capture on approval and fulfillment only after a verified `PAYMENT.CAPTURE.COMPLETED` webhook
- [[source-paypal-portal-wero]] - 2026-12-26 · Wero Orders v2 and JavaScript SDK overview for EU ecommerce sellers accepting EUR payments from buyers in Belgium, France, Germany, Luxembourg and the Netherlands, with automatic capture and fulfillment after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-wero-js-sdk]] - 2026-12-26 · Wero one-time checkout with JavaScript SDK v6 and Orders v2 for approved, onboarded sellers · Check eligibility before rendering, skip manual capture on automatic completion and fulfill on `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-wero-orders-v2-api]] - 2026-12-26 · Wero Orders v2 custom checkout guide for onboarded sellers accepting EUR from buyers in Belgium, France, Germany, Luxembourg or the Netherlands, with automatic capture on approval, no separate capture call and fulfillment on `PAYMENT.CAPTURE.COMPLETED`

### Developer portal updates from December 26, 2026 (P02)

- [[source-paypal-portal-api-disputes]] - 2026-12-26 · PayPal Disputes API guide with SDKv6 and API v6 badges and `/v1` endpoints, covering seller evidence deadlines, account-qualified Accelerated Response, return acknowledgements and server-side webhook verification
- [[source-paypal-portal-api-orders-v2-track-orders-integrate]] - 2026-12-26 · Orders v2 package tracking for captured orders only, covering physical goods paid for with PayPal, one tracker per shipped package and payer notifications
- [[source-paypal-portal-api-orders-v2-track-orders-use]] - 2026-12-26 · Orders v2 guide to adding package tracking only to `COMPLETED` captures, updating trackers and canceling them permanently
- [[source-paypal-portal-api-payment-links-buttons]] - 2026-12-26 · Payment Links and Buttons v1 REST API guide for merchants with a Business account and enabled app credentials, covering reusable payment links only, no button code, full replacement and permanent deletion
- [[source-paypal-portal-api-tracking-track-orders-integrate]] - 2026-12-26 · Add Tracking API v1 for physical goods outside Orders v2, including seller protection eligibility and the 20-transaction add limit. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations
- [[source-paypal-portal-api-tracking-track-orders-use]] - 2026-12-26 · Add Tracking API v1 guide for managing transaction trackers, including partial batch failures and the five-update limit per tracker. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations
- [[source-paypal-portal-payment-links-buttons-create-buy-button]] - 2026-12-26 · PayPal Business guide to embedding and testing single or stacked buy buttons, including when a currency code change requires replacing the embed code
- [[source-paypal-portal-payment-links-buttons-customize]] - 2026-12-26 · Payment Links and Buttons UI guide covering region-dependent second-button options, conflicting stacked checkout directions and auto-return for all cart transactions or each individual Payment Link or Buy Button
- [[source-paypal-portal-payment-links-buttons-faq]] - 2026-12-26 · Payment Links and Buttons FAQ covering one-time payments only for payment links, with no subscriptions, single-use links or expiration, Live-only Venmo testing and button code replacement after product currency changes
- [[source-paypal-portal-payment-links-buttons-manage-inventory-variants-taxes]] - 2026-12-26 · Payment Links and Buttons no-code dashboard guide for Business Account merchants covering inventory, checkout fees and taxes, and up to five variations per item with images and prices limited to the first variant’s options
- [[source-paypal-portal-payment-links-buttons-share-payment-link]] - 2026-12-26 · No-code guide to sharing and testing payment links and QR codes with a PayPal business account. QR codes do not expire, but deleting the link leads to Page not found. Payment methods depend on buyer country and eligibility
- [[source-paypal-portal-payment-links-buttons-troubleshooting]] - 2026-12-26 · Payment Links and Buttons troubleshooting for Business accounts, JavaScript SDK v5 loading once per currency per page and product-specific locale overrides affecting all buyers
- [[source-paypal-portal-payment-links-buttons-use-cases]] - 2026-12-26 · Payment Links and Buttons REST API v1 use cases for merchants with a business account and the app option enabled, covering payment links only, full replacement and permanent deletion, with no button code
- [[source-paypal-portal-payouts-faqs]] - 2026-12-26 · PayPal Payouts FAQ covering sender fees, the default USD 20,000 individual payment limit, tracking, missing payments and cancellation of unclaimed payments only, with automatic expiry and return of funds after 30 days
- [[source-paypal-portal-payouts-overview]] - 2026-12-26 · Compare PayPal Payouts for a single program with self-serve onboarding and Enterprise Payouts with Hyperwallet for multiple programs through one integration and personalized onboarding
- [[source-paypal-portal-payouts-troubleshooting]] - 2026-12-26 · Payout troubleshooting for senders, including corrected email resubmission, missing notifications and the 30-day unclaimed-funds exception to reversal limits for incorrect email addresses or mobile numbers in uploaded files
- [[source-paypal-portal-subscriptions-about]] - 2026-12-26 · PayPal Subscriptions overview for recurring billing with a no-code PayPal Business dashboard button or a JavaScript SDK button that calls the Subscriptions API after buyer agreement
- [[source-paypal-portal-track-orders]] - 2026-12-26 · Package tracking for shipped physical goods paid for with PayPal after payment capture. Use Orders v2 for all new integrations and deprecated Add Tracking API v1 only for existing integrations that don’t use Orders v2
- [[source-paypal-portal-track-orders-carriers]] - 2026-12-26 · Add Tracking API v1 carrier reference for choosing country-specific or global values and handling unlisted carriers with `OTHER` and `carrier_name_other`, with a separate reference for Orders v2
- [[source-paypal-portal-track-orders-shipping-status]] - 2026-12-26 · Add Tracking API v1 shipping statuses and when to set them. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations, without shipping statuses when adding tracking
- [[source-paypal-portal-boleto-bancario]] - 2026-12-26 · Beta JavaScript SDK v5 and Orders v2 guide for Brazil-only merchants accepting capture-only Boleto vouchers in BRL up to 35,000, with voucher retrieval on approval and delivery after `PAYMENT.CAPTURE.COMPLETED`
- [[source-paypal-portal-grabpay]] - 2026-12-26 · Beta Orders v2 guide to GrabPay wallet redirects for Singapore buyers, the SGD 5,000 limit, refunds within 365 days and automatic PayPal capture after buyer approval with `ORDER_COMPLETE_ON_PAYMENT_APPROVAL`
- [[source-paypal-portal-mbway]] - 2026-12-26 · Beta Orders v2 guide for Portugal’s MB WAY wallet, online EUR purchases with automatic capture after in-app approval, merchant enablement excluding Russia, Japan and Brazil, and upfront merchant onboarding for partners
- [[source-paypal-portal-pay-later-overview]] - 2026-12-26 · Pay Later overview for eight markets covering purchase ranges, one-time payment eligibility, recurring and reference transaction exclusions, messaging integrity, cross-border approval and limited UK availability with financial promotion risks
- [[source-paypal-portal-pay-later-reference]] - 2026-12-26 · Pay Later Messages SDK web reference for fetching and styling offers, including the `INLINE` logo fallback and the `buyerCountry` restriction to merchants approved for cross-border presentment
- [[source-paypal-portal-payment-methods]] - 2026-12-26 · PayPal payment method comparison covering buyer flows, funds availability, seller eligibility and refund limits, with OxxoPay seller countries linked separately and support ended for giropay and Sofort
- [[source-paypal-portal-payment-methods-error-codes]] - 2026-12-26 · Alternative payment method cancel URL error codes and when to retry `order_completion_in_progress` after customer approval while PayPal is still capturing an `ORDER_COMPLETE_ON_PAYMENT_APPROVAL` order
- [[source-paypal-portal-przelewy24]] - 2026-12-26 · Przelewy24 bank redirects for buyers in Poland via JavaScript SDK payment fields or the Orders REST API, with capture-only orders. Merchants in Russia, Japan and Brazil are excluded. Eligible merchants need a company tax ID or VAT number, and individuals without a separately registered company are ineligible
- [[source-paypal-portal-satispay]] - 2026-12-26 · Beta Orders v2 guide to Satispay EUR wallet redirects and capture verification for 18 listed seller countries, with enablement approval, upfront partner onboarding of merchants and refunds within 90 days
- [[source-paypal-portal-v5-checkout-fx-currency-codes]] - 2026-12-26 · FXaaS Currency Exchange v2 presentment and settlement codes, in-country account limits for BRL, CNY and MYR, MGA rounding and Bulgaria’s BGN replacement with EUR despite the table’s EURO entry
- [[source-paypal-portal-v5-checkout-fx-get-started]] - 2026-12-26 · FXaaS sandbox testing and production Business account setup, including eligible base and quote currencies and when payments outside holding currencies require manual approval
- [[source-paypal-portal-v5-checkout-fx-integrate]] - 2026-12-26 · FXaaS integration guide for eligible merchants with contract-based activation covering Currency Exchange v2 rate locking, Orders v2 capture within the quote validity window and repricing after a market-event 422
- [[source-paypal-portal-v5-checkout-fx-overview]] - 2026-12-26 · FXaaS overview for merchants and partners requiring Business account approval, API-only integration with Orders v2 capture and a partner choice of immediate or delayed disbursement
- [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-attempts-declines]] - 2026-12-26 · Partner Attempts and Declines report for merchants with unbranded transactions using Orders v2 API or JavaScript SDK v5 or later, excluding legacy integrations, with daily T-1 SFTP delivery by subscription
- [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-disbursement-reconciliation-report]] - 2026-12-26 · Disbursement Reconciliation report for embedded platforms using automated settlements to match successful bank payouts to merchant transactions by Transfer ID, with March 2026 coverage limits and T+2 SFTP delivery
- [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-marketplace-case-reconciliation]] - 2026-12-26 · Marketplace Case Reconciliation CSV guide for approved partners who onboard sellers before payment, covering cases opened or closed during the reporting period and daily SFTP delivery
- [[source-paypal-portal-platforms-reports-partner-merchant-reconciliation-revenue-share-transactions]] - 2026-12-26 · Revenue Share Transactions report guide for partners with revenue share payouts enabled and SFTP access, covering reconciliation by Transfer ID in payout currency across Net TPV, Net Revenue and Buy-Sell
- [[source-paypal-portal-reports-activity-download]] - 2026-12-26 · Activity Download report guide for account-level portal exports covering up to 12 months within seven years, with ZIP splitting above 50,000 CSV or TAB records, IIF for US accounts only and QIF for USD only
- [[source-paypal-portal-reports-attempts-declines]] - 2026-12-26 · Attempts and Declines report for merchants using the Orders v2 API or JavaScript SDK v5 or later, excluding legacy integrations, with daily SFTP delivery and fraud decline details available only to subscribers to PayPal’s fraud protection tool
- [[source-paypal-portal-reports-balance]] - 2026-12-26 · Balance Reconciliation report guide for merchants matching daily activity and totaling net-billed fees with `Total Net Fees` and gross-settled fees by merchant account with `Invoiced Fees`
- [[source-paypal-portal-reports-case-report-specification]] - 2026-12-26 · Case Report (DDR) specification for merchants tracking daily dispute and claim changes, with SFTP account requirements, concurrent version testing and conflicting file limits in the structure and version 8.1 history
- [[source-paypal-portal-reports-disbursement-reconciliation]] - 2026-12-26 · Disbursement Reconciliation Report for automatic settlements, covering deposits, fees and reversals by Transfer ID and merchant account. Use the Balance report for manual withdrawals, auto sweep or daily reconciliation before payouts
- [[source-paypal-portal-reports-fees-reports]] - 2026-12-26 · Fees report for merchants using IC++ card pricing — transaction-level CSV via merchant portal or SFTP, with the monthly statement needed for complete scheme fee totals
- [[source-paypal-portal-reports-monthly-custom-statements]] - 2026-12-26 · Merchant reporting portal guide to monthly and custom statement retention, PDF transaction limits and country exceptions, early monthly PDF omissions of MIF details, CSV splitting, US seller cryptocurrency estimates and monthly Interchange++ fees
- [[source-paypal-portal-reports-overview]] - 2026-12-26 · Merchant reporting and statements guide covering dashboard downloads, subscription delivery, automated payout reconciliation and IC++ fees for gross-billed merchants using IC++ pricing
- [[source-paypal-portal-reports-reference-t-codes]] - 2026-12-26 · Transaction event code reference for reconciling PayPal reports, interpreting credits and debits relative to the subject, and distinguishing Duty Clear holds pending shipment confirmation from hold releases and post-confirmation fees
- [[source-paypal-portal-reports-reference-terminology]] - 2026-12-26 · PayPal reporting terminology for accounting records, distinct payment method and instrument lists, and individual merchant filenames with conflicting length limits. PayPal ended giropay support July 1, 2024 and Sofort support April 19, 2024
- [[source-paypal-portal-reports-transaction-detail]] - 2026-12-26 · Transaction Detail report specification for reconciling all account transactions, including processing status `R` awaiting final settlement confirmation. Users must be approved merchants. SFTP retrieval also requires an SFTP account

### Developer portal updates from December 26, 2026 (P01)

- [[source-paypal-portal-api-orders-v2-save-with-purchase-cards]] - 2026-12-26 · Orders v2 guide to saving cards during checkout with approved Expanded Checkout, PCI SAQ D for direct card data and `VAULT.PAYMENT-TOKEN.CREATED` subscription for vault IDs when vault status is `APPROVED`
- [[source-paypal-portal-api-payment-tokens-save-without-purchase-cards]] - 2026-12-26 · Server-side Payment Method Tokens v3 guide to saving cards without a purchase in listed markets and charging later through Orders v2, with options including no verification and conditional 3D Secure payer action. Merchants need an existing Advanced Credit and Debit Card Payments integration, PayPal approval of their business account for that service and SAQ D PCI compliance
- [[source-paypal-portal-api-save-with-purchase-save-payment-methods]] - 2026-12-26 · Payment Method Tokens v3 guide to saving cards and PayPal Wallets without a purchase for later Orders v2 payments, covering sandbox and production vaulting, PayPal consent, card authentication and required risk data for customer-initiated PayPal and Venmo token payments
- [[source-paypal-portal-expanded-best-practices]] - 2026-12-26 · Expanded Checkout card authorization and stored credentials, including the MIT exception to general CVV guidance, the 24-hour idempotency limit and production webhook fulfillment
- [[source-paypal-portal-sdk-android-save-without-purchase-cards]] - 2026-12-26 · Android SDK guide to saving cards without purchase for approved Advanced Card Payments merchants with Vault enabled, including server-side token exchange and an unversioned listener example with no confirmed v3 compatibility
- [[source-paypal-portal-sdk-android-save-without-purchase-paypal]] - 2026-12-26 · Android SDK guide (version unspecified) for saving PayPal Wallets without purchase, with live vetting, required server-side token exchange and RDA for customer-initiated token payments
- [[source-paypal-portal-sdk-js-reference]] - 2026-12-26 · PayPal JavaScript SDK v6 reference for web checkout eligibility and payment sessions, including `advanced_cards` for inline fields and `auto` as the only documented guest card presentation mode
- [[source-paypal-portal-sdk-js-save-with-purchase-venmo]] - 2026-12-26 · JavaScript SDK v6 guide for saving US buyers’ Venmo accounts with a one-time purchase, enabling Save payment methods and retrieving the vault token after successful capture
- [[source-paypal-portal-sdk-js-v5-configuration]] - 2026-12-26 · JavaScript SDK v5 script configuration for `CardFields`, sandbox-only `buyer-country` and individual eligible payment buttons using `funding-eligibility` with `buttons`
- [[source-paypal-portal-sdk-js-v5-save-with-purchase-paypal]] - 2026-12-26 · JavaScript SDK v5 guide to saving PayPal Wallets with a purchase, including live vetting, the conflicting warning against saving during purchase and the `VAULT.PAYMENT-TOKEN.CREATED` subscription needed to retrieve the vault ID when vault status is `APPROVED`
- [[source-paypal-portal-sdk-react-reference]] - 2026-12-26 · React SDK v6 reference for checkout buttons, session hooks, card fields and server-side eligibility checks, with US-only Venmo one-time payments and conflicting subscription redirect guidance
- [[source-paypal-portal-sdk-save-without-purchase-paypal]] - 2026-12-26 · JavaScript SDK v6 guide to saving PayPal without a purchase, with sandbox and production vault setup, session eligibility checks and server-side token conversion after customer approval
- [[source-paypal-portal-v5-checkout-add-shipping]] - 2026-12-26 · Checkout v5 shipping guide for Orders v2 server-side callbacks with PayPal and Venmo, including the Venmo incompatibility of JS SDK client-side shipping callbacks
- [[source-paypal-portal-v5-checkout-best-practice-vaulted]] - 2026-12-26 · PayPal v5 mobile checkout best practices for vaulted payments averaging under $40 per transaction, with onboarding and login guidance and a recommendation to use one-time payments for customer-initiated, nonrecurring purchases
- [[source-paypal-portal-v5-checkout-uncaptured-payments]] - 2026-12-26 · Checkout v5 guide to handling missed captures after buyer approval, including the merchant-controlled 3-hour default, server-side reversal webhook and buyer notification when PayPal cancels the order
- [[source-paypal-portal-v5-fastlane-reference]] - 2026-12-26 · Fastlane reference on the v5 route for checkout troubleshooting, session restoration and reauthentication, vaulting limits and WCAG requirements, including guest fallback without profile creation when Fastlane is disabled in the PayPal dashboard
- [[source-paypal-portal-v5-fastlane-upgrade]] - 2026-12-26 · BETA JavaScript SDK v5 Fastlane upgrade guide for existing Orders v2 integrations, with authentication before saved-detail retrieval, quickstart for guest payment and billing collection in PayPal integrations and the existing card flow for guest collection in card integrations, subject to business account eligibility for production
- [[source-paypal-portal-venmo-test]] - 2026-12-26 · Pay with Venmo sandbox guide for JavaScript SDK button simulation with `buyer-country=US`, mobile app switching and error testing, excluding live desktop QR checkout and subsequent vault purchases
- [[source-paypal-portal-platforms-checkout-apm]] - 2026-12-26 · JavaScript SDK v5 Platforms checkout guide for select partners covering APM display defaults, incompatible configurations and webhook recovery of buyer-approved but unfinished payments
- [[source-paypal-portal-platforms-checkout-apm-pay-upon-invoice]] - 2026-12-26 · Platforms guide to Pay Upon Invoice with Ratepay in Germany, upfront merchant onboarding, 30-day SME terms and the 14-day term large enterprises must arrange with PayPal before 20 November 2026 to continue offering it from that date
- [[source-paypal-portal-platforms-checkout-delayed-disbursement]] - 2026-12-26 · Server-side Orders v2 guide for approved partners delaying seller disbursement with `DELAY_FUNDS_DISBURSEMENT`, including capture ID lookup and automatic release after 28 days
- [[source-paypal-portal-platforms-checkout-fastlane-3d-secure]] - 2026-12-26 · Platforms Fastlane 3D Secure guide for JavaScript SDK v5 and Orders v2, including the one-attempt Orders limit, SDK retries and server-only enrollment status
- [[source-paypal-portal-platforms-checkout-fastlane-getstarted]] - 2026-12-26 · Platforms Fastlane setup guide for guest and member checkout, sandbox Fastlane and Vault enablement, server-generated JS SDK client tokens with root domains only, and the Orders v2 upgrade required first for existing integrations
- [[source-paypal-portal-platforms-checkout-fastlane-integrate]] - 2026-12-26 · Platforms Fastlane integration with JavaScript SDK v5 for quick start and flexible checkout, member authentication before saved-data retrieval, guest fallback and server-side Orders v2 creation
- [[source-paypal-portal-platforms-checkout-fastlane-reference]] - 2026-12-26 · Unversioned Platforms Fastlane reference for checkout reload authentication, single-use tokens and profile changes that require server-side token and address submission through Orders v2
- [[source-paypal-portal-platforms-checkout-immediate-capture]] - 2026-12-26 · Server-side Orders v2 guide for approved partners to capture `CAPTURE` orders after buyer approval and disburse funds to onboarded sellers with `INSTANT` mode
- [[source-paypal-portal-platforms-checkout-payment-methods]] - 2026-12-26 · Platform checkout payment methods by country and refund eligibility, including buyer-country limits, seller exclusions and 180-day refunds for bank redirects
- [[source-paypal-portal-platforms-checkout-save-payment-methods-purchase-later]] - 2026-12-26 · Save payment methods for later charges with the server-side Payment Method Tokens API or the JavaScript SDK, whose client-only integrations can save only PayPal Wallets
- [[source-paypal-portal-platforms-checkout-standard-customize-multiseller-payments]] - 2026-12-26 · Standard Checkout multiseller payments with Orders v2, required JavaScript SDK merchant identifiers, per-unit capture outcomes and order lookup after timeout
- [[source-paypal-portal-platforms-create-account]] - 2026-12-26 · PayPal Complete Payments platform account and REST credential setup, including sandbox testing before approval, live partner approval and platform fee settlement restrictions
- [[source-paypal-portal-platforms-embedded-integration-accept-manage-payments]] - 2026-12-26 · Embedded integration payment operations for platforms, including Fastlane by default with Expanded Checkout and refund headers for tracking and merchant authentication
- [[source-paypal-portal-platforms-embedded-integration-build-merchant-onboarding-flow]] - 2026-12-26 · Partner SDK v1 embedded merchant onboarding guide covering completion even when provisioning is denied, server-side webhooks and polling for `ACTIVE` capabilities
- [[source-paypal-portal-platforms-embedded-integration-create-onboarding-credentials]] - 2026-12-26 · Partner SDK credentials for embedded merchant onboarding with a single-use referral URL and a nine-hour browser-safe client token generated server-side
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services]] - 2026-12-26 · Embedded integration merchant servicing guide (BETA) covering partner control of merchant role permissions, co-branded account access and embedded action widgets
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-build-action-widgets]] - 2026-12-26 · Partner SDK guide to embedding action widgets in an authenticated platform experience using the merchant’s spoke account payer ID and a PayPal Business sign-in pop-up
- [[source-paypal-portal-platforms-embedded-integration-manage-merchant-services-configure-rbac]] - 2026-12-26 · Embedded integration RBAC guide for configuring merchant component permissions with your account manager, including core money movement permissions enabled by default
- [[source-paypal-portal-platforms-embedded-integration-merchant-onboarding-flows]] - 2026-12-26 · Partner SDK embedded merchant onboarding flows, instant approval for verified existing business accounts, additional verification for unverified accounts and no webhook for rejected documents in the new merchant flow
- [[source-paypal-portal-platforms-embedded-integration-overview]] - 2026-12-26 · Embedded integration overview for US partners only, covering partner, merchant and PayPal roles in PayPal Complete Payments onboarding and verification
- [[source-paypal-portal-platforms-embedded-integration-reference]] - 2026-12-26 · Orders v2 soft descriptor precedence, 22-character limit and payment-type prefixes, plus Partner SDK theme token overrides
- [[source-paypal-portal-platforms-embedded-integration-set-up-partner-account]] - 2026-12-26 · Embedded merchant onboarding partner setup, PDMA inheritance and confirmed bank account requirements, with sandbox testing permitted before PayPal Complete Payments approval
- [[source-paypal-portal-platforms-embedded-integration-test-go-live]] - 2026-12-26 · Partner SDK v1 embedded onboarding guide covering case-sensitive sandbox CIP failure tests, live endpoint and credential changes, and required PayPal Business account approval for embedded integration
- [[source-paypal-portal-platforms-get-started]] - 2026-12-26 · PayPal Complete Payments integration guide for marketplaces and platforms, covering sandbox testing before partner approval, seller onboarding, checkout selection and going live with a PayPal representative
- [[source-paypal-portal-platforms-integration-checklist]] - 2026-12-26 · Platform go-live checklist for approved partners covering two-file submission, sandbox evidence and seller readiness, with conflicting checkout instructions and no JavaScript SDK version specified
- [[source-paypal-portal-platforms-troubleshoot]] - 2026-12-26 · PayPal Complete Payments partner troubleshooting for JavaScript SDK v5 (Advanced) — seller onboarding and app permission before order authorization, Orders v2 line items before launch, and live account support
- [[source-paypal-portal-api-rest-production]] - 2026-12-26 · PayPal sandbox-to-live guide covering live credentials and registration, Merchant API calls permitted upon registration subject to reviewer questions, and Mass Pay allowlisting before launch
- [[source-paypal-portal-api-rest-troubleshooting-rest-unprocessable-entity]] - 2026-12-26 · REST `UNPROCESSABLE_ENTITY` troubleshooting by API, including Orders v2 PATCH field-state checks and `PAYER_CANNOT_PAY` escalation for unexpectedly high volume
- [[source-paypal-portal-api-rest-troubleshooting-rest-validation-error]] - 2026-12-26 · REST validation troubleshooting for Orders v2 `INVALID_REQUEST` issue codes, with general checks for Orders v2 responses without a specific code and Payments v1 `VALIDATION_ERROR`
- [[source-paypal-portal-reference-guidelines-browser-support]] - 2026-12-26 · JavaScript SDK v5 payment button browser support, including working third-party web views and PayPal’s warning against loading your own site in a web view
- [[source-paypal-portal-reference-guidelines-info-security-guidelines]] - 2026-12-26 · PayPal integration security guidelines covering TLS 1.2 or higher for HTTPS, the WebView prohibition for PayPal pages and express user consent for no-login pre-approvals
- [[source-paypal-portal-sandbox-testing-accounts]] - 2026-12-26 · PayPal sandbox account guide covering buyer and seller setup, duplication, linking to one developer account at a time and deletion that preserves transactions and notifications
- [[source-paypal-portal-agent-ready-overview]] - 2026-12-26 · Agent Ready overview compares ChatGPT ACP through Braintree with Google AI Mode and Gemini UCP through Braintree or PayPal Orders v2 for merchants using Google Pay
- [[source-paypal-portal-log-in-build-button]] - 2026-12-26 · Manual Log in with PayPal button guide covering the sandbox `/connect` template, required `openid` scope and encoded redirect URI matching the configured Return URL

### Earlier sources

- [[source-paypal-agent-toolkit]] — Agent toolkit: 6 frameworks (Bedrock/CrewAI/LangChain/MCP/OpenAI/Vercel), TypeScript + Python, MCP config, 6 commerce agent types, Next.js frontend
- [[source-paypal-ai-developer-tools]] — PayPal AI developer tools: 3 paths (agent toolkit/LLM integration+MCP server/agentic commerce); agents handle payments/subscriptions/disputes/invoicing; PCI-compliant
- [[source-paypal-security-guidelines]] — Security guidelines: 12 principles, TLS 1.2+, webhook sig verification, CSP+SRI for SDK, OAuth examples in 7 languages, security tools table
- [[source-paypal-js-sdk-v6-setup]] — JS SDK v6 setup: script URLs, clientToken 15min expiry + domains[], 8 components, eligibility API, Pay Later/Credit sessions, web components, security rules
- [[source-paypal-orders-api-troubleshooting]] — Orders v2 troubleshooting: 31 error codes, 503/SERVICE_UNAVAILABLE, ORDER_ALREADY_AUTHORIZED/PAYER_ACTION_REQUIRED/PAYEE_NOT_CONSENTED fixes, 4 error samples
- [[source-paypal-payment-failures]] — Payment failures: 19 error codes (INSTRUMENT_DECLINED/CANNOT_BILL_PAST_DUE_BALANCE/REJECTED_DUE_TO_RISK_REVERSAL/etc.), actions.restart(), async failures, intelligent retry, webhook events (Orders+Subscriptions)
- [[source-paypal-rest-api-get-started]] — REST API getting started: OAuth token via POST /v1/oauth2/token (Basic Auth); expires_in 31668s; Business account required for go-live/non-US; sandbox personal+business accounts
- [[source-paypal-agent-ready]] — Agent Ready: Braintree-only ACP integration; ChatGPT app via requestCheckout(); MCP complete_checkout tool; allowance validation (4 fields); transaction.facilitator_details.oauth_application_name tracking
- [[source-paypal-store-sync-api-spec]] — Store Sync Cart API OpenAPI spec (v1.2.0, 2757 lines): PayPalCart schema, ValidationIssue typed contexts, CartTotals formula, 12 CheckoutField types, BusinessError structure
- [[source-paypal-store-sync-product-catalog]] — Store Sync product catalog: 3 feed specs (Google/OpenAI ACP/PayPal Enhanced), is_eligible_search/checkout flags, variant handling, 4GB limit, troubleshooting
- [[source-paypal-agentic-commerce]] — Agentic Commerce: Store Sync (product catalog + cart for AI assistants) + Agent Ready (payments via ChatGPT bots); gated access; partners: Wix/Cymbio/BigCommerce/Feedonomics/Shopware
- [[source-paypal-reports-fields-formats]] — Activity Download Report field reference: 87 fields, 5 formats (PDF/CSV/TAB/IIF/QIF), 50k row limit, 7yr retention, mandatory/selected/unselected states, Status values, Payment Source 20+ values
- [[source-paypal-reports-analytics]] — Reports & Analytics overview: no-code (dashboard/scheduled/basic) vs pro-code (Transaction Search API/Reporting APIs/Webhooks); CSV/PDF/JSON output
- [[source-paypal-disputes-api]] — Disputes API: 9 endpoints, INQUIRY→CHARGEBACK→PRE_ARBITRATION→ARBITRATION lifecycle, HATEOAS-driven actions, Accelerated Response, webhook pattern
- [[source-paypal-disputes-overview]] — Disputes overview: internal (180-day window, 20-day amicable, 10-day PayPal adjudication) vs external (chargeback + ACH return); pre-chargeback alert 20-hour refund window; 6 buyer issue types; 2 flow diagrams
- [[source-github-v6-web-sdk-sample-integration]] — direct v6 samples through `54e132e`: callback checkout, vaulting, returning buyers and 14 guides including production checks
- [[changelog-github-v6-web-sdk-sample-integration]] — commit history through `54e132e`: guidance changes, Credit save-session omission and demo limitations
- [[source-github-v6-web-sdk-with-braintree-sdk-sample-integration]] — Braintree v6 sample through `cd61bc4`: React wrapper v11, approval-to-nonce flows and static saved-payment editing
- [[changelog-github-v6-web-sdk-with-braintree-sdk-sample-integration]] — `f1c7123` to `06bc2de` to `cd61bc4`: baseline, returning buyers and import migration
- [[source-github-paypal-sdk-server-side-integration]] — historical JS SDK 5.1.x client/server sample for Orders, partners, Hosted Fields, shipping, and Subscriptions
- [[changelog-github-paypal-sdk-server-side-integration]] — commit-qualified `5409a3b` baseline, migration boundary, and retained sample defects
- [[source-github-paypal-android-sdk-demo-app]] — Jetpack Compose Android SDK `2.3.0` checkout and hosted Payment Link reference
- [[changelog-github-paypal-android-sdk-demo-app]] — commit-qualified `d1137d5` baseline and implementation limitations
- [[source-github-paypal-ios-sdk-demo-app]] — SwiftUI iOS SDK-compatible checkout and hosted Payment Link reference
- [[changelog-github-paypal-ios-sdk-demo-app]] — commit-qualified `047a50e` baseline and implementation limitations
- [[source-github-paypal-js-v6]] — GitHub paypal/paypal-js: SDK v6 + React v9 source; PayPalProvider internals, session hook impl, card fields context, SSR utils, types
- [[source-npm-react-paypal-js-v9]] — @paypal/react-paypal-js v9.1.1 (SDK v6): PayPalProvider, 8 button components, session hooks, card fields, SSR, v8→v9 migration guide
- [[source-paypal-donate-sdk]] — Donate SDK: pop-up overlay, hosted_button_id vs business param, onComplete callback, multiple buttons on same page
- [[source-paypal-payment-method-tokens-api]] — Payment Method Tokens API v3: cards + PayPal wallet, setup→payment token, HATEOAS, SAQ D for cards, billing agreement for PayPal
- [[source-paypal-guest-payments-sdk-v6]] — Guest Payments SDK v6: paypal-guest-payments component, 3 patterns (standard/auto-start/shipping), onWarn shape
- [[source-paypal-card-fields-sdk-v6]] — Card Fields SDK v6: hosted iframes, advanced_cards eligibility, submit() 3 states, liabilityShift, PCI SAQ A-EP
- [[source-paypal-troubleshoot]] — Troubleshoot JS SDK v6: button not appearing, Invalid Client, multipage scoping/race condition fixes
- [[source-paypal-save-payment-method]] — Save PayPal for future payments: vault flow, token path, server-side charges (docs.paypal.ai)
- [[source-paypal-split-shipments]] — Split shipments: multiple purchase_units per order, each with own address and amount
- [[source-paypal-reauthorize]] — Reauthorize: extend holds days 4–29, 115% amount limit, single-use, new auth ID returned
- [[source-paypal-bopis]] — BOPIS: authorize at checkout, capture at pickup verification, 7-day/24-hour hold windows
- [[source-paypal-delayed-capture]] — Delayed capture: AUTHORIZE intent, 3-day honor period, 29-day expiry, partial captures
- [[source-paypal-void-authorization]] — Void authorization: Payments API v2, all-or-nothing, saves fees vs refund, expiry timing
- [[source-paypal-refund-payment]] — Refund integration: Payments API v2, full/partial, 180-day window, error codes, void vs refund tip
- [[source-paypal-payments-quickstart]] — Quickstart integration guide: JS SDK v6 + API-only flows, negative testing, shipping preferences, go-live checklist
- [[source-paypal-standard-payments]] — Standard payments overview: capture flows, use cases, sub-feature index (docs.paypal.ai, SDK v6)
- [[source-paypal-checkout-getting-started]] — Official getting started guide for PayPal Checkout integration
- [[source-paypal-checkout-integrate-one-time-payment]] — Full frontend + backend integration guide with code samples
- [[source-paypal-checkout-recurring-payment]] — Recurring payments / vault integration guide
- [[source-paypal-best-practices-pay-with-paypal]] — Best practices: three payment flows (one-time, recurring, vaulted)
- [[source-paypal-best-practices-one-time-payment]] — Best practices deep-dive: one-time payments (button placement, conversion, UX)
- [[source-paypal-best-practices-recurring-payment]] — Best practices deep-dive: recurring payments (integration patterns, review page, webhooks)
- [[source-paypal-best-practices-vault-payment]] — Best practices deep-dive: vaulted payments (O2O, preselection, frictionless login)
- [[source-paypal-checkout-customize-overview]] — Checkout customization feature catalog (20 extension points)
- [[source-paypal-checkout-authorize-and-capture]] — Authorize and capture: 2-step payment flow, timing windows, API endpoints
- [[source-paypal-checkout-contact-module]] — Contact module: 3 preference modes, gift order use case, US only
- [[source-paypal-checkout-display-funding-source]] — Display funding source: onClick handler, 5 fundingSource values, Pay Later localisation
- [[source-paypal-checkout-display-payment-methods]] — Display payment methods: Marks component, radio button toggle pattern
- [[source-paypal-checkout-handle-errors]] — Handle errors: onError catch-all, script load guard, error handler taxonomy
- [[source-paypal-checkout-handle-funding-failures]] — Handle funding failures: INSTRUMENT_DECLINED, actions.restart(), auto vs manual restart
- [[source-paypal-checkout-messaging-with-buttons]] — Messaging with buttons: Pay Later, message.amount, updateProps gotcha, US only
- [[source-paypal-checkout-overcharge-handling]] — Overcharge handling: PSD2/SCA, PAYER_ACTION_REQUIRED, re-authorization flow
- [[source-paypal-checkout-pass-buyer-identifier]] — Pass buyer identifier: email prefill for PayPal login, payment_source.paypal.email_address
- [[source-paypal-checkout-pass-line-items]] — Pass line items: items[] schema, amount breakdown constraints, PATCH for updates
- [[source-paypal-checkout-pay-another-account]] — Pay another account: payee object, email_address or merchant_id routing
- [[source-paypal-checkout-single-page-app]] — SPA integration: React/Vue/Angular driver API, defer script tag, Vue style-object gotcha
- [[source-paypal-checkout-recurring-payments-module]] — Recurring payments module: full usage_pattern table (8 values), billing plan structure, setup vs purchase paths
- [[source-paypal-checkout-save-payment-methods-recurring]] — Save payment methods for recurring: field-level RBA schema, 7 use cases, billing plan constraints, 422 errors
- [[source-paypal-checkout-shipping-module]] — Shipping module: server-side callbacks (PayPal + Venmo), 3 shipping prefs, amount consistency rules, 6 decline codes
- [[source-paypal-checkout-show-cancellation-page]] — Show cancellation page: onCancel callback, error handler taxonomy
- [[source-paypal-checkout-standalone-buttons]] — Standalone buttons: getFundingSources, isEligible, 4 patterns, Marks, funding-eligibility component
- [[source-paypal-checkout-update-order-details]] — Update order details: PATCH order, commit=false, Continue button trade-off
- [[source-paypal-checkout-validate-user-input]] — Validate user input: onInit/onClick sync pattern, async reject/resolve, validation order
- [[source-paypal-checkout-upgrade-integration]] — Upgrade integration: checkout.js → JS SDK migration map, callback renames, script tag changes
- [[source-paypal-expanded-checkout-getting-started]] — Expanded Checkout getting started: hosted card fields, 3DS liabilityShift, cardFields.submit()
- [[source-paypal-javascript-sdk-overview]] — JavaScript SDK overview: buttons/marks/card-fields/funding-eligibility components
- [[source-paypal-javascript-sdk-configuration]] — JS SDK configuration: all query params + data-* attributes, v5 CardFields reference
- [[source-paypal-javascript-sdk-reference]] — JS SDK reference: full API for Buttons/Marks/CardFields/funding-eligibility (3,727 lines, all 4 integration patterns)
- [[source-paypal-javascript-sdk-performance]] — JS SDK performance: instant vs delayed render, pre-caching, hidden container pattern
- [[source-paypal-javascript-sdk-best-practices]] — JS SDK best practices: CSP domains + nonce vs unsafe-inline, COOP same-origin-allow-popups
- [[source-paypal-react-paypal-js-readme]] — @paypal/react-paypal-js v8.x README: PayPalScriptProvider, all components, hooks, Card Fields vs Hosted Fields
- [[source-github-paypal-js]] — cumulative GitHub evidence through core `12.0.0` and React `11.0.0`: v6 defaults, v5 compatibility imports, pending loader fix, and earlier history including PayPal Credit save-payment routing
- [[changelog-github-paypal-js]] — package-qualified paypal/paypal-js ledger through core `12.0.0` and React `11.0.0`, with dependency, migration, contradictions and immutable evidence
- [[source-github-paypal-checkout-components]] — stable `5.0.442` plus unreleased `4d94f89` saved-payment iframe height fix; earlier Card Fields and npm publishing history preserved
- [[changelog-github-paypal-checkout-components]] — package-qualified ledger through `5.0.442`, plus independently qualified unreleased `dcd6abf`, `f2c422a` and `4d94f89` checkpoints
- [[source-github-paypal-sdk-release]] — `@paypal/sdk-release@5.0.569` baseline through `5.0.588`: Checkout pin `5.0.440`, Messaging pin `1.101.0` and preserved assembly history
- [[changelog-github-paypal-sdk-release]] — package-qualified SDK release-assembly ledger
- [[source-github-paypal-sdk-client]] - shared SDK bootstrap, token handling and child-window loader at `4.0.206`
- [[changelog-github-paypal-sdk-client]] - independent SDK Client package history from `4.0.206`
- [[source-github-ai-toolkit]] - coding-agent plugin, sandbox MCP, checkout diagnostics and Fastlane integration paths
- [[changelog-github-ai-toolkit]] - independent default-branch history from `89ac03f`
- [[source-github-ruleshub]] - seven coding-agent rule packs, checkout migration, vaulting and integration discrepancies
- [[changelog-github-ruleshub]] - independent RulesHub default-branch history from `f46b10a`
- [[source-github-developer-cli]] - v6 feature selection, reusable webhook listener, development inbox and test events
- [[changelog-github-developer-cli]] - Developer CLI asset and scaffold pin history from `2124108`
- [[source-github-paypal-messaging-components]] — released `1.101.0` plus unreleased history through `95a481d`: APR disclosure, Spending Power, German labels and calculator editing
- [[changelog-github-paypal-messaging-components]] — package-qualified `1.95.1` through `1.101.0` ledger plus separate unreleased checkpoints
- [[source-github-react-paypal-js-v8]] — GitHub react-paypal-js v8 source: ScriptProvider internals, reducer state machine, Buttons lifecycle, CardFields architecture
- [[source-paypal-expanded-checkout-integrate]] — Expanded Checkout integration: CardFields+Buttons, 3DS SCA, billing address submit, authorize routes
- [[source-paypal-android-card-payments]] — Android SDK: CardClient, WebPayments, deprecated NativePayments, FraudProtection, 3DS SCA
- [[source-github-paypal-android]] — cumulative Android through `3.2.0`: separate VenmoClient, return/capture and telemetry limits; all v1/v2/3.0/3.1 history retained
- [[changelog-github-paypal-android]] — full additive `3.2.0` with supplement, prior full `3.0.0`, delta `3.1.0` and v1/v2 history, updated 2026-11-15
- [[source-paypal-ios-card-payments]] — iOS SDK: CardClient/CardDelegate, WebPayments, PaymentButtons (UIKit+SwiftUI), FraudProtection
- [[source-github-paypal-ios]] — cumulative iOS through full additive `3.2.0`: native Venmo supplement, return/server boundaries and all earlier history
- [[changelog-github-paypal-ios]] — full additive `3.2.0`, full `3.0.0`/`3.1.0`, delta `3.1.1`, support notice and preserved v1/v2, 2026-11-15
- [[source-paypal-ios-in-app-purchases]] — iOS in-app purchases: Apple external payment entitlement, 3 options (Payment Link, Buttons, Custom Checkout)
- [[source-paypal-expanded-checkout-customize-overview]] — Expanded Checkout customization catalog: 14 features, expanded vs standard comparison
- [[source-paypal-expanded-checkout-3d-secure]] — 3D Secure: liability shift, 36-country eligibility table, card brand/currency restrictions
- [[source-paypal-expanded-checkout-3ds-card-fields]] — 3DS CardFields integration: payment_source.card.verification, liabilityShift in onApprove, PSD2 billing address requirement
- [[source-paypal-expanded-checkout-3ds-orders-api]] — 3DS Orders API: HATEOAS payer-action redirect, empty-payload final capture, authentication_result structure
- [[source-paypal-3ds-response-parameters]] — 3DS response params: liability_shift/enrollment_status/authentication_status decision table, deprecated pre-2020 params
- [[source-paypal-3ds-test-scenarios]] — 3DS test cards: 9 scenarios × 10 countries (purchase) + 15 scenarios for save payment methods
- [[source-paypal-expanded-checkout-acquirer-reference-number]] — ARN: 3 retrieval endpoints, ARN field paths, not available immediately after capture
- [[source-paypal-expanded-checkout-card-field-style]] — Card Fields Style Guide: ~40 supported CSS properties, parent vs individual field scoping
- [[source-paypal-expanded-checkout-card-field-properties]] — Card Field Properties: 4 fields (3 required), inputEvents/style/placeholder options, stateObject
- [[source-paypal-expanded-checkout-card-fields-events]] — Card Fields Events & Methods: 4 events, 3 parent methods, 9 field methods, full type definitions
- [[source-paypal-expanded-checkout-fraud-protection]] — Fraud protection: no-integration ML risk toolkit, dashboard activation, send payer.phone + payer.email for signal
- [[source-paypal-expanded-checkout-fraud-protection-advanced]] — Fraud Protection Advanced (FPA): self-serve ML tool, risk score 0–100, filters/lists/review queue, 35 markets, per-transaction fee
- [[source-paypal-expanded-checkout-chargeback-protection]] — Chargeback Protection: automated ML decisions (no manual review), waives eligible chargeback fees, requires delivery evidence, 9 countries, mutually exclusive with FPA
- [[source-paypal-expanded-checkout-rtau]] — Real-Time Account Updater: recovers declined card-on-file payments; Mastercard (reactive) vs Visa (proactive) flows; expiry+last_digits in response; CARD_CLOSED error
- [[source-paypal-expanded-checkout-sca-payment-indicators]] — SCA payment indicators: stored_credential fields (payment_initiator/type/usage), 11 use case scenarios across one-time/recurring/unscheduled
- [[source-paypal-expanded-checkout-level-2-3-processing]] — Level 2/3 processing: IC++ interchange reduction, US/USD only, corp cards only, supplementary_data.card API path, PATCH deletion gotcha
- [[source-paypal-expanded-checkout-3rd-party-token-processing]] — Third-party network token processing: network_token object, ECI flag mapping, no reference transactions, bin_details in response, 32 countries
- [[source-paypal-expanded-checkout-update-order-details]] — Update order details (Expanded Checkout): commit=false → Continue button, PATCH /v2/checkout/orders, reduces payment methods
- [[source-paypal-expanded-checkout-reference-transactions]] — Reference transactions: Website Payments Pro only, payment_source.token with PAYPAL_TRANSACTION_ID or PNREF, 3-step create/authorize/capture flow
- [[source-paypal-expanded-checkout-card-decline-errors]] — Card decline errors: AVS/CVV codes for Visa/MC/Discover/Amex (alphabetical) and Maestro (numeric); codes that force decline
- [[source-paypal-expanded-checkout-eligibility]] — Eligibility: 37 countries, 22 currencies, country-specific card brand restrictions, 21 payment methods with refund windows; giropay/Sofort sunset
- [[source-paypal-expanded-checkout-upgrade]] — Upgrade guide: PayPal Checkout (script tag only) vs Express Checkout NVP/SOAP (full migration); NVP→Orders v2 method map; update+capture now 2 calls
- [[source-paypal-fastlane-getting-started]] — Fastlane: guest/member flows, client token (sdk_init), single_use_token payment source, SDK methods, OTP 111111, store_in_vault, PayPal member auto-handling
- [[source-github-fastlane-sample-application]] — GitHub fastlane-sample-application: 3 clients × 6 servers, Quick Start vs Flexible HTML structure, 3 token functions, Vue Composition API pattern
- [[source-paypal-fxaas-overview]] — FXaaS: contract-based currency conversion, 100+ display currencies, 25 holding currencies, rate locking, compatible with all Orders v2 payment methods
- [[source-paypal-pay-later]] — Pay Later by country (US/AU/CA/FR/DE): product tables, purchase ranges, eligibility; DE unique Pay in 30; recurring/reference transactions not eligible
- [[source-paypal-pay-with-venmo]] — Pay with Venmo: mobile app-switch + desktop QR code flows, eligibility (US/USD only), supported features table
- [[source-paypal-save-payment-methods]] — Save payment methods overview + JS SDK PayPal Wallet + Venmo vault: `data-user-id-token`, `target_customer_id`, Venmo US-only/no-sandbox
- [[source-paypal-payment-methods-reference]] — Full payment method catalog: 18 entries; doc errors (Google Pay as "bank redirect", Apple Pay "US only"); iDEAL BIC restriction; Multibanco absent
- [[source-paypal-apm-error-codes]] — APM error codes: 19 cancel_url error codes; `payee_not_enabled`, currency/country mismatch, idempotency errors, `order_completion_in_progress`
- [[source-paypal-apm-style-reference]] — APM style reference: 11 variables + 6 CSS rules for `paypal.PaymentFields()`; `paypal.FUNDING.OXXO` seen (Mexican voucher, unlisted)
- [[source-paypal-apm-js-sdk-reference]] — APM JS SDK reference: `paypal.FUNDING.*` constants (7 active + giropay/Sofort sunset); vertical-only layout; `isEligible()` pattern
- [[source-paypal-apm-handle-uncaptured-payments]] — APM uncaptured payment reference: `CHECKOUT.PAYMENT-APPROVAL.REVERSED`; 3-hour default capture window; cancel+refund
- [[source-paypal-apm-method-icons]] — APM icon reference: color+white SVGs for 6 APMs (iDEAL color-only); hosted at paypalobjects.com/images/checkout/alternative_payments/
- [[source-paypal-apm-subscribe-webhooks]] — APM webhook reference: 5 core events (APPROVED, REVERSED, PENDING, COMPLETED, DENIED); `POST /v1/notifications/webhooks`
- [[source-paypal-apm-overview]] — Alternative Payment Methods overview: 11 APMs (Apple/Google Pay, 7 bank redirects, Multibanco voucher, Pay upon Invoice); giropay/Sofort sunset; privacy disclosure requirement
- [[source-paypal-apm-apple-pay]] — Apple Pay integration: domain validation, 4 SDK touchpoints, non-Safari browser support, 34 countries/22 currencies, go-live onboarding
- [[source-paypal-apm-trustly]] — Trustly (12 EU countries/EUR+DKK+SEK+GBP+NOK): 365-day refunds; 7-day settlement; JS SDK + Orders API (unique `onApprove`, optional email, doc errors: Multibanco copy-paste, cancel_url placeholder)
- [[source-paypal-apm-przelewy24]] — Przelewy24 (Poland/PLN+EUR): JS SDK (`enable-funding=p24`, name+email); Orders API (email required in `payment_source.p24`); EUR support vs BLIK
- [[source-paypal-apm-mybank]] — MyBank (Italy/EUR): no minimum, bank redirect; JS SDK + Orders API (no mark image, no self-serve onboarding; doc error in Orders API webhook heading)
- [[source-paypal-apm-multibanco]] — Multibanco (Portugal/EUR): voucher, non-instant; JS SDK (BARCODE_URL); Orders API (2-step: create → confirm-payment-source, `payment_reference`+`payment_entity`, 7-day window)
- [[source-paypal-apm-ideal]] — iDEAL (Netherlands/EUR): 0.01 EUR min; ISU skips capabilities; JS SDK + Orders API; two onboarding failure scenarios; `experience_context` inside `payment_source.ideal`
- [[source-paypal-apm-swish]] — Swish (Sweden/SEK): push payment, 13-month refunds; Orders API (`payer` object required, auto+manual capture, `swish://` URL scheme, seller protection eligible)
- [[source-paypal-apm-crypto]] — Pay with Crypto (US merchants, global buyers): ~100 cryptos, auto local-currency settlement, PYUSD refunds; Orders API: `payment_source.crypto`, cancel_url handles errors, self-serve onboarding
- [[source-paypal-apm-pay-upon-invoice]] — Pay upon Invoice/Ratepay (Germany): BNPL; FraudNet + Legal Component required; `PHYSICAL_GOODS` only; `PENDING_APPROVAL` status; `payment_reference`+bank details; mandated Ratepay error messages
- [[source-paypal-apm-google-pay]] — Google Pay integration: 36 countries, all browsers, dual SDK (`config`/`confirmOrder`/`initiatePayerAction`), Japan PAN_ONLY override, 3DS handling; 38 test cards (5 countries)
- [[source-paypal-apm-eps]] — EPS (Austria/EUR): capture-only, no chargebacks; JS SDK (name-only fields); Orders API (auto-capture, no email in payment_source)
- [[source-paypal-apm-blik]] — BLIK (Poland/PLN): capture-only, no chargebacks; JS SDK (name+email fields); Orders API (optional email in `payment_source.blik`)
- [[source-paypal-apm-bancontact]] — Bancontact (Belgium/EUR): capture-only, no chargebacks; JS SDK (single/multi-page, name-only); Orders API (auto-capture, `application_context`); Progressive Onboarding not supported for APMs
- [[source-paypal-save-paypal-payment-tokens-api]] — Save PayPal Payment Method Tokens API: billing agreement approval required, `shipping_preference`, `payment_method_preference: IMMEDIATE_PAYMENT_REQUIRED`, 3-day expiry
- [[source-paypal-save-cards-payment-tokens-api]] — Save Cards Payment Method Tokens API: SAQ D, 3 setup token verification modes, smart auth (zero-value), 3DS, AVS/CVV test tables, off-session `vault_id`
- [[source-paypal-save-paypal-purchase-later-ios-sdk]] — Save PayPal Purchase Later iOS SDK: `PayPalVaultDelegate`, `PayPalVaultRequest`, `usage_type: PLATFORM`, `PAYER_ACTION_REQUIRED`
- [[source-paypal-save-cards-purchase-later-ios-sdk]] — Save Cards Purchase Later iOS SDK: `CardVaultDelegate`, `cardVaultDidCancel`, `CREATED` setup token status, `customer.id` in body
- [[source-paypal-save-paypal-purchase-later-android-sdk]] — Save PayPal Purchase Later Android SDK: `PayPalWebCheckoutClient.vault()`, `usage_type: PLATFORM` (vs MERCHANT elsewhere), `PAYER_ACTION_REQUIRED`
- [[source-paypal-save-cards-purchase-later-android-sdk]] — Save Cards Purchase Later Android SDK: `CardClient.vault()`, `CardVaultListener`, `CREATED` status, `customer.id` in setup token body
- [[source-paypal-save-paypal-purchase-later-js-sdk]] — Save PayPal Purchase Later JS SDK: Buttons with `createVaultSetupToken`, setup token `experience_context`, `merchant-id` param
- [[source-paypal-save-cards-purchase-later-js-sdk]] — Save Cards Purchase Later JS SDK: setup token→payment token, `createVaultSetupToken` replaces `createOrder`, 3DS option, 14 test cards
- [[source-paypal-save-paypal-orders-api]] — Save PayPal Orders API: reference transaction approval required, two-step flow, `experience_context`, `VAULT.PAYMENT-TOKEN.DELETION-INITIATED` webhook
- [[source-paypal-save-cards-orders-api]] — Save Cards Orders API: PCI SAQ D required, raw card in request, single-step capture+vault, no Venmo, RTAU
- [[source-paypal-save-applepay-js-sdk]] — Save Apple Pay JS SDK: vault flow, APPROVED vs VAULTED, VAULT.PAYMENT-TOKEN.CREATED webhook, merchant-initiated recurring
- [[source-paypal-save-cards-js-sdk]] — Save Cards JS SDK: checkbox UX, SCA_ALWAYS/SCA_WHEN_REQUIRED, APPROVED/VAULTED, 14 test cards
- [[source-paypal-save-paypal-ios-sdk]] — Save PayPal Wallet iOS SDK: `PayPalWebCheckoutClient`, `PayPalWebCheckoutDelegate`, 35 countries, `vault.id` for returning payers
- [[source-paypal-save-cards-ios-sdk]] — Save Cards iOS SDK: SwiftUI Toggle, `CardDelegate`, US-only availability (contradicts Android/JS SDK 35-country support)
- [[source-paypal-save-paypal-android-sdk]] — Save PayPal Wallet Android SDK: `PayPalWebCheckoutClient`, deep link scheme, `vault.id` for returning payers
- [[source-paypal-save-cards-android-sdk]] — Save Cards Android SDK: Compose checkbox, `customer.id` in Create Order for returning payers, `ApproveOrderListener` 3DS callbacks, RTAU
- [[source-github-paypal-messages-android]] — released `1.3.0` behavior, parallel untagged Braintree-only policy, and `aede075` demo sizing
- [[changelog-github-paypal-messages-android]] — managed `1.3.0`, earlier history/metadata conflicts, and untagged policy/demo changes
- [[source-github-paypal-messages-ios]] — cumulative Messages history through `2.0.0`: iOS 15 minimum and released Braintree-only policy; preserved `1.2.0` rendering/configuration, caching, modal and analytics
- [[changelog-github-paypal-messages-ios]] — managed `1.2.0` and additive `2.0.0` release history, earlier cumulative context and untagged documentation boundary
- [[source-paypal-subscriptions-overview]] — Subscriptions: 6-step flow, REST API vs dashboard, 12 customization capabilities, 4 pricing models (fixed/quantity/volume/tiered); volume vs tiered distinction; single currency per plan
- [[source-paypal-invoicing-overview]] — Invoicing: 4-step flow (draft→send→view→pay), REST API vs dashboard, QR payment + refunds + reminders; multi-country
- [[source-paypal-magnes]] — Magnes (limited release): mobile device fingerprinting SDK (iOS/Android); PayPal-Client-Metadata-Id bridge; formerly "Dyson"; FraudNet is non-mobile equivalent
- [[source-paypal-fraudnet]] — FraudNet (limited release): browser-based JS fraud fingerprinting; embed snippet + custom API header; web counterpart to Magnes
- [[source-paypal-customer-disputes]] — Disputes overview: two resolution paths (Resolution Center vs bank chargeback), buyer workflow, Disputes API actions (list/respond/evidence/accept/appeal)
- [[source-paypal-payouts-overview]] — Payouts access and country permissions for Standard vs Advanced (240+ countries, 50+ currencies, enterprise, multiple rails)
- [[source-github-paypal-payouts-php-sdk]] — GitHub Payouts PHP SDK: PayoutsPostRequest/GetRequest/ItemGetRequest/ItemCancelRequest, PayPalHttpClient pattern (github-repo, 2026-04-16)
- [[source-paypal-login-with-paypal]] — Log in with PayPal: OAuth flow, 8h token expiry, payer ID scope for payouts, app review required (webpage, 2026-04-16)
- [[source-github-postman-collections]] — cumulative GitHub Postman evidence: 204 Checkout, Public API, and Partner requests plus helper scripts at exact commit `7f7240a`
- [[changelog-github-postman-collections]] — commit-qualified Postman collection history and workspace-sync boundary
- [[source-github-paypal-rest-api-specifications]] — cumulative exact-SHA REST contract evidence for 13 API families, including detailed Orders, Payments, Vault, Subscriptions, Webhooks, and Tracking coverage; use the Developer Portal for current specs (github-repo, updated 2026-12-28)
- [[changelog-github-paypal-rest-api-specifications]] — REST API baseline `90e8041` and README-only update `1d6f9b9` explaining why GitHub may lag
- [[source-github-paypal-sdk-logos]] — SDK Logos: `2.3.3` SVG history, `2.3.7` and `2.3.8` source versus compiled CDN paths, inline and external rendering (github-repo, updated 2026-12-30)
- [[changelog-github-paypal-sdk-logos]] — SDK Logos history through `2.3.8`: PP monogram spacing, four external SVG variants and upgrade checks (github-repo, updated 2026-12-30)
- [[source-github-paypal-typescript-server-sdk]] — cumulative TypeScript Server SDK `2.3.0` baseline plus reviewed `2.4.0` delta: five controllers, OAuth client, processing instruction, configuration, retries, and payment-source models (github-repo, updated 2026-08-10)
- [[changelog-github-paypal-typescript-server-sdk]] — package-qualified TypeScript Server SDK ledger preserving the full `2.3.0` baseline and `2.4.0` delta
- [[source-github-paypal-googlepay-component]] — GitHub paypal-googlepay-component: googlePayConfig/confirmOrder/initiatePayerAction internals, GraphQL, 3DS via ZalgoPromise (github-repo, 2026-04-16)
- [[source-github-paypal-applepay-component]] — GitHub paypal-applepay-components: config/validateMerchant/confirmOrder, base64 session decode, countryCode uppercase fix (github-repo, 2026-04-16)
- [[source-github-paypal-php-server-sdk]] — cumulative PHP Server SDK `2.4.0` exact-SHA baseline: five controllers, OAuth client, configuration, retries, payment-source models, and release-attribution boundaries (github-repo, updated 2026-08-24)
- [[changelog-github-paypal-php-server-sdk]] — package-qualified PHP Server SDK ledger preserving the full `2.4.0` baseline and upstream history through `2.3.0`
- [[source-paypal-payment-links-overview]] — Payment Links and Buttons: 4 no-code options, Payment Links vs Invoicing comparison (webpage, 2026-04-16)
