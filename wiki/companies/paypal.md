---
title: "PayPal"
type: company
tags: [paypal, payment-gateway, checkout, venmo, javascript-sdk, orders-api, vault, recurring-payments, payouts, disputes, reporting, agentic-commerce]
source_count: 182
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

`@paypal/paypal-js@10.0.3` declares a v6 Venmo save-payment session for vault setup without a purchase, contradicting the older product documentation's save-for-purchase-later limitation. Treat this as unresolved package-versus-product evidence until current runtime and merchant eligibility are confirmed.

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

- **Standard**: 96 countries, 24 currencies, self-serve, 3 integration options (API / Large Batch SFTP / Payouts Web)
- **Advanced (Hyperwallet)**: 240+ countries, 50+ currencies, enterprise onboarding, additional rails (prepaid card, check, cash)

Key constraints: max 15,000 items per API call; $20,000 individual payout limit; funded from PayPal balance; Venmo US+USD only. Cancel only works on UNCLAIMED items (30-day auto-return). API rate limit: 400 POST/minute.

See [[paypal-payouts]] and [[source-paypal-payouts-overview]].

## Disputes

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
- [[source-paypal-payouts-overview]] — Payouts: Standard (96 countries, 20+ currencies, self-serve) vs Advanced (240+ countries, 50+ currencies, enterprise, multiple rails)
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
