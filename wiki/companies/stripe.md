---
title: "Stripe"
type: company
tags: [stripe, payment-gateway, payment-intents, checkout, subscriptions, elements, webhooks, payment-links]
source_count: 2636
---

## Stripe

Stripe is a global payments infrastructure company providing APIs and SDKs for accepting payments, managing subscriptions, invoicing, and financial automation. It competes directly with PayPal in the payment processing space but targets developers with a code-first integration model.

## Key Products

### Checkout Sessions API (Recommended)

Stripe's recommended API for most payment integrations. Manages the full checkout lifecycle with built-in tax, discounts, shipping, subscriptions, and Adaptive Pricing. Requires significantly less code than Payment Intents.

**3 UI modes**: Stripe-hosted page (redirect), Embedded form, Custom (`ui_mode: "custom"` with Stripe Elements).

Use Payment Intents instead only if you need full checkout state control or plan to build discount/tax/subscription/currency logic yourself.

See [[source-stripe-checkout-sessions]].

### Payment Intents API

The API tour illustrates a PaymentIntent tracking the intent to collect a payment through a simplified flow. It is not a claim that every Stripe payment path uses the same object or that the diagram exhausts its transitions. See [[source-stripe-api-tour]].

The dated API tour says a failed payment **can** be retried by confirming the same PaymentIntent, **usually** with new payment details. It does not make this an unconditional retry obligation or guarantee success. See [[source-stripe-api-tour]].

**Full lifecycle**: `requires_payment_method` → `requires_confirmation` → `requires_action` (3DS) → `processing` → `succeeded`; or `requires_capture` (auth+capture flow).

> [!info] Stripe recommends **Checkout Sessions over Payment Intents** for most integrations — same use cases, less code. Adaptive Pricing only available with Checkout Sessions.

### PaymentMethod

API object representing stored payment credentials (card, bank, wallet). Can be saved for future charges via the SetupIntents API.

### Charge

The dated API tour says **in most cases** confirmation creates a Charge representing a particular attempt to move money; that attempt can succeed or fail. Its simplified diagram is not an exhaustive lifecycle contract. See [[source-stripe-api-tour]].

### Stripe Elements

Drop-in UI components for custom integrations. Enables custom-built checkout flows while Stripe handles PCI compliance and UI rendering.

The `@stripe/stripe-js` npm package is the web loader and TypeScript declaration layer for Stripe.js, not a self-hosted runtime. The retained history covers v8.11.0 on `clover`, the v9.12.1 transition to `dahlia`, and approved deltas through v9.16.0, while preserving standard and deferred `/pure` entrypoints and server-side `null` behavior. V9.13.0 adds Checkout Form promotion-code display control and makes wallet visibility creation-only; v9.14.0 adds updateable wallet contact requirements, embedded Custom Payment Method rendering, a beta Express Checkout CPM surface, and an Embedded Checkout dynamic-shipping deprecation; v9.15.0 adds typed ConfirmationToken metadata and an Elements `buttonBoxShadow` appearance variable. V9.16.0 adds beta Link Signup declarations and Checkout tiered/package pricing response types; typed line-item mocks need new required-but-nullable fields. This does not prove beta eligibility, React exports, or hosted-runtime behavior. See [[source-github-stripe-js]].

`@stripe/react-stripe-js` is the separate React binding layer. Its retained history through `6.10.0` provides standard Elements, provider-specific Checkout Elements and beta Checkout Form hooks, Embedded Checkout, SSR-safe initialization, and typed component lifecycle. Version `6.8.1` makes Checkout Sessions plus `ui_mode: 'elements'` the recommended path for most new custom React checkout pages and modernizes demos to typed TSX and Storybook 10; `6.8.2` adds readiness, submission, error, client-secret, and server-response checks. Those patches preserve the 6.8.x peer range `>=9.5.0 <10.0.0`. Version `6.9.0` raises the Stripe JS minimum to `>=9.10.0 <10.0.0` without changing retained runtime APIs; CI adds minimum-peer checks. Version `6.10.0` adds beta Link Signup wrappers for standard Elements and Checkout Elements, explicitly excluding Checkout Form, and raises the peer floor to `>=9.16.0 <10.0.0`. These separately collected React exports do not independently prove runtime rollout or merchant eligibility. See [[source-github-react-stripe-js]].

`@stripe/stripe-react-native` is the mobile bridge to Stripe's native iOS and Android SDKs. The cumulative source preserves the legacy `0.65.1` capsule, the approved `0.72.0` baseline, and deltas through `0.75.0`. Version `0.72.0` made Link SetupIntent confirmation an explicit post-selection step; `0.73.0` adds private-preview Link configuration, Tempo typing, and corrected nested iOS deferred-capture parsing; `0.74.0` adds per-request iOS Apple Pay network restriction and wraps Stripe Android `23.15.0` plus Stripe iOS `26.6.0`. Its Connect notification banner remains experimental and non-root-exported. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]]. Version `0.75.0` adds Android Samsung Pay for Crypto Onramp, five wallet-verification error types, and native pins Android `23.16.0`/iOS `26.7.0`; Samsung's SDK must be supplied by the app.

React Native `0.76.0` adds authenticated Onramp wallet deletion and advances native pins to Android `23.17.1`/iOS `26.9.0`. Its newly exported Checkout private-preview controller/hook/view are explicitly unimplemented. Earlier 0.75.0 native Checkout was already unavailable; the replacement is not evidence of a usable mobile Checkout flow. Ordinary Intent-based PaymentSheet remains separate. See [[source-github-stripe-react-native]] and [[stripe-react-native-sdk]].

React Native `0.77.0` requires new architecture, migrates Android Google Pay creation to Activity Result handling, adds KYC ID types, and pins Android `23.19.0`/iOS `26.11.0`. Checkout mapper scaffolding does not change the unimplemented public-API boundary. Older versions remain queryable in [[changelog-github-stripe-react-native]].

React Native `0.78.0` defaults native iOS dependency resolution to SPM on RN >=0.75 and requires dynamic frameworks; the wrapper still needs `pod install`. CocoaPods fallback and older RN are deprecated. Checkout controller creation/mutations gain partial native wiring, but presentation/confirmation/server-update and the hook/view remain unimplemented. Native pins: Android `23.20.0`/iOS `26.12.0`. See [[stripe-react-native-sdk]] for migration and platform-specific gaps.

React Native `0.79.0` pins Android `23.21.0`/iOS `26.12.1`, fixes Connect loading appearance and implements the reactive Checkout hook/server-update callback. Presentation, confirmation and the embedded view remain unimplemented; this is partial preview support, not an end-to-end payment flow. See [[source-github-stripe-react-native]].

React Native `0.80.0` adds Financial Connections pre-collected consent in private preview and inline Checkout element rendering. Consent uses a server-issued ID and the buyer's original affirmative-acceptance timestamp in seconds; Stripe may still show consent UI. Inline rendering does not enable the still-unimplemented modal presentation/payment confirmation. Native versions remain Android `23.21.0`/iOS `26.12.1`. See [[stripe-react-native-sdk]] and [[changelog-github-stripe-react-native]].

React Native `0.81.0` adds native private-preview Checkout presentation/confirmation bridges on both platforms, replacing the prior stubs. Presentation resolves after request, not dismissal/selection; confirmation preserves payment status and is not paid-funds proof. CustomerSession request correlation/error handling and Android host/PromiseViewModel wiring address announced crash/loading/presentation fixes without proving every lifecycle case. Financial Connections adds session IDs; Android ConfirmationToken FutureUsage casing/null mapping is corrected. Native pins: Android `23.22.0`, iOS `26.13.0`. Preview access and platform mutation gaps remain; see [[stripe-react-native-sdk]], [[stripe-checkout]] and [[source-github-stripe-react-native]].

React Native `0.82.0` adds a nullable private-preview Checkout Currency Selector when configured and Adaptive Pricing is available. Payment Element generic view props and Checkout-only testEnv/save-opt-in options are removed; iOS email and Android null-shipping updates now bridge natively. Android adds theme-aware icons/default-phone/appearance mapping and lifecycle/font/build fixes. Onramp gains country hint/contact-prefill contracts with contacts distinct from KYC submission; the later raw note's retrospective 0.81.0 attribution is preserved separately from the observed 0.81.0 -> 0.82.0 bridge boundary. Native pins are Android `23.23.0`/iOS `26.14.0`, not the newer native releases. All earlier knowledge remains; source inspection is not device/payment or merchant-access proof. See [[stripe-react-native-sdk]], [[stripe-crypto-onramp]], [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

`stripe-android` is the native Android SDK behind Stripe's prebuilt and low-level mobile payment surfaces. The cumulative source preserves the legacy `23.8.0` capsule and adds the approved `23.13.1` baseline: builder-first PaymentSheet, FlowController, Embedded Payment Element, direct Intent APIs, Google Pay, and specialized Connect, Identity, Financial Connections, Crypto Onramp, messaging, and card-scan modules. A completed SDK result can still represent a processing payment, so fulfillment remains webhook-gated. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

The approved additive `stripe-android@23.24.0` baseline moves the preview ApiConfigurationPreview import to com.stripe.android.core, adds Mondu/Naira bank-transfer/USSD/Wallet declarations with announced PaymentIntent PaymentSheet support, and exposes a library-restricted Onramp KYC delegate. Wallet labels, country autofill and Identity test-mode uploads remain announcement-qualified; eligibility and excluded runtime behavior are not inferred. Earlier platform floors/history and retrospective changelog labels remain preserved in [[source-github-stripe-android]], [[changelog-github-stripe-android]] and [[stripe-android-sdk]].

Android `24.1.0` fixes stale Link state after logout or customer changes and respects intentionally cleared billing inputs. Private-preview Mobile Checkout Elements passes updated Google Pay totals into confirmation. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

Android `24.2.0` fixes reading restored PaymentSheet and Google Pay results. The Connect notification banner leaves preview; eligible Financial Connections sessions support in-flow verification of manually entered US bank accounts. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

Android `24.3.0` matches iOS 27.2.0 on opt-in billing defaults for payments made with saved Link details. Android wallet preselection is not evidence of the iOS experimental saved-card prompt. Preview Checkout also exposes per-item discounts. See [[source-github-stripe-android]] and [[changelog-github-stripe-android]].

`stripe-ios` is the native Swift SDK behind Stripe's prebuilt and low-level iOS payment surfaces. The cumulative source preserves the legacy `25.14.0` capsule and adds the approved `26.4.1` baseline: PaymentSheet, FlowController, Embedded Payment Element, CustomerSheet, Apple Pay, low-level Intent and 3DS APIs, and specialized Connect, Identity, Financial Connections, Issuing, and alpha Crypto Onramp modules. The `26.5.0` delta adds private-preview Link billing/appearance configuration and retained selection, presentation, and internal Checkout confirmation changes; alpha Tempo registration is release-note-only evidence. Version 26 requires iOS 15+, and a completed SDK result can still represent a processing payment, so fulfillment remains event-gated. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

`stripe-terminal-ios` is the separate native SDK for card-present checkout and reader control. The retained `StripeTerminal@5.8.0` baseline covers backend-issued ConnectionTokens, reader discovery and connection, Tap to Pay, split and combined payment/SetupIntent flows, in-person refunds, offline forwarding, reader updates, QR methods, and the v5 iOS 15 migration boundary. Manual capture and authoritative reconciliation remain backend responsibilities. The additive `5.8.1` delta records Stripe's offline Tap to Pay/onBehalfOf parameter-preservation fix; the revised `6.0.0` notes confirm the same fix on v6 (2026-12-29 collection). Proprietary binary behavior is not independently verified. The additive `6.0.0` major requires iOS 16, announces SPM-only future updates (including older-major patches), defaults SDK-side creation to automatic-async capture, and migrates consent configuration, card/Intent models and reader delegates. Refund/MSI/Swish previews remain access-gated; both v5 and v6 branch histories are retained. See [[source-github-stripe-terminal-ios]] and [[changelog-github-stripe-terminal-ios]].

Terminal iOS `6.1.0` adds simulated offline Tap to Pay on iOS 16.7+ and fixes simulated smart-reader forwarding. Its demo blocks unknown reader types and tests online linked refunds after capture. The physical-only testing guide conflicts with the release; live offline Tap to Pay remains private preview. See [[stripe-terminal]].

Terminal iOS `6.2.0` adds [[stripe-payment-line-items]] and demonstrates reusing an existing PaymentIntent by client secret. It fixes overlapping reader operations and Tap to Pay offline retries. Preview users should check the new [[stripe-surcharge]] limits. Alipay+ on smart readers is private preview. See [[source-github-stripe-terminal-ios]].

Terminal Android `6.1.0` fixes a WisePad 3 crash during back-to-back sales with tipping enabled. Its API reference already contains line-item models; the release does not announce payment processing with them. See [[source-github-stripe-terminal-android]].

Terminal Android `6.2.0` documents PaymentIntent line items and smart-reader card-slot events (reader software 2.48+). The linked-refund preview now includes Apps on Devices. Simulated Tap to Pay on Android shows the surcharge consent screen instead of using a preset. Unlike iOS, this release adds no Tap to Pay offline recovery changes. See [[source-github-stripe-terminal-android#Android and iOS at 6.2.0]].

The `stripe-ios@26.6.0` additive baseline adds MB WAY/Bizum PaymentSheet support, private-preview Link error propagation, and alpha wallet deletion. Expanded native Checkout SPI evidence exposes unfinished confirmation-result mapping and wallet/UI actions; it is not a production integration recommendation. Older native SDK history remains in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.7.0` delta adds PaymentSheet's Financial Connections Lite dependency (manual/Carthage embedding required), Link button hiding without disabling Link, autocomplete flag changes and typed Vipps support. Eligibility remains unverified; its outer Checkout code is excluded, so the unfinished finding above remains specific to 26.6.0.

The `26.8.0` additive baseline retains CheckoutController SPI confirmation-result mapping through a bounded supplement, without proving full Apple Pay behavior or general availability. It also adds FPX banks, preserves decline text after 3DS, and exposes private-preview Link permissions and low-level Alipay/Klarna options. Earlier history remains intact in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.9.0` additive baseline adds five payment-method API bindings and broader Checkout SPI polling, result and creation-visibility changes. Polling timeout and client completion are not settlement proof. Current Apple Pay and delegated API internals remain explicit evidence gaps. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]]; older versions remain queryable.

The `26.10.0` delta records announced PaymentSheet support for Naver Pay, Korean cards, PAYCO and SeQura, plus Arabic localization. Retained code changes PaymentIntent-only mandate inference and adds scoped branding, Identity and rendering behavior. Excluded implementation and merchant eligibility remain explicit limits in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.11.0` additive baseline adds Scalapay bindings/support announcements and Checkout SPI no-method/missing-Intent confirmation changes. A timeout can still yield SDK completion with an open session; this is not payment proof. Revised Link visibility documentation and the retrospective Kakao Pay note remain version-qualified in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.13.0` iOS delta adds MoMo/GoPay/ShopeePay bindings and announced PaymentIntent support, with MoMo processing distinct from the other two in client completion. FlowController preserves Checkout updater plumbing; alpha CryptoOnramp adds pre-auth Apple Pay collection, merchant-of-record hint/cache handling and delegated additional KYC. Announced Apple Pay/card-brand/currency fixes and excluded internals remain explicitly qualified; older history is retained in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.14.0` iOS additive baseline adds nine payment-method bindings/support announcements, shared-container presentation, structured display labels and alpha Apple Pay KYC-region revalidation with explicit recollection recovery. New-method processing is not client success; account eligibility, concrete presentation internals and the announced redirect-crash repair remain bounded evidence. Older native history stays in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.15.0` iOS additive baseline records the plural alpha KYC method/result rename, wallet funding-label forwarding, native Identity test-mode placeholder uploads and flow-stable presentation plumbing. The deferred preparation path drops one saved-method Radar helper while ordinary Radar session APIs remain; image substitution does not mean all camera/PII handling stops. Historical attribution and excluded/runtime boundaries remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.15.1` iOS additive baseline removes CocoaPods support after its final 26.15.0 release; future updates require SPM or manually linked XCFrameworks. Existing apps do not automatically stop working. It also announces a React Native initialization fix for slow Apple Pay checks and records internal Checkout request/SEPA/challenge and SPI lifecycle changes. Those implementation findings are not public Checkout integration guarantees; all earlier history and evidence limits remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.16.0` iOS additive baseline updates internal Checkout confirmation to preserve reported Session state on polling timeout; client completion is not proof of a paid order. Link adds a private-preview bank return URL and announces native OTP/MFA and 3DS interaction support/fixes. SwiftPM uses tools version 6.1 and an optional Identity MediaPipe trait. Prior CocoaPods migration history, announcement limits and exact evidence remain in [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `26.16.1` iOS delta goes beyond the announced card-entry heading: retained Checkout source changes the internal Apple Pay merchant-ID guard and no-method shipping arguments; Link and CustomerSheet adjust customer lookup/reset plumbing. The SPM 3DS target adds a dependency, not verified runtime behavior. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] for both versions.

The `27.0.0` iOS additive baseline moves the SDK to the Endive API without requiring a server API bump, requires explicit deferred capture mode and main-actor sheet access, changes some load failure paths, and declares Mobile Checkout Elements private preview. SwiftPM users of Identity or CryptoOnramp must enable the Identity trait. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] for the migration and earlier versions.

The `27.1.0` iOS additive baseline distinguishes an internal, default-off Embedded Link verification flow from experiment-based preselection. Preview Checkout updates native Link totals and extends Apple Pay tax restoration on unsuccessful exits. Connect's notification banner becomes public. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The `27.2.0` iOS delta fixes opt-in billing defaults on Link payments without modifying saved Link details. A separate Embedded card-form experiment can select a saved Link card and return control to the merchant for confirmation. It is not a new vaulting flow. See [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]].

The separate SwiftPM mirror baseline, `stripe-ios-spm@26.16.1`, records tools version 6.1, Swift 5 language mode, iOS 15, and the package products and dependency graph. Its manifest matches the same-version main SDK manifest; the mirror baseline does not duplicate native SDK behavior. See [[source-github-stripe-ios-spm]] and [[changelog-github-stripe-ios-spm]].

React Native `0.83.0` adds opt-in private-preview Checkout shipping-address UI and incompatible preview type changes, plus Connect initialization serialization repair and Android keyless-autocomplete deprecation guidance. Presentation resolves before selection/dismissal; native pins are Android 23.24.0/iOS 26.15.0. Ordinary PaymentSheet remains separate and earlier history is preserved in [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.84.0` requires RN >=0.75 and native iOS SPM/dynamic frameworks; legacy SPM opt-outs now error, while the wrapper still needs pod install. It removes public root/type-barrel Checkout preview exports but retains internal implementation, adds internal shipping appearance/Apple Pay hide configuration, repairs Android PaymentSheet callback-kind switching and Connect navigation/CSV export routing. Native pins: Android 23.25.1/iOS 26.15.1. The exact-SHA SPM helper is separately retained; this is not a new public Checkout integration or runtime verification. Earlier versions remain in [[source-github-stripe-react-native]].

React Native `0.85.0` adds Onramp KYC/terms bridges and Celo typing, fixes overlapping iOS Messaging prop updates and moves internal Checkout to Checkout Elements without restoring its public exports. Express Checkout remains a stub. Native pins: Android 23.25.1 / iOS 26.16.0. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.85.1` declares iOS 15.0 and pins Stripe iOS 26.16.1 / Android 23.26.0. It fixes bridge promise settlement and scopes Messaging events per view. Express Checkout rendering is internal and Android-only; Expo web import compatibility is not web payment support. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.86.0` raises the framework and Android requirements, pins Android 24.0.0 / iOS 27.0.0 and requires explicit deferred Intent modes with payment capture matching the backend. Private-preview Checkout Elements return at the package root with native express results and local logout. The Onramp build requires Xcode 26.4+. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.87.0` adds independent Crypto Onramp card filters for Link passthrough and Android Google Pay. The example uses a backend session after Link consent, not a new general-purpose saved-card API. Pins: Android 24.1.0 / iOS 27.0.0. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.88.0` exports the inline Connect notification banner, fixes Android payout onboarding for tokenless Financial Connections sessions and scopes Connect returns to the application ID. Remove duplicate scheme registration. Pins: Android 24.2.0 / iOS 27.1.0. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

React Native `0.88.1` preserves partial iOS billing addresses and corrects Apple Pay request handling for PaymentSheet and Embedded Payment Element. The nested-request fix is in the tagged source, not the notes. It also corrects iOS Connect scrolling and Android 3DS Next styling. Pins: Android 24.3.0 / iOS 27.2.0. See [[source-github-stripe-react-native]] and [[changelog-github-stripe-react-native]].

### AI Developer and Token-Billing Tooling

At the August `1953b6c` baseline, the `stripe/ai` repository supplies independently versioned LLM token-billing packages, a local bridge to Stripe's remote MCP server, TypeScript and Python agent toolkits, provider-specific agent skills/plugins, and integration benchmarks. At that SHA, token billing is private preview, the Stripe AI SDK proxy does not support tool calling, native token-meter delivery is fire-and-forget, and the agent toolkits require remote MCP availability.

At the November `1bb4869` baseline, the repository focuses on active skills, provider plugins, and benchmarks. It directs agent integrations to hosted Stripe MCP and deprecates the local MCP bridge, both old toolkits, and both LLM token-billing packages without further updates. See [[source-github-ai]] and [[changelog-github-ai]] for the exact-SHA evidence and retained history.

At `335fe82` (collected 2027-01-01), [Stripe AI](../sources/stripe/github/source-github-ai.md) adds direct plugin install guides, separates payment discovery from transfer approval and distinguishes hosted provisioning from local secrets. The checkout references are unchanged, but the benchmark tree is gone. For conflicting Express direct-charge guidance, see [[stripe-accounts-v2]]. The [changelog](../sources/stripe/github/changelog-github-ai.md) retains all three snapshots.

### Operational Data Synchronization

`stripe/sync-engine` is an experimental Stripe-to-Postgres synchronization framework with OpenAPI-driven discovery, resumable backfill, event and webhook live paths, account-qualified records, PostgreSQL projection, and Temporal orchestration. The retained baseline is exact default-branch commit `93321ab`, not a tagged `0.2.5` release. It assumes trusted internal deployment, exposes an unauthenticated internal query endpoint, and redirects active development to a separately owned fork. See [[source-github-sync-engine]] and [[changelog-github-sync-engine]].

### Stripe Apps

`stripe/stripe-apps` provides manifest schemas and examples for embedding custom UI extensions in the Stripe Dashboard. The retained `default-branch@9b14b71` baseline covers standard, local-development, and extension manifests plus a full-page React example. The example is fully mock-backed, its manifest drifts from the retained standard schema, and payment-related permission enums do not establish a live Checkout flow or merchant eligibility. See [[source-github-stripe-apps]], [[changelog-github-stripe-apps]], and [[stripe-apps]].

### Stripe CLI

Latest curated release: `stripe-cli@1.55.15`; all earlier releases preserved. History and limitations: [[source-github-stripe-cli]], [[changelog-github-stripe-cli]].

`stripe-cli@1.50.0` is Stripe's command-line developer and test tool for direct API requests, fixtures, synthetic event triggers, local webhook forwarding, request-log streaming, and account or sandbox contexts. Its embedded trigger payloads are test recipes rather than canonical API lifecycle evidence. The exact `1.50.0` release note adds agent identity metadata to telemetry; it does not establish the rest of the baseline as new in that release. See [[source-github-stripe-cli]], [[changelog-github-stripe-cli]], and [[stripe-cli]].

The additive `1.50.1` ingest adds exact OAuth access-service destination checks, disabled redirects and trusted browser-host checks, attempted old-session revocation on `--new-session`, error categories, raw agent-host telemetry, and internal proxy/Unix-socket routing. It does not establish a new merchant checkout capability. Feedback-command and credential-RPC details remain outside the retained capsule. See [[source-github-stripe-cli]] and [[changelog-github-stripe-cli]].

### Link CLI for Agents

`@stripe/link-cli@0.13.0` is a separate consumer-wallet tool for agents, not the merchant developer Stripe CLI. It uses user-approved Link spend requests to issue a virtual card for standard checkout, a one-time Shared Payment Token for Stripe MPP `402` payments, or a merchant-bound Link Pay Token for supported AI-agent steering surfaces. It also exposes read-only financial-insight commands, local and HTTP MCP modes, and credential-file protections. The internal `@stripe/link-sdk` is private, and the retained Web Bot Auth code is not registered as a CLI command. See [[source-github-link-cli]], [[changelog-github-link-cli]], and [[stripe-link-cli]].

### Stripe PHP SDK

Latest additive ingest: `stripe-php@23.1.0`, API `2026-11-18.endive`, PHP 7.4+. Updates the API pin, preserves custom API bases during pagination, and drops keys from serialized clients and clients from serialized notifications. The 22.0.0 Endive migration and earlier v21 evidence remain in [[source-github-stripe-php]] and [[changelog-github-stripe-php]].

`stripe-php@21.2.0` is Stripe's retained server-side PHP SDK baseline, pinned to Stripe API `2026-07-29.dahlia` and requiring PHP 7.2+. It covers Checkout, PaymentIntents, SetupIntents, Payment Links, subscriptions, webhooks and event notifications, and Terminal server operations. Public webhooks still require signature verification; the v21.2.0 `WithoutVerification` helpers are only for previously verified or trusted payloads. See [[source-github-stripe-php]], [[changelog-github-stripe-php]], and [[stripe-php-sdk]].

### Stripe Node SDK

The cumulative Node server SDK evidence preserves v22 through `stripe@22.6.2` and now adds a full `stripe@23.0.0` baseline: Node20+, Endive API `2026-09-30.endive`, selected request-field/API removals, callback-client context binding fix, explicit subscription pause and generated checkout/Billing contracts. V22 webhook guards, request/upload hardening, coercion and idempotency findings remain versioned history. The v23 exact-SHA handler supplement addresses the earlier shallow-copy issue; source tracing is not live routing proof. Webhook zero-tolerance behavior differs between snapshot and thin parsers, and stale retry/pause comments remain flagged. See [[source-github-stripe-node]], [[changelog-github-stripe-node]], [[stripe-node-sdk]] and [[stripe-subscriptions]]. No account or payment-method eligibility is inferred.

### Express Checkout Element

Single component that renders multiple one-click payment buttons (Link, Apple Pay, Google Pay, PayPal, Klarna, Amazon Pay). Buttons are dynamically sorted by customer location. New payment methods activate from the Dashboard — no frontend changes needed. See [[stripe-express-checkout-element]].

### Stripe Checkout

Hosted payment page. Stripe creates the PaymentIntent and handles confirmation, events, and responses.

### Payment Links

Stripe-hosted shareable payment URLs, with no-code Dashboard creation and separate embedded/API integration routes. The captured create guide broadly describes Adaptive Pricing as enabled; the API-only US automatic-surcharge private preview is incompatible with it and excludes subscriptions. Payment-method availability and preview access remain qualified. See [[source-stripe-payment-links]].

> [!warning] Contradiction
> The create guide’s broad Adaptive Pricing wording must retain the separate dated surcharge-preview exception. Link creation, a persistent QR code and checkout completion alone do not establish payment success or settlement; delayed methods require the documented payment confirmation and fulfillment handling. See [[stripe-payment-links]] and [[source-stripe-payment-links]].

**3 sharing surfaces**: direct URL (email/SMS/social), embeddable buy button (`<stripe-buy-button>` web component), QR code (never expires).

**Key customization**: payment limits (`restrictions.completed_sessions.limit`), adjustable quantities, custom fields (text/number/dropdown), address/phone/name collection, Stripe Tax, ToS consent, custom domain (`pay.example.com` instead of `buy.stripe.com`), UTM tracking + `client_reference_id` for reconciliation.

**Supports subscriptions** via recurring price; Smart Retries + reminders apply to subscription links only.

See [[stripe-payment-links]].

### Subscriptions & Invoicing

Recurring billing via Subscription objects. Also supports standalone Invoicing.

### Events & Webhooks

`Event` objects represent activity such as a Charge succeeding or failing. The API tour describes prewritten responses for parts of Checkout and Payment Links, while merchant fulfillment still follows documented payment-outcome handling; a completed Session may precede success for delayed methods. See [[source-stripe-api-tour]] and [[source-stripe-payment-links]].

## Android SDK 23.25.0 Update

The additive `stripe-android@23.25.0` delta adds Touch 'n Go/TrueMoney API declarations and an Onramp card-funding display getter. PaymentSheet method support and address-discard confirmation remain announcement-qualified; eligibility, request routing and UI behavior are not execution-tested. The newer changelog backdates Link email OTP/MFA support to 23.24.0; preserve that attribution without calling it a new 23.25.0 feature. All earlier SDK history remains in [[source-github-stripe-android]], [[changelog-github-stripe-android]] and [[stripe-android-sdk]].

The following `23.25.1` delta announces a Link-return PaymentSheet error-display fix and adds a retained AndroidX WebKit dependency declaration, not a new payment/authentication API. The relevant fix implementation and exact resolved WebKit version remain outside the capsule; all earlier Android history is preserved. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

The `23.25.2` Android delta records Stripe's PaymentSheet warm-up freeze fix announcement and the retained experimental Onramp presenter change: successful configuration is documented and restoration is no longer called by `createPresenter()`. The patch also adjusts Identity build declarations. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

The `23.26.0` Android delta moves PaymentSheet/FlowController's builder API configuration to public preview and preserves beta settings when copying it. Klarna confirmation token options are private-preview declarations and release notes, not source-verified serialization. Bank visibility and PaymentSheet Activity retention fixes remain announcements. [[source-github-stripe-android]] [[changelog-github-stripe-android]]

## API Deprecations

| API | Dated documentation |
| --- | --- |
| Sources API for local payment methods | The April and November 2026 Older APIs captures describe planned removal of acceptance through Sources and direct users to migrate. |
| Sources API for cards and legacy Cards | The November Older APIs overview says Sources card acceptance is deprecated with no then-current shutoff plan. The separate November transition guide describes planned removal and required migration. |
| Charges API | The November Charges guides describe planned removal of card-payment creation and direct new integrations to Checkout or PaymentIntents. Charge reads and refunds have separate documentation. |
| Legacy ACH | The November dedicated legacy ACH guide bars new onboarding, directs new integrations to ACH Direct Debit, and recommends migration for existing integrations. |

See [[source-stripe-legacy-apis]] for exact dates, source discrepancies, and migration routes.

## Core Philosophy

- **Everything is an object** — all activity (balance, subscriptions, payment methods) maps to an API object, even Dashboard actions
- **Objects are state machines** — track process state via `status` field
- **Integrations are cooperating objects** — combine PaymentIntent + PaymentMethod + Charge + Event + Customer etc.

## Integration guide routes

| Path | Who controls flow |
| --- | --- |
| Payment Intents (direct) | Developer |
| Stripe Elements | Developer (UI) + Stripe (PCI) |
| Stripe Checkout | Stripe |
| Payment Links | Stripe (no-code) |
| Subscriptions/Invoicing | Developer + Stripe |

The API tour links five guides—Payment Links, Checkout, Subscriptions, Invoicing and Payment Intents—and describes Elements separately as UI within integrations. The table groups products for orientation; it is not an exhaustive taxonomy. See [[source-stripe-api-tour]].

### Stripe.js 10.2.0 Payment Element layout migration and Checkout actions

The typed `update()` layout no longer accepts `defaultCollapsed` or `paymentMethodLogoPosition` in inline objects; set those at creation. Checkout Elements gains name actions and Contact Details lookup without adding those APIs to Checkout Form. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.2.1 Beta Pricing SDK and Canary Islands tax ID

The beta browser Pricing SDK adds typed currency selection, localized price lookup and pricing tokens; Canary Islands NIF enters the Checkout and Tax ID Element unions. See [[stripe-pricing-sdk]] and [[stripe-tax-id-element]]. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.3.0 Beta Payment Element field state

The beta Payment Element `fieldchange` declaration exposes field state and nested validation errors, not raw values or payment success. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js unreleased shipping and Checkout Form changes

After stable `10.5.1`, `default-branch@d733afe` requires a shipping decision in each lower-level Payment Request `updateWith()` call. See [[source-github-stripe-js#Payment Request shipping at d733afe|the TypeScript example]]. The same comparison revises [[stripe-checkout#Checkout Form access at d733afe (unreleased)|Checkout Form access guidance]] without changing the API. The compact layout still needs beta access. This branch evidence does not replace the stable release.

### Stripe.js 10.5.1 Elements update errors

When an integration changes the displayed amount with `elements.update()`, check the returned `error` or the `update-end` event before continuing. The new result type can break wrappers that directly return the SDK promise as `Promise<void>`. This is a TypeScript change for ordinary [[stripe-elements]], not a change to Checkout Sessions or payment confirmation. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.5.0 Card wallet types and Checkout Form amount summary

Narrows `PaymentMethod.Card.wallet` to a typed nullable object and adds `features.amountSummary.expanded` for Checkout Form creation. The Endive loader remains unchanged; the declarations do not establish hosted rollout. See [[source-github-stripe-js]], [[changelog-github-stripe-js]], [[stripe-wallets]] and [[stripe-checkout]].

### Stripe.js 10.4.0 Billing names and Checkout Sessions Express Checkout availability

Adds optional billing-name types to Payment Element and Checkout Form, and the availability-change overload to Checkout Sessions Express Checkout. The Endive loader remains unchanged. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 10.1.0 Loader and Typed Delta

`@stripe/stripe-js@10.1.0` fixes 10.0.0 shared-loader concurrency by caching the in-flight constructor load including its single retry. Public calls still create separate Stripe instances; payment operations are not retried. Adds accordion trigger normal/selected/hover appearance colors and WeChat Pay direct-confirmation `mobile_web` typing. Endive and runtime/eligibility boundaries remain unchanged. README train table is corrected but its manual Dahlia URL remains stale. See [[source-github-stripe-js]], [[changelog-github-stripe-js]], [[stripe-elements]] and [[stripe-wallets]].

### Stripe.js 10.0.0 Endive Baseline

`@stripe/stripe-js@10.0.0` targets Endive, removes Payment Request Button declarations and explicit mode-based Elements payment-method-list fields, and adds Pay by Bank confirmation/BLIK setup typing. The lower-level PaymentRequest API remains. Its single script-load retry does not retry payment operations; a missing shared in-flight cache creates a version-specific concurrency risk, separate from the standard entrypoint cache. README train guidance is stale. Existing v8/v9 history, source count, eligibility and hosted-runtime boundaries remain. See [[source-github-stripe-js]] and [[changelog-github-stripe-js]].

### Stripe.js 9.17.0 Consent Types

`@stripe/stripe-js@9.17.0` adds optional beta pre-collected consent evidence to four Financial Connections/bank-account collection methods. It does not guarantee skipping the consent pane, establish an ACH mandate, or change the loader. See [[source-github-stripe-js]] and [[stripe-ach-direct-debit]].

## React Stripe.js 7.0.1 Update

Fixes wrapper attribution for Embedded Checkout by passing the Stripe instance rather than its ref to registration. Public entrypoints and peer ranges are unchanged. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js demo at 9bc4341 (unreleased)

The [[source-github-react-stripe-js#Checkout Form demo at 9bc4341|Checkout Form demo]] drops the loader beta flag and client-secret logging. This is an example change only. The latest ingested release is `8.0.1`, and [[stripe-checkout#React Checkout Form demo at 9bc4341 (unreleased)|compact layout remains a private preview]].

## React Stripe.js 8.0.1

`8.0.1` corrects registry login instructions for package maintainers. Merchants upgrading from `8.0.0` have no checkout migration. The Stripe.js minimum remains `10.3.0`, but the Checkout Form amount summary option first compiled with `10.5.0` in the tested versions. See [[source-github-react-stripe-js#Checkout Form compatibility in 8.0.1|the compatibility checks]].

## React Stripe.js 8.0.0 Disclosure Migration

Version `8.0.0` removes the root `FinancialAccountDisclosure` export in favor of the existing `TreasuryDisclosure`. The replacement's source, Checkout Form forwarding and peer ranges are unchanged from 7.1.0. See [[stripe-financial-account-disclosures]], [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js 7.1.0 Update

Adds beta React pricing providers/hooks and Payment Element field state callbacks. Stripe.js peers rise to `>=10.3.0 <11.0.0`; React/React DOM ranges are unchanged. See [[stripe-pricing-sdk]] and [[stripe-elements]]. See [[source-github-react-stripe-js]] and [[changelog-github-react-stripe-js]].

## React Stripe.js 7.0.0 Update

The full `@stripe/react-stripe-js@7.0.0` baseline removes the Payment Request Button React wrapper/types/demos and requires Stripe JS `>=10.0.0 <11.0.0`. React/React DOM peers still permit `>=16.8.0 <20.0.0`; React 19 is the development baseline, not the sole allowed consumer version. Standard Elements gains a scoped initialization guard and Checkout hooks retain provider-kind errors. Deprecated `useCheckout()` is still exported despite its stale promised-v7-removal comment; prefer provider-specific hooks. Migration to retained Express Checkout is not just a component rename. Prior history, source count and underlying hosted-runtime/eligibility limits remain intact. See [[source-github-react-stripe-js]], [[changelog-github-react-stripe-js]] and [[stripe-express-checkout-element]].

## React Stripe.js 6.11.0 Update

React binding update: `@stripe/react-stripe-js@6.11.0` improves Checkout initialization-error reporting and separates SDK context from session changes, with memoized hook results. Peer ranges remain unchanged; no automatic retry or new payment capability is added. Earlier release history is retained in [[source-github-react-stripe-js]].

## Sources

- [[source-stripe-changelog-endive-2026-12-16-ach-debit-controls-spending-mandates-financial-account-flow-settings]] — Stripe Treasury Money Management v2 `2026-12-16.preview` release note on external ACH debit controls and Spending Mandates for `storage` Financial Accounts.
- [[source-stripe-changelog-endive-2026-12-16-add-address-element-phone-collection-to-checkout]] — Stripe `2026-12-16.endive` release note on collecting a required phone number through one billing or shipping Address Element with the Checkout Sessions API.
- [[source-stripe-changelog-endive-2026-12-16-add-browser-binding-to-billing-portal-configurations]] — Stripe `2026-12-16.endive` release note on optional browser binding for hosted Customer Portal sessions through Configuration Create and Update.
- [[source-stripe-changelog-endive-2026-12-16-adds-a-specific-failure-reason-for-transaction-limit-errors-on-payout-intents]] — Stripe Money Management v2 `2026-12-16.endive` release note on identifying sender amount limit failures on Payout Intents for the selected rail.
- [[source-stripe-changelog-endive-2026-12-16-adds-appeal-method-to-the-dispute-object]] — Stripe API `2026-12-16.endive` release note on reading the appeal stage and submission method separately from the original chargeback response on a Dispute.
- [[source-stripe-changelog-endive-2026-12-16-adds-card-parameters-to-osi-and-pom-api]] — Stripe Money Management v2 `2026-12-16.endive` release note on submitting card details when creating or updating Outbound Setup Intents and the additional access required.
- [[source-stripe-changelog-endive-2026-12-16-adds-off-session-payments-resource-in-api-v2-public-preview]] — Stripe’s `2026-12-16.preview` release note introduces v2 `OffSessionPayment` and covers migration from `Payment Intents` and REST and SDK upgrades.
- [[source-stripe-changelog-endive-2026-12-16-adds-payment-record-support-for-refunds-in-public-preview]] — Stripe `2026-12-16.preview` changelog for creating and filtering Refunds by Payment Record ID with Off-Session Payments API or Orchestration access.
- [[source-stripe-changelog-endive-2026-12-16-adds-semantic-events]] — Stripe `2026-12-16.endive` release note on over 100 semantic thin v2 events, optional milestone subscriptions and SDK upgrades.
- [[source-stripe-changelog-endive-2026-12-16-adds-sepa-instant-network-support-for-outbound-flows]] — Stripe Global Payouts `2026-12-16.preview` release note on SEPA Instant network preferences for Outbound Transfers and Outbound Payment Quotes and estimated network fees.
- [[source-stripe-changelog-endive-2026-12-16-adds-support-for-wero-a-pan-european-payment-method]] — Stripe `2026-12-16.endive` release note on Wero bank-redirect integration, manual capture, five customer countries and API upgrades
- [[source-stripe-changelog-endive-2026-12-16-balance-settings-api-settlement-currency-management-ga]] — December 16, 2026 Stripe changelog announcing general availability of `Balance Settings API` settlement currency management for own and connected accounts and required response fields in `2026-12-16.preview`.
- [[source-stripe-changelog-endive-2026-12-16-bank-account-token-to-payment-method]] — Stripe `2026-12-16.endive` changelog on general availability of `us_bank_account.token` for creating US bank account payment methods from bank account tokens obtained through manual entry in a Financial Connections Session.
- [[source-stripe-changelog-endive-2026-12-16-billing-cycle-anchor-timestamp-update]] — Stripe `2026-12-16.preview` changelog for flexible-mode Subscription anchor timestamp updates, paused Subscription resumes and invoice previews.
- [[source-stripe-changelog-endive-2026-12-16-blik-deferred-payments]] — Stripe `2026-12-16.endive` release note covering deferred BLIK payments in the Payment Element and server-side finalization with a `ConfirmationToken`.
- [[source-stripe-changelog-endive-2026-12-16-contracts-api]] — Stripe Billing Contracts API `2026-12-16.preview` public preview release note for negotiated billing, contract lifecycle, term retrieval and integration upgrades.
- [[source-stripe-changelog-endive-2026-12-16-create-disabled-event-destinations]] — Stripe API v2 `2026-12-16.endive` release note on creating disabled event destinations, the enabled default and upgrade steps.
- [[source-stripe-changelog-endive-2026-12-16-elements-update-error-handling]] — December 16, 2026 Endive release note on Stripe.js `elements.update()` error results in `dahlia` and later, the earlier-version `update-end` fallback and partial updates.
- [[source-stripe-changelog-endive-2026-12-16-enable-proof-of-registration-submission-upon-account-creation]] — Stripe `2026-12-16.endive` release note for Connect platforms submitting proof of registration at v1 `Account` creation and supplying a signer by subsequent update.
- [[source-stripe-changelog-endive-2026-12-16-global-payouts-sepa-instant-network-support]] — Stripe `2026-12-16.endive` release note on configuring SEPA Instant for eligible EU recipients and selecting it on Global Payouts `OutboundPayment` and `PayoutIntent` requests.
- [[source-stripe-changelog-endive-2026-12-16-invoice-parent-contract-details]] — Stripe `2026-12-16.preview` release note on identifying contract-generated invoices, invoice items and line items and previewing or listing invoices by contract.
- [[source-stripe-changelog-endive-2026-12-16-is-free-trial-radar-options]] — Stripe `2026-12-16.endive` release note on the Radar free trial indicator and value precedence when creating or confirming PaymentIntents and SetupIntents.
- [[source-stripe-changelog-endive-2026-12-16-launches-the-terminal-deploy-api-for-general-availability]] — Stripe Terminal `2026-12-16.endive` release note on general availability of API app deployment and removal for Apps on Devices users and migration from preview.
- [[source-stripe-changelog-endive-2026-12-16-non-controlled-accounts-in-accounts-v2]] — Stripe `2026-12-16.endive` release note for platforms listing, retrieving and making limited updates to non-controlled connected accounts in Accounts v2.
- [[source-stripe-changelog-endive-2026-12-16-one-time-vipps-payments-public-preview]] — Stripe `2026-12-16.preview` changelog for the one-time Vipps public preview, business eligibility, capture options and separate recurring private preview.
- [[source-stripe-changelog-endive-2026-12-16-opens-external-network-token-support-for-card-payments-to-public-preview]] — Stripe `2026-12-16.preview` release note on public preview access and API and SDK upgrades for externally vaulted Visa and Mastercard network tokens.
- [[source-stripe-changelog-endive-2026-12-16-outbound-setup-intents-create-from-financial-connections]] — Stripe Money Management v2 `2026-12-16.preview` release note on creating Outbound Setup Intents from Financial Connections Account IDs and the `usage_intent` default.
- [[source-stripe-changelog-endive-2026-12-16-payment-evaluations-card-testing-and-bot-signals]] — Stripe `2026-12-16.endive` release note on requesting card testing and bot signals when creating Radar Payment Evaluations, including Radar Pro and Radar Session requirements for `bot`.
- [[source-stripe-changelog-endive-2026-12-16-payment-record-failure-details]] — Stripe `2026-12-16.preview` release note on diagnosing payment failures by attempt and reading failure details for the latest attempt on `PaymentRecord`.
- [[source-stripe-changelog-endive-2026-12-16-pix-payment-details-qr-code-preview-removal]] — Stripe API `2026-12-16.endive` changelog for Pix bank transaction ID and PaymentIntent QR code response fields leaving preview, with SDK exceptions.
- [[source-stripe-changelog-endive-2026-12-16-settlement-currency-management-via-balance-settings-ga]] — December 16, 2026 `2026-12-16.endive` changelog for Balance Settings settlement currency updates on own and Connect connected accounts and the bank account requirement for payouts.
- [[source-stripe-changelog-endive-2026-12-16-subscription-invoice-revisions]] — December 16, 2026 Endive release note on the public preview for revising finalized subscription invoices in the Stripe Dashboard and Invoices API.
- [[source-stripe-changelog-endive-2026-12-16-subscriptions-billing-cycle-anchor-timestamp-error]] — Stripe `2026-12-16.endive` changelog for invalid billing cycle anchor timestamps on subscription updates and invoice previews.
- [[source-stripe-changelog-endive-2026-12-16-terminal-server-driven-surcharging-preview]] — December 16, 2026 Stripe Terminal release note for `2026-12-16.preview` covering server-driven surcharging in public preview, private-preview migration and connected-account currency handling.
- [[source-stripe-changelog-endive-2026-12-16-v2-reject-unreject-apis]] — Stripe `2026-12-16.endive` release note on Accounts v2 `Reject` and `Unreject` for platforms responsible for connected-account losses, including payout preservation and reversal limits.
- [[source-stripe-js-appendix-supported-locales]] — December 29, 2026 Stripe.js appendix on choosing locale tags for Elements and Checkout, including product-specific Portuguese display and Arabic and Hebrew support.
- [[source-stripe-js-custom-checkout-checkout-form-set-view]] — December 29, 2026 Stripe.js reference for `checkoutForm.setView()` and view selection in the private-preview compact embedded form.
- [[source-stripe-js-custom-checkout-create-billing-address-element]] — December 29, 2026 Stripe.js Checkout Elements reference for creating a Billing Address Element, configuring phone collection and choosing autocomplete settings.
- [[source-stripe-js-custom-checkout-create-form]] — December 29, 2026 Stripe.js browser reference for `checkoutFormSdk.createForm()` and embedded Express Checkout settings for Klarna display and button styling.
- [[source-stripe-js-custom-checkout-element-events-on-availablepaymentmethodschange]] — December 29, 2026 Stripe.js Checkout Elements reference for `availablepaymentmethodschange` on initial render and subsequent changes to available payment methods.
- [[source-stripe-js-custom-checkout-update-phone-number]] — December 29, 2026 Stripe.js Checkout reference for setting or clearing the customer’s phone number with `actions.updatePhoneNumber` before confirmation.
- [[source-stripe-js-deprecated-confirm-payment-intent]] — December 29, 2026 Stripe.js reference for the non-Element `confirmPaymentIntent` variant, the `dahlia` error and migration to `confirmCardPayment` with manual next actions.
- [[source-stripe-js-deprecated-confirm-payment-intent-element]] — December 29, 2026 Stripe.js reference for the deprecated `confirmPaymentIntent` Element overload, the `dahlia` error and migration to `confirmCardPayment` with manual next-action handling.
- [[source-stripe-js-deprecated-confirm-setup-intent]] — December 29, 2026 Stripe.js reference for the non-Element `confirmSetupIntent` variation, the `dahlia` error and migration to `confirmCardSetup` with manual next actions.
- [[source-stripe-js-deprecated-handle-card-payment]] — December 29, 2026 Stripe.js reference for the existing-card `handleCardPayment` variation, its `dahlia` error and migration to `confirmCardPayment`.
- [[source-stripe-js-deprecated-handle-card-payment-element]] — December 29, 2026 Stripe.js reference for the legacy `handleCardPayment` Element overload, its `dahlia` error and migration to `confirmCardPayment`.
- [[source-stripe-js-deprecated-handle-card-setup]] — December 29, 2026 Stripe.js reference for `handleCardSetup` without an Element, the `dahlia` error and migration to `confirmCardSetup`.
- [[source-stripe-js-deprecated-handle-card-setup-element]] — December 29, 2026 Stripe.js reference for the deprecated `handleCardSetup` Element overload, its `dahlia` error boundary and migration to `confirmCardSetup`.
- [[source-stripe-js-deprecated-handle-fpx-payment]] — December 29, 2026 Stripe.js browser reference for legacy FPX confirmation with a positional `fpxBank` Element and the `handleFpxPayment` error starting in `dahlia`.
- [[source-stripe-js-element]] — December 29, 2026 Stripe.js browser reference for individual Elements, Express Checkout billing and overflow defaults, Apple Pay shipping responses and Address Element lookup.
- [[source-stripe-js-elements-object-create-express-checkout-element]] — December 29, 2026 Stripe.js reference for ordinary `elements.create('expressCheckout', options)`, including row overflow and billing address defaults.
- [[source-stripe-js-elements-object-create-without-intent]] — December 29, 2026 Stripe.js browser reference for creating an Elements group without an Intent, including setup-mode amounts and PayPal capture options.
- [[source-stripe-js-elements-object-get-address-element]] — December 29, 2026 Stripe.js reference for retrieving an existing Address Element with `elements.getElement` and selecting its `mode`.
- [[source-stripe-js-elements-object-update-payment-element]] — December 29, 2026 Stripe.js browser reference for updating an existing Payment Element and letting Stripe select its layout with `layout: 'auto'`.
- [[source-stripe-js-embedded-checkout]] — December 29, 2026 Stripe.js browser reference for embedded Checkout page creation, client secret selection, completion callbacks and instance lifecycle.
- [[source-stripe-js-embedded-checkout-create]] — December 29, 2026 Stripe.js browser reference for creating an embedded Checkout instance, choosing one client secret option and handling Session completion.
- [[source-stripe-js-embedded-checkout-destroy]] — December 29, 2026 Stripe.js browser method reference for destroying embedded Checkout and creating a replacement with `stripe.createEmbeddedCheckoutPage`.
- [[source-stripe-js-issuing-retrieve-issuing-card]] — December 2026 Stripe.js method reference for `stripe.retrieveIssuingCard` in Issuing Elements and the `issuing_elements_2` requirement when initializing with any betas.
- [[source-stripe-js-payment-intents-confirm-affirm-payment]] — December 29, 2026 Stripe.js reference for `stripe.confirmAffirmPayment`, account-specific shipping requirements and authorization redirects.
- [[source-stripe-js-payment-intents-confirm-blik-payment]] — December 29, 2026 Stripe.js reference for `stripe.confirmBlikPayment`, the nested BLIK code, form error recovery and manual confirmation checks.
- [[source-stripe-js-payment-intents-confirm-fpx-payment]] — December 29, 2026 Stripe.js `stripe.confirmFpxPayment` reference for self-collected FPX bank codes, PaymentMethod inputs and authorization redirects
- [[source-stripe-js-payment-intents-confirm-ideal-payment]] — December 2026 Stripe.js reference for `stripe.confirmIdealPayment`, self-collected iDEAL bank data, authorization redirects and optional SEPA Direct Debit setup
- [[source-stripe-js-payment-intents-confirm-sepa-debit-payment]] — December 29, 2026 Stripe.js browser reference for `stripe.confirmSepaDebitPayment`, PaymentMethod inputs and off-session reuse.
- [[source-stripe-js-payment-intents-confirm-us-bank-account-payment]] — December 2026 Stripe.js reference for confirming ACH Direct Debit PaymentIntents with `stripe.confirmUsBankAccountPayment`, including the corrected account type spelling and unchanged default.
- [[source-stripe-js-payment-intents-confirm-wechat-pay-payment]] — December 29, 2026 Stripe.js web reference for confirming a WeChat Pay PaymentIntent with an attached PaymentMethod ID and the `web` client setting.
- [[source-stripe-js-payment-methods]] — December 2026 Stripe.js browser reference for both `stripe.createPaymentMethod` forms and changes to the documented FPX and iDEAL inputs.
- [[source-stripe-js-react-stripe-js-checkout-billing-address-element]] — December 29, 2026 React Stripe.js Checkout `BillingAddressElement` reference for billing address updates, phone collection and callback arguments.
- [[source-stripe-js-react-stripe-js-checkout-checkout-provider]] — December 29, 2026 React Stripe.js `CheckoutElementsProvider` reference for nullable `stripe` inputs, saved payment method defaults and Adaptive Pricing setup.
- [[source-stripe-js-react-stripe-js-checkout-confirm]] — December 29, 2026 React Stripe.js reference for confirming a Checkout Session, including phone collection prerequisites, the Address Element exception and redirect behavior.
- [[source-stripe-js-react-stripe-js-checkout-express-checkout-element]] — December 29, 2026 React Stripe.js Checkout reference for `ExpressCheckoutElement` button layout, payment method configuration and event callbacks.
- [[source-stripe-js-react-stripe-js-checkout-shipping-address-element]] — December 29, 2026 React Stripe.js Checkout reference for `ShippingAddressElement` phone collection and the `onReady` and `onLoaderStart` arguments.
- [[source-stripe-js-react-stripe-js-checkout-update-phone-number]] — December 29, 2026 React Stripe.js Checkout reference for `updatePhoneNumber`, Session phone collection and avoiding conflicting phone sources at confirmation.
- [[source-stripe-js-react-stripe-js-checkout-use-checkout]] — December 29, 2026 React Stripe.js `useCheckout` reference for the deprecated hook’s loading, error and success states and provider-specific replacements.
- [[source-stripe-js-react-stripe-js-checkout-form-checkout-form-provider]] — December 29, 2026 React Stripe.js `CheckoutFormProvider` reference for embedded form setup, nullable `stripe` promises and the Checkout Session client secret.
- [[source-stripe-js-react-stripe-js-elements-elements-provider]] — December 29, 2026 React Stripe.js `Elements` provider reference covering nullable `stripe` inputs, immediate child rendering and hook readiness.
- [[source-stripe-js-react-stripe-js-elements-elements-provider-without-intent]] — December 29, 2026 React Stripe.js `Elements` provider reference for rendering without an Intent, nullable hooks and mode-specific amounts.
- [[source-stripe-js-react-stripe-js-elements-express-checkout-element]] — December 29, 2026 React Stripe.js reference for `ExpressCheckoutElement` inside `Elements`, covering button overflow, billing address defaults and the `onReady` payload.
- [[source-stripe-js-react-stripe-js-elements-other-iban-element]] — December 29, 2026 React Stripe.js `IbanElement` reference covering SEPA IBAN collection, placeholder defaults and the `onReady` argument.
- [[source-stripe-js-react-stripe-js-elements-other-payment-request-button-element]] — React `PaymentRequestButtonElement` reference for Stripe.js `dahlia` or earlier with `@stripe/react-stripe-js` 6.x, covering callback arguments and migration to Express Checkout.
- [[source-stripe-js-react-stripe-js-elements-payment-element]] — December 29, 2026 React Stripe.js `PaymentElement` reference for the standard `Elements` provider, callback arguments, layout and Apple Pay deferred payment options.
- [[source-stripe-payments-mobile-external-payment-methods]] — December 29, 2026 Mobile Payment Element selector marking external payment methods guidance deprecated and directing developers to Add custom payment methods.

- [[source-stripe-payments-checkout-express-checkout-element]] — December 29, 2026 web integration guide for one-click payments with the Express Checkout Element and Checkout Sessions, covering Session method controls and confirmation in JavaScript and React.
- [[source-stripe-payments-checkout-save-customer-payment-methods]] — December 29, 2026 Payment Element guide to saving and redisplaying payment methods with Checkout Sessions, external consent and subscription removal safeguards.
- [[source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-446e168219]] — Android Mobile Checkout Elements private-preview guide to automatic tax, shipping address updates and Session totals, with a `2026-12-16.preview` Checkout Session example.
- [[source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-32408288dc]] — iOS Mobile Checkout Elements private-preview guide to automatic tax, shipping or billing address collection and Session totals, with a one-time payment example on API `2026-12-16.preview`.
- [[source-stripe-payments-mobile-checkout-sessions-collect-taxes-variant-59bf2e349f]] — React Native Mobile Checkout Elements private-preview guide to automatic tax, custom shipping address updates and Session totals, with a `2026-12-16.preview` one-time purchase example.
- [[source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-446e168219]] — Android private-preview guide to accepting one-time Checkout Sessions payments with Google Pay and Link on API `2026-03-25.preview` or later preview versions, including wallet eligibility and automatic express confirmation.
- [[source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-32408288dc]] — iOS private-preview guide to accepting one-time express wallet payments with Checkout Sessions on API `2026-03-25.preview` or later preview versions, including Apple Pay and Link eligibility and automatic confirmation.
- [[source-stripe-payments-mobile-checkout-sessions-express-checkout-element-accept-a-payment-variant-59bf2e349f]] — React Native private-preview guide to accepting one-time express wallet payments with Checkout Sessions on `2026-03-25.preview` or later preview versions, including Link restrictions and separate Payment Element confirmation.
- [[source-stripe-payments-mobile-save-during-payment-variant-48618a550f]] — December 2026 Android Payment Sheet guide for saving payment details during a purchase, with SDK 24.2.0 examples, CustomerSession setup and later off-session charges.
- [[source-stripe-payments-mobile-save-during-payment-variant-fd597f397d]] — December 2026 iOS Payment Sheet guide for saving eligible payment methods during a purchase with a Customer and attempting later off-session charges.
- [[source-stripe-payments-mobile-save-during-payment-variant-dac5c9962b]] — December 2026 React Native Payment Sheet guide for saving eligible payment details during an in-app purchase and attempting a later off-session charge.
- [[source-stripe-payments-off-session-payments-orchestration]] — Stripe Orchestration private-preview guide for routing off-session card payments, with a `2026-12-16.preview` server-side example and post-attempt Dashboard and `PaymentRecord` checks.
- [[source-stripe-payments-use-cases-get-started]] — December 29, 2026 use-case guide for choosing Payment Links, full-page Checkout, custom Elements, in-person payments, billing and platform integrations.
- [[source-stripe-quotes-create]] — December 29, 2026 Stripe Dashboard and API guide to creating, finalizing, emailing and accepting quotes for one-time invoices and subscriptions.
- [[source-stripe-stripe-apps-patterns]] — Stripe Apps design pattern overview covering Dashboard placements and settings sign-in for apps with neither a drawer nor a full-page view.
- [[source-stripe-changelog-endive-2026-10-28-adds-intended-submission-method-for-disputes]] — Stripe `2026-10-28.endive` API release note on setting `intended_submission_method` when updating a dispute and choosing when manual submission applies.
- [[source-stripe-changelog-endive-2026-10-28-adds-payment-intent-data-configuration-when-updating-checkout-sessions]] — Stripe `2026-10-28.endive` changelog for configuring `payment_intent_data` on active payment-mode Checkout Session updates with Elements.
- [[source-stripe-changelog-endive-2026-10-28-alternative-requirements-accounts-v2-api]] — Stripe `2026-10-28.endive` release note on identifying and completing alternative onboarding requirements for each Accounts v2 Account.
- [[source-stripe-changelog-endive-2026-10-28-card-on-file-usage-indicators-support]] — Stripe `2026-10-28.endive` API changelog for card-on-file usage declarations when saving cards and charging saved cards off-session.
- [[source-stripe-changelog-endive-2026-10-28-connect-embedded-components-ordering-terminal-hardware]] — Stripe Connect `2026-10-28.endive` release note on embedding Terminal hardware shopping and order management for connected accounts.
- [[source-stripe-changelog-endive-2026-10-28-customer-portal-subscription-pausing]] — Stripe `2026-10-28.endive` release note on enabling subscription pausing and directing customers to a specific subscription’s pause flow in the redesigned customer portal
- [[source-stripe-changelog-endive-2026-10-28-data-api]] — Stripe `2026-10-28.preview` release note on `/v2/data` SQL queries, Stripe-defined reports and migration from Sigma and earlier Reporting APIs.
- [[source-stripe-changelog-endive-2026-10-28-error-code-billing-cycle-trial-end-validation-subscriptions]] — Stripe `2026-10-28.endive` changelog for billing cycle anchor and trial end validation errors on subscription updates and invoice previews.
- [[source-stripe-changelog-endive-2026-10-28-evidence-submission-appeal-dispute-decisions]] — Stripe API `2026-10-28.endive` release note on staging and submitting appeal evidence through Dispute updates for eligible cases.
- [[source-stripe-changelog-endive-2026-10-28-evidence-submission-method-property-disputes]] — Stripe API `2026-10-28.endive` release note on reading the original chargeback’s evidence submission method from Dispute objects and dispute webhooks.
- [[source-stripe-changelog-endive-2026-10-28-financial-addresses-v2-api]] — Stripe Money Management `2026-10-28.endive` release note on creating, retrieving and listing financial addresses to receive funds in financial accounts.
- [[source-stripe-changelog-endive-2026-10-28-global-payouts-capabilities-accounts-api-v2]] — Stripe’s `2026-10-28.endive` release note covers Accounts v2 recipient capabilities and migration to per-currency payout defaults for Global Payouts.
- [[source-stripe-changelog-endive-2026-10-28-inbound-transfers-v2-api]] — Stripe `2026-10-28.endive` release note covering Inbound Transfers v2 ACH Direct Debit funding, six transfer events and upgrade steps.
- [[source-stripe-changelog-endive-2026-10-28-invoice-settings-parameters-checkout-sessions-payment-links-subscriptions]] — Stripe `2026-10-28.endive` changelog for subscription invoice settings on Checkout Session creation and Payment Link creation and updates.
- [[source-stripe-changelog-endive-2026-10-28-ousd-token-currency]] — Stripe `2026-10-28.endive` release note on reporting `ousd` for Charges, Payment Attempt Records and Payment Records, with SDK impact and upgrade steps.
- [[source-stripe-changelog-endive-2026-10-28-outbound-flows-api-support]] — Stripe Money Management API v2 `2026-10-28.endive` release note covering programmatic outbound payments, payout intents, recipient verification and upgrade steps.
- [[source-stripe-changelog-endive-2026-10-28-received-credits-v2-api]] — Stripe Money Management `2026-10-28.endive` release note on Received Credits v2 list and retrieve operations, lifecycle events and upgrade steps.
- [[source-stripe-changelog-endive-2026-10-28-refund-reference-klarna-paypal-afterpay]] — Stripe `2026-10-28.endive` changelog for Klarna, PayPal, and Afterpay Clearpay refund reference tracking in API responses and events.
- [[source-stripe-changelog-endive-2026-10-28-rtp-fednow-support-us-bank-transfer-network-types]] — Stripe `2026-10-28.endive` changelog for RTP and FedNow response values on US bank transfer Cash Balance Transactions.
- [[source-stripe-changelog-endive-2026-10-28-scalapay-payment-method-support-payment-links]] — Stripe `2026-10-28.endive` changelog for explicit Scalapay selection on Payment Link creation and update and the corresponding object field.
- [[source-stripe-changelog-endive-2026-10-28-semantic-thin-events-subscriptions-invoicing-financial-connections]] — Stripe `2026-10-28.endive` release note on optional migration to semantic API v2 thin events for subscriptions, invoicing and Financial Connections.
- [[source-stripe-changelog-endive-2026-10-28-sequra-payment-method-support-invoices-subscriptions]] — Stripe API `2026-10-28.endive` release note on SeQura installments for `send_invoice` invoices and subscriptions in Spain and authorization for each invoice.
- [[source-stripe-changelog-endive-2026-10-28-settlement-currency-management-balance-settings]] — October 28, 2026 `2026-10-28.preview` changelog for Balance Settings settlement currency updates and default currency lookup on connected and own accounts.
- [[source-stripe-changelog-endive-2026-10-28-smart-disputes-availability-validation]] — Stripe API `2026-10-28.endive` release note on submission-only Smart Disputes availability validation and HTTP 400 handling when updating a dispute.
- [[source-stripe-changelog-endive-2026-10-28-standalone-3ds-error-messages-and-webhook-events]] — Stripe `2026-10-28.endive` release note for Standalone 3DS Authentication webhooks, unsupported cards and retryable upstream errors.
- [[source-stripe-changelog-endive-2026-10-28-terminal-configuration-admin-menu-passcode]] — Stripe Terminal `2026-10-28.endive` release note on setting, retrieving and removing reader admin menu passcodes through Terminal Configuration.
- [[source-stripe-changelog-endive-2026-10-28-transaction-regulatory-receipts]] — Stripe Money Management v2 `2026-10-28.endive` release note on migrating hosted regulatory receipts to Transactions and refreshing receipt URLs.
- [[source-stripe-changelog-endive-2026-10-28-us-bank-account-external-token-parameter-support]] — Stripe `2026-10-28.preview` changelog for creating verified ACH Direct Debit payment methods with Plaid processor tokens, including Intent updates and upgrade steps.
- [[source-stripe-changelog-endive-2026-10-28-v2-financial-accounts-transactions-adjustments]] — Stripe `2026-10-28.endive` release note on Global Payouts Money Management v2 resources, the fee flow rename and List filter migration.
- [[source-stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-outbound-setup-intents]] — Stripe `2026-10-28.endive` release note on production version requirements for Global Payouts API v2 vaulted bank account credentials, Payout Methods and Outbound Setup Intents.
- [[source-stripe-changelog-endive-2026-10-28-wero-bank-redirect-payment-method-support]] — Stripe `2026-10-28.preview` release note on accepting Wero bank redirects, the three-country customer limit and API upgrade steps
- [[source-stripe-changelog-endive-2026-10-28-wire-network-value-fedwire-rename-financial-address-credit-simulations]] — Stripe Money Management v2 `2026-10-28.preview` release note on migrating the Financial Address credit simulation `network` parameter from `wire` to `fedwire` in a sandbox.
- [[source-stripe-changelog-endive-2026-11-18-additional-material-parameter-for-konbini-payments-accounts-v2-api]] — Stripe `2026-11-18.endive` changelog for submitting Konbini partner rejection information through Accounts v2 Create and Update.
- [[source-stripe-changelog-endive-2026-11-18-adds-custom-coupon-support-to-preview-sdks]] — Stripe `2026-11-18.preview` changelog for creating extension-backed Coupons directly in preview SDKs and upgrading integrations.
- [[source-stripe-changelog-endive-2026-11-18-adds-pix-payments-capability-to-the-accounts-api]] — Stripe `2026-11-18.endive` release note for platforms requesting and tracking Pix activation on eligible connected accounts through Accounts v2 Create and Update.
- [[source-stripe-changelog-endive-2026-11-18-adds-the-claimable-sandboxes-api-for-platforms]] — Stripe `2026-11-18.endive` release note for app-building platforms covering API v2 claimable sandbox creation, retrieval, onboarding link renewal and upgrade steps.
- [[source-stripe-changelog-endive-2026-11-18-adds-tron-as-a-supported-network-for-stablecoin-payments]] — Stripe `2026-11-18.endive` changelog for USDT payments over Tron and the `tron` crypto network value in payment details.
- [[source-stripe-changelog-endive-2026-11-18-apple-pay-global-payouts]] — Stripe `2026-11-18.preview` release note on registering Apple Pay for Global Payouts and using the Payout Method ID in a Payout Intent.
- [[source-stripe-changelog-endive-2026-11-18-automatic-tax-address-collection-precision]] — November 18, 2026 Endive changelog (`2026-11-18.endive`) for automatic tax address precision when creating Checkout Sessions with `ui_mode` set to `form`.
- [[source-stripe-changelog-endive-2026-11-18-billie-mb-way-nz-becs-direct-debit-capabilities-accounts-v2-api]] — Stripe `2026-11-18.endive` release note on Accounts v2 Merchant capability requests for Billie, MB WAY and NZ BECS Direct Debit, the `card_payments` prerequisite and validator updates.
- [[source-stripe-changelog-endive-2026-11-18-car-rental-and-lodging-industry-metadata]] — Stripe `2026-11-18.endive` release note on PaymentIntent car rental and lodging metadata and the required migration from `taxes` to `tax_items` for preview integrations using `taxes`.
- [[source-stripe-changelog-endive-2026-11-18-dashboard-access-use-case-account-links-v2]] — November 18, 2026 Endive changelog for platforms creating Account Links v2 Dashboard links for Standard and Express connected accounts.
- [[source-stripe-changelog-endive-2026-11-18-documents-account-session-parameters-and-responses-for-additional-connect-embedded-components]] — Stripe Connect `2026-11-18.preview` release note on Account Session request parameters, response properties and upgrade steps for additional embedded components.
- [[source-stripe-changelog-endive-2026-11-18-error-code-for-blocked-account-creation-requests]] — Stripe `2026-11-18.endive` release note for Connect platforms identifying and resolving inactivity blocks on `POST /v1/accounts`.
- [[source-stripe-changelog-endive-2026-11-18-express-accounts-v1-stripe-owned-pricing-negative-balance-liability]] — Stripe Connect `2026-11-18.endive` release note for platforms creating Accounts v1 Express connected accounts with either pricing model and Stripe liability for unrecoverable connected-account balances.
- [[source-stripe-changelog-endive-2026-11-18-express-accounts-v2-stripe-owned-pricing-negative-balance-liability]] — Accounts v2 `2026-11-18.endive` release note for platforms creating Express connected accounts with direct-charge pricing choices and Stripe liability for unrecoverable connected-account losses.
- [[source-stripe-changelog-endive-2026-11-18-issuing-card-shipping-timestamps-always-included]] — Stripe `2026-11-18.endive` release note on required but nullable Issuing Card shipping timestamps in responses.
- [[source-stripe-changelog-endive-2026-11-18-manually-apply-customer-balance-to-open-invoices]] — Stripe Endive `2026-11-18.preview` release note on creating a customer balance transaction to apply invoice credit to a specific open invoice.
- [[source-stripe-changelog-endive-2026-11-18-payment-links-update-capture-method]] — Stripe `2026-11-18.endive` changelog for updating `payment_intent_data.capture_method` on an existing Payment Link while retaining its shared URL.
- [[source-stripe-changelog-endive-2026-11-18-paypay-payment-method-support-accounts-v2-api]] — Stripe `2026-11-18.endive` release note for PayPay settings and capability requests on Accounts v2 Create and Update for direct merchants in Japan accepting one-time online JPY payments.
- [[source-stripe-changelog-endive-2026-11-18-refund-destination-details-bizum-upi]] — Stripe `2026-11-18.endive` changelog for tracking Bizum and UPI refund references through Refund API responses and webhook events.
- [[source-stripe-changelog-endive-2026-12-16-account-funding-transactions-on-payment-intents]] — Stripe `2026-12-16.preview` release note for requesting account funding transactions on `PaymentIntents` and upgrading SDKs and webhook endpoints.
- [[source-stripe-changelog-endive-2026-12-16-account-signals-api]] — Stripe Signals API `2026-12-16.endive` general availability release note covering account risk evaluations, activities, signal retrieval, webhook events and migration from preview.

- [[source-stripe-connect-dashboard-filters]] — Stripe Connect Dashboard guide to finding onboarded accounts with requirements due, restricted or soon-to-be-restricted accounts with a balance, and accounts excluded from volume filters.
- [[source-stripe-connect-platform-embedded-taxes-walkthrough]] — December 2026 Stripe Connect walkthrough for platform support teams covering embedded 1099 consent, optional paper-copy requests in account management and downloads in documents.
- [[source-stripe-connect-platform-express-dashboard-taxes]] — December 2026 Stripe Connect guide to 1099 season preparation, platform support and finding a 1099 in Express or a Stripe-issued 1099-K in the Dashboard.
- [[source-stripe-connect-platform-express-dashboard-taxes-communication]] — December 2026 Stripe Connect guide to pre-filing confirmation and post-filing 1099 retrieval emails for platforms using Express Dashboard or embedded e-delivery.
- [[source-stripe-connect-platform-express-dashboard-taxes-implementation]] — December 2026 Stripe Connect guide to preparing for 1099 e-delivery before Stripe outreach and reminding connected accounts already emailed.
- [[source-stripe-connect-supported-embedded-components-documents]] — Stripe Connect Documents guide for enabling downloadable tax invoices for connected accounts through Account Sessions v1 or private-preview v2 and rendering the list with ConnectJS.
- [[source-stripe-connect-supported-embedded-components-payouts-list]] — Stripe Connect Payouts list guide for platforms embedding a filterable payout list through Account Sessions v1 or private-preview v2 and ConnectJS.
- [[source-stripe-data]] — December 2026 Stripe data overview covering scheduled CSV exports, Google Cloud Storage imports and outbound Data Pipeline sync.
- [[source-stripe-data-data-pipeline]] — Use the Stripe Data Pipeline overview to compare public-preview Postgres sync with warehouse and cloud storage exports by coverage, schema, freshness and completeness.
- [[source-stripe-data-import-external-data]] — December 29, 2026 Stripe external data import guide for choosing scheduled connectors or one-time CSV uploads and verifying destination product processing.
- [[source-stripe-data-query-data]] — December 2026 Stripe guide to querying business and product data with Stripe Sigma, Data Pipeline and the `Queries`, `Reports` and `Metrics` APIs.
- [[source-stripe-data-schema]] — December 2026 Stripe data schema guide to discovering and verifying Stripe Sigma tables and columns with the `Schemas API` in the `analytical` dataset.
- [[source-stripe-elements-appearance-api]] — December 29, 2026 web guide to styling Stripe Elements with the Payment Intents API using themes, variables and component rules.
- [[source-stripe-extensions-extension-points]] — December 29, 2026 Stripe extension point registry covering preview access, extension point IDs and supported implementation types.
- [[source-stripe-get-started-checklist-go-live]] — Stripe’s December 2026 integration go-live checklist covers Dashboard API upgrades, live object IDs, production webhook testing and API key security.
- [[source-stripe-invoicing-customer-balance]] — December 29, 2026 Stripe Invoicing guide to customer invoice credit adjustments, Dashboard currency selection and internal note visibility.
- [[source-stripe-issuing-categories]] — December 2026 Stripe Issuing reference for matching Authorization merchant category names to MCCs when configuring issued-card spending controls.
- [[source-stripe-issuing-connect-embedded-components]] — December 2026 Stripe Connect guide to embedding Issuing card management for connected-account admins, with v1 and private-preview v2 spending-control permissions and JSON ephemeral-key exchange.
- [[source-stripe-payments-alipay-plus]] — December 29, 2026 Alipay+ private-preview guide for Stripe Terminal covering business onboarding, wallet bundle eligibility and in-person QR payments.
- [[source-stripe-payments-checkout-dynamic-updates]] — December 29, 2026 Checkout guide index for shipping, line items and Elements updates to amounts, subscription trials, discounts and customer attachment.

- [[source-stripe-api-balance-transactions-list]] — Stripe API v1 list reference for `GET /v1/balance_transactions` and the restriction on combining `payout` and `source` filters.
- [[source-stripe-api-confirmation-tokens]] — December 29, 2026 Stripe REST overview of `ConfirmationToken` use for server-side Intent confirmation and the 12-hour lifetime of unused tokens.
- [[source-stripe-api-confirmation-tokens-object]] — December 29, 2026 Stripe REST object reference for the 12-hour expiry of unused `ConfirmationToken` objects used for PaymentIntent or SetupIntent confirmation.
- [[source-stripe-api-coupons]] — Stripe Coupons v1 API overview covering discount types, billing objects, product eligibility and one-off payment exclusions.
- [[source-stripe-api-plans-object]] — December 29, 2026 Stripe Plan object REST reference covering sandbox `livemode` values and licensed versus metered subscription billing.
- [[source-stripe-api-promotion-codes-object]] — December 29, 2026 Stripe Promotion Code object reference for valid code characters, customer eligibility, redemption limits and sandbox `livemode` values.
- [[source-stripe-api-reserve-hold]] — Stripe Reserve Holds API reference covering direct creation by Stripe or the account’s platform, automatic creation by a `ReservePlan`, endpoints and events.
- [[source-stripe-api-reserve-plan-list]] — Stripe List ReservePlans REST reference for your account or one connected account, including how to interpret `active` during collection pauses.
- [[source-stripe-api-reserve-release-retrieve]] — Stripe REST API reference for retrieving a `ReserveRelease` by ID on your own account or one of your connected accounts.
- [[source-stripe-api-shared-payment-issued-token]] — December 29, 2026 Stripe Issued Token API overview covering issuer operations and seller payment processing on Stripe or through credential forwarding off-Stripe.
- [[source-stripe-api-terminal-locations-list]] — December 29, 2026 Stripe Terminal REST API reference for listing Locations by DeviceDeployGroup ID and paginating results.
- [[source-stripe-api-terminal-locations-object]] — December 29, 2026 Stripe Terminal Location object reference covering `livemode`, sandbox objects and nullable device deploy group fields.
- [[source-stripe-api-terminal-readers]] — December 29, 2026 Stripe Terminal Readers REST reference covering endpoints, reader actions and asset deployment events.
- [[source-stripe-api-terminal-readers-list]] — December 29, 2026 Stripe Terminal REST reference for listing readers by deployment details, device deploy group and device type, including five Devkit values.
- [[source-stripe-api-v2-core-claimable-sandboxes-create]] — Stripe API v2 operation reference for platforms creating claimable sandboxes, with a `2026-12-16.endive` example, app channel defaults and provisioning errors.
- [[source-stripe-api-v2-core-claimable-sandboxes-event-types]] — Stripe API v2 reference for Claimable Sandbox thin event processing and the distinction between the seven-day warning and expiry.
- [[source-stripe-api-v2-core-claimable-sandboxes-object]] — Stripe API v2 Core object reference for interpreting claimable sandbox status, owner onboarding, mode and field availability.
- [[source-stripe-api-v2-core-claimable-sandboxes-renew-onboarding-link]] — Stripe API v2 reference for platforms renewing claimable sandbox onboarding links, illustrated with `2026-12-16.endive`.
- [[source-stripe-api-v2-core-claimable-sandboxes-retrieve]] — Stripe API v2 retrieval reference for platforms looking up a claimable sandbox by ID and requesting API key details, illustrated with `2026-12-16.endive`.
- [[source-stripe-api-v2-core-persons-retrieve]] — Stripe Accounts v2 Retrieve a person REST reference for fetching one Person and diagnosing connected-account KYC read errors.
- [[source-stripe-atlas-stripe-treasury-offer]] — December 2026 Stripe Atlas Treasury reward terms covering the 7-day application deadline, incorporation fee refunds and the 500 USD reward.
- [[source-stripe-batch-api-supported-endpoints]] — Stripe Batch Jobs endpoint catalog for December 29, 2026 covering supported `/v1` methods, paths and per-job input line limits.
- [[source-stripe-billing-subscriptions-build-subscriptions-variant-19f7a662a6]] — December 29, 2026 Stripe Billing guide to embedded Checkout for fixed-price web subscriptions, return-page retries and access provisioning.
- [[source-stripe-billing-usage-based]] — December 2026 Stripe usage-based billing overview covering Stripe secret key and token guidance for the Metronome API.
- [[source-stripe-cli-additional-commands]] — December 2026 Stripe CLI additional commands guide covering `stripe open` Dashboard sandbox selection, live mode, revised shortcuts, updates and Terminal quickstart removal.
- [[source-stripe-cli-agent-setup]] — December 29, 2026 Stripe CLI `agent setup` reference for client selection, tooling installation and previewing planned actions.
- [[source-stripe-cli-api-keys]] — December 29, 2026 Stripe CLI guide to retrieving a regular sandbox secret key from the Dashboard and applying credential overrides.
- [[source-stripe-cli-completion]] — December 29, 2026 Stripe CLI guide to `stripe completion` for Bash, fish and zsh on macOS and Linux, including shell selection and profile setup.
- [[source-stripe-cli-feedback]] — December 2026 Stripe CLI `stripe feedback` reference for authenticated product feedback, required flags, interactive prompts and support limitations.
- [[source-stripe-cli-flags]] — December 29, 2026 Stripe CLI global flags reference covering `stripe provision` JSON configuration, log levels and standalone version output.
- [[source-stripe-cli-install]] — December 2026 Stripe CLI installation guide covering operating-system scripts, the new terminal session and update responsibilities by installation method.
- [[source-stripe-cli-open]] — December 29, 2026 Stripe CLI `open` reference for browser shortcuts, Dashboard sandbox selection and live mode.
- [[source-stripe-cli-pay]] — December 29, 2026 Stripe CLI pay plugin guide covering financial-account transfer priority, Checkout fallback and dry-run review without approval submission.
- [[source-stripe-cli-pay-send-transfer]] — December 29, 2026 Stripe CLI `pay` command reference for financial-account transfer review, approval and recipient-only Checkout fallback.
- [[source-stripe-cli-projects-llm-context]] — December 29, 2026 Stripe CLI `projects llm-context` reference for active-provider guidance URLs, local agent skill files and guidance flags.
- [[source-stripe-cli-projects-upgrade]] — December 29, 2026 Stripe CLI `projects upgrade` reference for service identifiers, plan selection and billing confirmation.
- [[source-stripe-cli-sandbox]] — December 29, 2026 Stripe CLI sandbox command reference for creation by credential state, non-interactive authorization and claiming temporary sandboxes.
- [[source-stripe-cli-telemetry]] — December 29, 2026 Stripe CLI telemetry guide covering collected identifiers, command inputs, diagnostic reports, privacy exclusions and opt-out settings.
- [[source-stripe-cli-trigger]] — December 29, 2026 Stripe CLI `trigger` reference for local webhook testing, fixture step names and failures after skipping dependencies.
- [[source-stripe-cli-uninstall]] — December 29, 2026 Stripe CLI uninstall guide for macOS, Linux and Windows, including custom installation and configuration paths.

- [[source-stripe-agentic-commerce-agents-elements]] — December 29, 2026 Stripe agent platform guide to saving Visa and Mastercard cards without charging through Elements and the Intents APIs, then validating them on the server for agentic token enrollment.
- [[source-stripe-agentic-commerce-agents-embed-checkout]] — December 29, 2026 Stripe guide to choosing an embedded form or Elements for AI assistants to collect new details or let buyers confirm saved information within requested scopes.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-balance-and-approval-policies]] — December 29, 2026 Link Agent Wallet guide to automatic approval when the customer’s balance covers the purchase and the amount is within that OAuth client’s policy threshold, manual approval fallback and Mercator payment recovery.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-ucp-checkout]] — December 29, 2026 Stripe guide to invite-only private-preview UCP gateway shopping with Link CLI 1.7.1 or later, sample catalog searches, live checkout commands and checkout completion after customer payment approval.
- [[source-stripe-agentic-commerce-concepts-agent-identification]] — December 29, 2026 Stripe guide to Radar rules for agent-initiated payments, browser signal requirements and credential-based detection without a browser.
- [[source-stripe-agentic-commerce-concepts-agentic-tokens]] — December 2026 private-preview guide for agent platforms enrolling Visa or Mastercard cards and resolving active issued SPTs for amount-specific, single-use cryptograms.
- [[source-stripe-agentic-commerce-concepts-shared-payment-tokens-referral-fees]] — December 29, 2026 private preview guide for agent and marketplace SPT referral fees, seller or Connect platform rate checks, Stripe-only processing even at 0%, and separate monthly invoicing.
- [[source-stripe-agentic-commerce-protocols-ucp-catalog-feed-discovery]] — December 2026 UCP platform guide for agents to discover sellers with confirmed agreements, check feed support and verify complete market-specific catalog snapshots before replacement.
- [[source-stripe-agentic-commerce-sellers-one-time-payments]] — December 29, 2026 Stripe seller guide to accepting a single agent purchase through an API or MCP server with a purchase-specific SPT and an existing Payment Intents integration, illustrated with `2026-09-30.preview`.
- [[source-stripe-billing-retention]] — December 2026 Stripe Billing overview of customer portal retention offers targeted by standard or custom cancellation reasons, performance analytics and the Managed Operations migration private preview.
- [[source-stripe-billing-secret-keys]] — Stripe’s December 29, 2026 guide to creating a linked Metronome account with a Stripe sandbox secret key and activating production access beyond customer listing.
- [[source-stripe-billing-subscriptions-consolidate-subscription-invoices]] — Stripe Billing Groups private preview guide (`2026-12-16.preview`) for consolidating one customer’s same-currency renewals on a group schedule and using Billing Intent for a shared initial invoice.
- [[source-stripe-billing-subscriptions-manage-subscriptions-requiring-attention]] — Stripe Billing Dashboard and API guide to failed subscription invoice finalization, recovery through the referenced or a later-created invoice, and separate handling of older drafts.
- [[source-stripe-billing-subscriptions-subscription-schedules-use-cases]] — Stripe Billing Dashboard and API use cases for scheduled plan changes, preserving phase settings and choosing fixed-term cancellation or API release, with phase `duration` requiring `2025-06-30.basil` or later.
- [[source-stripe-cli-update]] — Stripe CLI update guide covering automatic patch and minor updates for recommended installations, the STRIPE_NO_AUTO_UPDATE opt-out and platform-specific options for alternate installations.
- [[source-stripe-connect-accept-payments]] — Choose a Stripe Connect charge type by who charges the customer and where funds go, then check the merchant of record for payment method setup and negative balance responsibility for disputes.
- [[source-stripe-connect-account-dashboards]] — Stripe Connect guide to choosing full, Express or no Dashboard access, including the platform’s duty to provide needed features without Dashboard access and Stripe’s recommendations for indirect charges.
- [[source-stripe-connect-integration-fundamentals]] — Stripe Connect platform guide to overriding the default platform context for connected-account API requests and choosing event scopes for direct charges and Accounts v2 events.
- [[source-stripe-connect-manage-platform]] — Stripe Connect Dashboard guide to choosing earnings reports regardless of who pays Stripe fees or margin reports for activity where the platform sets pricing and pays the fees.
- [[source-stripe-connect-platform-funded-discounts]] — Stripe Connect private-preview guide for platforms funding monthly rebates from their Stripe balance to reduce selected connected accounts’ effective processing fees without taking over pricing.
- [[source-stripe-connect-test-tax-form-corrections]] — December 2026 Stripe Connect preview guide for platforms responsible for connected accounts’ tax reporting, covering numerical and payee corrections on federally accepted sandbox 1099 forms, acceptance with errors, pending state filing limits and separate Dashboard submission.
- [[source-stripe-connect-using-v2-account-sessions]] — Stripe Connect Account Sessions v2 guide for enabling eligible components on connected accounts and setting shared top-level scopes for accounts with the `merchant` configuration. The example uses `2026-12-16.preview`.
- [[source-stripe-data-import-external-data-connectors-gcs]] — Google Cloud Storage connector guide for recurring Stripe imports, covering bucket-wide read access despite prefix filtering, the initial 90-day lookback and daily checks.
- [[source-stripe-declines-how-declines-work]] — December 29, 2026 Stripe Dashboard and API guide to diagnosing failures before Charge creation and handling same-card blocks on new purchases after issuer advice against retrying.
- [[source-stripe-directory-inspect]] — Stripe Directory Inspect preview guide (`2026-10-28.preview`) for agents checking transaction routes for a known business hostname and falling back when no usable route is listed.
- [[source-stripe-disputes-evidence-library]] — Stripe Dashboard evidence library guide for saving reusable dispute policies, including the 5 MB file limit, the 10-policy limit under Other and when Smart Disputes can use them.
- [[source-stripe-disputes-use-smart-disputes]] — Stripe Dashboard guide to meeting the evidence-strength threshold for Smart Disputes, choosing a manual response and checking evidence before irreversible submission.
- [[source-stripe-financial-connections-acss-direct-debit-payments]] — December 2026 Canadian Financial Connections guide for enabled accounts covering PAD verification and mandate collection in Checkout payment or setup mode and standalone Stripe.js flows, including fallback limits on account data
- [[source-stripe-get-started-account-plans-and-fees-invoice-history]] — Stripe Dashboard guide to retrieving Stripe-issued invoices and credit notes one account at a time in an organization and reconciling charges with the Fees report.
- [[source-stripe-get-started-account-plans-and-fees-pricing]] — Stripe Dashboard guide to reviewing account pricing and distinguishing organization accounts with any custom pricing from those using only standard pricing. Missing rates do not establish standard pricing.
- [[source-stripe-invoicing-combine-proration-line-items]] — Stripe Invoicing private preview guide for enabling account-wide Dashboard grouping of credit and debit pairs per subsequent change to each flexible-mode subscription item, with no change to billed amounts or API resources.
- [[source-stripe-invoicing-india-emandate-guide]] — Stripe Invoicing API-only guide to India e-mandates for one-time off-session invoice payments, including 3DS setup, active mandate amount and frequency limits, and the 26-hour wait before charging.
- [[source-stripe-invoicing-lite]] — Stripe Treasury Invoicing Lite preview guide for Dashboard invoicing with all revenue routed to a Stripe financial account, read-only API access for live one-time invoices and automatic transfer to paid Starter if payout eligibility ends.
- [[source-stripe-managed-support-programs]] — Stripe Managed Support program guide covering Issuing credit and debit cards, mandatory stablecoin-backed card coverage, program-specific authentication and Treasury marketplace consumer wallet dispute intake by phone and the lack of API intake.
- [[source-stripe-managed-support-set-up]] — Stripe Managed Support setup for branded and unbranded consumer programs covers eligibility, authentication, eligible complaint routing and launch checks. Wallet dispute API intake is unsupported, so direct consumers to initiate wallet disputes by phone.
- [[source-stripe-payments-account-funding-transactions-overview]] — Stripe AFT preview guide for businesses processing card-funded transfers to non-merchant accounts, covering compliance, costs and per-card limits by network, transfer type and geography, including Visa’s domestic EEA treatment and Mastercard’s combined F07/F08 limits.
- [[source-stripe-payments-ach-direct-debit-plaid-processor-token-integration]] — December 2026 Stripe guide to Plaid-verified US ACH payments and setup for Accounts v2 customers or Customers v1 on `2026-10-28.preview`, including mandate duties and adding a payout bank account for an Accounts v1 connected account when the platform has permission to create external accounts for it.
- [[source-stripe-payments-cards-account-funding-transactions]] — Stripe preview card integration guide for requesting eligible account transfers through PaymentIntents and checking the Charge for AFT or standard purchase processing.
- [[source-stripe-payments-checkout-custom-payment-methods]] — December 29, 2026 Elements guide to displaying custom payment methods with the Checkout Sessions API and building and hosting an adapter for provider redirects.
- [[source-stripe-payments-checkout-dynamically-update-amounts]] — December 29, 2026 web Elements guide to server-validated amount changes on active Checkout Sessions awaiting payment, client refresh with `runServerUpdate` and separate handling of server and Stripe retrieval failures.
- [[source-stripe-payments-checkout-express-checkout-element-migration]] — December 2026 Payment Request Button migration guide for Express Checkout with Checkout Sessions, covering the Charges-with-tokens prerequisite, server-created Sessions, eligible wallet buttons, confirmation and fulfillment webhooks.
- [[source-stripe-payments-checkout-tax-id-element]] — December 29, 2026 Checkout Sessions guide for Elements covering mandatory server tax ID enablement, business name overrides and confirmation conflicts, and real-time verification for Tax Complete or Tax Custom customers.
- [[source-stripe-payments-compliance-and-security]] — Stripe online payment authentication guide covering when to use checkout 3DS, standalone 3DS or imported 3DS results based on who authenticates the cardholder and processes the payment.
- [[source-stripe-payments-customer-balance-move-balance]] — December 29, 2026 Stripe Dashboard-only private preview guide for Admins or Operators with customer edit permission to move available misdirected bank transfer funds between same-account, same-currency customer cash balances.
- [[source-stripe-payments-customer-balance-verify-incoming-funds]] — December 29, 2026 Stripe private preview guide to reviewing pending bank transfers in the Dashboard or API before approving funds for cash-balance reconciliation or declining them for automatic return.
- [[source-stripe-payments-gcash]] — December 29, 2026 Stripe guide to the one-time GCash preview for US businesses serving Philippine customers, five-minute app authorization and alternative repayment after a failed refund.
- [[source-stripe-payments-jaywan]] — December 2026 Stripe Jaywan guide covering the UAE online private preview, reuse of existing card integrations, Charge network identification and the exclusion of card-present payments.
- [[source-stripe-payments-machine-mpp-tax]] — December 2026 Stripe Tax guide for MPP sellers covering active registrations, tax-exclusive calculation before the challenge, tax-inclusive calculation after credential submission and recording on PaymentIntent success.
- [[source-stripe-payments-mobile-checkout-sessions]] — Private-preview guide to native iOS and Android checkout with shared Checkout Sessions state, server and app responsibilities, and migration limits for Payment Intents users, including unsupported subscription and setup-mode Sessions.
- [[source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-446e168219]] — Android Mobile Checkout Elements private-preview guide for one-time Checkout Sessions covering Adaptive Pricing enablement, conditional currency selection and rendering all amounts from the latest client Session.
- [[source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-32408288dc]] — iOS private preview guide for enabling Adaptive Pricing on one-time Checkout Sessions, showing the currency selector when available and keeping all checkout amounts synchronized with the client Session.
- [[source-stripe-payments-mobile-checkout-sessions-adaptive-pricing-variant-59bf2e349f]] — React Native guide to Adaptive Pricing in the Mobile Checkout Elements private preview for one-time Checkout Sessions, including conditional currency selector rendering and localized amount updates.
- [[source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-446e168219]] — Android private-preview integration guide for one-time Stripe Checkout Sessions using `mobile_elements`, shared Elements and express or app-initiated confirmation on API `2026-03-25.preview` or later preview versions.
- [[source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-32408288dc]] — Stripe iOS private-preview guide to one-time checkout with Mobile Checkout Elements on API `2026-03-25.preview` or later preview, covering Express Checkout Element confirmation during the wallet flow and Payment Element confirmation through the app’s Pay button.
- [[source-stripe-payments-mobile-checkout-sessions-build-a-checkout-page-variant-59bf2e349f]] — React Native private-preview guide for building a one-time checkout on `2026-03-25.preview` or later preview versions, with Express Checkout Element confirmation during the wallet flow and Payment Element confirmation through the app’s Pay button.
- [[source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-446e168219]] — Android private-preview guide to styling Stripe Mobile Checkout Elements, including per-Element configuration opt-in and wallet branding limits.
- [[source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-32408288dc]] — iOS private-preview guide to styling Mobile Checkout Elements, including configuration opt-in and wallet branding limits.
- [[source-stripe-payments-mobile-checkout-sessions-customize-appearance-variant-59bf2e349f]] — React Native private-preview guide to styling Payment, Express Checkout and Currency Selector on iOS and Android. Configuration opts in each Element, and a missing Android font resource prevents Checkout initialization. The December 29, 2026 React Native appearance guide excludes the Shipping Address Element while the same-date React Native build guide includes it, leaving support unresolved.
- [[source-stripe-payments-mobile-checkout-sessions-express-checkout-element]] — Mobile Express Checkout Element guide for one-time Checkout Sessions payments in private preview, covering wallet eligibility, automatic Session confirmation after wallet completion and server-provided email restrictions.
- [[source-stripe-payments-mobile-checkout-sessions-fulfillment]] — Mobile Checkout Elements guide to fulfilling each payment once through server webhooks, including a separate success event for delayed payment methods.
- [[source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-446e168219]] — Android private-preview migration guide for one-time payments from Payment Intents to Mobile Checkout Elements, covering Checkout Session creation, confirmation through `presenter.confirm()` and payment-status checks before fulfillment.
- [[source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-32408288dc]] — iOS private-preview migration guide for one-time payments from Payment Intents to Checkout Sessions, including the `payment_intent_data` exception and payment-status checks before fulfillment.
- [[source-stripe-payments-mobile-checkout-sessions-migrate-from-payment-intents-variant-59bf2e349f]] — React Native private-preview migration guide for one-time payments from Payment Intents to Mobile Checkout Elements, including Session creation, email requirements and payment-status checks before fulfillment.
- [[source-stripe-payments-off-session-payments-batch-payments]] — Stripe Batch Jobs API private-preview guide for bulk off-session payments, including Connect account selection, `2026-12-16.preview` or later for job creation, final payment tracking and duplicate prevention.
- [[source-stripe-payments-payment-methods-custom-payment-methods-redirect]] — December 2026 Stripe Checkout preview guide for redirect-based custom payment methods requiring the Checkout Sessions API and a merchant-hosted adapter to initiate payment, return the redirect URL and report the result.
- [[source-stripe-payments-swish-set-up-future-payments]] — December 2026 private preview guide to Swish through Banking Circle, covering customer mandate approval and saving payment details with or without an initial payment for off-session charges.
- [[source-stripe-payments-touch-n-go]] — December 2026 Stripe Touch 'n Go eWallet preview guide for Malaysian and US Stripe accounts covering waitlist eligibility, MYR checkout, off-session-only mandate setup and asynchronous refund outcomes.
- [[source-stripe-payments-touch-n-go-save-during-payment]] — December 2026 Stripe server-side guide for Accounts v2 and Customers v1 on saving Touch 'n Go details during an MYR payment, separate recurring access and active mandate checks before off-session charges.
- [[source-stripe-payments-touch-n-go-set-up-future-payments]] — December 29, 2026 Stripe server-side Touch 'n Go guide for Accounts v2 and Customers v1 covering separate recurring access beyond preview, off-session SetupIntents and active mandate checks before charging.
- [[source-stripe-payments-truemoney]] — December 29, 2026 Stripe TrueMoney guide for US accounts accepting THB from Thai customers, covering wallet approval, required separate preview access for recurring payments, saved mandates and asynchronous refunds.
- [[source-stripe-payments-vault]] — Stripe Vault guide to saved-card reuse, forwarding access through a dedicated Stripe account team, private-preview agentic tokens and registration of interest in storage without Stripe processing.
- [[source-stripe-processing-external-network-tokens]] — Stripe server integration guide with `2026-12-16.preview` examples for externally vaulted Visa and Mastercard tokens, raw card data API access, cryptogram retries and optional same-brand card fallback.
- [[source-stripe-provisioning-mcp]] — December 29, 2026 Stripe MCP guide to the `stripe-projects` skill, eligible live-account provisioning and Vercel deployment, with production required for custom domains.
- [[source-stripe-radar-delinquency-recommendations]] — December 29, 2026 Stripe Radar private-preview guide for platforms retrieving connected-account delinquency recommendations and deciding whether to update, maintain or clear reserves after reviewing existing holds and projected profitability.
- [[source-stripe-radar-transaction-risk-prevention-bank-payments]] — December 29, 2026 Stripe Radar invitation-only private-preview guide to final charge rerouting before submission and manual review without a hold for Stripe-processed ACH and SEPA Direct Debits, plus API recommendations and outcome reporting for externally processed ACH.
- [[source-stripe-reports-v1-api]] — Stripe Reports v1 API guide for existing integrations using live-mode keys to automate financial report runs and download CSV results. Stripe directs new integrations to Reports v2.
- [[source-stripe-security-logs-and-alerts]] — Stripe private preview guide to streaming account activity logs to Amazon S3 or account-enabled Google Cloud Storage, with ID-based deduplication, no backfill and no API request logs or Stripe-generated security alerts.
- [[source-stripe-security-logs-and-alerts-get-started]] — Stripe private-preview setup guide for one activity log destination per log type in Amazon S3 or Google Cloud Storage, covering bucket permissions and how to verify delivery after supported activity.
- [[source-stripe-signals-growth-signals]] — Stripe growth signals guide for eligible US-based Link customers (`2026-11-18.preview`) covers Account Evaluations, an extended trial for very strong affinity or business buyers, and Account Activities reporting after the customer responds.
- [[source-stripe-signals-growth-signals-user-affinity]] — Stripe Growth Signals preview guide for US-based Link customers covers requesting `user_affinity`, the eligibility and 40-point score threshold, sandbox testing and restrictions on personalized pricing.
- [[source-stripe-signals-growth-signals-user-buyer-classification]] — Stripe Growth signals preview guide for requesting user buyer classification and interpreting `business` versus `unknown`, including score eligibility and pricing restrictions.
- [[source-stripe-stripe-apps-change-app-id]] — December 2026 Stripe Apps guide to changing an app’s public ID from its owning account when ID changes are enabled for that app, covering Dashboard and CLI procedures, the normal five-ID limit, OAuth migration and manifest synchronization with apps plugin 1.29.0 or later.
- [[source-stripe-tax-certificates]] — December 2026 Stripe Tax Certificates API private-preview guide (`2026-11-18.preview`) for attaching and replacing one active exemption or resale certificate per customer exemption without changing tax calculations.
- [[source-stripe-tax-supported-countries-united-states-california-software-tax]] — December 2026 Stripe Tax guide to California SB 122 software collection from January 1, 2027, customer MPU allocations and the USD 5 million buyer direct-payment threshold per seller, with separate private-preview automation.
- [[source-stripe-terminal-encryption]] — December 29, 2026 Stripe Terminal encryption guide covering default E2EE, eligibility checks and enablement for optional paid P2PE, and post-enablement implementation guidance.
- [[source-stripe-terminal-encryption-p2pe]] — December 29, 2026 Stripe Terminal P2PE guide covering Connect charge type and reader ownership checks, Apps on Devices manual approval and mandatory rollout, reader reboot after enablement and continued end-to-end encryption after disabling P2PE.
- [[source-stripe-terminal-encryption-p2pe-connect]] — December 29, 2026 Stripe Terminal Connect guide to P2PE settings by charge type and reader owner, platform permission and the requirement to disable P2PE on all connected accounts before disallowing enablement.
- [[source-stripe-terminal-features-dynamic-currency-conversion]] — December 2026 Stripe Terminal DCC private-preview guide for smart readers and Tap to Pay on Android in select countries, covering approval even for testing, Visa and Mastercard cardholder choice before processing, and tipping and surcharge restrictions.
- [[source-stripe-terminal-references-react-native-migration-guide]] — December 2026 Stripe Terminal React Native migration guide from `0.0.1-beta.33` to GA `6.0.0`, covering the narrower beta.34 upgrade, native rebuilds and explicit manual capture for separate server capture.
- [[source-stripe-treasury-connect-examples-issuing-v2-financial-account]] — Stripe Treasury for platforms preview API guide to matching an Issuing program, creating cards funded by a connected account’s v2 storage account and activating and testing them in a GB sandbox using GBP.
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1]] — Treasury for platforms `2026-12-16.preview` guide to using legacy v1 Financial Account balances for v2 OutboundPayments after asynchronous projection with active `treasury` and an independent v2 payout capability request.
- [[source-stripe-treasury-connect-savings-financial-accounts]] — Stripe Treasury for platforms `2026-12-16.preview` guide to separate savings access for UK Accounts v2 connected accounts, GBP capability activation, closed-loop transfers, interest reconciliation and closure forwarding.
- [[source-stripe-treasury-convert-funds-api]] — Stripe Currency Conversions API guide with `2026-12-16.preview` examples for eligible payments and Treasury balances, optional 5-minute FX locks and Connect fee allocation when Stripe bills another account.
- [[source-stripe-treasury-convert-funds-availability]] — Stripe instant currency conversion guide covering location-specific currency pairs, fees, daily limits for payments balances and financial accounts, and the payments balance cap of 25 conversions within 24 hours.
- [[source-stripe-treasury-statements]] — December 2026 Stripe Treasury Dashboard guide to downloading monthly PDFs by currency for a business’s own US and UK storage accounts and US-only payments accounts, with account-based periods and posted activity only.
- [[source-stripe-use-stripe-apps-campfire]] — December 2026 Stripe Tax for Campfire private-preview guide to workspace authorization, invoice tax recording on sending or receiving even partial payment, whole-number quantities and same-currency credit memos.
- [[source-stripe-use-stripe-apps-netsuite-sales-order-payment-page]] — Stripe Connector for NetSuite sales order payment guide covering full payment on open orders, the free link’s stopping point, deposit sync and separate capture of authorize-only holds.
- [[source-stripe-use-stripe-apps-quickbooks]] — December 2026 private-preview Stripe Tax guide for QuickBooks Online invoices and refund receipts, covering email-triggered tax recording and the original-invoice requirements for matching refunds.
- [[source-stripe-use-stripe-apps-rillet]] — December 2026 Stripe Tax for Rillet private preview guide to writable API key and webhook setup, invoice tax confirmation before sending or paying, and tax transaction recording only on full payment.
- [[source-stripe-webhooks-thin-event-idempotency]] — December 2026 Stripe webhook migration guide for sharing snapshot and thin event keys, falling back to the thin event ID when unpaired and releasing keys after processing failures.

- [[source-stripe-billing-metronome-invoice-payment-reference]] — Stripe’s Metronome invoice and payment reference covers invoice ownership, collection failures and cross-system corrections.
- [[source-stripe-billing-set-up-metronome-with-stripe]] — Setup checklist for Metronome billing with Stripe payment collection and customer linking for Stripe Subscriptions.
- [[source-stripe-payments-checkout-metronome-contracts]] — Checkout Sessions `2026-12-16.preview` private preview guide for hosted Metronome contract sign-up, optional Stripe subscriptions and access webhooks.

- [[source-stripe-changelog-endive-2026-10-28-deposit-insurance-eligibility-financial-accounts-create-removal]] — Stripe `2026-10-28.preview` release note on removing deposit insurance eligibility from v2 Financial Account create requests and migrating integrations.
- [[source-stripe-changelog-endive-2026-10-28-financial-addresses-eur-currency-sepa-networks-support]] — Stripe Money Management API v2 `2026-10-28.preview` release note on EUR Financial Addresses and the breaking SEPA network rename for Financial Addresses and Received Credits.
- [[source-stripe-changelog-endive-2026-10-28-financial-addresses-settlement-currency]] — Stripe `2026-10-28.preview` changelog covering the breaking `settlement_currency` change and migration for Financial Addresses v2.
- [[source-stripe-changelog-endive-2026-10-28-financial-addresses-v2-api-shape-updates]] — Financial Addresses v2 release note for `2026-10-28.preview` covering breaking bank account field changes and migration checks.
- [[source-stripe-changelog-endive-2026-10-28-outbound-flows-api-updates]] — Stripe `2026-10-28.preview` release note covering outbound payment and transfer APIs, date-filter migration and the next-day ACH submission default.
- [[source-stripe-changelog-endive-2026-10-28-received-credits-v2-api-shape-updates]] — Received Credits v2 `2026-10-28.preview` release note covering the breaking bank account field migration and `sepa_instant` network handling.
- [[source-stripe-changelog-endive-2026-10-28-vaulted-bank-account-credentials-payout-methods-apis]] — Stripe `2026-10-28.preview` release note covering Vaulted bank account credentials and Payout Methods v2 validation changes, unarchiving and migration.
- [[source-stripe-changelog-endive-2026-11-18-makes-microdeposit-arrival-dates-nullable]] — Stripe API `2026-11-18.preview` release note on nullable microdeposit arrival dates for PaymentIntents and SetupIntents and how to migrate.
- [[source-stripe-changelog-endive-2026-12-16-2026-12-16-updates-terminal-reader-device-health-preview]] — Stripe Terminal `2026-12-16.preview` release note on reader device health reporting and migration from private preview.
- [[source-stripe-changelog-endive-2026-12-16-adds-the-currency-conversions-api]] — Stripe `2026-12-16.preview` release note on the Currency Conversions API and migration from its private preview.
- [[source-stripe-changelog-endive-2026-12-16-makes-the-signals-api-generally-available]] — Stripe Signals API `2026-12-16.preview` release note covering breaking request and response changes, signal history limits and migration checks.
- [[source-stripe-changelog-endive-2026-12-16-moves-hosted-regulatory-receipt-url-to-transactions]] — Stripe Money Management v2 changelog for `2026-12-16.preview` covering the removal of `receipt_url` and migration to Transaction regulatory receipts.

The `@stripe/react-stripe-js@6.12.0` delta adds standalone `TreasuryDisclosure` for Financial Accounts, with unchanged checkout code and dependencies. Returned-error callbacks do not cover rejected promises, and the wrapper lacks post-await unmount/race guards. This is not eligibility or compliance proof. See [[stripe-financial-account-disclosures]] and [[source-github-react-stripe-js]].

- [[source-github-stripe-js]] — cumulative `stripe/stripe-js` v8.11.0 through v10.5.1: Elements update errors and migration, Endive loader, typed card wallets and Checkout Form options; unreleased `d733afe` covers Payment Request shipping and Form access
- [[changelog-github-stripe-js]] — package-qualified Stripe JS release history and separately identified unreleased commits
- [[source-metronome-integrations-tax-integrations-stripe-tax]] — Stripe Tax on Metronome-created Stripe invoices, including customer and product mapping
- [[source-metronome-guides-pricing-packaging-apply-credits-and-commits-manual-payment-gated-commits]] — Stripe product mapping, invoice voiding, and retry boundary for a Metronome-gated commit
- [[source-metronome-guides-customers-billing-manage-customers-schedule-billing-provider-change]] — contract invoice-routing transitions between Stripe, NetSuite, and marketplaces
- [[source-github-stripe-postman]] — Stripe API Postman collection: 107 endpoint groups, 4 versioned collections in public workspace, fork/import setup, 2024-04-15 changelog
- [[source-github-stripe-android]] — cumulative Android SDK through v24.3.0: Link billing and selection versus iOS, Google Pay, restored results and v24 migration
- [[changelog-github-stripe-android]] — package-qualified Android history through v24.3.0 with earlier version attributions
- [[source-github-stripe-ios]] — cumulative SDK through v27.2.0: Link billing and selection, preview wallet totals and Apple Pay, v27 migration and prior releases
- [[changelog-github-stripe-ios]] — package-qualified iOS history through v27.2.0; integration impact, migration and exact release evidence
- [[source-github-stripe-ios-spm]] — SwiftPM distribution and toolchain contract at 26.16.1
- [[changelog-github-stripe-ios-spm]] — package-qualified SwiftPM mirror ledger
- [[source-github-stripe-terminal-ios]] — Terminal iOS through 6.2.0: checkout, line items, reader recovery, offline testing and linked refunds; earlier v5/v6 history retained
- [[changelog-github-stripe-terminal-ios]] — package-qualified Terminal iOS history through 6.2.0, previews and divergent-branch/runtime evidence limits
- [[source-github-stripe-terminal-android]] — Terminal Android through 6.2.0: v5 history, v6 migration, WisePad 3 fix, line items, reader events, refunds and surcharge consent
- [[changelog-github-stripe-terminal-android]] — package-qualified Android Terminal history through 6.2.0, UnionPay deltas, migration and runtime/evidence limits
- [[source-github-stripe-react-native]] - cumulative SDK through v0.88.1: PaymentSheet, native Checkout Elements, Onramp, Connect and Apple Pay
- [[changelog-github-stripe-react-native]] - package-qualified history through v0.88.1; native pins, migrations, wallet and saved-method boundaries
- [[source-github-ai]]: Stripe AI through `335fe82`, hosted MCP, agent skills, payment review, historical packages and benchmarks
- [[changelog-github-ai]]: August packages, November migration and January skill and provider updates
- [[source-github-stripe-cli]] — additive Stripe CLI history from `1.50.0` through `1.55.15`, including authentication, account grouping, request encoding and tooling evidence boundaries
- [[changelog-github-stripe-cli]] — package-qualified Stripe CLI history through `1.55.15`, retaining baseline and evidence gaps
- [[source-github-link-cli]] — `@stripe/link-cli@0.13.0` agent wallet baseline: virtual cards, SPT/MPP, Link Pay Token, spend requests, MCP, and financial insights
- [[changelog-github-link-cli]] — package-qualified Link CLI baseline and exact `0.13.0` financial-insight and duplicate-request messaging changes
- [[source-github-sync-engine]] — operational Stripe-to-Postgres history from `93321ab` to `559fc8e`: CLI wizard, stricter sync inputs, remote connection errors, and Supabase wrapper boundary
- [[changelog-github-sync-engine]] — commit-qualified Sync Engine baseline and November update, with trust and evidence boundaries
- [[source-github-stripe-apps]] — August manifest and Dashboard UI baseline plus `default-branch@696d0d9` Pizzazz Loyalty routing and tooling delta; example remains mock-backed
- [[changelog-github-stripe-apps]] — commit-qualified Stripe Apps baseline, schema/example drift, and November example delta
- [[source-github-stripe-php]] — cumulative Stripe PHP through `23.1.0`: November Endive, pagination endpoint continuity and client/notification serialization; older versions retained (updated 2026-12-06)
- [[changelog-github-stripe-php]] — package-qualified Stripe PHP history through `23.1.0`, preserving all earlier ingests
- [[source-stripe-billing-benchmarks]] — billing benchmarking: k-NN peer matching, ≥5 subs access, peer eligibility ≥100 subs, 7 metrics benchmarked, percentile display
- [[source-stripe-billing-analytics]] — Stripe Billing's Dashboard analytics guide defines recurring-revenue, subscriber, trial, churn, retention, and usage metrics. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-backdate]] — backdating: classic vs flexible line items, 3 patterns (charge/no-charge/anchor), coupon duration counts from backdate not API call
- [[source-stripe-subscriptions-schedules]] — December 2026 Stripe Billing guide to subscription schedule phases, API updates, Dashboard limits and Accounts v2 preview scope.
- [[source-stripe-billing-taxes-migration]] — Stripe Billing — Migrate to Stripe Tax · December 29, 2026 · [[source-stripe-billing-taxes-migration#December 29, 2026 · Update existing subscriptions|Update existing subscriptions]]
- [[source-stripe-billing-customer-tax-ids]] — December 2026 Stripe Billing guide to customer tax ID management, verification events and Uzbekistan TIN tax treatment.
- [[source-stripe-billing-taxes-collect]] — Stripe Billing — Collect Taxes for Recurring Payments · December 29, 2026 · [[source-stripe-billing-taxes-collect#December 29, 2026 · Collect taxes for recurring payments|Collect taxes for recurring payments]]
- [[source-stripe-subscriptions-third-party]] — Stripe's combined 2026-05-13 guide documents two ways to use Billing subscriptions and invoices with a third-party processor: an own-processor path with custom PaymentMethods and PaymentRecords, and a separate out-of-band invoice path. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pause-payment]] — Stripe subscription payment collection guide covering invoice choices and the Workflows option for charging all retained drafts after resumption
- [[source-stripe-subscriptions-ideal]] — The 2026-11-07 capture of this canonical URL is an index to hosted and Direct API variants, not either variant's instructions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-twint]] — The May 13, 2026 guide describes three TWINT subscription examples: Stripe-hosted Checkout, Setup Intents API, and Subscriptions API. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-stablecoins]] — The May 13, 2026 full guide covers subscription payments from a customer's crypto wallet through three paths: Stripe-hosted Checkout, Payment Intents API, and Setup Intents API. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-sepa-debit]] — The May 13, 2026 guide documents two SEPA Direct Debit subscription examples: a hosted Checkout page and an advanced web integration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-acss-debit]] — Canadian PAD subscription guide for Accounts v2 and Customers v1 covering invoice confirmation, microdeposit fallback, fulfillment and trial setup
- [[source-stripe-subscriptions-naver-pay]] — The 2026-05-13 capture is a full Naver Pay subscription guide with SetupIntents-labeled, Subscriptions API, and Stripe-hosted Checkout variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-kakao-pay]] — The 2026-05-13 capture is a full Kakao Pay subscription guide with SetupIntents-labeled, Subscriptions API, and Stripe-hosted Checkout variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-kr-card]] — Stripe's 2026-05-13 capture explains three `kr_card` subscription integration variants: SetupIntents, direct Subscriptions API with PaymentIntent confirmation, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-revolut-pay]] — The May 13, 2026 full guide documents three Revolut Pay subscription paths: SetupIntents API, direct Subscriptions API plus PaymentIntent confirmation, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pix]] — The 2026-11-07 capture of this canonical URL is a 15-line navigation index pointing to Stripe-hosted Checkout, Setup Intents API, and Subscriptions API variants. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-paypal]] — Stripe's May 2026 PayPal subscription guide describes two paths: Stripe-hosted Checkout and a Direct API flow using a SetupIntent and PayPal billing agreement. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-klarna]] — The 2026-05-13 Klarna subscription guide contains two paths: Stripe-hosted Checkout, which it recommends for saving Klarna as a payment method, and an advanced Payment Element integration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-cash-app-pay]] — The 2026-05-13 combined guide describes three Cash App Pay subscription paths: Setup Intents API (save a payment method, then subscribe), Subscriptions API (create and confirm separately), and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-becs-debit]] — December 2026 Australian BECS Direct Debit subscription guide covering DDR setup, Accounts v2 and Customers v1, first-payment verification and trial timing
- [[source-stripe-subscriptions-bank-transfers]] — Stripe Subscriptions — Set Up Bank Transfer Subscription · December 29, 2026 · [[source-stripe-subscriptions-bank-transfers#December 29, 2026 · Set up a subscription with bank transfers|Set up a subscription with bank transfers]]
- [[source-stripe-subscriptions-bacs-debit]] — December 29, 2026 Stripe Checkout guide for Bacs Direct Debit subscriptions, delayed payment confirmation and local webhook testing
- [[source-stripe-subscriptions-amazon-pay]] — The 2026-05-13 Stripe guide describes three Amazon Pay subscription paths: Setup Intents API, Payment Intents API, and a Stripe-hosted Checkout page. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-ach-debit]] — ACH subscription setup: 10-day microdeposit window, default PM webhook step, trial SetupIntent flow, Checkout delayed events, 11 test scenarios
- [[source-stripe-subscriptions-payment-methods-setting]] — Stripe's November 7, 2026 guide explains that subscription `payment_settings.payment_method_types` limits the **types allowed** to pay subscription invoices; it does not select a single saved default payment method. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-billing-collection-method]] — Stripe's Billing collection-method guide describes `charge_automatically` and `send_invoice` for invoices and subscriptions. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-invoices]] — Stripe Subscriptions — Subscription Invoices · December 29, 2026 · [[source-stripe-subscriptions-invoices#December 29, 2026 · Bulk update invoice line items|Bulk update invoice line items]] · [[source-stripe-subscriptions-invoices#December 29, 2026 · Update an invoice's line item|Update an invoice's line item]] · [[source-stripe-subscriptions-invoices#December 29, 2026 · Create an invoice item|Create an invoice item]]
- [[source-stripe-billing-ios-sdk]] — BillingSDK for iOS integration. May describes the private preview. November covers Customer Sessions, buy controls, entitlements and the portal.
- [[source-stripe-subscriptions-prebilling]] — Prebilling uses `billing_schedules` on a subscription to invoice licensed-price items for future service periods when creating or updating the subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-pause]] — Stripe Billing guide to immediate subscription pause, cancellation timing with `cancel_at_period_end` and resume payment outcomes
- [[source-stripe-subscriptions-cancel]] — Stripe Billing cancellation guide covering multiple live subscriptions, card dispute thresholds and the Adaptive Pricing fallback
- [[source-stripe-subscriptions-pending-updates]] — Stripe's pending updates normally defer an invoice-generating subscription change until payment succeeds. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-prorations]] — Stripe subscription prorations guide covering invoice display, manual subscription and schedule credits, previews and per-request billing controls.
- [[source-stripe-subscriptions-change-price]] — Stripe's Subscriptions API guide describes changing a subscription item's price to upgrade or downgrade an existing subscription. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-modify]] — Modify subscriptions hub: billing-related vs non-billing updates, discount+proration mixed-call behavior, pending updates
- [[source-stripe-billing-entitlements]] — 2026-12-29 Feature object API reference covering default inclusion of inactive Features, the `archived=false` exclusion and sandbox `livemode`. December 29, 2026 Feature Update API reference covering editable attributes, permanent deactivation and default list visibility for inactive Features.
- [[source-stripe-products-prices]] — Stripe Products and Prices · December 29, 2026 · [[source-stripe-products-prices#December 29, 2026 · How products and prices work|How products and prices work]] · [[source-stripe-products-prices#December 29, 2026 · Manage products and prices|Manage products and prices]]
- [[source-stripe-payment-records]] — Stripe Payment Records API · December 29, 2026 · [[source-stripe-payment-records#December 29, 2026 · Report a refund|Report a refund]]
- [[source-stripe-payment-methods]] — Stripe Payment Methods API · December 29, 2026 · [[source-stripe-payment-methods#December 29, 2026 · Create a PaymentMethod|Create a PaymentMethod]]
- [[source-stripe-checkout-sessions]] — December 2026 Checkout Sessions API overview distinguishes embedded full pages from forms and identifies native mobile checkout as a private preview.
- [[source-stripe-payment-intents]] — Stripe PaymentIntents and SetupIntents Lifecycle · December 29, 2026 · [[source-stripe-payment-intents#December 29, 2026 · Create a PaymentIntent|Create a PaymentIntent]] · [[source-stripe-payment-intents#December 29, 2026 · Retrieve a PaymentIntent|Retrieve a PaymentIntent]] · [[source-stripe-payment-intents#December 29, 2026 · Update a PaymentIntent|Update a PaymentIntent]] · [[source-stripe-payment-intents#December 29, 2026 · Create a SetupIntent|Create a SetupIntent]] · [[source-stripe-payment-intents#December 29, 2026 · Update a SetupIntent|Update a SetupIntent]]
- [[source-stripe-api-tour]] — Conceptual tour of how Stripe API objects cooperate across payment integrations, including an illustrative PaymentIntent path and the roles of PaymentMethod, Charge, and Event. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-legacy-apis]] — Stripe Legacy APIs · December 29, 2026 · [[source-stripe-legacy-apis#December 29, 2026 · Migrate to the Payment Intents API|Migrate to the Payment Intents API]] · [[source-stripe-legacy-apis#December 29, 2026 · Charges versus Payment Intents APIs|Charges versus Payment Intents APIs]] · [[source-stripe-legacy-apis#December 29, 2026 · Confirm a Setup Intent with an Element|Confirm a Setup Intent with an Element]]
- [[source-stripe-glossary]] — Stripe Glossary, 2026-12-29 — Dashboard processor selection, retry actions and analytics in Orchestration
- [[source-stripe-building-with-ai]] — AI developer tools: MCP server, agent skills (npx/Claude Code/Cursor), AI coding platforms, plain text docs, VS Code AI assistant
- [[source-stripe-accept-a-payment]] — Stripe: Accept a Payment · December 29, 2026 · [[source-stripe-accept-a-payment#December 29, 2026 · Online payments|Online payments]]
- [[source-stripe-payment-links]] — Stripe Payment Links Overview · December 29, 2026 · [[source-stripe-payment-links#December 29, 2026 · Update a payment link|Update a payment link]] · [[source-stripe-payment-links#December 29, 2026 · Create a payment link|Create a payment link]] · [[source-stripe-payment-links#December 29, 2026 · Customize checkout for Payment Links|Customize checkout for Payment Links]]
- [[source-stripe-build-payments-page]] — December 29, 2026 website guide comparing three `Checkout Sessions` payment UIs and linking to the `Payment Intents` alternative for Elements.
- [[source-stripe-checkout-quickstart]] — Stripe Checkout Quickstart — Hosted & Embedded · December 29, 2026 · [[source-stripe-checkout-quickstart#December 29, 2026 · Embed a checkout page in your site|Embed a checkout page in your site]]
- [[source-stripe-checkout-form]] — Checkout form (custom path): single iframe, 100+ methods, built-in returning UI, Appearance API, 2 layouts (single-page + multi-step)
- [[source-stripe-how-checkout-works]] — The April 20, 2026 full guide captured hosted page, embedded page, and Checkout Elements bodies: their Checkout Session lifecycles, 26-row Hosted feature table, mixed carts, saving, expiration, webhooks, and agentic checkout. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-appearance]] — The full guide captured on 2026-04-20 describes Dashboard branding defaults and per-Checkout Session `branding_settings` for its Hosted page and Embedded page variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-card-brands]] — Card brand blocking: brands_blocked param, 4 brands (discover_global_network covers Discover/Diners/JCB/UnionPay/Elo), filters Link/Apple Pay/Google Pay/saved PMs
- [[source-stripe-checkout-product-images]] — Product images: products.create images param, inline price_data.product_data, drives conversion
- [[source-stripe-checkout-shipping]] — Charge for shipping: ShippingRate API, shipping_options, delivery estimates, shipping tax, payment mode only
- [[source-stripe-checkout-taxes]] — Collect taxes: automatic_tax param, new/existing customer flows, Accounts v2 + Customers v1, customer_update, wallet constraints
- [[source-stripe-checkout-manual-tax-rates]] — Manual Tax Rates: TaxRate API, fixed + dynamic rates, 30-country list, wallet constraints, Dashboard reporting exports
- [[source-stripe-checkout-custom-shipping-options]] — Historical April 2026 Embedded Checkout shipping callback and related line-item guide. Stripe.js 9.14.0 deprecates `onShippingDetailsChange`; retain the historical pattern for version-specific maintenance and verify a current replacement before new implementation. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-checkout-custom-components]] — Custom fields (3 types), custom text (4 placements), ToS consent, payment method reuse agreement, localization, Dashboard policies
- [[source-stripe-checkout-build-subscriptions]] — Full subscription integration: product/price setup, Checkout Session, webhook provisioning, customer portal, flexible billing mode
- [[source-stripe-checkout-dashboard-payment-methods]] — Dashboard payment methods: migration guide, Apple Pay/Google Pay defaults, delayed notification PM webhook pattern, test table
- [[source-stripe-adaptive-pricing]] — Adaptive Pricing: 150+ countries, 20 local PMs, presentment_details, 0% merchant / 2–4% customer fee, restrictions, refunds
- [[source-stripe-checkout-discounts]] — Stripe Checkout: Add Discounts · December 29, 2026 · [[source-stripe-checkout-discounts#December 29, 2026 · Add discounts, upsells, and optional items|Add discounts, upsells, and optional items]]
- [[source-stripe-checkout-optional-items]] — Optional items: optional_items API, adjustable_quantity, cross-sells, limitations table
- [[source-stripe-checkout-save-and-reuse]] — December 29, 2026 full embedded Stripe Checkout guide to saving payment methods, later off-session charges and recovery after HTTP 402.
- [[source-stripe-checkout-save-during-payment]] — Save during payment: setup_future_usage vs payment_method_save, allow_redisplay, customer_creation, PM removal, GDPR note
- [[source-stripe-checkout-fulfillment]] — Fulfill orders: dual-trigger pattern, fulfill_checkout function, webhook handler, delayed PMs, landing page config
- [[source-stripe-checkout-receipts]] — Receipts + paid invoices: automatic setup, branding, invoice_creation param, invoice_data hash, delayed PM behavior, localization
- [[source-stripe-checkout-custom-success-page]] — Redirect behavior: hosted success page, embedded return page + session status, redirect_on_completion (3 modes), onComplete callback
- [[source-stripe-checkout-abandoned-carts]] — Abandoned cart recovery: consent + after_expiration.recovery, checkout.session.expired, recovery URL, anti-spam, conversion tracking
- [[source-stripe-checkout-conversion-funnel]] — GA4 conversion funnel: gtag instrumentation, begin_checkout event, Measurement Protocol, client ID linking
- [[source-stripe-checkout-embedded-analytics]] — Embedded analytics (private preview): onAnalyticsEvent, 6 event types, client_metadata, failureReason, TypeScript types
- [[source-stripe-elements-advanced-payments]] — December 2026 guide to building a custom checkout with Stripe Elements and the Payment Intents API
- [[source-stripe-checkout-elements-quickstart]] — December 29, 2026 web quickstart for Checkout Sessions with the Payment Element in HTML or React, including Session creation safeguards and delayed payment handling.
- [[source-stripe-payment-intents-quickstart]] — December 29, 2026 Stripe web quickstart for creating a PaymentIntent after Payment Element validation and confirming it in the browser.
- [[source-stripe-web-elements-overview]] — December 29, 2026 Stripe Elements web guide covering Payment Element API selection, integration-specific guides and client confirmation in React and HTML.
- [[source-stripe-payment-element]] — Payment Element: layout (3 options), Appearance API, 8 options, element combining, 17 auto-handled error codes
- [[source-stripe-payment-element-best-practices]] — Payment Element best practices: LLM instruction, HTML confirm pattern, 7-item + 5-item checklists
- [[source-stripe-payment-element-vs-card-element]] — Payment Element vs Card Element: 7 comparison tables, Card Element legacy status, migration guide
- [[source-stripe-payment-element-migration]] — December 29, 2026 web Payment Element guide to migrating from PaymentMethods to ConfirmationTokens for server-side PaymentIntent confirmation.
- [[source-stripe-payment-element-migration-ewcs]] — Payment Element migration to Checkout Sessions (recommended): one-time + future paths, 12 session options, actions.confirm()
- [[source-stripe-express-checkout-element]] — Stripe Express Checkout Element · December 29, 2026 · [[source-stripe-express-checkout-element#December 29, 2026 · Create an Express Checkout Element|Create an Express Checkout Element]] · [[source-stripe-express-checkout-element#December 29, 2026 · Update an Express Checkout Element|Update an Express Checkout Element]]
- [[source-stripe-express-checkout-element-accept-payment]] — Accept a Payment with the Express Checkout Element · December 29, 2026 · [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Accept a payment with the Express Checkout Element|Accept a payment with the Express Checkout Element]] · [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingaddresschange event|Shippingaddresschange event]] · [[source-stripe-express-checkout-element-accept-payment#December 29, 2026 · Shippingratechange event|Shippingratechange event]]
- [[source-stripe-express-checkout-element-migration]] — Migrate to the Express Checkout Element · December 29, 2026 · [[source-stripe-express-checkout-element-migration#December 29, 2026 · Migrate to the express checkout element|Migrate to the express checkout element]]
- [[source-stripe-address-element]] — Stripe Address Element · December 29, 2026 · [[source-stripe-address-element#December 29, 2026 · Address Element|Address Element]]
- [[source-stripe-currency-selector-element]] — The Currency Selector Element is an embeddable UI toggle for presenting Adaptive Pricing currency options to customers. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-link-authentication-element]] — Link Authentication Element: dual-purpose email + Link auth, onChange event, defaultValues prefill, combining with other elements
- [[source-stripe-payment-method-messaging-element]] — The Payment Method Messaging Element is a web Stripe UI component that displays localized information about available buy now, pay later (BNPL) plans on product, cart, and payment pages. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-tax-id-element]] — Stripe Tax ID Element · December 29, 2026 · [[source-stripe-tax-id-element#December 29, 2026 · Tax ID Element|Tax ID Element]]
- [[source-stripe-checkout-sessions-vs-payment-intents]] — Stripe API comparison for on-session checkout, off-session charges to saved payment methods and failed-payment recovery
- [[source-stripe-payment-element-design-integration]] — Design a Custom Payment Element Integration · December 29, 2026 · [[source-stripe-payment-element-design-integration#December 29, 2026 · Design a custom integration|Design a custom integration]]
- [[source-stripe-payment-element-custom-payment-methods]] — Add Custom Payment Methods to the Payment Element · December 29, 2026 · [[source-stripe-payment-element-custom-payment-methods#December 29, 2026 · Add custom payment methods|Add custom payment methods]]
- [[source-stripe-payment-element-customize-payment-methods]] — December 29, 2026 Payment Element guide to method eligibility, ordering, accordion count and browser card filters with Link, wallet and server enforcement limits
- [[source-stripe-migrate-payment-methods-dashboard]] — Migrate Payment Methods to the Dashboard · December 29, 2026 · [[source-stripe-migrate-payment-methods-dashboard#December 29, 2026 · Migrate payment methods to the Dashboard|Migrate payment methods to the Dashboard]]
- [[source-stripe-collect-addresses]] — Collect Physical Addresses and Phone Numbers · December 29, 2026 · [[source-stripe-collect-addresses#December 29, 2026 · Collect physical addresses and phone numbers|Collect physical addresses and phone numbers]]
- [[source-stripe-payment-element-billing-details]] — December 29, 2026 Payment Element guide to billing field choices and supplying a hidden address in `stripe.confirmPayment()`.
- [[source-stripe-charge-shipping]] — Charge for Shipping · December 29, 2026 · [[source-stripe-charge-shipping#December 29, 2026 · Charge for shipping|Charge for shipping]]
- [[source-stripe-build-subscriptions-elements]] — Build a Subscriptions Integration with Elements · December 29, 2026 · [[source-stripe-build-subscriptions-elements#December 29, 2026 · Build a subscriptions integration with Elements|Build a subscriptions integration with Elements]]
- [[source-stripe-checkout-dynamic-shipping]] — The April 21, 2026 full guide documents a beta Checkout Sessions `ui_mode: 'elements'` path for address-based server updates to shipping details and options. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-dynamic-line-items]] — The 2026-04-21 full guide demonstrates a subscription interval toggle in Checkout Sessions with `ui_mode: "elements"`: the client requests a server update, the server changes the Session's line items, and `runServerUpdate` refreshes the client Session. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-dynamic-trials]] — Dynamic trial durations (private preview): trial_period_days/trial_end mutual exclusion, removal rules, subscription mode only
- [[source-stripe-checkout-dynamic-discounts]] — Dynamic discounts (private preview): permissions.update_discounts=server_only, inline coupon_data, remove via [], loyalty/cart/promo use cases
- [[source-stripe-checkout-dynamic-amounts]] — Dynamically Update Payment Amounts · December 29, 2026 · [[source-stripe-checkout-dynamic-amounts#December 29, 2026 · Dynamically update payment amounts|Dynamically update payment amounts]]
- [[source-stripe-checkout-adjustable-quantities]] — The full 2026-04-21 guide describes quantity adjustment for Checkout Session line items. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-checkout-update-customer]] — April/November 2026 guide to attaching a Customer to an existing Checkout Session during checkout. The November guide marks preview access; an access request or registration does not establish entitlement. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-checkout-add-discounts]] — The 2026-04-21 and 2026-11-07 captures document coupons and customer-facing promotion codes for discounts in Checkout Sessions with the Elements UI. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-checkout-collect-taxes]] — Collect Taxes — Checkout Sessions and Payment Intents · December 29, 2026 · [[source-stripe-checkout-collect-taxes#December 29, 2026 · Collect taxes|Collect taxes]]
- [[source-stripe-checkout-redeem-credits]] — Access-gated Checkout Session credits overview for applying store credit or prepaid gift card amounts. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-checkout-local-currency]] — Local currency hub: Adaptive Pricing vs FX Quotes API vs Manual currency prices (FX Quotes and Manual not yet ingested)
- [[source-stripe-adaptive-pricing-elements]] — Stripe's April and November 2026 guides describe Adaptive Pricing for Checkout Sessions with Elements: Stripe chooses a relevant presentment currency, calculates a localized price, and handles conversion. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-fx-quotes-api]] — Enable Currency Conversion Using the FX Quotes API · December 29, 2026 · [[source-stripe-fx-quotes-api#December 29, 2026 · The FX Quotes API|The FX Quotes API]]
- [[source-stripe-manual-currency-prices]] — Manual multi-currency pricing lets merchants set exact amounts for additional currencies with `Price.currency_options` and pass that Price to a Checkout Session. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-payment-element-saved-pms]] — December 2026 Payment Element guide for Payment Intents covering saved-method consent, Customer Session redisplay and subscription removal, with a separate route for Checkout Sessions.
- [[source-stripe-save-during-payment-elements]] — Save a Customer's Payment Method During Payment · December 29, 2026 · [[source-stripe-save-during-payment-elements#December 29, 2026 · Save a customer's payment method when they use it for a payment|Save a customer's payment method when they use it for a payment]]
- [[source-stripe-save-and-reuse-elements]] — Save a Payment Method Without Making a Payment · December 29, 2026 · [[source-stripe-save-and-reuse-elements#December 29, 2026 · Save a customer's payment method without making a payment|Save a customer's payment method without making a payment]]
- [[source-stripe-email-receipts]] — Email receipts: CS (invoice_creation, invoice_data) vs PI (receipt_email additional, no invoices, no browser locale), Charge update rule
- [[source-stripe-checkout-manual-approval]] — Manual approval (CS only): server-side fraud/inventory/PM checks before finalizing, compatible with dynamic line items
- [[source-stripe-auth-and-capture]] — Authorization and capture windows, including up to 30 days for named JPY card networks on Japan-based accounts, partial capture and expiry.
- [[source-stripe-checkout-elements-beta-changelog]] — Dated migration history for the Elements with Checkout Sessions API beta, covering `custom_checkout_beta_*` through Basil and Clover. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-payments-overview]] — In-app payments. See the dated UI paths, payment outcome handling and Android-only NFC tap-to-add scope.
- [[source-stripe-inapp-payment-sheet]] — Payment Sheet. Dated documentation and November 2026 changes.
- [[source-stripe-inapp-custom-payment-methods]] — Mobile custom payment methods. See dated platform-specific handlers and reporting. The FlowController cancellation example applies to Android.
- [[source-stripe-inapp-appearance-api]] — Mobile Appearance API: fonts/colors/shapes/primary button across iOS/Android/RN, dark mode patterns, font name conventions (7 images)
- [[source-stripe-inapp-finalize-payments-server]] — Server finalization for in-app payments. Compare the dated ConfirmationToken flow, wallet configuration and CustomerSession setup across platforms.
- [[source-stripe-inapp-save-during-payment]] — Saving during a mobile payment. See the dated supported-method scope, applicable consent and redisplay requirements, and off-session reuse.
- [[source-stripe-inapp-set-up-future-payments]] — Mobile setup (no initial charge): SetupIntent supports card/Bancontact/iDEAL/Link/SEPA/Sofort/US bank, setupIntentClientSecret, FlowController
- [[source-stripe-inapp-filter-card-brands]] — PaymentSheet card-brand filters. See dated platform wallet, client filtering and server confirmation scope.
- [[source-stripe-inapp-payment-element]] — Mobile Payment Element: embeds in app screen (vs Payment Sheet full-screen), radio/checkmark/floating layouts, inline wallets
- [[source-stripe-inapp-accept-payment-embedded]] — Embedded Payment Element mobile integration. See dated platform flows, saving and redisplay, and the separate per-method configuration preview.
- [[source-stripe-inapp-embedded-appearance-api]] — Embedded Appearance API: selectedBorderWidth, 4 row styles, flatWithDisclosure requires immediateAction, per-style separators/colors
- [[source-stripe-inapp-embedded-custom-payment-methods]] — Custom payment methods in Embedded Payment Element. See the dated platform handlers, result reporting and example differences.
- [[source-stripe-inapp-embedded-filter-card-brands]] — Mobile Embedded Payment Element card-brand filters. See the April guide, retained iOS 26.11.0 type aliases and wallet behavior by platform.
- [[source-stripe-inapp-address-element]] — Mobile Address Element. See the April platform-specific PaymentSheet, Payment Element and Link pairings and the November platform selector.
- [[source-stripe-inapp-collect-addresses]] — Mobile Address Element integration. The guide compares platform-specific collection, requirements, address prefill and payment handoff.
- [[source-stripe-inapp-payment-method-messaging-element]] — Mobile payment-method messaging. Compare April iOS and Android guidance, November platform navigation and separately dated React Native preview scope.
- [[source-stripe-inapp-display-bnpl-messaging]] — Display BNPL Messaging — Mobile Integration Guide. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-inapp-ios-android-purchases]] — Stripe's April 22, 2026 mobile digital-goods overview is a short **US-scoped navigation page**. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-checkout]] — Stripe's 2026-11-07 capture describes a US iOS digital-goods and subscription app-to-web Checkout path: model credits with Products and Prices, use a customer-configured Account (Accounts v2) or Customer (Customers v1), open Checkout in Safari, return through a Universal Link, and update server-owned entitlements from payment events. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-payment-links]] — The April and November 2026 captures describe an iOS digital-goods and subscription path that opens a **Stripe-hosted Payment Link page in Safari** and returns to the app through a universal link. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-custom-checkout]] — The April and November 2026 captures describe an **iOS app-to-web subscription checkout**: the app opens the merchant's own Elements/Payment Element checkout page in Safari, then uses a universal link to return to the app. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-digital-goods-customer-portal]] — Guide for **managing** iOS digital-goods subscriptions through a Stripe-hosted customer portal opened from the app in Safari. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-inapp-customer-sheet]] — CustomerSheet (Payment Method Settings Sheet): app settings PM management, CustomerSession+SetupIntent endpoints, iOS UIKit/SwiftUI/Android/RN, ACH optional
- [[source-stripe-inapp-migrate-confirmation-tokens]] — Mobile ConfirmationToken migration. See the April examples for conditional context and optional saved-card CVC and the November platform selector.
- [[source-stripe-inapp-without-card-auth]] — Basic mobile card acceptance. See the dated geographic scope and the distinction between an authentication-required error and an integration that handles customer actions.
- [[source-stripe-inapp-save-card-without-auth]] — Basic mobile card saving. The dated guide distinguishes Customer attachment, future use and later on-session or off-session confirmation.
- [[source-stripe-inapp-upgrade-to-handle-actions]] — Basic mobile card integration upgrade. The dated guide explains manual confirmation, required customer action, reconfirmation and a conflicting historical sandbox row.
- [[source-stripe-managed-payments-overview]] — December 2026 Managed Payments overview covering Checkout and Payment Links compatibility and excluded Elements and advanced API flows.
- [[source-stripe-managed-payments-eligibility]] — Managed Payments eligibility. The November capture lists 37 merchant locations and describes conditional Stripe refund authority within 60 days.
- [[source-stripe-managed-payments-tax-compliance]] — Managed Payments tax coverage and exceptions. See seller and buyer scope and the no-additional-fee rule for automatic Stripe Tax calculation on these transactions.
- [[source-stripe-managed-payments-how-it-works]] — December 2026 Managed Payments guide to refund approval settings, Klarna and Afterpay access, and three Private Preview payment methods
- [[source-stripe-managed-payments-changelog]] — Managed Payments changelog covering Stripe Sigma table names, Checkout future-usage options and invoice payment restrictions
- [[source-stripe-managed-payments-setup]] — Managed Payments Checkout setup. See the dated product eligibility, consent, tax behavior and webhook requirements.
- [[source-stripe-managed-payments-update-checkout]] — December 2026 migration guide for existing hosted or embedded Checkout, covering one-time payments, new Managed Payments subscriptions and mode-specific parameter removals.
- [[source-stripe-managed-payments-mobile]] — December 2026 iOS Safari Checkout guide for eligible digital purchases and new Managed Payments subscriptions in countries permitting external payment links.
- [[source-stripe-managed-payments-payment-links]] — Use Payment Links with Managed Payments. Dated documentation and November 2026 changes.
- [[source-stripe-recurring-payments-overview]] — Stripe’s December 2026 recurring payments guide covers charging saved methods when customers are absent, setting installment phase `duration` on API `2025-06-30.basil` or later and using `end_behavior=cancel` to cancel the subscription at phase end.
- [[source-stripe-terminal-overview]] — Stripe Terminal integration options, including the dated November no-code route and its eligibility boundaries.

- [[source-stripe-terminal-additional-payment-methods]] — Terminal QR payment methods and dated smart-reader API evidence.

- [[source-stripe-terminal-collect-tips]] — Terminal tipping: on-reader (reader-prompted, wide country support) vs on-receipt (US only, tip added at capture); mandatory tips in original amount
- [[source-stripe-terminal-on-receipt-tipping]] — US on-receipt tipping through overcapture, including the iOS and Android SDK 6.0.0 manual-capture requirement.
- [[source-stripe-terminal-on-reader-tipping]] — On-reader tipping with dated reader-market availability, capture and amount conditions.
- [[source-stripe-terminal-save-payment-details]] — Save payment details: generated_card for online reuse, off-session charging, card fingerprints, compliance requirements
- [[source-stripe-terminal-save-directly]] — Terminal payment-detail saving with SetupIntents, dated card and platform limits and November variant navigation.
- [[source-stripe-terminal-save-after-payment]] — Terminal payment-detail saving after payment, dated generated-card caveats and November variant navigation.
- [[source-stripe-terminal-incremental-authorizations]] — Stripe Terminal incremental authorizations guide for card-present eligibility, manual capture setup and server-side increment and capture outcomes.
- [[source-stripe-terminal-extended-authorizations]] — Stripe Terminal extended authorization guide covering card eligibility, manual capture on iOS and Android SDK 6.0.0, and authorization capture deadlines on the Charge.
- [[source-stripe-terminal-regional]] — Regional Terminal guidance and the dated Basil Interac capture migration.

- [[source-stripe-terminal-refunds]] — Terminal cancellation and refund routes, with dated Interac and amount-unit requirements.
- [[source-stripe-terminal-receipts]] — Terminal receipts, test-key handling and confirmation and capture timing.
- [[source-stripe-terminal-display-cart]] — Terminal cart display, clearing and pre-dip scope by integration, with November variant navigation.
- [[source-stripe-terminal-collect-inputs]] — Terminal on-screen inputs, device and SDK scope, and November integration-route navigation.
- [[source-stripe-terminal-collect-data]] — Terminal customer data collection, reader and preview limits, retention and November SDK route selection.
- [[source-stripe-terminal-collect-nfc-data]] — Terminal NFC collection preview, compatibility and result scope, with November route selection.
- [[source-stripe-terminal-apps-on-devices]] — December 2026 Stripe Terminal Apps on Devices overview covering Dashboard enablement, Android POS integration modes, supported readers, DevKit limits and Connect deployment eligibility.
- [[source-stripe-terminal-apps-on-devices-build]] — Stripe Terminal Apps on Devices build and test guide covering DevKit setup, Android and React Native integration, serverless access and sandbox kiosk testing
- [[source-stripe-terminal-apps-on-devices-app-review]] — Stripe Terminal Apps on Devices guide to review eligibility, DevKit preparation and payment UI safeguards
- [[source-stripe-terminal-apps-on-devices-submit]] — Stripe Terminal: Apps on Devices — Submit Your App · December 29, 2026 · [[source-stripe-terminal-apps-on-devices-submit#December 29, 2026 · Submit your app|Submit your app]]
- [[source-stripe-terminal-apps-on-devices-deploy-dashboard]] — December 2026 Stripe Terminal Dashboard guide to deploying approved Android apps by device type and location, sharing apps across accounts and staging rollouts.
- [[source-stripe-terminal-apps-on-devices-deploy-api]] — Apps on Devices deploy via API (private preview): deploy groups + locations, same behavior as Dashboard
- [[source-stripe-terminal-apps-on-devices-monitor]] — Dashboard app deployment monitoring, with dated status and installation-attempt distinctions.
- [[source-stripe-terminal-apps-on-devices-troubleshooting]] — Terminal app troubleshooting, protected settings, multi-app behavior and Dashboard deployment boundaries.
- [[source-stripe-terminal-order-and-return-readers]] — Stripe Terminal: Place Hardware Orders · December 29, 2026 · [[source-stripe-terminal-order-and-return-readers#December 29, 2026 · Terminal hardware orders|Terminal hardware orders]]
- [[source-stripe-terminal-warranty-claims]] — Warranty claims: 1-year coverage on readers, Dashboard flow, 48h review, replacement warranty carryover
- [[source-stripe-terminal-register-readers]] — Terminal reader registration, including November Connect delegation and order preregistration.
- [[source-stripe-terminal-locations-and-zones]] — Terminal Locations and zones, reader discovery and dated country and address requirements.
- [[source-stripe-terminal-configurations]] — Terminal configurations and inheritance, with dated Dashboard and API limits and November route selection.
- [[source-stripe-terminal-admin-menu-passcode]] — Terminal admin menu passcode settings, inheritance and timing, with November Dashboard and API navigation.
- [[source-stripe-terminal-splash-screen]] — Terminal splash screen configuration by model and connection path, with November Dashboard and API navigation.
- [[source-stripe-terminal-offline-mode-config]] — Fleet offline configuration, device forwarding and propagation, with November Dashboard and API navigation.
- [[source-stripe-terminal-reboot-time]] — Terminal reboot configuration, timezone and timing, with November Dashboard and API navigation.
- [[source-stripe-terminal-tipping-config]] — Terminal fleet tipping configuration and propagation, with November Dashboard and API navigation.
- [[source-stripe-terminal-wifi-config]] — Terminal fleet Wi-Fi configuration, user selection and credential behavior, with November route navigation.
- [[source-stripe-terminal-cellular-config]] — Terminal fleet cellular setup, dated activation and network scope, with November Dashboard and API navigation.
- [[source-stripe-terminal-monitor-readers]] — Monitor readers: Dashboard readers list, smart reader health/connectivity details, 30-day event log (public preview)

- [[source-stripe-terminal-testing]] — December 2026 Stripe Terminal testing guide covering sandbox setup, payment verification, simulated readers and physical test cards.

- [[source-stripe-terminal-js-sdk-reference]] — Stripe Terminal JavaScript SDK reference for displaying a surcharge notice during collection and configuring reader consent during payment processing.
- [[source-stripe-terminal-mobile-readers]] — Terminal mobile-reader lineup and dated market and Chipper support guidance.
- [[source-stripe-terminal-bbpos-wisepad3]] — BBPOS WisePad 3 reader reference for December 2026 covering mobile SDK connections, regional software versions and firmware `4.01.09.00`.
- [[source-stripe-terminal-stripe-m2]] — Stripe Reader M2 connection and status indications, with dated firmware and setup discrepancies.
- [[source-stripe-terminal-smart-readers]] — December 2026 Stripe Terminal smart-reader overview covering the expanded 39-market S710 list, integration options and maintenance guidance.
- [[source-stripe-terminal-s700-s710]] — December 2026 Stripe Reader S700/S710 reference covering app `2.47.4.0` fixes, regional firmware versions, diagnostics and automatic updates.
- [[source-stripe-terminal-bbpos-wisepos-e]] — BBPOS WisePOS E operations and regional firmware guide, December 29, 2026, covering reader app `2.47.4.0` and its display, update progress and crash fixes.
- [[source-stripe-terminal-tap-to-pay]] — Stripe Terminal: Tap to Pay (iPhone + Android) · December 29, 2026 · [[source-stripe-terminal-tap-to-pay#December 29, 2026 · Create an Onboarding Link|Create an Onboarding Link]]

- [[source-stripe-terminal-tap-to-pay-readers]] — Tap to Pay reader market lists and platform-specific MPoC statements as documented in November 2026.
- [[source-stripe-terminal-sdk-migration-guide]] — Historical Terminal SDK v5 migration guidance and November v6 iOS and Android route selection.
- [[source-stripe-terminal-sdk-v4-migration-guide]] — Historical Terminal SDK v4 consent, reconnect and SDK migration details, with November platform navigation.
- [[source-stripe-terminal-sdk-v3-migration-guide]] — Historical Terminal SDK v3 behavior by platform, with November iOS and Android navigation.
- [[source-stripe-terminal-deployment-checklist]] — Deployment checklist: 10 items (ConnectionToken, capture, receipts, reconcile, Chipper updates, registration, Locations, reader UI, SDK, passcode)
- [[source-stripe-terminal-reader-product-sheets]] — Reader product sheets index: S700/S710/M2/BBPOS/Verifone PDF specs and operating info
- [[source-stripe-payment-methods-overview]] — December 2026 Add payment methods overview covering Dashboard activation, explicit `payment_method_types` and regional preview listings
- [[source-stripe-payment-method-integration-options]] — December 2026 web integration guide covering Checkout recommendations, custom payment method support across five paths and versioned payment method restrictions
- [[source-stripe-automatic-payment-methods]] — Aug 2023 API change: dynamic payment methods as default, allow_redirects option, 3 server-side confirmation paths
- [[source-stripe-cards]] — December 2026 Stripe online card guide covering brand and country restrictions, Jaywan’s UAE private preview and UnionPay through Apple Pay on the web and iOS.
- [[source-stripe-cit-mit]] — CIT/MIT: definitions, MIT compliance requirements, card brand change blocks MIT, Card Account Updater event
- [[source-stripe-how-cards-work]] — Stripe explains an online card payment as **format check → possible customer authentication → bank authorization hold → capture**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-card-product-codes]] — Card product codes: brand_product field, Visa 41 + Mastercard 200+ codes, test card PMs
- [[source-stripe-cartes-bancaires]] — Stripe's **2026-05-01 full capture** describes Cartes Bancaires (CB), France's local card network. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-mastercard-tlid]] — Mastercard TLID: 2026 requirement (Jun 2 retain, Oct 23 send with MIT), 22-char identifier, Stripe auto-handles
- [[source-stripe-eftpos-australia]] — December 29, 2026 Stripe eftpos Australia guide covering Apple Pay capture defaults, token routing and manual capture restrictions
- [[source-stripe-co-badged-cards-compliance]] — The 2026-05-01 Stripe guide explains cardholder network choice for co-badged cards, including regional applicability, Stripe integration variants, Connect merchant-of-record conditions, and test examples. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-installments]] — Installments index: Mastercard Installments (4×), Mexico meses sin intereses, Japan 分割払い
- [[source-stripe-jp-installments]] — Stripe's May 1 and November 7, 2026 captures describe Japanese credit-card installments (分割払い): the customer splits a purchase over billing statements while the card issuer extends credit and collects installments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-jp-installments-accept-payment]] — The full guide captured **2026-05-01** describes Japan installment card payments through Checkout, Payment Element, Direct Payment Intents API, Invoices, and Payment Links, with sandbox card examples. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-mastercard-installments]] — Mastercard Installments. Compare separately dated customer and Stripe-account locations, prohibited business categories and availability for recurring payments.
- [[source-stripe-mx-installments]] — Mexico meses sin intereses. Compare dated consumer card eligibility, available installment terms and issuer lists.
- [[source-stripe-mx-installments-accept-payment]] — Accept Meses Sin Intereses Card Payments. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-balance-pay]] — Stripe: Pay with Stripe Balance · December 29, 2026 · [[source-stripe-balance-pay#December 29, 2026 · Charge SaaS fees to your connected accounts|Charge SaaS fees to your connected accounts]]
- [[source-stripe-stablecoin-payments]] — Dated stablecoin and network support, business eligibility, USD settlement, refunds and product availability.
- [[source-stripe-accept-stablecoin-payments]] — The May 1, 2026 capture is a detailed, bundled guide for enabling Pay with Crypto and integrating through **six variant routes**: Checkout, Elements with Checkout Sessions API, Elements with Payment Intents API, Direct API, iOS, and Android. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-crypto-deposit-mode]] — December 2026 Stripe API-only deposit mode guide covering USDC overpayment limits on Tempo, Base and Solana under `2026-03-25.preview`.
- [[source-stripe-bank-debits]] — Stripe describes bank debits as mandate-authorized pulls from a customer's bank account for one-time or recurring purchases. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-ach-direct-debit]] — Stripe ACH Direct Debit guide for US bank accounts, including manual verification fallback, partial refunds and in-app payment support.
- [[source-stripe-ach-accept-payment]] — The guide captured 2026-05-02 at this URL covers ACH Direct Debit through Checkout, Elements with the Checkout Sessions API, Elements with the Payment Intents API, Direct API, iOS, Android, React Native, and Webview. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-ach-set-up-payment]] — The 2026-11-07 base-URL capture is a variant index for Checkout, Elements, iOS, Android, and React Native. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-ach-migration]] — Stripe ACH Direct Debit migration guide covering legacy payment identification, mandate requirements and asynchronous Checkout payment outcomes
- [[source-stripe-ach-migrate-bank-accounts]] — The 2026-05-02 guide at this canonical URL explains how to reuse existing ACH `BankAccount` objects collected through Stripe's Tokens API with Checkout Sessions or the Payment Intents API. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-ach-migrate-from-processor]] — ACH migrate from another processor: Stripe-managed vs self-service, verification skip, raw bank details SetupIntent
- [[source-stripe-twint]] — December 2026 TWINT overview covering Swiss CHF payments, off-session private preview, mandate limits and Connect statement names.
- [[source-stripe-twint-accept-payment]] — TWINT integration: Checkout + Direct API (confirmTwintPayment), redirect flow, save-during-payment
- [[source-stripe-twint-save-during-payment]] — TWINT save during payment: setup_future_usage, off-session charging, return_url not required for saved method
- [[source-stripe-twint-set-up-future-payments]] — TWINT setup-only (no payment): SetupIntent via Checkout/Elements/Direct API, confirmTwintSetup, mandate_data
- [[source-stripe-wero]] — December 2026 standalone Wero guide for B2C payments in preview account markets, EUR limits, app authorization, refunds and bank-dependent disputes
- [[source-stripe-wero-accept-payment]] — Wero acceptance across Checkout, Elements and Direct API, with scoped return parameters and status handling.
- [[source-stripe-usage-based-billing-how-it-works]] — December 2026 guide to the basic Billing Meters lifecycle, asynchronous usage summaries and when Stripe recommends Metronome.
- [[source-stripe-usage-based-billing-use-cases]] — Usage-based pricing models: pay-as-you-go, flat fee+overages (v1 only), credit-based
- [[source-stripe-usage-based-billing-payg]] — Dated basic Billing Meters pay-as-you-go workflow. The November guide recommends Metronome for new usage-based integrations, while existing Billing Meters integrations need not migrate; it does not establish account access. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-usage-based-billing-flat-fee-overages]] — Stripe’s December 2026 flat fee and overages guide covers Billing Meters, invoice timing, conflicting rate units and Accounts v2 customer setup.
- [[source-stripe-usage-based-billing-credits]] — December 2026 Stripe guide to credit-based subscriptions with basic Billing Meters, invoice-time reconciliation and Accounts v2 customer setup.
- [[source-stripe-usage-based-billing-recording-usage]] — Stripe's dated recording-usage hub for basic [[stripe-usage-based-billing|Billing Meters]] explains how existing Billing Meters users record customer usage and routes to the API, Dashboard CSV, and Amazon S3 guides. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-usage-based-billing-meters-configure]] — Stripe: Create and Configure a Meter · December 29, 2026 · [[source-stripe-usage-based-billing-meters-configure#December 29, 2026 · Create and configure a meter|Create and configure a meter]]
- [[source-stripe-usage-based-billing-recording-usage-api]] — Stripe: Record Usage for Billing with the API · December 29, 2026 · [[source-stripe-usage-based-billing-recording-usage-api#December 29, 2026 · Create a Meter Event with synchronous validation|Create a Meter Event with synchronous validation]]
- [[source-stripe-usage-based-billing-recording-usage-dashboard]] — Dashboard ingestion: manual input + CSV upload (5 MB limit, field schema, error file workflow)
- [[source-stripe-usage-based-billing-recording-usage-s3]] — December 29, 2026 Stripe guide to bulk Amazon S3 meter-event imports and Python webhook testing with the Stripe CLI.
- [[source-stripe-usage-based-billing-configure-grace-period]] — December 2026 Stripe invoice finalization guide covering grace-period rules, draft threshold invoices and the omitted mid-cycle price-change warning
- [[source-stripe-usage-based-billing-credits-overview]] — December 2026 Stripe Billing credits guide covering metered subscription eligibility and the differences between billing credits, customer invoice balances and cash balances.
- [[source-stripe-usage-based-billing-credits-setup]] — Billing credits setup: create grant, price-level scoping via billable_items, funding flow
- [[source-stripe-usage-based-billing-monitor-usage-alerts]] — Stripe: Monitor Usage with Alerts · December 29, 2026 · [[source-stripe-usage-based-billing-monitor-usage-alerts#December 29, 2026 · Monitor usage with alerts|Monitor usage with alerts]]
- [[source-stripe-usage-based-billing-alerts-setup]] — Stripe: Set Up Usage-Based Alerts · December 29, 2026 · [[source-stripe-usage-based-billing-alerts-setup#December 29, 2026 · Archive a billing alert|Archive a billing alert]]
- [[source-stripe-usage-based-billing-thresholds-setup]] — Stripe: Set Up Thresholds · December 29, 2026 · [[source-stripe-usage-based-billing-thresholds-setup#December 29, 2026 · Set up thresholds|Set up thresholds]]
- [[source-stripe-usage-based-billing-manage-setup]] — UBB management: transform_quantity, mid-cycle price updates, backdated subscriptions, cancellation
- [[source-stripe-bank-transfers]] — December 29, 2026 bank transfer overview covering GBP business locations including JP, activation review, customer balance reconciliation and unresolved wire and dispute limits.
- [[source-stripe-bank-transfers-accept-payment]] — Stripe's November 7, 2026 capture of this URL is a variant index. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-customer-balance]] — Stripe: Customer Balance · December 29, 2026 · [[source-stripe-customer-balance#December 29, 2026 · The Cash balance object|The Cash balance object]] · [[source-stripe-customer-balance#December 29, 2026 · Customer invoice balance|Customer invoice balance]]
- [[source-stripe-customer-balance-reconciliation]] — Stripe: Customer Balance Reconciliation · December 29, 2026 · [[source-stripe-customer-balance-reconciliation#December 29, 2026 · Reconcile a customer_balance PaymentIntent|Reconcile a customer_balance PaymentIntent]]
- [[source-stripe-customer-balance-funding-instructions]] — This guide shows how to give a customer bank-transfer funding details before their first payment **without creating a PaymentIntent**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-bank-transfers-vban]] — VBAN permanence, allocation triggers, best practices, per-region daily/lifetime limits
- [[source-stripe-bank-transfers-refunds]] — The November 7, 2026 full guide and the older capture describe three destinations or origins: refund a bank-transfer payment to the customer's bank, refund that payment to the customer's **cash balance**, or return available customer cash balance to the customer's bank. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-fr-meal-vouchers]] — France Titres-Restaurant (Meal Vouchers). Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-accept-payment]] — French meal voucher acceptance. Compare May SIRET handling with November preview PaymentLocations, confirmation and benefit details.
- [[source-stripe-fr-meal-vouchers-connect]] — Connect for French meal vouchers. See the dated location and SIRET onboarding requirements, confirmation-time identification and fee routing.
- [[source-stripe-fr-meal-vouchers-check-balance]] — Check French Meal Vouchers Balances. Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-save-payment]] — Save a French Meal Voucher Payment Method. Dated documentation and November 2026 changes.
- [[source-stripe-fr-meal-vouchers-setup-restaurant]] — French meal voucher SIRET setup. Compare dated Dashboard and Connect paths, location checks and the Dashboard immutability scope.
- [[source-stripe-bnpl-overview]] — Stripe BNPL overview for December 29, 2026 covering SeQura invoiced subscriptions, Klarna country and option limits, and Zip’s Australian minimum.
- [[source-stripe-affirm]] — December 2026 Affirm overview covering country-specific MCCs, direct and platform financing limits, and dispute evidence deadlines
- [[source-stripe-affirm-accept-payment]] — The detailed guide captured on May 6, 2026 describes four Affirm web/API integration variants: Checkout (hosted or embedded), Checkout Sessions API with Elements, Payment Intents API with Elements, and Direct API. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-affirm-messaging]] — Legacy affirmMessage Element (deprecated); Payment Method Messaging Element is recommended
- [[source-stripe-afterpay-clearpay]] — December 2026 Afterpay and Clearpay overview covering Australian Pay in 4 limits, domestic eligibility and off-session preview wording
- [[source-stripe-afterpay-clearpay-accept-payment]] — Stripe's Afterpay/Clearpay acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-afterpay-clearpay-messaging]] — Legacy afterpayClearpayMessage Element (deprecated); auto-localizes Clearpay for UK
- [[source-stripe-alma]] — December 29, 2026 Alma payments guide for domestic EUR installments and Connect platform and marketplace onboarding
- [[source-stripe-alma-accept-payment]] — The 2026-11-07 capture of Stripe's Alma acceptance guide is a variant index. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-billie]] — December 29, 2026 Billie payments guide covering domestic B2B transaction limits and `send_invoice` subscriptions
- [[source-stripe-billie-accept-payment]] — The May 6, 2026 full guide describes integrating Billie's single-use, business Pay by Invoice method across hosted Checkout, Checkout Sessions with Elements, Payment Intents with Elements, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna]] — December 2026 Klarna payment guide covering country and plan limits, checkout verification, refunds, Connect and Terminal preview restrictions
- [[source-stripe-klarna-accept-payment]] — May 6, 2026 Klarna acceptance guide for Stripe, with Checkout, Elements, Direct API, iOS, Android, and React Native variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna-set-up-future-payments]] — The 2026-05-06 full Stripe guide describes saving a Klarna PaymentMethod for later subscription renewals or on-demand purchases. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-klarna-best-practices]] — Stripe's May and November 2026 Klarna best-practices guides recommend early Express Checkout Element placement, product-page Payment Method Messaging, relevant cart line items, and optional shipping and billing data. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-compliance]] — This Stripe page records Klarna network eligibility, marketing, termination and merchant duties. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-disputes]] — Stripe guide to Klarna payment disputes: a customer files a complaint or return request in the Klarna app; most cases pass through an inquiry before a chargeback, while some reach chargeback directly. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-klarna-supplementary-data]] — The May 6 and November 7, 2026 captures describe the same Klarna-only public preview for sending industry-specific supplementary purchase data on a PaymentIntent. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-kriya]] — Kriya B2B BNPL for the UK and GBP. The November method page lists Connect support and an early-access request. See the dated payout, dispute and refund terms.
- [[source-stripe-kriya-accept-payment]] — Kriya acceptance. The May guide describes redirects and seven-day manual capture. The November selector lists separate Checkout, Elements and Direct API routes.
- [[source-stripe-mondu]] — Stripe’s December 29, 2026 Mondu guide covers B2B private preview eligibility, currency limits, conflicting API and checkout support, and dispute deadlines.
- [[source-stripe-mondu-accept-payment]] — Mondu acceptance. See the dated May checkout, redirect and manual-capture rules and November implementation routes.
- [[source-stripe-payment-on-invoice]] — Payment on invoice: consumer BNPL DE/AT, 14-day terms, risk-based, branded invoice, T+2
- [[source-stripe-scalapay]] — December 29, 2026 Scalapay guide for Stripe account and customer markets, installment limits and single-use B2C checkout
- [[source-stripe-scalapay-accept-payment]] — Scalapay acceptance, with separate Checkout and Direct API markets, currencies, return and capture requirements.
- [[source-stripe-sequra]] — SeQura payments in Spain — single-use installments, one-off invoicing, refund verification and dispute evidence
- [[source-stripe-sequra-accept-payment]] — seQura acceptance, with dated Checkout and Direct API coverage, return handling and capture.
- [[source-stripe-sunbit]] — December 29, 2026 Sunbit payments guide for domestic US B2C eligibility, USD limits, manual capture and reuse exclusions
- [[source-stripe-sunbit-accept-payment]] — Sunbit acceptance, with dated Checkout and Direct API guidance, return handling and capture support.
- [[source-stripe-zip]] — December 29, 2026 Zip payments guide for domestic Australian and US purchases, activation review, branding and integration limits
- [[source-stripe-zip-accept-payment]] — Zip acceptance, with separate Checkout and older Direct API coverage and dated capture and redirect conditions.
- [[source-stripe-real-time-payments]] — Real-time payments: Pay by Bank/PayNow/PayTo/PromptPay/Swish, PayTo standout (SetupIntents)
- [[source-stripe-pay-by-bank]] — December 2026 Stripe Pay by Bank overview covering business locations, customer bank eligibility and Bacs-backed recurring private-preview integrations.
- [[source-stripe-pay-by-bank-accept-payment]] — Pay by Bank acceptance. The May guide documents Checkout and Elements and dates the manual statement-descriptor requirement. The November capture links variants.
- [[source-stripe-p24]] — Stripe’s December 29, 2026 Przelewy24 guide covers Polish customer payments, eligibility, Connect activation and `send_invoice`-only subscription collection.
- [[source-stripe-p24-accept-payment]] — Przelewy24 acceptance. The May guide details variant-specific fields and flows. The November selector lists Checkout, Elements and mobile routes.
- [[source-stripe-paynow]] — December 2026 Stripe PayNow overview for Singapore SGD QR payments, customer-paid subscription invoices, Radar and Connect payee names.
- [[source-stripe-paynow-accept-payment]] — PayNow Checkout and web acceptance, with QR rendering and payment outcome handling.
- [[source-stripe-payto]] — December 29, 2026 Stripe PayTo guide for Australian AUD payments, business eligibility, mandate limits and optional Billing retries.
- [[source-stripe-pix]] — December 2026 Pix guide covering domestic Brazilian one-time invoice restrictions, off-session private preview and Pix Automático mandate requirements.
- [[source-stripe-pix-accept-payment]] — Pix acceptance, with dated Checkout and Elements modes, tax identifier requirements and QR timing.
- [[source-stripe-pix-save-payment-details]] — Pix future-payment setup and mandates, with scoped Checkout and Direct API paths and outcome events.
- [[source-stripe-pix-automatico]] — Stripe Pix Automático guide covering recurring mandates, pre-debit notices, retries and IOF when Brazilian customers pay businesses outside Brazil (2026-12-29).
- [[source-stripe-promptpay]] — Stripe PromptPay overview for Thai customers paying in THB, including transaction limits, refund paths and repeat QR debits
- [[source-stripe-promptpay-accept-payment]] — PromptPay acceptance with Checkout and web QR confirmation, including channel-specific customer data.
- [[source-stripe-swish]] — Swish payments overview for December 2026 covering Swedish B2C eligibility, authorization, refund webhook verification and product limits.
- [[source-stripe-swish-accept-payment]] — Swish acceptance, with dated Checkout, Elements, Direct API and mobile variants and QR rules.
- [[source-stripe-upi]] — December 29, 2026 Stripe UPI guide for India customer payments in INR, business eligibility, AutoPay mandates and dispute responses
- [[source-stripe-upi-accept-payment]] — UPI acceptance via Checkout and the two Elements API paths, with distinct QR, Session and payment outcomes.
- [[source-stripe-upi-set-up-future-payments]] — UPI future-payment setup, mandate and recurring charge routes, including the separate Direct API path.
- [[source-stripe-upi-autopay]] — UPI AutoPay guide covering INR mandates for Adaptive Pricing subscriptions, setup authorization, recurring debit notices and mandate limits
- [[source-stripe-vouchers]] — Cash vouchers and method-specific payment channels, outcome timing, product support and refund rules.
- [[source-stripe-boleto]] — Stripe Boleto overview for domestic BRL vouchers, December 2026 in-app support and off-session private preview limits.
- [[source-stripe-boleto-accept-payment]] — Stripe: Accept a Boleto Payment · December 29, 2026 · [[source-stripe-boleto-accept-payment#December 29, 2026 · Confirm a Boleto payment|Confirm a Boleto payment]]
- [[source-stripe-boleto-subscription]] — Stripe’s December 2026 Boleto subscription guide covers emailed invoices and automatic voucher generation with Accounts v2 or Customers v1.
- [[source-stripe-boleto-invoices]] — Stripe Boleto invoice guide, December 2026 — pending item inclusion, collection choices and voucher payment after finalization
- [[source-stripe-konbini]] — December 2026 Stripe Konbini guide for Japanese cash vouchers, payment confirmation, subscription invoices, refunds and conflicting Connect guidance.
- [[source-stripe-konbini-accept-payment]] — Konbini Checkout and Direct API. The May guide documents voucher issuance, later fulfillment, expiry and refunds. The November selector links both routes.
- [[source-stripe-multibanco]] — December 2026 Multibanco overview covering single-use EUR vouchers, `send_invoice` subscriptions and delayed payment confirmation.
- [[source-stripe-multibanco-accept-payment]] — Multibanco acceptance. The May guide documents voucher instructions, expiry and async payment confirmation. The November capture routes to integration variants.
- [[source-stripe-oxxo]] — Stripe’s December 2026 OXXO overview covers merchant eligibility, cash vouchers for customers in Mexico, payment confirmation and settlement.
- [[source-stripe-oxxo-accept-payment]] — OXXO acceptance. The May guide documents voucher creation and later cash payment confirmation. The November capture links implementation variants.
- [[source-stripe-wallets]] — Stripe Wallets guide for December 2026 covering regional preview requests, product and API compatibility, Vipps Invoicing and WeChat Pay mobile web restrictions.
- [[source-stripe-alipay]] — Stripe Alipay payments guide, December 2026 — business website and purchase requirements, in-app support ambiguity and recurring preview limits.
- [[source-stripe-alipay-accept-payment]] — The detailed 2026-05-07 guide describes a single-use Alipay payment: the customer authenticates through Alipay after a website or app redirect, then returns for a payment-status notification. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-amazon-pay]] — December 2026 Amazon Pay overview covering eligibility, hosted authorization and the private preview for off-session payments
- [[source-stripe-amazon-pay-accept-payment]] — The May 7, 2026 full guide describes one-time Amazon Pay acceptance through hosted or embedded Checkout, Payment Element, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-amazon-pay-set-up-future-payments]] — The May 7, 2026 guide describes saving Amazon Pay details for later charges through hosted Checkout, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-apple-pay]] — Apple Pay: iOS/RN/Web, Stripe CSR required, domain registration, merchant tokens (iOS 16+), real card test only
- [[source-stripe-apple-pay-best-practices]] — Stripe's Apple Pay best-practices guide covers express checkout placement, moving registration until after purchase, default payment selection, Apple Pay setup prompts, certificate renewal, testing changes, and merchant tokens for recurring transactions. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-apple-pay-cartes-bancaires]] — Cartes Bancaires + Apple Pay: EUR only, iOS one-line config, web automatic
- [[source-stripe-apple-pay-recurring]] — Stripe's May 7, 2026 guide describes the customer-initiated transaction (CIT) that consumes an Apple Pay cryptogram before later off-session merchant-initiated transactions (MITs). [[stripe]] Checkout and Elements automatically apply the guide's best practices; its manual implementation sequence is for API integrations. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-apple-pay-merchant-tokens]] — The May 7 and November 7, 2026 [[stripe]] guide captures describe requesting Apple Pay merchant tokens (MPANs) for future merchant-initiated recurring, automatic-reload or deferred payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-apple-pay-disputes-refunds]] — This short [[stripe]] guide covers Apple Pay disputes, liability shift, and refunds. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-cash-app-pay]] — Cash App Pay overview for US B2C businesses covering domestic USD payments, activation review, subscriptions and Connect reuse limits.
- [[source-stripe-cash-app-pay-accept-payment]] — Stripe Cash App Pay acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-cash-app-pay-set-up-payment]] — Stripe's 2026-05-07 detailed guide describes four Cash App Pay setup variants: Checkout, Direct API, iOS, and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-google-pay]] — The 2026-11-07 base URL capture is a navigation index linking Android, React Native, and Web variants; those variant bodies were not fetched in this job. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-grabpay]] — December 2026 GrabPay overview for domestic Singapore and Malaysia payments, access review and Connect statement descriptors
- [[source-stripe-grabpay-accept-payment]] — Stripe's archived GrabPay acceptance guide describes five variants: Checkout, Direct API, iOS, Android, and React Native. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-link]] — Link: two PM type paths (link vs card+wallet), Instant Bank Payments exclusive, Thailand/Brazil caveat
- [[source-stripe-mb-way]] — December 29, 2026 MB WAY overview covering EUR payments in Portugal, app approval, Checkout limits and hosted subscription invoices.
- [[source-stripe-mb-way-accept-payment]] — MB WAY acceptance. The May guide documents app approval, delayed outcomes and dated configuration. The November capture links implementation variants.
- [[source-stripe-mobilepay]] — Stripe’s December 29, 2026 MobilePay overview covers Greenland’s DKK condition, the announced Vipps rename, checkout policy and the 10-minute authorization window.
- [[source-stripe-mobilepay-accept-payment]] — MobilePay acceptance. See the May authorization, redirect and capture distinctions and the November implementation selector.
- [[source-stripe-paypal]] — Stripe-processed PayPal guide for European businesses covering recurring approval, mandates, marketplace eligibility, refunds and disputes
- [[source-stripe-paypal-button]] — PayPal button and redirect behavior, with dated Checkout and Express Checkout Element conditions.
- [[source-stripe-paypal-activate]] — PayPal activation, account connections and dated Connect onboarding and recurring-payment qualifications.
- [[source-stripe-paypal-accept-payment]] — PayPal accept-a-payment: 5 platforms, auth windows by settlement type, preferred locale, statement descriptor, payer fields
- [[source-stripe-paypal-set-up-future-payments]] — PayPal future-payment setup, with distinct Checkout, SetupIntent, mandate and customer-action routes.
- [[source-stripe-paypal-settlement]] — PayPal settlement preference: Stripe vs PayPal balance, Dashboard reporting, reconciliation, support ticket to change
- [[source-stripe-paypal-disputes]] — PayPal disputes, evidence and resolution with separately scoped Stripe and PayPal settlement models.
- [[source-stripe-paypal-reconciliation]] — PayPal payout reconciliation via the merchant reference and PayPal transaction identifier.
- [[source-stripe-paypal-import]] — PayPal billing agreement import: billing_agreement_id on SetupIntent, offline mandate, no cancellation webhooks for imported BAIDs
- [[source-stripe-revolut-pay]] — Dated Revolut Pay geographic and currency support, capture, refunds and disputes.
- [[source-stripe-revolut-pay-accept-payment]] — Revolut Pay acceptance across browser and mobile routes, with scoped payment status, capture and test behavior.
- [[source-stripe-revolut-pay-set-up-future-payments]] — Revolut Pay setup, saved-method authorization and separate on-session and off-session customer action.
- [[source-stripe-paypay]] — December 29, 2026 PayPay guide for one-time domestic JPY payments, B2C approval, business restrictions and authorization expiry.
- [[source-stripe-paypay-accept-payment]] — PayPay acceptance across six variant routes, with dated Checkout mode, return and payment-outcome guidance.
- [[source-stripe-satispay]] — Stripe Satispay method guide for Italy and EUR, including subscription support and the off-session private preview.
- [[source-stripe-satispay-accept-payment]] — Satispay acceptance, with dated variant coverage, confirmation, capture and test limitations.
- [[source-stripe-secure-remote-commerce]] — Dated Click to Pay enrollment and confirmation guidance, with the card payment-method type and nested card.masterpass details.
- [[source-stripe-vipps]] — December 29, 2026 Vipps overview for Norway covering one-time public-preview payments, eligibility, invoice limits and separate private-preview multicapture.
- [[source-stripe-vipps-accept-payment]] — Vipps acceptance, with Checkout, Elements and Direct API examples, authorization timing and capture limits.
- [[source-stripe-wechat-pay]] — Stripe WeChat Pay guide for website eligibility, purchase paths and the Android Mobile Payment Element via the H5 private preview
- [[source-stripe-wechat-pay-accept-payment]] — WeChat Pay acceptance, with dated Checkout and Direct API QR guidance and separate business-location scope.
- [[source-stripe-local-payment-methods-by-country]] — hub: Nigeria (Naira cards) + South Korea (KakaoPay, local cards), no local entity required
- [[source-stripe-nigeria-payment-methods]] — May/November 2026 Nigerian local-payment overviews: a Nigerian partner acts as merchant of record. November access is invite-only; wallet prose conflicts with its unsupported product/API cells, so the source preserves both rather than inferring availability. (S03 reviewed update, 2026-11-15; dated qualifications apply.)
- [[source-stripe-ng-bank-transfer-accept-payment]] — Nigeria bank transfer. See the May PaymentIntent redirect and fulfillment guidance and the November implementation selector.
- [[source-stripe-ng-card-accept-payment]] — Accept a payment using local cards in Nigeria. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-ng-card-set-up-future-payments]] — Set up future payments with Naira card. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-korea-payment-methods]] — The May 8 and November 7, 2026 Stripe overviews describe KRW payments from South Korean customers through local cards and wallets, using Stripe and a local processor partner without requiring a local South Korean entity. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-kr-card-accept-payment]] — South Korea card acceptance. See the May Direct API disclosure, eligibility and redirect scope and the November selector.
- [[source-stripe-kr-card-set-up-future-payments]] — South Korea card setup and recurring charges. The May guide separates Accounts v2 and Customers v1 and scopes the automatic-capture rule to recurring use. November links variants.
- [[source-stripe-kakao-pay-accept-payment]] — The full 2026-05-08 guide describes one-time Kakao Pay (`kakao_pay`) acceptance through Checkout or a Direct API PaymentIntent, with a redirect to Stripe's local processor partner for authentication and authorization. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-kakao-pay-set-up-future-payments]] — The full guide captured on 2026-05-08 describes saving Kakao Pay (`kakao_pay`) for later payments through Checkout setup mode or a Direct API SetupIntent, and a separate PaymentIntent route for saving during a payment. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-naver-pay-accept-payment]] — One-time Naver Pay acceptance. The May guide covers Checkout, Elements and Direct API. November links variants.
- [[source-stripe-naver-pay-set-up-future-payments]] — Naver Pay setup and recurring charges. The May guide limits recurring capture to automatic and contains a dated currency example discrepancy. November links setup variants.
- [[source-stripe-payco-accept-payment]] — Accept a payment using PAYCO in South Korea. November 2026 variant navigation and earlier detailed guidance.
- [[source-stripe-custom-payment-methods]] — December 2026 guide to externally processed custom payment methods, payment-form display and private-preview Checkout redirects
- [[source-stripe-paypal-custom-payment-method]] — PayPal as CPM: low-code adapter for Checkout, EU→standard PM vs global→CPM adapter decision rule
- [[source-stripe-payment-method-support]] — December 2026 Stripe payment method matrix for geography, Checkout modes, product and API support, and custom payment form versus redirect integrations.
- [[source-stripe-payment-method-connect-support]] — December 2026 Connect guide to Alma onboarding for marketplaces and platforms and MB WAY connected-account requirements for direct and `on_behalf_of` charges.
- [[source-stripe-pmd-registration]] — May embedded-web domain, iframe and Connect charge-type guidance, with a November Dashboard and API variant selector.
- [[source-stripe-dynamic-payment-methods]] — Stripe’s December 2026 guide to migrating static payment method lists across Intents, Checkout, Billing and Payment Links, including stop conditions and `2026-09-30.endive` restrictions.
- [[source-stripe-a-b-testing-payment-methods]] — Stripe's captured guide describes a no-code Dashboard experiment that offers selected payment methods to treatment traffic and compares outcomes with control traffic. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-payment-method-rules]] — Conditional amount and location rules, with product limitations and separate Connect enablement scope.
- [[source-stripe-payment-method-configurations]] — Stripe Docs — Payment method configurations · December 29, 2026 · [[source-stripe-payment-method-configurations#December 29, 2026 · Create a payment method configuration|Create a payment method configuration]] · [[source-stripe-payment-method-configurations#December 29, 2026 · Update payment method configuration|Update payment method configuration]]
- [[source-stripe-link-payment-methods]] — Dated payment methods offered within Link, with customer, business and configuration conditions.
- [[source-stripe-instant-bank-payments]] — Instant Bank Payments. Compare dated dynamic amount limits, settlement conditions, bank returns and the mobile documentation discrepancy.
- [[source-stripe-klarna-on-link]] — Klarna on Link. Compare the dated eligibility, buyer flow and Stripe-balance and payout wording.
- [[source-stripe-pix-on-link]] — Pix on Link for BRL payments. Compare the November USD-equivalent range, the May minimum and dated US eligibility and non-US preview scope.
- [[source-stripe-stablecoins-on-link]] — Stablecoins on Link for eligible one-time, on-session USD payments. See dated merchant and buyer eligibility, payment limits and completed USD balance settlement.
- [[source-stripe-upi-on-link]] — UPI on Link. The November INR range starts at the USD 0.50 equivalent and is capped at INR 100,000. See the dated May minimum and eligibility qualifications.
- [[source-stripe-checkout-link]] — Link in hosted and embedded Checkout — manual Session allowlists and hiding Link for one Session or an entire payment method configuration.
- [[source-stripe-elements-link]] — Stripe Docs — Link with Web Elements · December 29, 2026 · [[source-stripe-elements-link#December 29, 2026 · Contact Details Element|Contact Details Element]]
- [[source-stripe-express-checkout-link]] — Link in Express Checkout Element. The guide names six built-in methods and qualifies when eligible buttons appear.
- [[source-stripe-payment-element-link]] — Stripe’s browser Payment Element guide for Link email collection, `defaultValues` prefill, enrollment controls and sandbox authentication
- [[source-stripe-payment-request-button-link]] — Historical Link integration for Payment Request Button. See the versioned Endive cutoff and the dedicated migration paths.
- [[source-stripe-card-element-link]] — Adding Link to existing Card Element integrations. See typical field dimensions, Connect scope and the separately dated Contact Details Element guidance.
- [[source-stripe-mobile-payment-element-link]] — Link in the Mobile Payment Element. Dated documentation and November 2026 changes.
- [[source-stripe-invoicing-link]] — Link on Stripe-hosted invoices. Enabling Link on the Hosted Invoice Page requires no extra implementation code. See dated account defaults, API overrides and invoice states.
- [[source-stripe-link-payment-integrations]] — Standalone and card-specific Link integration. See the dated routing and request fields, response shapes, pricing and retry conditions.
- [[source-stripe-add-link-elements-integration]] — Custom Link checkout with PaymentIntents. November shows Contact Details Element and CustomerSession redisplay. May retains Link Authentication Element and Ephemeral Key examples.
- [[source-stripe-link-save-and-reuse]] — Link payment method reuse. Compare dated contact and account examples with server confirmation and later off-session use.
- [[source-stripe-payments-optimization]] — Stripe Payments optimization guide for interpreting Authorization Boost recovery estimates and IC+ network cost savings on card-not-present payments.
- [[source-stripe-authorization-boost-ab-test]] — December 29, 2026 Stripe Authorization Boost A/B test guide covering IC+ savings estimates and charge-level analysis of the 30-day experiment.
- [[source-stripe-payments-recommendations]] — The May 8 and November 7, 2026 full captures describe **Payments analytics recommendations** as suggestions shown on the Stripe Dashboard **Acceptance** page to help a business consider revenue or fraud-protection changes. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-3d-secure-authentication-flow]] — December 2026 Stripe checkout 3DS guide for Web, iOS, Android and React Native, including the authentication requirement when creating Indian e-mandates for off-session payments.
- [[source-stripe-sca-exemptions]] — The 2026-05-08 and 2026-11-07 captures describe SCA exemptions and Data Only for EEA, Switzerland, and UK card payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-standalone-3ds]] — Stripe's standalone 3DS API runs EMV 3D Secure authentication separately from payment authorization. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-3ds-import]] — December 2026 Stripe guide to importing external 3DS results into PaymentIntents and SetupIntents, including card network restrictions on cryptogram reuse.
- [[source-stripe-3ds-sigma-query]] — Sigma authentication_report_attempts: is_final_attempt dedup, auth rate calc, SCA exemption columns
- [[source-stripe-sca-readiness]] — Stripe SCA readiness, with Billing states, mandate handling and issuer and off-session qualifications.
- [[source-stripe-currencies]] — Stripe's supported-currencies guide describes 135+ charge currencies, payment-method/presentment/settlement currencies, API amount formatting, special currency rules, charge minima and maxima, and its EEA card-pricing grouping. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-react-stripejs]] — React Stripe.js Elements and Checkout providers with navigation to the November documentation variants.
- [[source-github-stripe-node]] — cumulative Node SDK through `23.2.0`: November Endive pin, event fetch context, webhook diagnostics and checkout types; older versions retained (updated 2026-12-05)
- [[changelog-github-stripe-node]] — package-qualified Stripe Node history through `23.2.0`, preserving v22 and earlier v23 entries
- [[source-github-react-stripe-js]] — cumulative React Stripe.js through `8.0.1`: publishing correction, Stripe.js peer compatibility, TreasuryDisclosure migration and earlier history
- [[changelog-github-react-stripe-js]] — React Stripe.js releases through `8.0.1` and the separate unreleased `9bc4341` example
- [[source-stripe-bizum]] — Stripe Bizum overview, December 29, 2026 — B2C eligibility, onboarding approval, Spanish buyer checkout and dispute handling.
- [[source-stripe-declines-overview]] — Stripe's May 9 and November 7, 2026 guides distinguish issuer or payment-provider declines, Stripe-blocked payments, and invalid API calls. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-card-declines]] — The May 9 and November 7, 2026 [[stripe]] guide captures explain card-issuer declines, their network and Stripe advice fields, retry guidance, and on-session versus off-session handling. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-decline-codes]] — December 2026 Stripe decline-code reference for identifying code sources and handling card and local payment method failures.
- [[source-stripe-network-decline-codes]] — The May 9, 2026 [[stripe]] reference lists raw response codes for seven payment-method groupings: ACH Direct Debit, Australia BECS, Bacs, Cash App Pay, New Zealand BECS, Canadian pre-authorized debit, and SEPA Direct Debit. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-how-disputes-work]] — Stripe card dispute guide covering when to send evidence, how acceptance closes a case and when an enabled business may appeal an eligible decision.
- [[source-stripe-disputes-responding]] — Stripe — Respond to Disputes · December 29, 2026 · [[source-stripe-disputes-responding#December 29, 2026 · Mastercard compliance disputes|Mastercard compliance disputes]]
- [[source-stripe-disputes-categories]] — Stripe dispute reason code guide for selecting evidence by payment method, claim and product type, including qualifying Visa CE 3.0 disputes.
- [[source-stripe-disputes-reason-codes]] — Stripe's 2026-11-07 guide describes common Visa, Mastercard, and American Express dispute reason codes in seven categories, with possible evidence examples for each code. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-visual-evidence]] — Stripe gives **illustrative, non-exhaustive** evidence-packet examples for seven dispute categories. **Credit not processed** and **Duplicate** explicitly show paired **Approved** and **Denied** packet sections; the other categories give counter-evidence examples without that paired structure. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-best-practices]] — Stripe’s December 2026 dispute evidence guide covers 3DS as authorization proof, upload limits and Visa CE 3.0 response preparation.
- [[source-stripe-disputes-api]] — Stripe — Use the API to Respond to Disputes · December 29, 2026 · [[source-stripe-disputes-api#December 29, 2026 · The Dispute object|The Dispute object]]
- [[source-stripe-disputes-visa-ce3]] — Stripe Visa CE 3.0 API guide covering qualifying prior transactions and the 120–365-day window before dispute creation.
- [[source-stripe-disputes-visa-compliance]] — Stripe’s Visa compliance disputes API guide explains how to identify a case, close it irreversibly or acknowledge the network fee when submitting evidence.
- [[source-stripe-disputes-withdrawals]] — Stripe's guide to cardholder withdrawals of financial chargebacks, evidence after a withdrawal request, refund limits, fees, and late issuer adjustments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-high-risk-lists]] — MATCH (code 4: >1% MC chargebacks + $5k) and VMSS (code 22: 1000 disputes + 1.8%) criteria, removal rules
- [[source-stripe-disputes-measuring]] — The May 10 and November 7, 2026 captures distinguish dispute activity by dispute date from dispute rate by original charge date, each using successful payments as its denominator. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-monitoring-programs]] — Stripe's dated general monitoring guide adds Visa MERP for Asia Pacific, effective October 2026, alongside VAMP and other programs; this is not authoritative current network-rule or account-status proof. (S02 reviewed update, 2026-11-09.)
- [[source-stripe-disputes-prevention]] — Stripe — Dispute Prevention · December 29, 2026 · [[source-stripe-disputes-prevention#December 29, 2026 · Dispute prevention|Dispute prevention]]
- [[source-stripe-disputes-prevention-how-it-works]] — Stripe's 2026-11-07 guide covers Visa/Verifi Rapid Dispute Resolution (RDR) and Order Insights (OI), and Mastercard/Ethoca Alerts and Consumer Clarity (CC). (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-smart-disputes]] — Stripe Smart Disputes guide for eligible card disputes explains when Stripe sends a prepared response and when you need to submit evidence by the deadline.
- [[source-stripe-smart-disputes-setup]] — Stripe Smart Disputes setup guide covering when to add evidence, send a manual response or enable auto-respond for an available response.
- [[source-stripe-smart-disputes-auto-respond]] — Stripe — Configure Smart Disputes Auto-Respond Settings · December 29, 2026 · [[source-stripe-smart-disputes-auto-respond#December 29, 2026 · Configure auto-respond settings for Smart Disputes|Configure auto-respond settings for Smart Disputes]]
- [[source-stripe-radar-how-it-works]] — Stripe Radar guide covering optional `SetupIntents` screening, plan features, fee choices, Billing renewals and Connect fees
- [[source-stripe-radar-optimize-risk-factors]] — Stripe Radar risk factor guide, December 29, 2026 — choosing one browser library per page and sending session IDs only with payments that require a Radar Session.
- [[source-stripe-radar-sessions]] — Stripe Radar Sessions payment guide covering Radar.js, Stripe.js reuse, on-session and off-session attachment, and Charge or PaymentMethod verification.
- [[source-stripe-radar-risk-evaluation]] — Risk levels (highest/elevated/normal), 0-99 score, outcome fields, object support, feedback loop, 92%/82%/71% network coverage
- [[source-stripe-radar-custom-fraud-models]] — Custom fraud models, with structured payment metadata and volume review before training, and dated preview access.
- [[source-stripe-radar-customer-evaluation]] — Stripe’s December 2026 v2 Account Evaluations guide covers registration and login risk, customer identity requirements, decision reporting and retrieval.
- [[source-stripe-radar-free-trial-abuse]] — December 2026 Radar guide to identifying free trial starts by integration, enabling abuse prevention and monitoring blocked trials.
- [[source-stripe-radar-payg-abuse]] — Radar abuse insights for pay-as-you-go billing, with the November preview Billing Evaluation workflow and historical Payment Evaluation evidence.
- [[source-stripe-radar-bot-abuse]] — December 29, 2026 Stripe Radar Pro guide to bot scoring and automatic or custom threshold blocking for Checkout integrations, advanced integrations and Radar Sessions.
- [[source-stripe-radar-multiprocessor]] — Stripe Radar Payment Evaluation guide for any processor, including explicit signal selection, private-preview US bank accounts, risk thresholds and Stripe evaluation reuse.
- [[source-stripe-radar-issuing]] — Radar for Issuing: IssuingAuthorizationEvaluation API, real-time fraud scoring before authorization decision
- [[source-stripe-radar-risk-settings]] — Stripe — Risk Settings and Risk Controls · December 29, 2026 · [[source-stripe-radar-risk-settings#December 29, 2026 · Use Radar with Connect|Use Radar with Connect]]
- [[source-stripe-radar-supported-payment-methods]] — Radar payment-method coverage by plan, default controls and the dated Bacs predicate example.
- [[source-stripe-radar-reviews]] — Review queue: Smart Refunds (72% very high), actions, assignments, review.opened/closed webhooks
- [[source-stripe-radar-risk-insights]] — Radar review risk insights and related payments, with dated views and lookup boundaries.
- [[source-stripe-radar-reviews-auth-capture]] — Radar review and capture, including the November Workflows template and separate manual or API capture routes.
- [[source-stripe-radar-lists]] — Radar default and custom list types, dated product entitlement and list limits.
- [[source-stripe-radar-rules]] — Stripe Radar fraud prevention rules guide covering payment and connected account triggers, staged enforcement and MCP agent controls.
- [[source-stripe-radar-rules-reference]] — Stripe Radar rules reference for December 2026 covering payment priority, private-preview Reroute and Treasury review holds, and condition syntax.
- [[source-stripe-radar-rules-supported-attributes]] — December 29, 2026 Stripe Radar attribute reference for choosing account-supported payment methods and interpreting private-preview bank return scores and rerouted payment counters.
- [[source-stripe-radar-testing]] — December 2026 Stripe Radar testing guide for sandbox payment evaluations, historical rule backtesting and private-preview rerouting.
- [[source-stripe-radar-rules-disputes]] — Stripe Radar dispute resolution rules, plan eligibility, automatic refunds and the December 2026 clarification that the example includes exactly 10 USD
- [[source-stripe-radar-analytics]] — Radar analytics: fraud/dispute/block rate charts, benchmarks, rule match breakdown, 24hr delay
- [[source-stripe-radar-fraud-alerts]] — Fraud alerts: auto-detected attack patterns, email+bell, investigation page, Fraud Teams extra actions
- [[source-stripe-radar-fraud-insights]] — Fraud insights: Insights tab, default filters (risk>65+velocity), pivot chart, drill-down transaction list
- [[source-stripe-radar-for-platforms]] — Radar for Platforms: connected account risk scores (highest≥90%/elevated 50-89%), investigation, reject (7 codes), reserves
- [[source-stripe-radar-account-risk-signals]] — Stripe — Account Risk Signals · December 29, 2026 · [[source-stripe-radar-account-risk-signals#December 29, 2026 · Fraudulent merchant signal|Fraudulent merchant signal]] · [[source-stripe-radar-account-risk-signals#December 29, 2026 · Fraudulent website signal|Fraudulent website signal]] · [[source-stripe-radar-account-risk-signals#December 29, 2026 · Merchant delinquency risk|Merchant delinquency risk]]
- [[source-stripe-disputes-prevention-overview]] — Dispute prevention nav page (links to fraud types, card testing, identify fraud, best practices)
- [[source-stripe-disputes-fraud-types]] — The May 10 and November 7, 2026 captures describe the same online-fraud patterns, actors, possible loss, and prevention ideas. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-card-testing]] — Stripe's card-testing prevention guide describes how stolen or enumerated card details can be tested through card setup or small payments, how to recognize possible attacks, and mitigations for integrations that save cards or make payments. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-identifying-fraud]] — Stripe's guide lists possible payment-fraud indicators and merchant review steps for physical shipping, digital goods, and donations. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-verification]] — The May and November 2026 captures give substantively the same guidance on CVC and address verification. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-prevention-best-practices]] — The May 10 and November 7, 2026 same-URL captures organize dispute and fraud prevention practices into tools for everyone, tools for users of Radar, and developer tools. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-advanced-fraud-detection]] — Stripe's November 7, 2026 guide describes device and activity signals collected through Stripe.js and the iOS and Android SDKs for fraud detection. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-disputes-customer-abuse]] — Customer abuse: refund/resale/trial abuse, Sigma refund query, Radar velocity rules for resellers
- [[source-stripe-payouts]] — Stripe’s December 29, 2026 guide to scheduling bank payouts, qualifying for default settlement timing and handling negative payout amounts in events.
- [[source-stripe-payouts-reconciliation]] — Stripe payout reconciliation guide for automatic payout itemization, source matching and Connect account permissions.
- [[source-stripe-payouts-trace-ids]] — Payout trace IDs: 3 statuses, 10-day window, unsupported countries, Connect support
- [[source-stripe-payouts-statement-descriptors]] — Stripe — Payout Statement Descriptors · December 29, 2026 · [[source-stripe-payouts-statement-descriptors#December 29, 2026 · Payout statement descriptors|Payout statement descriptors]]
- [[source-stripe-payouts-multicurrency]] — December 2026 Stripe account-level multi-currency settlement guide covering currency setup, disabling, payout minimums and settlement fees.
- [[source-stripe-payouts-next-day]] — Stripe next-day settlement guide covering Dashboard eligibility, balance availability, bank payout timing and regional limits.
- [[source-stripe-payouts-instant]] — Stripe — Instant Payouts for Dashboard Users · December 29, 2026 · [[source-stripe-payouts-instant#December 29, 2026 · Instant Payouts for Stripe Dashboard users|Instant Payouts for Stripe Dashboard users]] · [[source-stripe-payouts-instant#December 29, 2026 · Institution support for Instant Payouts|Institution support for Instant Payouts]]
- [[source-stripe-payouts-start-of-day]] — Stripe’s December 29, 2026 Dashboard guide to automatic payout cutoffs, default time zones, listed markets and when changes take effect.
- [[source-stripe-payouts-minimum-balance]] — Minimum balances for eligible payouts, with country limitations and separate Connect setup.
- [[source-stripe-receipts]] — December 29, 2026 Stripe receipts guide for platforms sending their own direct-charge receipts. Omit the payment’s receipt email and ensure the connected account has **Successful payments** off.
- [[source-stripe-refunds]] — Stripe’s December 2026 refund and cancellation guide covers conflicting insufficient-funds expiry thresholds, card refund cancellation deadlines and API cancellation of processing PaymentIntents.
- [[source-stripe-payments-existing-customers]] — Stripe's 2026-11-07 canonical capture identifies charging an existing payment method while the customer is on-session and lists five web variants. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-two-step-confirmation]] — December 2026 Stripe web guide to reviewing Payment Element details and calculating tax with a ConfirmationToken before PaymentIntent confirmation.
- [[source-stripe-surcharge]] — December 29, 2026 Stripe PaymentIntent surcharge guide for `2026-03-25.preview` covering card limits, capture rules and invoice exclusions
- [[source-stripe-accept-payment-deferred]] — The 2026-05-11 retained guide describes rendering the Payment Element before creating an Intent, with separate web payment, setup, and subscription variants. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-finalize-payments-server]] — The 2026-11-07 canonical capture describes rendering the Payment Element before creating a PaymentIntent or SetupIntent and confirming the Intent on the server. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-moto]] — MOTO: SCA out-of-scope exemption, PCI compliance required, moto parameter on PI/SI
- [[source-stripe-payments-without-auth]] — Stripe’s December 2026 guide to synchronous US and Canadian card payments explains the card-only PaymentIntent restriction for `error_on_requires_action`.
- [[source-stripe-save-card-without-auth]] — Stripe web guide for saving cards without bank authentication in the US and Canada and restricting server-confirmed PaymentIntents to cards when declining required actions.
- [[source-stripe-migrate-basic-card-integration]] — Migrate legacy to auth-handling: remove error_on_requires_action, confirmation_method='manual', handleCardAction
- [[source-stripe-vault-and-forward]] — Stripe Vault and Forward guide, December 2026 — third-party endpoint changes, token vault guidance and Rewards Network member ID substitution.
- [[source-stripe-forwarding-third-party]] — This Stripe guide describes collecting card details with Payment Element, creating a Stripe PaymentMethod on the client, then asking a merchant server to create a ForwardingRequest for a configured third-party processor. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.)
- [[source-stripe-forwarding-token-vault]] — Stripe’s December 29, 2026 own-vault forwarding guide covers dedicated account-team access and destination setup for self-operated and provider-operated vaults.
- [[source-stripe-payment-line-items]] — Payment line items: L2/L3 interchange savings, Klarna/PayPal auth rates, field requirements, MCC eligibility, arithmetic validation
- [[source-stripe-payment-line-items-flexible]] — Payment line items with flexible payments: multicapture aggregation rules, overcapture, incremental auth, partial auth mismatch handling, surcharge
- [[source-stripe-industry-metadata]] — Stripe Industry metadata guide for PaymentIntent booking data, card and Klarna processing, and flight preview requirements
- [[source-stripe-multicapture]] — Multicapture. Compare dated feature availability, request and final-capture rules, and integration-specific behavior.
- [[source-stripe-overcapture]] — Overcapture. Compare dated availability, network and category limits, authentication constraints and integration-specific behavior.
- [[source-stripe-extended-authorization]] — The May 11, 2026 full guide describes an IC+ online card feature that can extend an uncaptured authorization beyond the usual seven-day online window, up to 30 days under qualifying network and merchant-category rules. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-incremental-authorization]] — Stripe incremental authorization increases the authorized amount on a **confirmed, uncaptured PaymentIntent** before capture. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-partial-authorization]] — Partial Authorization for eligible cards. See dated network, issuer, approval and capture conditions, including the overcapture limit after partial approval.
- [[source-stripe-flexible-features-migration]] — The **2026-05-11 full guide** describes migration of four non-card-present flexible payment scenarios from private beta to general release: incremental authorization, overcapture, extended authorization and multicapture. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-off-session-payments-api]] — Stripe — Off-Session Payments API · December 29, 2026 · [[source-stripe-off-session-payments-api#December 29, 2026 · How Off-Session Payments work|How Off-Session Payments work]] · [[source-stripe-off-session-payments-api#December 29, 2026 · Migrate from Payment Intents to the Off-Session Payments API|Migrate from Payment Intents to the Off-Session Payments API]] · [[source-stripe-off-session-payments-api#December 29, 2026 · Smart Retries on Off-Session Payments|Smart Retries on Off-Session Payments]]
- [[source-stripe-orchestration]] — Stripe Payment Orchestration. Compare dated preview access, rule-based processor routing, retry and payment-method exclusions.
- [[source-stripe-orchestration-route-payments]] — December 2026 private-preview routing guide covering processor onboarding and preview API reconciliation for Stripe-processed payments.
- [[source-stripe-orchestration-rules]] — Stripe Orchestration private-preview Dashboard guide for rule management permissions, routing order and sandbox and live activation.
- [[source-stripe-orchestration-retries]] — Stripe Orchestration private-preview guide to cross-processor retry rules, 3DS exclusions and processor compatibility, December 29, 2026
- [[source-stripe-orchestration-feature-support]] — Stripe Orchestration private-preview guide to five processors’ routing, network tokens, dispute notifications, account overrides and error protection.
- [[source-stripe-orchestration-wallet-payments]] — Apple Pay and Google Pay routing with Orchestration. See the dated saved-method, authentication and processor compatibility limits.
- [[source-stripe-crypto-onramp]] — The May 11 and November 7, 2026 captures describe [[stripe]]'s fiat-to-crypto onramp, where customers can purchase and exchange crypto through Stripe-hosted, embedded web, or embedded mobile components paths. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-crypto-onramp-stripe-hosted]] — Stripe-hosted crypto onramp guide covering frontend `Standalone` prefill limits and backend session redirects per visit, December 29, 2026
- [[source-stripe-crypto-onramp-embedded]] — Embedded onramp: credit/debit/ApplePay/ACH, instant delivery post-KYC, Link for returning users, webhook per status change
- [[source-stripe-crypto-onramp-embedded-quickstart]] — Stripe embedded web onramp quickstart for React or direct scripts, with private-preview server SDKs and beta migration guidance.
- [[source-stripe-crypto-onramp-embedded-setup]] — Stripe — Crypto Onramp: Embedded Setup Guide · December 29, 2026 · [[source-stripe-crypto-onramp-embedded-setup#December 29, 2026 · Embedded onramp|Embedded onramp]]
- [[source-stripe-crypto-onramp-embedded-components]] — Stripe — Crypto Onramp: Embedded Components Hub and Historical Headless Quickstart · December 29, 2026 · [[source-stripe-crypto-onramp-embedded-components#December 29, 2026 · Embedded Components onramp quickstart|Embedded Components onramp quickstart]]
- [[source-stripe-crypto-onramp-embedded-components-integration]] — Stripe — Crypto Onramp: Embedded Components Integration Guide · December 29, 2026 · [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (Android)|Integrate the Embedded Components onramp (Android)]] · [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (iOS)|Integrate the Embedded Components onramp (iOS)]] · [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (React Native)|Integrate the Embedded Components onramp (React Native)]] · [[source-stripe-crypto-onramp-embedded-components-integration#December 29, 2026 · Integrate the Embedded Components onramp (web)|Integrate the Embedded Components onramp (web)]]
- [[source-stripe-crypto-onramp-kyc-integration]] — Stripe — Crypto Onramp: KYC Tier Integration Guide · December 29, 2026 · [[source-stripe-crypto-onramp-kyc-integration#December 29, 2026 · KYC integration best practices|KYC integration best practices]]
- [[source-stripe-agentic-commerce-for-sellers]] — Agentic Commerce Suite: catalog feed (v2 API), order fulfillment, order approval + customization hooks, manual capture
- [[source-stripe-agentic-commerce-custom-integration]] — ACS custom integration (third-party processors): reverse API hooks, SPT resolve + credential types, payment recording
- [[source-stripe-mcp-monetize]] — MCP app monetization: Redirect (public) vs Instant Checkout (OpenAI private beta), feature comparison
- [[source-stripe-mcp-accept-payment]] — MCP accept payment: Redirect (Checkout Session) + Instant Checkout (window.openai.requestCheckout + SPT) integration
- [[source-stripe-agentic-commerce-for-agents]] — ACS for agents: OCA lifecycle, SFTP product feeds, RequestedSession checkout, payment methods, next actions, mobile SDK
- [[source-stripe-machine-payments]] — December 2026 Stripe machine payments overview for MPP and x402, covering OUSD network listings, payment and settlement minimums, and access checks.
- [[source-stripe-machine-payments-mpp]] — MPP implementation: mppx library, HTTP 402 middleware, crypto + SPT flows, link-cli testing
- [[source-stripe-machine-payments-mpp-quickstart]] — Stripe MPP endpoint guide for card SPTs and Tempo, including December 2026 minimums, hosted fee sponsorship and sandbox testing.
- [[source-stripe-machine-payments-x402-quickstart]] — x402 Base USDC quickstarts. Compare May deposit-mode payment with November precreated recipients and recording verified on-chain settlement.
- [[source-stripe-machine-payments-x402]] — x402 integration guide: USDC contract addresses for Tempo/Base/Solana, CDP mainnet facilitator
- [[source-stripe-shared-payment-tokens]] — Stripe — Shared Payment Tokens · December 29, 2026 · [[source-stripe-shared-payment-tokens#December 29, 2026 · Create a SharedPaymentIssuedToken|Create a SharedPaymentIssuedToken]]
- [[source-stripe-agentic-commerce-product-feed]] — Catalog feed specifications from May and November 2026. See the dated sale-window and fee differences, product replacement rules, and promotion fields.
- [[source-stripe-agentic-commerce-sftp-catalog]] — Agent-side SFTP catalog ingestion from May and November 2026. See the manifest formats, full and delta behavior, and deletion rules.
- [[source-stripe-ucp]] — Universal Commerce Protocol: open standard, 4 capabilities, Stripe as UCP Tech Council member
- [[source-stripe-acp]] — Agentic Commerce Protocol: co-built by Stripe/OpenAI/Meta, 5 capabilities (checkout/cart/payment/auth/orders)
- [[source-stripe-billing-apis]] — Stripe's Billing API overview relates the 11 subscription, billing, payment, customer, and entitlement objects. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-overview]] — Stripe Billing subscription lifecycle guide covering delayed payment failures, renewal retries and access decisions by subscription status
- [[source-stripe-checkout-subscriptions-quickstart]] — Stripe’s December 29, 2026 hosted Checkout subscription quickstart covers same-sandbox portal testing and the `active` status check after successful payment and redirect.
- [[source-stripe-subscriptions-design-integration]] — Stripe subscription design guide covering pricing, checkout interfaces, payment timing and six implementation examples
- [[source-stripe-build-subscriptions]] — Stripe — Build a Subscriptions Integration · December 29, 2026 · [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (iOS)|Build a subscriptions integration (iOS)]] · [[source-stripe-build-subscriptions#December 29, 2026 · Build a subscriptions integration (React Native)|Build a subscriptions integration (React Native)]]
- [[source-stripe-recurring-pricing-models]] — Flat-rate, per-seat, tiered and usage-based pricing, with separately scoped tier calculations.
- [[source-stripe-flat-rate-pricing]] — Flat-rate subscription setup and price selection, with dated product catalog editability guidance.
- [[source-stripe-per-seat-pricing]] — Per-seat subscription quantity and dated Dashboard start and schedule guidance.
- [[source-stripe-usage-based-pricing]] — Usage-based pricing: fixed fee+overage (licensed+metered prices), pay-as-you-go, credit burndown via billing.creditGrants
- [[source-stripe-tiered-pricing]] — Volume and graduated tiers, with dated licensed and metered pricing examples.
- [[source-stripe-pricing-table]] — Stripe’s subscription pricing table guide covers pricing table embedding and hosted Checkout, cancellation messaging, existing customer identities and product limits.
- [[source-stripe-subscriptions-setup-intents]] — Stripe — Set Up Payment Methods for Subscriptions with No Initial Payment · December 29, 2026 · [[source-stripe-subscriptions-setup-intents#December 29, 2026 · Set up payment methods for subscriptions with no initial payment|Set up payment methods for subscriptions with no initial payment]]
- [[source-stripe-subscriptions-migration]] — Subscription migration: Zuora/Recurly/Chargebee → toolkit or APIs, PAN import, decision matrix
- [[source-stripe-subscriptions-migration-toolkit]] — Stripe Billing migration toolkit guide, December 29, 2026 — choose `create_prorations` to bill backdated service on the initial invoice or `none` to suppress prorations.
- [[source-stripe-subscriptions-migration-api]] — Stripe Billing API migration guide for importing subscriptions, mapping legacy prices and scheduling future starts.
- [[source-stripe-subscriptions-webhooks]] — Stripe’s December 2026 subscription webhook guide covers payment failures, access decisions and invoice identification by endpoint API version.
- [[source-stripe-subscriptions-billing-cycle]] — Stripe renewal-date guide, December 29, 2026 — flexible-mode timestamp resets in public preview on `2026-12-16.preview` and Checkout Session redirects.
- [[source-stripe-subscriptions-trial-offers]] — Stripe — Configure Trial Offers on Subscriptions · December 29, 2026 · [[source-stripe-subscriptions-trial-offers#December 29, 2026 · Configure trial offers on subscriptions|Configure trial offers on subscriptions]]
- [[source-stripe-subscriptions-trial-compliance]] — Trial compliance: 7-day reminder emails, statement descriptor 22-char limit + * TRIAL OVER, manual path
- [[source-stripe-subscriptions-free-trials]] — Stripe’s December 2026 legacy subscription trial guide covers creation timestamps, missing payment methods and resumption.
- [[source-stripe-subscriptions-billing-mode]] — Stripe's subscription billing mode guide documents the `classic` and `flexible` modes, their version-dependent defaults, creation and migration routes, and proration discount display. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-billing-mode-compare]] — Stripe compares classic and flexible subscription billing to help an integration assess a migration. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-mixed-interval]] — The 2026-05-13 combined Stripe guide describes mixed interval subscriptions: one subscription with items that have different prices and billing periods. (S01 reviewed update, 2026-11-08; dated source qualifications apply.)
- [[source-stripe-subscriptions-coupons]] — Stripe — Coupons and Promotion Codes for Subscriptions · December 29, 2026 · [[source-stripe-subscriptions-coupons#December 29, 2026 · Create a coupon|Create a coupon]] · [[source-stripe-subscriptions-coupons#December 29, 2026 · Create a promotion code|Create a promotion code]]
- [[source-stripe-bizum-accept-payment]] — Stripe's Bizum acceptance guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-metronome-guides-customers-billing-optimize-customer-experience-india-e-mandates]] — Metronome-documented Indian-card flow in which Stripe creates and manages the SetupIntent mandate, reports action-required handling, and owns mandate lifecycle
- [[source-stripe-ach-sec-codes]] — Standard Entry Class (SEC) codes describe how a customer or business authorized an ACH transaction. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-acss-accept-payment]] — The 2026-05-02 guide covers Canadian pre-authorized debit (PAD/ACSS Debit) through Checkout and a Direct API PaymentIntent flow, including mandate options, bank verification, delayed payment status, testing, and target debit dates. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.
- [[source-stripe-acss-custom-pad-agreement]] — Guide for businesses considering a custom Canadian PAD mandate agreement for ACSS. (S02 reviewed update, 2026-11-09; dated source qualifications apply.)
- [[source-stripe-acss-debit]] — December 2026 Canadian PAD guide covering Financial Connections verification, Billing subscriptions, Checkout limits and delayed payment confirmation
- [[source-stripe-acss-set-up-payment]] — The retained 2026-05-02 guide explains saving Canadian pre-authorized debit (PAD/ACSS Debit) bank details for later payments through Checkout setup mode or the Direct API SetupIntent flow. (S02 reviewed update, 2026-11-09; dated source qualifications apply.) The November capture supplies variant navigation; functional details remain attributed to earlier full captures.

- [[source-stripe-au-becs-debit]] — December 29, 2026 Stripe AU BECS Direct Debit overview covering AUD eligibility, DDR acceptance, delayed confirmation, refund cancellation and dispute risk.
- [[source-stripe-au-becs-accept-payment]] — This Stripe integration guide covers accepting AU BECS Direct Debit payments through Checkout, web Elements with either the Checkout Sessions API or Payment Intents API, iOS, Android, and React Native. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-au-becs-set-up-payment]] — This Stripe guide covers using the Setup Intents API to save AU BECS Direct Debit details and a mandate for future payments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-sepa-accept-payment]] — SEPA payment acceptance, with dated implementation evidence and November variant routes.
- [[source-stripe-sepa-debit]] — Stripe SEPA Direct Debit overview covering activation approval, eligibility, mandate collection, delayed confirmation, refunds and Connect destination charges.
- [[source-stripe-sepa-set-up-payment]] — SEPA future-payment setup through Checkout, web Elements and React Native, with dated later-debit test fixtures.
- [[source-stripe-nz-becs-debit]] — Stripe’s December 2026 New Zealand BECS Direct Debit overview covers approval, delayed confirmation, the five-calendar-day retry window, refunds and final bank dispute decisions.
- [[source-stripe-nz-becs-accept-payment]] — NZ BECS acceptance. See the dated PaymentIntent, mandate and scheduled-debit guidance and November implementation routes.
- [[source-stripe-nz-becs-set-up-payment]] — NZ BECS future-payment setup. See the dated SetupIntent and advance-notice guidance and the separate November product-matrix qualification.
- [[source-stripe-nz-becs-migrate-from-processor]] — NZ BECS migration from another processor. See the dated consent, notification, debit setup and stored payment-method guidance.
- [[source-stripe-bacs-direct-debit]] — Stripe Bacs Direct Debit guide, 2026-12-29, covering UK account mandates, delayed GBP payment outcomes, refund handling and Connect branding.
- [[source-stripe-bacs-accept-payment]] — The May 2, 2026 full guide describes UK-bank-account Bacs Direct Debit payments in GBP through Checkout and web Elements with a PaymentIntent. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-bancontact]] — Bancontact payments guide, 2026-12-29 — Belgian EUR redirects, Connect eligibility, `send_invoice` subscriptions and refund verification
- [[source-stripe-bancontact-accept-payment]] — Bancontact is a single-use, customer-authenticated payment method in the detailed 2026-05-03 guide. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-bank-redirects]] — Stripe bank redirects guide, December 29, 2026 — product and API choices, Bancontact future usage and removed BLIK integration exclusions
- [[source-stripe-blik]] — December 29, 2026 BLIK overview covering Polish customers, PLN limits, one-time in-app payments, off-session private preview and Connect mandate prerequisites
- [[source-stripe-blik-accept-payment]] — The November 7, 2026 capture of this Stripe URL is a **variant index** for Checkout, Direct API, iOS and Android. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-blik-save-during-payment]] — The detailed 2026-05-03 guide shows how to save a BLIK PaymentMethod while processing a payment, so a later recurring off-session charge need not collect another BLIK code. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-blik-set-up-payment]] — The May 3, 2026 detailed guide describes saving a customer's BLIK PaymentMethod for recurring use through mandate authorization **without an initial payment**. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-eps]] — Stripe EPS guide for Austrian bank redirects, `send_invoice` subscriptions and the 365-day refund window
- [[source-stripe-eps-accept-payment]] — Stripe acceptance guide for EPS, an Austrian bank-redirect method. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-fpx]] — December 2026 FPX overview for Malaysian MYR bank payments, B2C and B2B confirmation, and `send_invoice`-only subscriptions
- [[source-stripe-fpx-accept-payment]] — The May 3, 2026 detailed guide describes FPX Checkout and a legacy Elements `fpxBank` integration, with a short Mobile Payment Element pointer. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal]] — December 2026 iDEAL | Wero overview of Dutch bank redirects, the 0.01 EUR minimum, account review, SEPA reuse, off-session private preview and refunds
- [[source-stripe-ideal-accept-payment]] — Stripe's archived iDEAL | Wero acceptance guide covers Checkout, iOS, Android, React Native, and web Elements. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal-save-during-payment]] — The 2026-05-03 guide describes saving a customer's IBAN from an initial iDEAL | Wero payment as a generated SEPA Direct Debit PaymentMethod for later payments. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.
- [[source-stripe-ideal-set-up-payment]] — The detailed 2026-05-03 guide uses an iDEAL | Wero SetupIntent to collect a mandate and bank details for later SEPA Direct Debit. (S03 reviewed update, 2026-11-15; capture-dated qualifications apply.) November capture is variant navigation; detailed behavior remains dated to earlier full captures.

### November 2026 Stripe documentation

#### Account Sessions

- [[source-stripe-api-account-sessions]] — Stripe — Account Sessions for Connect embedded components · December 29, 2026 · [[source-stripe-api-account-sessions#December 29, 2026 · Financial Account|Financial Account]] · [[source-stripe-api-account-sessions#December 29, 2026 · Financial account transactions|Financial account transactions]]
- [[source-stripe-api-account-sessions-object]] — Stripe — The Connect Account Session object · December 29, 2026 · [[source-stripe-api-account-sessions-object#December 29, 2026 · Balance report|Balance report]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Balances|Balances]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Disputes for a payment|Disputes for a payment]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Disputes list|Disputes list]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Export tax transactions|Export tax transactions]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Financial account rewards|Financial account rewards]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Issuing card|Issuing card]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Payout details|Payout details]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Payout reconciliation report|Payout reconciliation report]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Tax registrations|Tax registrations]] · [[source-stripe-api-account-sessions-object#December 29, 2026 · Tax settings|Tax settings]]

#### App Installs

- [[source-stripe-api-apps-installs]] — App Installs API overview
- [[source-stripe-api-apps-installs-create]] — Create an app install API reference covering private self-installs and connected-account installs. For an embedding platform to install or reinstall an app, the developer must approve the platform’s request to embed that app and the platform must accept the Embedding Platform Terms and Conditions in the Dashboard.
- [[source-stripe-api-apps-installs-list]] — Stripe API reference for `GET /v1/apps/installs` and visibility across accounts, sandboxes and legacy test mode.
- [[source-stripe-api-apps-installs-object]] — The App Install object
- [[source-stripe-api-apps-installs-retrieve]] — Retrieve a Stripe App install
- [[source-stripe-api-apps-installs-update]] — Reauthorize a Stripe App install

#### Balance

- [[source-stripe-api-balance]] — Balances API overview
- [[source-stripe-api-balance-balance-object]] — The Balance object

#### Additional Stripe documentation

- [[source-stripe-acceptable-verification-documents]] — Stripe’s December 2026 country guide explains how to check Account status and submit documents when Stripe requests verification.
- [[source-stripe-account-approvals]] — Stripe two-party approvals guide covering when administrators can require review of approval rule changes and Subscription API creation or cancellation, and how to verify execution.
- [[source-stripe-accounting-integrations]] — Accounting Integrations and QuickBooks Exports
- [[source-stripe-accounts-v2-use-accounts-as-customers]] — Stripe — Represent Customers with Accounts v2 · December 29, 2026 · [[source-stripe-accounts-v2-use-accounts-as-customers#December 29, 2026 · Reuse payment credentials for Global Payouts|Reuse payment credentials for Global Payouts]]
- [[source-stripe-ach-deprecated]] — Deprecated ACH Direct Debit with Charges
- [[source-stripe-activity-logs]] — Activity Logs preview guide covering how to include member accounts in organization audits with `logs_from` on `2026-11-18.preview` or a later supporting version.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet]] — December 29, 2026 Link Agent Wallet guide to when an agent can spend a customer’s Link balance without approval and when a spend request needs approval.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-machine-payments]] — Pay Machine-Payment Businesses with Link Agent Wallet
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-oauth]] — December 2026 Stripe guide to hosted-agent Link Agent Wallet OAuth registration, approval and token management.
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-use-link-wallet-pay-online]] — December 2026 Link Agent Wallet guide for buyer agents choosing payment credentials, setting buffers before approval and requesting higher approved totals.
- [[source-stripe-agentic-commerce-agents-webmcp]] — WebMCP for Browser Payments
- [[source-stripe-agentic-commerce-monetize-mcp]] — December 2026 experimental MCP guide for one-time MPP purchases, including how Connect charge type affects the SPT network ID.
- [[source-stripe-agentic-commerce-protocols-ucp-stripe-payments-handler]] — Stripe UCP Payments handler guide for card and card-funded Link SPTs, direct wallet credentials and checkout completion.
- [[source-stripe-agentic-commerce-sellers-use-cases-booking]] — December 29, 2026 Stripe seller guide to accepting agent bookings through web checkout, APIs or MCP and processing customer-approved payment credentials.
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-catalog]] — Share Your Retail Catalog with Agents
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] — December 2026 seller guide to Stripe-managed retail checkout for agent purchases, catalog imports, agent approval and order fulfillment
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]] — Customize agentic retail checkout with hooks
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-orders]] — Handle retail orders from agents
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-how-it-works]] — Retail guide to Stripe-managed agent purchases and seller control over catalog, checkout, payments and orders.
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-ucp]] — Stripe seller guide to configuring the payments handler and charging card SPTs in a seller-run UCP checkout.
- [[source-stripe-agents-plugin]] — Agent plugins for Stripe
- [[source-stripe-api-includable-response-values]] — Include-dependent response values in API v2
- [[source-stripe-api-v2-overview]] — December 2026 API v2 overview covering CLI version handling, direct requests, v1 and v2 replay rules and thin-event scope.
- [[source-stripe-api-versions]] — Stripe’s 2026-12-29 API versioning guide covers request overrides, server-side SDK pins, sandbox defaults and webhook endpoint versions.
- [[source-stripe-api-account-reject]] — Reject a connected account
- [[source-stripe-api-account-unreject]] — Unreject a connected account
- [[source-stripe-api-account-links-create]] — Create a Connect Account Link
- [[source-stripe-api-accounts]] — Stripe — Connect Accounts v1 API overview · December 29, 2026 · [[source-stripe-api-accounts#December 29, 2026 · Onboarding solutions for Custom accounts|Onboarding solutions for Custom accounts]]
- [[source-stripe-api-accounts-create]] — Stripe — Create a Connect Account with Accounts v1 · December 29, 2026 · [[source-stripe-api-accounts-create#December 29, 2026 · Migrate your Connect integration to use controller properties instead of account types|Migrate your Connect integration to use controller properties instead of account types]]
- [[source-stripe-api-accounts-delete]] — Delete a Connect Account with Accounts v1
- [[source-stripe-api-accounts-object]] — Accounts v1 Account object reference for checking when Connect platforms receive `requirements` and `future_requirements` and when own-account retrieval omits them.
- [[source-stripe-api-accounts-update]] — Stripe — Update a Connect Account with Accounts v1 · December 29, 2026 · [[source-stripe-api-accounts-update#December 29, 2026 · W-8 and W-9 additional verifications|W-8 and W-9 additional verifications]]
- [[source-stripe-api-application-fees]] — Connect Application Fees API overview
- [[source-stripe-api-apps-secret-store-secret-resource]] — The Stripe Apps Secret Store object
- [[source-stripe-api-authentication]] — API authentication
- [[source-stripe-api-balance-transactions-object]] — Stripe Balance Transaction object reference for interpreting `exchange_rate` in each currency’s smallest unit when reconciling converted amounts.
- [[source-stripe-api-billing-alert-notifications-object]] — Stripe Billing Alert Notification object reference covering notification actions, grouping fields and delivered event IDs.

### Stripe API reference

#### Billing Meters and event adjustments

- [[source-stripe-api-billing-meter]] — Billing Meters
- [[source-stripe-api-billing-meter-event-summary-list]] — List Billing Meter Event Summaries
- [[source-stripe-api-billing-meter-event-summary-object]] — December 29, 2026 Billing Meter Event Summary object reference clarifying the inclusive start and exclusive end of the returned aggregation window.
- [[source-stripe-api-billing-meter-deactivate]] — Deactivate a Billing Meter
- [[source-stripe-api-billing-meter-reactivate]] — Reactivate a Billing Meter

#### Connect capabilities

- [[source-stripe-api-capabilities]] — Account Capabilities Overview
- [[source-stripe-api-capabilities-object]] — Account Capability Object
- [[source-stripe-api-capabilities-update]] — Update an Account Capability

#### Stripe Capital

- [[source-stripe-api-capital-connect-financing-object]] — Stripe Capital Financing offer object reference for connected account country at creation, environment and offer status
- [[source-stripe-api-capital-financing-offers-mark-delivered]] — Mark a Financing Offer Delivered
- [[source-stripe-api-capital-financing-summary-object]] — Capital Financing Summary Object

#### Legacy Cards and Charges

- [[source-stripe-api-cards-object]] — Card Object
- [[source-stripe-api-charges-list]] — List Charges
- [[source-stripe-api-charges-object]] — Charge Object

#### Checkout Sessions

- [[source-stripe-api-checkout-sessions-create]] — December 29, 2026 REST reference for Checkout Session creation, endpoint protection, payment method filters, attribution limits and submit-button defaults.
- [[source-stripe-api-checkout-sessions-expire]] — Expire a Checkout Session
- [[source-stripe-api-checkout-sessions-object]] — December 29, 2026 Checkout Session REST object reference for payment and subscription submit labels, the `ui_mode=elements` restriction on setting `submit_type` at creation, locale, environment and payment status.
- [[source-stripe-api-checkout-sessions-update]] — Update a Checkout Session

#### Climate Orders and products

- [[source-stripe-api-climate-order]] — Climate Orders Overview
- [[source-stripe-api-climate-order-cancel]] — Cancel a Climate Order
- [[source-stripe-api-climate-order-create]] — Stripe Climate Orders API — Create an order with a product ID and specify a budget including fees or a quantity in metric tons.
- [[source-stripe-api-climate-order-object]] — Climate Order Object
- [[source-stripe-api-climate-order-update]] — Update a Climate Order
- [[source-stripe-api-climate-product-object]] — Climate Product Object

#### Confirmation Tokens

- [[source-stripe-api-confirmation-tokens-test-create]] — Create a Test ConfirmationToken

### Stripe API reference

#### Coupons and Discounts

- [[source-stripe-api-discounts-object]] — Stripe — Discount object

#### Credit Notes

- [[source-stripe-api-credit-notes-create]] — Stripe Credit Note Create REST reference for finalized invoices, credit allocation and refund limits, with a `2026-12-16.endive` line-item example.
- [[source-stripe-api-credit-notes-line-item]] — Stripe — Credit Note Line Item object
- [[source-stripe-api-credit-notes-lines]] — Stripe — Retrieve Credit Note Line Items
- [[source-stripe-api-credit-notes-object]] — Stripe — Credit Note object
- [[source-stripe-api-credit-notes-preview]] — Credit Note Preview REST reference for `GET /v1/credit_notes/preview` and the `2026-12-16.endive` invoice line example.
- [[source-stripe-api-credit-notes-preview-lines]] — Stripe — Retrieve Credit Note Preview Line Items

#### Onramp and headless Crypto

- [[source-stripe-api-crypto-onramp-quotes-object]] — Stripe Crypto Onramp Quote REST object reference for network-keyed prices, quote timing and `livemode` interpretation.
- [[source-stripe-api-crypto-onramp-quotes-retrieve]] — Stripe — Retrieve Crypto Onramp Quotes
- [[source-stripe-api-crypto-onramp-sessions-create]] — Stripe — Create a Crypto Onramp Session
- [[source-stripe-api-crypto-onramp-transaction-limits-object]] — Stripe — Crypto Onramp Transaction Limit object
- [[source-stripe-api-crypto-onramp-transaction-limits-retrieve]] — Stripe — Retrieve Onramp Transaction Limits

#### Legacy Customer Bank Accounts

- [[source-stripe-api-customer-bank-accounts-object]] — Stripe — Customer Bank Account object

#### Customer Portal

- [[source-stripe-api-customer-portal-configurations-create]] — Stripe — Create a Customer Portal Configuration
- [[source-stripe-api-customer-portal-configurations-object]] — Stripe — Customer Portal Configuration object · December 29, 2026 · [[source-stripe-api-customer-portal-configurations-object#December 29, 2026 · Add a cancellation page to the customer portal|Add a cancellation page to the customer portal]]
- [[source-stripe-api-customer-portal-configurations-update]] — Stripe — Update a Customer Portal Configuration
- [[source-stripe-api-customer-portal-sessions]] — Stripe — Customer Portal Sessions API
- [[source-stripe-api-customer-portal-sessions-create]] — Stripe — Create a Customer Portal Session · December 29, 2026 · [[source-stripe-api-customer-portal-sessions-create#December 29, 2026 · Deep links in the customer portal|Deep links in the customer portal]]

#### Customer Sessions

- [[source-stripe-api-customer-sessions-create]] — Stripe — Create a Customer Session
- [[source-stripe-api-customer-sessions-object]] — Stripe — Customer Session object

#### Customers v1

- [[source-stripe-api-customers-create]] — 2026-12-29 Stripe Customers v1 Create REST reference for the 10-attribution limit and conditional tax and payment source inputs.
- [[source-stripe-api-customers-delete]] — Stripe — Delete a Customer
- [[source-stripe-api-customers-list]] — Stripe — List Customers
- [[source-stripe-api-customers-object]] — Stripe — Customer object · December 29, 2026 · [[source-stripe-api-customers-object#December 29, 2026 · Customers|Customers]]
- [[source-stripe-api-customers-retrieve]] — Stripe — Retrieve a Customer
- [[source-stripe-api-customers-search]] — Stripe — Search Customers
- [[source-stripe-api-customers-update]] — Customers v1 Update API — one-time advertising attribution input, default source replacement and past-due subscription invoice retries.

#### Disputes

- [[source-stripe-api-disputes-close]] — Stripe — Close a Dispute

### Stripe documentation S10

#### api/ephemeral_keys

- [[source-stripe-api-ephemeral-keys-create]] — Stripe — Create an ephemeral key
- [[source-stripe-api-ephemeral-keys-delete]] — Stripe — Immediately invalidate an ephemeral key

#### api/errors

- [[source-stripe-api-errors]] — Stripe — REST API Errors · December 29, 2026 · [[source-stripe-api-errors#December 29, 2026 · Error codes|Error codes]]

#### api/events

- [[source-stripe-api-events]] — Stripe — Snapshot Events API overview
- [[source-stripe-api-events-list]] — Stripe API v1 List all events reference covering account scope, snapshot versions and webhook delivery filters.
- [[source-stripe-api-events-object]] — Stripe v1 Event object reference covering snapshot versions, account and fetch context, non-live mode and webhook delivery counts for endpoints belonging to Connect platforms or apps with account access.
- [[source-stripe-api-events-retrieve]] — Stripe — Retrieve a v1 snapshot event
- [[source-stripe-api-events-types]] — Stripe API v1 snapshot event reference for selecting webhook event types and distinguishing Terminal asset review, reader actions and deployment outcomes.

#### api/expanding_objects

- [[source-stripe-api-expanding-objects]] — Stripe — Expand API v1 responses · December 29, 2026 · [[source-stripe-api-expanding-objects#December 29, 2026 · Expanding responses guide|Expanding responses guide]]

#### api/external_account_bank_accounts

- [[source-stripe-api-external-account-bank-accounts-create]] — Stripe — Create a connected account external bank account
- [[source-stripe-api-external-account-bank-accounts-delete]] — Stripe — Delete a connected account external bank account
- [[source-stripe-api-external-account-bank-accounts-update]] — Stripe — Update a connected account external bank account

#### api/external_account_cards

- [[source-stripe-api-external-account-cards-create]] — Stripe — Create a connected account external card

#### api/fee_refunds

- [[source-stripe-api-fee-refunds-create]] — December 2026 Stripe REST reference for refunding a collected Connect application fee up to its remaining unrefunded amount.

#### api/file_links

- [[source-stripe-api-file-links]] — Stripe — File Links API overview
- [[source-stripe-api-file-links-create]] — Stripe — Create a file link
- [[source-stripe-api-file-links-object]] — Stripe — File Link object
- [[source-stripe-api-file-links-update]] — Stripe — Update or expire a file link

#### api/files

- [[source-stripe-api-files-create]] — Stripe — Create a File · December 29, 2026 · [[source-stripe-api-files-create#December 29, 2026 · File upload guide|File upload guide]]
- [[source-stripe-api-files-object]] — Stripe — File object

#### api/financial_connections

- [[source-stripe-api-financial-connections-accounts]] — Stripe — Financial Connections Accounts API overview
- [[source-stripe-api-financial-connections-accounts-disconnect]] — Stripe — Disconnect a Financial Connections Account
- [[source-stripe-api-financial-connections-accounts-list]] — Stripe — List Financial Connections Accounts
- [[source-stripe-api-financial-connections-accounts-object]] — Stripe — Financial Connections Account object · December 29, 2026 · [[source-stripe-api-financial-connections-accounts-object#December 29, 2026 · Manage bank accounts with Tokenized Account Numbers|Manage bank accounts with Tokenized Account Numbers]]
- [[source-stripe-api-financial-connections-accounts-refresh]] — Stripe — Refresh Financial Connections Account data
- [[source-stripe-api-financial-connections-accounts-subscribe]] — Stripe — Subscribe to Financial Connections Account refreshes
- [[source-stripe-api-financial-connections-ownership-list]] — Stripe — List Financial Connections Account owners
- [[source-stripe-api-financial-connections-sessions-create]] — Stripe — Create a Financial Connections Session
- [[source-stripe-api-financial-connections-sessions-object]] — Financial Connections Session object reference for interpreting collected accounts, requested permissions, the country filter example and `livemode` in sandbox environments.
- [[source-stripe-api-financial-connections-transactions-object]] — Stripe — Financial Connections Transaction object

#### api/idempotent_requests

- [[source-stripe-api-idempotent-requests]] — Stripe REST reference for API v1 keyed `POST` retries, result replay and automatic key removal, with separate API v2 retry behavior.

#### api/identity

- [[source-stripe-api-identity-verification-reports]] — Stripe — Identity Verification Reports API overview
- [[source-stripe-api-identity-verification-reports-list]] — Stripe Identity REST API reference for listing and filtering VerificationReports with `GET /v1/identity/verification_reports`.
- [[source-stripe-api-identity-verification-reports-object]] — Stripe Identity VerificationReport API object reference for check results, session linkage and `livemode` interpretation.
- [[source-stripe-api-identity-verification-sessions-cancel]] — Stripe — Cancel an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-create]] — Stripe — Create an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-list]] — Stripe — List Identity VerificationSessions
- [[source-stripe-api-identity-verification-sessions-object]] — Stripe — Identity VerificationSession object
- [[source-stripe-api-identity-verification-sessions-redact]] — Stripe Identity v1 API reference for irreversible VerificationSession redaction, eligible session states and completion signals.
- [[source-stripe-api-identity-verification-sessions-retrieve]] — Stripe — Retrieve an Identity VerificationSession
- [[source-stripe-api-identity-verification-sessions-update]] — Stripe — Update an Identity VerificationSession

#### api/invoice-line-item

- [[source-stripe-api-invoice-line-item-invoices-remove-lines-bulk]] — Stripe — Bulk remove invoice line items
- [[source-stripe-api-invoice-line-item-object]] — December 2026 Invoice Line Item object reference for subscription metadata inheritance, direct overrides and sandbox `livemode` values.

#### api/invoice-payment

- [[source-stripe-api-invoice-payment]] — Stripe — Invoice Payments API overview
- [[source-stripe-api-invoice-payment-list]] — Stripe — List InvoicePayments
- [[source-stripe-api-invoice-payment-object]] — Stripe — InvoicePayment object

#### api/invoice-rendering-template

- [[source-stripe-api-invoice-rendering-template-archive]] — Stripe — Archive an invoice rendering template
- [[source-stripe-api-invoice-rendering-template-object]] — Stripe — Invoice Rendering Template object · December 29, 2026 · [[source-stripe-api-invoice-rendering-template-object#December 29, 2026 · Invoice rendering templates|Invoice rendering templates]]
- [[source-stripe-api-invoice-rendering-template-retrieve]] — Stripe — Retrieve an invoice rendering template
- [[source-stripe-api-invoice-rendering-template-unarchive]] — Stripe — Unarchive an invoice rendering template

### Stripe documentation S11

#### api/invoiceitems

- [[source-stripe-api-invoiceitems-list]] — Stripe — List Invoice Items
- [[source-stripe-api-invoiceitems-object]] — December 29, 2026 Invoice Item object reference for amount interpretation, sandbox `livemode`, invoicing eligibility and frozen fields.

#### api/invoices

- [[source-stripe-api-invoices]] — Stripe — Invoices API
- [[source-stripe-api-invoices-attach-payment]] — Stripe — Attach a payment to an Invoice
- [[source-stripe-api-invoices-create]] — Stripe — Create an Invoice
- [[source-stripe-api-invoices-create-preview]] — Create a preview invoice API reference for subscription and schedule previews, recurring estimates and the `2026-12-16.endive` subscription example
- [[source-stripe-api-invoices-finalize]] — December 2026 API reference for manual draft invoice finalization and when Stripe returns `paid` instead of `open`.
- [[source-stripe-api-invoices-object]] — Stripe — Invoice object
- [[source-stripe-api-invoices-pay]] — Stripe — Pay an Invoice
- [[source-stripe-api-invoices-retrieve]] — December 29, 2026 API reference for retrieving an invoice by ID and interpreting line amounts, discounts, taxes and the next automatic payment attempt.
- [[source-stripe-api-invoices-send]] — Stripe — Send an Invoice for manual payment

#### api/issuing

- [[source-stripe-api-issuing-authorizations-approve]] — December 2026 Stripe Issuing API reference for deprecated pending authorization approval, amount limits and the direct webhook response replacement.
- [[source-stripe-api-issuing-authorizations-decline]] — Stripe Issuing — Decline an authorization (deprecated)
- [[source-stripe-api-issuing-authorizations-list]] — Stripe Issuing — List authorizations
- [[source-stripe-api-issuing-authorizations-object]] — Stripe Issuing — Authorization object
- [[source-stripe-api-issuing-authorizations-test-mode-capture]] — Stripe Issuing — Capture a test-mode authorization
- [[source-stripe-api-issuing-authorizations-test-mode-create]] — Stripe Issuing — Create a test-mode authorization
- [[source-stripe-api-issuing-cardholders-create]] — Stripe Issuing — Create a cardholder
- [[source-stripe-api-issuing-cardholders-object]] — Stripe Issuing — Cardholder object
- [[source-stripe-api-issuing-cardholders-update]] — Stripe Issuing — Update a cardholder
- [[source-stripe-api-issuing-cards]] — Stripe Issuing — Cards API
- [[source-stripe-api-issuing-cards-create]] — Stripe Issuing — Create a card
- [[source-stripe-api-issuing-cards-object]] — December 2026 Issuing Card object reference covering fraud warning removal, permanent cancellation and sandbox `livemode` values.
- [[source-stripe-api-issuing-cards-retrieve]] — December 2026 Stripe Issuing API reference for retrieving a Card by ID and the omission of deleted-card response guidance.
- [[source-stripe-api-issuing-cards-test-mode-return]] — Stripe Issuing — Return a test-mode card
- [[source-stripe-api-issuing-cards-update]] — December 2026 Stripe Issuing API reference for updating an existing card, including omitted status, activation restrictions and permanent cancellation.
- [[source-stripe-api-issuing-dispute-submit]] — Stripe Issuing — Submit a dispute
- [[source-stripe-api-issuing-disputes]] — Stripe Issuing — Disputes API
- [[source-stripe-api-issuing-disputes-create]] — Stripe Issuing — Create a dispute
- [[source-stripe-api-issuing-disputes-object]] — Stripe Issuing — Dispute object
- [[source-stripe-api-issuing-disputes-update]] — Stripe Issuing — Update a dispute
- [[source-stripe-api-issuing-funding-instructions]] — Stripe Issuing — Funding Instructions API
- [[source-stripe-api-issuing-funding-instructions-create]] — Stripe Issuing — Create funding instructions
- [[source-stripe-api-issuing-funding-instructions-fund]] — Stripe Issuing — Simulate a balance top-up
- [[source-stripe-api-issuing-personalization-designs]] — Stripe Issuing — Personalization Designs API
- [[source-stripe-api-issuing-personalization-designs-create]] — Stripe Issuing — Create a personalization design
- [[source-stripe-api-issuing-personalization-designs-object]] — Stripe Issuing — Personalization Design object
- [[source-stripe-api-issuing-personalization-designs-update]] — Stripe Issuing — Update a personalization design
- [[source-stripe-api-issuing-physical-bundles-object]] — Stripe Issuing — Physical Bundle object
- [[source-stripe-api-issuing-tokens]] — Stripe Issuing — Tokens API
- [[source-stripe-api-issuing-tokens-object]] — Stripe Issuing — Token object
- [[source-stripe-api-issuing-tokens-update]] — Stripe Issuing — Update a token status
- [[source-stripe-api-issuing-transactions]] — Stripe Issuing — Transactions API
- [[source-stripe-api-issuing-transactions-object]] — Stripe Issuing — Transaction object
- [[source-stripe-api-issuing-transactions-test-mode-create-force-capture]] — Stripe Issuing — Create a test-mode force capture
- [[source-stripe-api-issuing-transactions-test-mode-create-unlinked-refund]] — Stripe Issuing — Create a test-mode unlinked refund
- [[source-stripe-api-issuing-transactions-test-mode-refund]] — Stripe Issuing — Refund a test-mode transaction

#### api/mandates

- [[source-stripe-api-mandates-object]] — Stripe — Mandate object

#### api/metadata

- [[source-stripe-api-metadata]] — Stripe — API metadata

#### api/pagination

- [[source-stripe-api-pagination]] — Stripe — API v1 List pagination
- [[source-stripe-api-pagination-auto]] — Stripe — SDK auto-pagination
- [[source-stripe-api-pagination-search]] — Stripe — API v1 Search pagination

#### api/payment-attempt-record

- [[source-stripe-api-payment-attempt-record-object]] — Stripe — Payment Attempt Record object

### Stripe documentation S12

#### api/payment-link

- [[source-stripe-api-payment-link-create]] — December 29, 2026 Payment Link Create API reference for `vipps` in `payment_method_types` and the `submit_type=pay` button label.
- [[source-stripe-api-payment-link-object]] — December 2026 Payment Link object reference covering non-live status, payment method types and the `pay` button label.

#### api/payment-record

- [[source-stripe-api-payment-record-object]] — Stripe — Payment Record object

#### api/payment_intents

- [[source-stripe-api-payment-intents-cancel]] — Stripe — Cancel a PaymentIntent
- [[source-stripe-api-payment-intents-capture]] — December 2026 Stripe PaymentIntent capture API reference covering `requires_capture`, capture amounts, multicapture and card statement descriptor fallback.
- [[source-stripe-api-payment-intents-confirm]] — December 2026 Stripe PaymentIntent Confirm API reference for automatic and manual confirmation, retry limits and excluding Vipps from a payment.
- [[source-stripe-api-payment-intents-list]] — Stripe — List PaymentIntents
- [[source-stripe-api-payment-intents-object]] — December 29, 2026 Stripe PaymentIntent object reference for compatible payment methods, Vipps exclusions and sandbox `livemode` interpretation.
- [[source-stripe-api-payment-intents-verify-microdeposits]] — Stripe — Verify microdeposits on a PaymentIntent

#### api/payment_method_configurations

- [[source-stripe-api-payment-method-configurations-object]] — Stripe Payment Method Configuration object reference covering active and default flags, Connect child links, sandbox mode and nullable `vipps`.

#### api/payment_methods

- [[source-stripe-api-payment-methods-customer-list]] — December 2026 Customer-scoped PaymentMethods list API and its `type` filter, including `vipps`.
- [[source-stripe-api-payment-methods-list]] — December 2026 List PaymentMethods API for optional Customer or Account scope and type filtering, including `vipps`.
- [[source-stripe-api-payment-methods-object]] — December 2026 PaymentMethod response schema covering type-specific details, Vipps and sandbox `livemode`.

#### api/payouts

- [[source-stripe-api-payouts-create]] — Stripe — Create a payout
- [[source-stripe-api-payouts-object]] — Stripe — Payout object

#### api/persons

- [[source-stripe-api-persons]] — Stripe — Persons API
- [[source-stripe-api-persons-create]] — Stripe — Create a Person
- [[source-stripe-api-persons-delete]] — Stripe — Delete a Person relationship
- [[source-stripe-api-persons-list]] — Stripe — List Persons
- [[source-stripe-api-persons-object]] — Stripe — The Person object
- [[source-stripe-api-persons-retrieve]] — Stripe — Retrieve a person
- [[source-stripe-api-persons-update]] — Stripe — Update a person

#### api/plans

- [[source-stripe-api-plans-create]] — Stripe Plan Create REST reference, December 29, 2026 — choosing Product inputs and licensed or metered billing for `POST /v1/plans`.
- [[source-stripe-api-plans-list]] — Stripe — List all plans
- [[source-stripe-api-plans-update]] — Stripe — Update a plan

#### api/prices

- [[source-stripe-api-prices-list]] — Stripe — List all prices
- [[source-stripe-api-prices-object]] — Stripe — The Price object

#### api/privacy

- [[source-stripe-api-privacy-redaction-job]] — Stripe — Redaction Jobs API
- [[source-stripe-api-privacy-redaction-job-validation-error-object]] — Stripe — The Redaction Job Validation Error object
- [[source-stripe-api-privacy-redaction-job-cancel]] — Stripe — Cancel a redaction job
- [[source-stripe-api-privacy-redaction-job-create]] — Stripe — Create a redaction job
- [[source-stripe-api-privacy-redaction-job-object]] — Stripe — The Redaction Job object
- [[source-stripe-api-privacy-redaction-job-run]] — Stripe — Run a redaction job
- [[source-stripe-api-privacy-redaction-job-update]] — Stripe — Update a redaction job
- [[source-stripe-api-privacy-redaction-job-validate]] — Stripe — Validate a redaction job

### Stripe documentation S13

#### api/products

- [[source-stripe-api-products-object]] — Stripe — The Product object

#### api/quotes

- [[source-stripe-api-quotes]] — Stripe — Billing Quotes API
- [[source-stripe-api-quotes-accept]] — Stripe — Accept a Billing Quote
- [[source-stripe-api-quotes-create]] — Stripe — Create a Billing Quote
- [[source-stripe-api-quotes-finalize]] — Stripe — Finalize a Billing Quote
- [[source-stripe-api-quotes-line-items-list]] — Stripe — List Billing Quote line items
- [[source-stripe-api-quotes-line-items-upfront-list]] — Stripe — List Billing Quote upfront line items
- [[source-stripe-api-quotes-list]] — Stripe — List Billing Quotes
- [[source-stripe-api-quotes-object]] — Stripe — The Billing Quote object
- [[source-stripe-api-quotes-pdf]] — Stripe — Download a Billing Quote PDF
- [[source-stripe-api-quotes-update]] — Stripe — Update a Billing Quote

#### api/radar

- [[source-stripe-api-radar-early-fraud-warnings-list]] — Stripe — List Radar Early Fraud Warnings

#### api/refunds

- [[source-stripe-api-refunds-object]] — Refund object reference for Connect application attribution, expansion and null handling

#### api/reporting

- [[source-stripe-api-reporting-report-run]] — Stripe — Report Runs API
- [[source-stripe-api-reporting-report-run-create]] — Stripe — Create a Report Run
- [[source-stripe-api-reporting-report-run-object]] — Stripe — The Report Run object
- [[source-stripe-api-reporting-report-type]] — Stripe — Report Types API
- [[source-stripe-api-reporting-report-type-object]] — Stripe — The Report Type object

#### api/reserve

- [[source-stripe-api-reserve-hold-create]] — Stripe REST reference for creating a `ReserveHold` on a connected account.
- [[source-stripe-api-reserve-hold-list]] — List ReserveHolds API reference for your own account or one connected account, with filters and cursor pagination.
- [[source-stripe-api-reserve-hold-object]] — Stripe ReserveHold object reference covering Hold origin, live and sandbox status, and release fields
- [[source-stripe-api-reserve-hold-update]] — Update a ReserveHold API reference covering release schedules, metadata and the exclusion of Stripe-created holds.
- [[source-stripe-api-reserve-plan]] — Stripe — Reserve Plans API
- [[source-stripe-api-reserve-plan-create]] — Create a ReservePlan API reference for connected accounts, including percentage, release type and currency scope.
- [[source-stripe-api-reserve-plan-disable]] — Disable a ReservePlan API reference covering irreversible disablement, the exclusion of Stripe-created plans and asynchronous hold release.
- [[source-stripe-api-reserve-plan-object]] — ReservePlan object reference covering collection thresholds, active status during pauses and sandbox `livemode` values
- [[source-stripe-api-reserve-plan-update]] — Update a ReservePlan API reference covering configuration, percentage and metadata updates and the exclusion of Stripe-created plans.
- [[source-stripe-api-reserve-release-create]] — Create a ReserveRelease API reference for manual releases from Holds other than those created by Stripe.
- [[source-stripe-api-reserve-release-object]] — Stripe — The Reserve Release object

#### api/reserves

- [[source-stripe-api-reserves]] — Stripe — Reserves API overview

### Stripe documentation S14

#### api/setup_attempts

- [[source-stripe-api-setup-attempts-object]] — Stripe — SetupAttempt object

#### api/setup_intents

- [[source-stripe-api-setup-intents-confirm]] — December 2026 Stripe Confirm a SetupIntent REST reference for credentials, optional Radar configuration and setup outcomes.
- [[source-stripe-api-setup-intents-list]] — Stripe — List SetupIntents
- [[source-stripe-api-setup-intents-object]] — Stripe SetupIntent object reference for payment method exclusions, ownership, setup status and sandbox identification limits.
- [[source-stripe-api-setup-intents-verify-microdeposits]] — Stripe — Verify microdeposits on a SetupIntent

#### api/shared-payment

- [[source-stripe-api-shared-payment-granted-token-object]] — Stripe — Shared Payment Granted Token object
- [[source-stripe-api-shared-payment-issued-token-object]] — Stripe — Shared Payment Issued Token object

#### api/sigma

- [[source-stripe-api-sigma-scheduled-queries]] — Stripe — Sigma Scheduled Query Runs
- [[source-stripe-api-sigma-scheduled-queries-object]] — Stripe — Sigma Scheduled Query Run object

#### api/stripe_balance_debit_agreements

- [[source-stripe-api-stripe-balance-debit-agreements]] — Stripe — Stripe Balance Debit Agreements
- [[source-stripe-api-stripe-balance-debit-agreements-create]] — Stripe — Create a Stripe Balance Debit Agreement
- [[source-stripe-api-stripe-balance-debit-agreements-object]] — Stripe — Stripe Balance Debit Agreement object
- [[source-stripe-api-stripe-balance-debit-agreements-revoke]] — Stripe — Revoke a Stripe Balance Debit Agreement

#### api/subscription_items

- [[source-stripe-api-subscription-items-delete]] — Stripe — Delete a Subscription Item
- [[source-stripe-api-subscription-items-object]] — Stripe — Subscription Item object

#### api/subscriptions

- [[source-stripe-api-subscriptions-create]] — Stripe — Create a Subscription
- [[source-stripe-api-subscriptions-list]] — Stripe — List Subscriptions
- [[source-stripe-api-subscriptions-object]] — December 2026 Stripe Subscription object reference covering collection issues and sandbox `livemode` values.
- [[source-stripe-api-subscriptions-update]] — Stripe — Update a Subscription

#### api/tax

- [[source-stripe-api-tax-associations-find]] — Stripe — Find a Tax Association
- [[source-stripe-api-tax-associations-object]] — Stripe — Tax Association object
- [[source-stripe-api-tax-calculations-create]] — December 2026 Stripe Tax Calculation Create API reference covering `tax_date` in Unix seconds, jurisdictional time zones and expanded line-item limits.
- [[source-stripe-api-tax-calculations-line-items-object]] — Stripe — Tax Calculation Line Item object
- [[source-stripe-api-tax-calculations-object]] — December 2026 Stripe Tax Calculation object reference covering `tax_date` units, jurisdiction timezones and `livemode`.
- [[source-stripe-api-tax-calculations-retrieve]] — Stripe — Retrieve a Tax Calculation
- [[source-stripe-api-tax-location-create]] — Stripe — Create a Tax Location
- [[source-stripe-api-tax-location-object]] — Stripe — Tax Location object
- [[source-stripe-api-tax-registrations]] — Stripe — Tax Registrations API
- [[source-stripe-api-tax-registrations-create]] — Stripe — Create a Tax Registration
- [[source-stripe-api-tax-registrations-object]] — Stripe — Tax Registration object
- [[source-stripe-api-tax-registrations-update]] — Stripe — Update a Tax Registration
- [[source-stripe-api-tax-settings]] — Stripe — Tax Settings API
- [[source-stripe-api-tax-settings-object]] — Stripe — Tax Settings object
- [[source-stripe-api-tax-settings-update]] — Stripe — Update Tax Settings
- [[source-stripe-api-tax-transactions-create-reversal]] — Stripe — Create a Tax Transaction reversal
- [[source-stripe-api-tax-transactions-line-items-object]] — November 2026 Tax Transaction Line Item Object
- [[source-stripe-api-tax-transactions-object]] — December 29, 2026 Stripe Tax Transaction object reference for `tax_date` units, jurisdiction time zones and `livemode` interpretation.

### Stripe documentation S15

#### api/tax_codes

- [[source-stripe-api-tax-codes-list]] — November 2026 List Tax Codes API
- [[source-stripe-api-tax-codes-object]] — November 2026 Tax Code Object

#### api/tax_ids

- [[source-stripe-api-tax-ids]] — November 2026 Tax IDs API Family

#### api/tax_rates

- [[source-stripe-api-tax-rates-object]] — December 2026 Stripe Tax Rate object reference for `rate_type` by creator, non-live environments and inactive-rate restrictions.

#### api/tax_reporting

- [[source-stripe-api-tax-reporting-forms-list]] — November 2026 List Tax Reporting Forms API
- [[source-stripe-api-tax-reporting-forms-object]] — November 2026 Tax Reporting Form Object
- [[source-stripe-api-tax-reporting-forms-pdf]] — November 2026 Download Tax Form PDF API

#### api/terminal

- [[source-stripe-api-terminal-hardware-products-object]] — December 2026 Terminal Hardware Product object reference covering product types, new-order status and SKU-derived cutoff.
- [[source-stripe-api-terminal-onboarding-link-object]] — December 2026 Stripe Terminal Onboarding Link object reference covering Apple terms and the 30-minute redirect URL lifetime.
- [[source-stripe-api-terminal-readers-activate-gift-card]] — November 2026 Activate Gift Card on a Terminal Reader API
- [[source-stripe-api-terminal-readers-cashout-gift-card]] — November 2026 Cash Out Gift Card on a Terminal Reader API
- [[source-stripe-api-terminal-readers-check-gift-card-balance]] — November 2026 Check Gift Card Balance on a Terminal Reader API
- [[source-stripe-api-terminal-readers-object]] — Stripe Terminal Reader object reference — interpret last-report timestamps by field and avoid using network status to block payments.
- [[source-stripe-api-terminal-readers-print-content]] — November 2026 Print Content on a Terminal Reader API
- [[source-stripe-api-terminal-readers-reload-gift-card]] — November 2026 Reload Gift Card on a Terminal Reader API

#### api/test_clocks

- [[source-stripe-api-test-clocks]] — November 2026 Billing Test Clocks API Family
- [[source-stripe-api-test-clocks-advance]] — Advance Billing Test Clock API · December 29, 2026 · [[source-stripe-api-test-clocks-advance#December 29, 2026 · Advance a test clock|Advance a test clock]]
- [[source-stripe-api-test-clocks-create]] — November 2026 Create Billing Test Clock API
- [[source-stripe-api-test-clocks-object]] — November 2026 Billing Test Clock Object

### Stripe documentation S16

#### Tokens API (v1)

- [[source-stripe-api-tokens-create-account]] — November 2026 Create Connect Account Token API
- [[source-stripe-api-tokens-create-bank-account]] — November 2026 Create Bank Account Token API
- [[source-stripe-api-tokens-create-cvc-update]] — November 2026 Create CVC Update Token API
- [[source-stripe-api-tokens-create-person]] — November 2026 Create Connect Person Token API
- [[source-stripe-api-tokens-create-pii]] — November 2026 Create PII Token API

#### Balance Top-ups API (v1)

- [[source-stripe-api-topups]] — November 2026 Balance Top-ups API Family
- [[source-stripe-api-topups-cancel]] — November 2026 Cancel Balance Top-up API
- [[source-stripe-api-topups-create]] — November 2026 Create Balance Top-up API
- [[source-stripe-api-topups-object]] — November 2026 Balance Top-up Object
- [[source-stripe-api-topups-update]] — November 2026 Update Balance Top-up API

#### Connect Transfer Reversals API (v1)

- [[source-stripe-api-transfer-reversals]] — November 2026 Connect Transfer Reversals API Family
- [[source-stripe-api-transfer-reversals-create]] — November 2026 Create a Transfer Reversal API
- [[source-stripe-api-transfer-reversals-list]] — November 2026 List Transfer Reversals API
- [[source-stripe-api-transfer-reversals-object]] — November 2026 Transfer Reversal Object
- [[source-stripe-api-transfer-reversals-update]] — November 2026 Update a Transfer Reversal API

#### Connect Transfers API (v1)

- [[source-stripe-api-transfers]] — November 2026 Connect Transfers API
- [[source-stripe-api-transfers-create]] — November 2026 Create a Connect Transfer API
- [[source-stripe-api-transfers-object]] — November 2026 Connect Transfer Object
- [[source-stripe-api-transfers-update]] — November 2026 Update a Connect Transfer API

#### Treasury Credit Reversals API (v1)

- [[source-stripe-api-treasury-credit-reversals]] — November 2026 Treasury Credit Reversals API
- [[source-stripe-api-treasury-credit-reversals-object]] — November 2026 Treasury CreditReversal Object

#### Treasury Debit Reversals API (v1)

- [[source-stripe-api-treasury-debit-reversals]] — November 2026 Treasury Debit Reversals API
- [[source-stripe-api-treasury-debit-reversals-create]] — November 2026 Create a Treasury DebitReversal API
- [[source-stripe-api-treasury-debit-reversals-list]] — November 2026 List Treasury DebitReversals API
- [[source-stripe-api-treasury-debit-reversals-object]] — November 2026 Treasury DebitReversal Object

#### Treasury Financial Account Features API (v1)

- [[source-stripe-api-treasury-financial-account-features]] — November 2026 Treasury Financial Account Features API
- [[source-stripe-api-treasury-financial-account-features-object]] — November 2026 Treasury FinancialAccount Features Object
- [[source-stripe-api-treasury-financial-account-features-update]] — November 2026 Update Treasury FinancialAccount Features API

#### Treasury Financial Accounts API (v1)

- [[source-stripe-api-treasury-financial-accounts]] — November 2026 Treasury Financial Accounts API
- [[source-stripe-api-treasury-financial-accounts-create]] — November 2026 Create a Treasury FinancialAccount API
- [[source-stripe-api-treasury-financial-accounts-object]] — November 2026 Treasury FinancialAccount Object
- [[source-stripe-api-treasury-financial-accounts-update]] — November 2026 Update a Treasury FinancialAccount API

#### Treasury Inbound Transfers API (v1)

- [[source-stripe-api-treasury-inbound-transfers]] — November 2026 Treasury Inbound Transfers API
- [[source-stripe-api-treasury-inbound-transfers-cancel]] — November 2026 Cancel a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-create]] — November 2026 Create a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-object]] — November 2026 Treasury InboundTransfer Object
- [[source-stripe-api-treasury-inbound-transfers-test-mode-fail]] — November 2026 Test-Mode Fail a Treasury InboundTransfer API
- [[source-stripe-api-treasury-inbound-transfers-test-mode-return]] — November 2026 Test-Mode Return a Treasury InboundTransfer API

#### Treasury Outbound Payments API (v1)

- [[source-stripe-api-treasury-outbound-payments]] — November 2026 Treasury Outbound Payments API
- [[source-stripe-api-treasury-outbound-payments-cancel]] — November 2026 Cancel a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-create]] — November 2026 Create a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-object]] — November 2026 Treasury OutboundPayment Object
- [[source-stripe-api-treasury-outbound-payments-test-mode-post]] — November 2026 Test-Mode Post a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-test-mode-return]] — November 2026 Test-Mode Return a Treasury OutboundPayment API
- [[source-stripe-api-treasury-outbound-payments-test-mode-update]] — November 2026 Test-Mode Update a Treasury OutboundPayment API

#### Treasury Outbound Transfers API (v1)

- [[source-stripe-api-treasury-outbound-transfers]] — November 2026 Treasury Outbound Transfers API
- [[source-stripe-api-treasury-outbound-transfers-cancel]] — November 2026 Cancel a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-create]] — November 2026 Create a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-object]] — November 2026 Treasury OutboundTransfer Object
- [[source-stripe-api-treasury-outbound-transfers-test-mode-post]] — November 2026 Test-Mode Post a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-test-mode-return]] — November 2026 Test-Mode Return a Treasury OutboundTransfer API
- [[source-stripe-api-treasury-outbound-transfers-test-mode-update]] — November 2026 Test-Mode Update a Treasury OutboundTransfer API

#### Treasury Received Credits API (v1)

- [[source-stripe-api-treasury-received-credits]] — November 2026 Treasury Received Credits API
- [[source-stripe-api-treasury-received-credits-object]] — November 2026 Treasury ReceivedCredit Object
- [[source-stripe-api-treasury-received-credits-test-mode-create]] — November 2026 Test-Mode Create a Treasury ReceivedCredit API

#### Treasury Received Debits API (v1)

- [[source-stripe-api-treasury-received-debits]] — November 2026 Treasury Received Debits API
- [[source-stripe-api-treasury-received-debits-object]] — November 2026 Treasury ReceivedDebit Object
- [[source-stripe-api-treasury-received-debits-test-mode-create]] — November 2026 Test-Mode Create a Treasury ReceivedDebit API

#### Treasury Transaction Entries API (v1)

- [[source-stripe-api-treasury-transaction-entries]] — November 2026 Treasury Transaction Entries API
- [[source-stripe-api-treasury-transaction-entries-list]] — November 2026 List Treasury TransactionEntries API
- [[source-stripe-api-treasury-transaction-entries-object]] — November 2026 Treasury TransactionEntry Object

#### Treasury Transactions API (v1)

- [[source-stripe-api-treasury-transactions]] — November 2026 Treasury Transactions API
- [[source-stripe-api-treasury-transactions-list]] — November 2026 List Treasury Transactions API
- [[source-stripe-api-treasury-transactions-object]] — November 2026 Treasury Transaction Object

### Stripe documentation S17

#### Core Account Links API (v2)

- [[source-stripe-api-v2-core-account-links-create]] — Create an Accounts v2 Account Link API · December 29, 2026 · [[source-stripe-api-v2-core-account-links-create#December 29, 2026 · Onboard your connected account|Onboard your connected account]]

#### Core Account Tokens API (v2)

- [[source-stripe-api-v2-core-account-tokens-create]] — Stripe Accounts v2 Account Token creation reference covering live and sandbox keys and the conflicting live-mode example.
- [[source-stripe-api-v2-core-account-tokens-object]] — November 2026 Accounts v2 Account Token Object

#### Core Accounts API (v2)

- [[source-stripe-api-v2-core-accounts]] — Accounts v2 API · December 29, 2026 · [[source-stripe-api-v2-core-accounts#December 29, 2026 · Connect and the Accounts v2 API|Connect and the Accounts v2 API]] · [[source-stripe-api-v2-core-accounts#December 29, 2026 · Compare SaaS platform configurations for Accounts v1 and Accounts v2|Compare SaaS platform configurations for Accounts v1 and Accounts v2]]
- [[source-stripe-api-v2-core-accounts-close]] — November 2026 Close an Accounts v2 Account API
- [[source-stripe-api-v2-core-accounts-create]] — December 2026 Accounts v2 Create API reference for configuration restrictions and platform provisioning authority errors.
- [[source-stripe-api-v2-core-accounts-event-types]] — Accounts v2 thin event reference for distinguishing platform or app connection changes from Account creation and closure and choosing what to fetch during processing.
- [[source-stripe-api-v2-core-accounts-list]] — Accounts v2 List accounts reference covering configuration and closure filters and the KYC Read restricted key exclusion
- [[source-stripe-api-v2-core-accounts-object]] — Accounts v2 Account object reference for interpreting nullable `rejection` when checking whether the platform rejected an Account.
- [[source-stripe-api-v2-core-accounts-retrieve]] — Stripe Accounts v2 Retrieve an account REST reference covering response field selection and connected-account KYC read errors.
- [[source-stripe-api-v2-core-accounts-update]] — Accounts v2 Update REST reference for distinguishing unsupported Account updates from configuration, field and platform provisioning restrictions.

#### Core Event Destinations API (v2)

- [[source-stripe-api-v2-core-event-destinations]] — November 2026 Core Event Destinations API
- [[source-stripe-api-v2-core-event-destinations-create]] — Stripe API v2 Create an Event Destination reference covering initial delivery status, subscription scope and webhook signing-secret access at creation.
- [[source-stripe-api-v2-core-event-destinations-event-types]] — November 2026 Core Event Destination Thin Event Types
- [[source-stripe-api-v2-core-event-destinations-list]] — November 2026 List Core Event Destinations API
- [[source-stripe-api-v2-core-event-destinations-object]] — November 2026 Core Event Destination Object
- [[source-stripe-api-v2-core-event-destinations-update]] — November 2026 Update a Core Event Destination API

#### Core Events API (v2)

- [[source-stripe-api-v2-core-events]] — November 2026 Core Events API v2
- [[source-stripe-api-v2-core-events-event-types]] — December 2026 Stripe public thin event catalog for v1 and v2 resources, with trigger conditions and required retrieval during processing.
- [[source-stripe-api-v2-core-events-list]] — November 2026 Stripe API v2 List Events
- [[source-stripe-api-v2-core-events-object]] — November 2026 Stripe API v2 Event Object
- [[source-stripe-api-v2-core-events-ping]] — November 2026 Ping a Stripe Event Destination
- [[source-stripe-api-v2-core-events-retrieve]] — November 2026 Stripe API v2 Retrieve an Event

#### Core Person Tokens API (v2)

- [[source-stripe-api-v2-core-person-tokens-create]] — Accounts v2 REST reference for creating a single-use Person Token and choosing a key in live mode or a sandbox.
- [[source-stripe-api-v2-core-person-tokens-object]] — November 2026 Account v2 Person Token Object

#### Core Account Persons API (v2)

- [[source-stripe-api-v2-core-persons-create]] — November 2026 Create a Person on an Accounts v2 Account
- [[source-stripe-api-v2-core-persons-delete]] — November 2026 Delete an Accounts v2 Person
- [[source-stripe-api-v2-core-persons-list]] — Stripe Accounts v2 List persons REST reference for account-scoped pagination and KYC read access errors.
- [[source-stripe-api-v2-core-persons-object]] — November 2026 Accounts v2 Person Object
- [[source-stripe-api-v2-core-persons-update]] — November 2026 Update an Accounts v2 Person

#### Money Management Financial Addresses API (v2)

- [[source-stripe-api-v2-money-management-financial-addresses]] — November 2026 Stripe Money Management v2 Financial Addresses
- [[source-stripe-api-v2-money-management-financial-addresses-credit]] — November 2026 Stripe Money Management v2 Financial Address Credit Simulation

#### Money Management Inbound Transfers API (v2)

- [[source-stripe-api-v2-money-management-inbound-transfers]] — November 2026 Stripe Money Management v2 Inbound Transfers
- [[source-stripe-api-v2-money-management-inbound-transfers-create]] — December 2026 Stripe Money Management v2 Create reference for pulling funds from a verified bank account, checking scheme-dependent mandates and attaching optional structured metadata.
- [[source-stripe-api-v2-money-management-inbound-transfers-list]] — November 2026 List Stripe Money Management v2 Inbound Transfers
- [[source-stripe-api-v2-money-management-inbound-transfers-object]] — Stripe Money Management v2 Inbound Transfer object reference for reading nullable `metadata` and determining current status from `transfer_history`.

#### Money Management Outbound Payments API (v2)

- [[source-stripe-api-v2-money-management-outbound-payments-cancel]] — November 2026 Cancel a Stripe Money Management v2 Outbound Payment
- [[source-stripe-api-v2-money-management-outbound-payments-create]] — Stripe Money Management v2 Outbound Payment Create reference covering account sending limits and when the requester must confirm in the Dashboard.
- [[source-stripe-api-v2-money-management-outbound-payments-list]] — November 2026 List Stripe Money Management v2 Outbound Payments
- [[source-stripe-api-v2-money-management-outbound-payments-object]] — November 2026 Stripe Money Management v2 Outbound Payment Object

#### Money Management Received Credits API (v2)

- [[source-stripe-api-v2-money-management-received-credits-list]] — Stripe Money Management v2 List Received Credits API reference covering creation-time filtering, pagination and the `2026-12-16.endive` ACH response example.
- [[source-stripe-api-v2-money-management-received-credits-object]] — Stripe Money Management v2 Received Credit object reference for interpreting credited amounts, ACH origin fields and balance availability after success.

#### API versioning and migration

- [[source-stripe-api-versioning]] — Stripe API Versioning by Client · December 29, 2026 · [[source-stripe-api-versioning#December 29, 2026 · Set a Stripe API version|Set a Stripe API version]] · [[source-stripe-api-versioning#December 29, 2026 · Upgrade your integration|Upgrade your integration]]

#### Webhook Endpoints API (v1)

- [[source-stripe-api-webhook-endpoints-create]] — November 2026 Create a Stripe v1 Webhook Endpoint
- [[source-stripe-api-webhook-endpoints-delete]] — November 2026 Delete a Stripe v1 Webhook Endpoint
- [[source-stripe-api-webhook-endpoints-object]] — November 2026 Stripe v1 Webhook Endpoint Object
- [[source-stripe-api-webhook-endpoints-update]] — November 2026 Update a Stripe v1 Webhook Endpoint

#### Stripe Assistant

- [[source-stripe-assistant]] — November 2026 Stripe Dashboard Assistant

#### Stripe Atlas

- [[source-stripe-atlas]] — December 2026 Stripe Atlas overview of Delaware company formation, application submission, pre-EIN banking and payments, and partner perks.
- [[source-stripe-atlas-83b-election]] — November 2026 Stripe Atlas Section 83(b) Elections
- [[source-stripe-atlas-83b-elections-non-us-founders]] — November 2026 Stripe Atlas Section 83(b) for Non-US Founders
- [[source-stripe-atlas-accept-payments]] — Stripe Atlas guide to activating payments after Delaware incorporation, pre-EIN payment methods and payouts, and EIN retrieval times.
- [[source-stripe-atlas-add-cofounder-after-incorporation]] — December 2026 Stripe Atlas guide to adding a cofounder after incorporation, choosing vesting terms and filing a Section 83(b) election.
- [[source-stripe-atlas-agents]] — November 2026 Prepare a Stripe Atlas Application with an Agent or CLI
- [[source-stripe-atlas-business-taxes]] — Stripe Atlas business taxes guide covering Delaware annual deadlines, late charges and entity-specific file number lookup.
- [[source-stripe-atlas-company-types]] — November 2026 Stripe Atlas Company Types
- [[source-stripe-atlas-equity-terms]] — Stripe Atlas C corporation guide to choosing each founder’s vesting period, cliff and start date or opting out of vesting.
- [[source-stripe-atlas-fundraise-with-safes]] — Fundraise with SAFEs in Stripe Atlas · December 29, 2026 · [[source-stripe-atlas-fundraise-with-safes#December 29, 2026 · Fundraise with SAFEs|Fundraise with SAFEs]]
- [[source-stripe-atlas-incorporation-documents]] — Stripe Atlas incorporation documents guide for Delaware C corporations and LLCs, including Dashboard limits and external amendments.
- [[source-stripe-atlas-indian-founder-guide]] — November 2026 Stripe Atlas Guide for Indian Resident Founders
- [[source-stripe-atlas-payments-business-bank]] — November 2026 Stripe Atlas Business Bank Accounts
- [[source-stripe-atlas-signup]] — December 2026 Stripe Atlas incorporation guide covering prior inventions, pre-EIN payments and conditional EIN timing.
- [[source-stripe-atlas-singapore-founder-guide]] — November 2026 Stripe Atlas Guide to Incorporating a US Company from Singapore

### Stripe documentation S18

#### Automated testing

- [[source-stripe-automated-testing]] — December 2026 guide to mocking Stripe payment errors in CI and checking API responses in a sandbox.
- [[source-stripe-automated-testing-webhooks]] — Stripe Test Webhook Endpoints Guide

#### Bank reconciliation

- [[source-stripe-bank-reconciliation]] — December 2026 Dashboard guide to matching payouts with bank deposits for direct US-based Stripe accounts on automated payout schedules.

#### Batch Jobs API

- [[source-stripe-batch-api]] — Stripe Batch Jobs overview covering endpoint-specific line limits, asynchronous file processing and result retrieval.
- [[source-stripe-batch-api-best-practices]] — Stripe Batch Jobs best practices for endpoint-specific file limits, validation, subscription migration and per-request failures.
- [[source-stripe-batch-api-create]] — December 2026 Stripe API v2 batch execution guide covering required validation choice, endpoint limits, thin events and partial results.

#### Billing Automations

- [[source-stripe-billing-automations]] — Stripe Billing Automations

#### Billing Contracts

- [[source-stripe-billing-contracts]] — Stripe Billing Contracts `2026-12-16.preview` guide to negotiated billing, activation, scheduled fees, collection and cancellation.
- [[source-stripe-billing-contracts-automatic-collection]] — Stripe Billing Contracts `2026-12-16.preview` guide to automatic charges, collection method changes and invoice recovery.

#### Billing customers and balances

- [[source-stripe-billing-customer]] — Stripe Billing Customers guide, December 29, 2026 — default currency lock, multi-currency billing and the active subscription currency limit.

#### Stripe and Metronome

- [[source-stripe-billing-how-metronome-works-with-stripe]] — December 2026 Stripe guide to choosing a Metronome billing pattern and linking usage invoices to Stripe payments.

#### Multi-entity Billing

- [[source-stripe-billing-multi-entity-business]] — Stripe Billing for a Multi-Entity Business

#### Billing Retention

- [[source-stripe-billing-retention-migrate-from-managed-operations]] — Stripe Billing Retention Migration from Managed Operations
- [[source-stripe-billing-retention-performance]] — Stripe Billing Retention Performance
- [[source-stripe-billing-retention-rules]] — December 2026 Stripe Billing Dashboard guide to customer portal cancellation rules, pause offers and per-subscription discount limits.

#### Billing Revenue Recovery

- [[source-stripe-billing-revenue-recovery-customer-emails]] — December 2026 Stripe Billing guide to recovery email settings, collection methods and sandbox payment confirmation testing.
- [[source-stripe-billing-revenue-recovery-recovery-analytics]] — Stripe Billing Revenue Recovery Analytics
- [[source-stripe-billing-revenue-recovery-smart-retries]] — December 2026 Stripe Billing guide to subscription and invoice retries, unsupported payment methods and local retry limits.
- [[source-stripe-billing-revenue-recovery-smart-retries-signal]] — Stripe Billing Smart Retries Signal
- [[source-stripe-billing-revenue-recovery-smart-retries-pause-on-payment-failure]] — December 2026 guide to payment-failure pauses for eligible flexible-mode subscriptions, invoice-driven resumption and fixed-date cancellation.

#### Billing Scripts

- [[source-stripe-billing-scripts]] — Stripe Billing Scripts Overview
- [[source-stripe-billing-scripts-author-your-own]] — Stripe Billing Scripts authoring guide for typed TypeScript extensions, sandbox review, installation and production approval.
- [[source-stripe-billing-scripts-configure]] — December 2026 Stripe Billing Dashboard guide to installation by script author, configuration roles, activation, reversion and monitoring.
- [[source-stripe-billing-scripts-customer-balance]] — December 2026 Stripe Billing public preview guide to using `billing.customer_balance_application` to control how much customer balance applies to subscription invoices.
- [[source-stripe-billing-scripts-discount-calculation]] — December 2026 Stripe guide to configuring discount calculators during custom coupon creation and testing customer portal cancellation offers on subscriptions without active prebilling.
- [[source-stripe-billing-scripts-item-handling]] — December 2026 Stripe public preview guide to subscription invoice item creation, deferral and grouping.
- [[source-stripe-billing-scripts-prorations]] — December 2026 Stripe Billing guide to customizing account-wide subscription prorations with `billing.prorations`, including the private-preview `prorateItems` method planned for deprecation.
- [[source-stripe-billing-scripts-stripe-authored]] — December 2026 Stripe-authored Billing Scripts guide to Dashboard configuration, invoice item creation and routing, subscription eligibility and version changes.
- [[source-stripe-billing-scripts-stripe-authored-customer-balance]] — Stripe-Authored Customer Balance Scripts for Subscription Invoices
- [[source-stripe-billing-scripts-stripe-authored-discount-calculation]] — December 2026 Stripe guide to creating and testing custom coupons with prebuilt capped, quantity and Price-targeted discount calculators.
- [[source-stripe-billing-scripts-stripe-authored-invoice-item-creation-and-routing]] — Stripe-Authored Invoice Item Creation and Routing Scripts
- [[source-stripe-billing-scripts-stripe-authored-proration]] — Stripe-Authored Proration Scripts

#### Building a subscription integration

- [[source-stripe-billing-subscriptions-build-subscriptions-elements-checkout-sessions]] — Stripe web guide for fixed-price subscriptions using Elements with Checkout Sessions, including tax setup, verified webhooks, billing anchors and customer disclosures.
- [[source-stripe-billing-subscriptions-build-subscriptions-elements-paymentintents]] — Stripe web guide for fixed-price subscriptions with Elements and Payment Intents, covering Subscription creation before payment collection, conditional tax setup and verified webhook handling.
- [[source-stripe-billing-subscriptions-build-subscriptions-android-payment-element]] — Stripe’s December 2026 Android Mobile Payment Element guide for fixed-price subscriptions, first-invoice confirmation and webhook-based access management.

#### Subscription proration and deferral

- [[source-stripe-billing-subscriptions-credit-proration-deferral]] — Stripe — Defer Credit Prorations

#### Subscription lifecycle

- [[source-stripe-billing-subscriptions-manage-fraud]] — Stripe — Reduce Subscription Fraud and Nonpayment Risk
- [[source-stripe-billing-subscriptions-pause-schedules]] — Stripe — Pause and Resume Subscriptions on a Schedule
- [[source-stripe-billing-subscriptions-quantities]] — Stripe Billing guide to grouping subscription items, setting licensed quantities and configuring a meter for the email pricing example.
- [[source-stripe-billing-subscriptions-sales-led-billing]] — December 29, 2026 sales-led B2B billing guide covering Quote negotiation, conversion and private-preview access requirements.
- [[source-stripe-billing-subscriptions-script-coupons]] — Stripe Billing guide to script coupons for subscriptions and invoices, including capped percentages and private-preview review of custom scripts.
- [[source-stripe-billing-subscriptions-service-period-coupons]] — Stripe private-preview guide to subscription service period coupons, their schedules and the Checkout Sessions exclusion.

#### Subscription payment methods

- [[source-stripe-billing-subscriptions-ng-card-hosted-checkout]] — Stripe — Naira Card Subscriptions with Hosted Checkout
- [[source-stripe-billing-subscriptions-payto-hosted-checkout]] — Stripe — PayTo Subscriptions with Hosted Checkout
- [[source-stripe-billing-subscriptions-payto-setup-intents]] — Stripe — PayTo Subscriptions with Setup Intents

#### Usage-based Billing

- [[source-stripe-billing-subscriptions-usage-based-legacy]] — December 2026 Stripe Usage Records guide on migration choices for legacy integrations and SDK upgrades using a pre-Basil API version pin.
- [[source-stripe-billing-subscriptions-usage-based-legacy-migration-guide]] — Stripe migration guide for legacy Usage Records users choosing basic Billing Meters, with Metronome recommendations and pre-Basil API requirements.
- [[source-stripe-billing-subscriptions-usage-based-legacy-pricing-models]] — Stripe’s December 2026 legacy usage-record pricing guide covers migration choices, graduated rates, combined prices and decimal amounts.
- [[source-stripe-billing-subscriptions-usage-based-legacy-recording-usage]] — Stripe’s December 2026 legacy usage-record guide covers subscription-item reporting and migration guidance for users who haven’t adopted Billing Meters.
- [[source-stripe-billing-subscriptions-usage-based-legacy-sdk-upgrade]] — Stripe’s December 2026 guide to pre-Basil `RawRequest` pins for legacy usage records and migration choices.
- [[source-stripe-billing-subscriptions-usage-based-analytics]] — Stripe Meter Usage Analytics public preview guide for updating field names and handling paginated customer usage when upgrading to `2025-09-30.preview`.
- [[source-stripe-billing-subscriptions-usage-based-compare-metronome]] — Stripe — Compare Basic Usage-based Billing and Metronome

#### Stripe and Metronome migration

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-design-your-migration]] — Stripe — Design a Migration to Metronome
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-migrate-existing-customers]] — Stripe — Migrate Existing Customers to Metronome
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-scope-your-migration]] — Stripe guide to scoping a basic usage-based billing migration to Metronome

### Stripe documentation S19

#### Metronome setup and deployment

- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-set-up]] — Stripe — Set Up Metronome for a Usage-Based Billing Migration
- [[source-stripe-billing-subscriptions-usage-based-migrate-to-metronome-test-and-deploy]] — Stripe — Test and Deploy a Migration to Metronome

#### Billing testing and Test Clocks

- [[source-stripe-billing-testing]] — Stripe — Test a Billing Integration
- [[source-stripe-billing-test-subscription-cleanup]] — December 2026 Stripe Billing guide to test clock concurrency, sandbox subscription cleanup and local webhook fixtures with Stripe CLI v1.51.0 or later.
- [[source-stripe-billing-test-clocks-api-advanced-usage]] — December 2026 Stripe sandbox test clock guide covering advance limits, customer attachment and simulation monitoring.

#### Token Billing

- [[source-stripe-billing-token-billing]] — Stripe — Bill for LLM Tokens with Metronome
- [[source-stripe-billing-token-billing-ai-prices]] — Stripe’s December 29, 2026 Metronome token pricing guide covers choosing listed models for a rate card, using `author/model` in API requests and checking cache-write rates.

#### Extensions and plugins

- [[source-stripe-building-extensions]] — Stripe — Deprecated Legacy Connect Extensions
- [[source-stripe-building-plugins]] — Stripe — Deprecated Legacy Plugins

#### Bundled pricing terms

- [[source-stripe-bundled-pricing-terms]] — Stripe — Foundations, Expansion and Scale Bundled Plan Terms

#### Capital platform and direct financing

- [[source-stripe-capital]] — December 2026 Stripe Capital direct financing guide covering when US applicants must choose an amount, how approval precedes payout and what fixed-payment borrowers can pay manually.
- [[source-stripe-capital-api-integration]] — Stripe — Build a Custom Capital Program
- [[source-stripe-capital-connect-integration]] — December 2026 Stripe Capital guide to Connect financing balances, charge-type withholding and manual payout guidance.
- [[source-stripe-capital-embedded-component-integration]] — Stripe — Capital Embedded Components Integration · December 29, 2026 · [[source-stripe-capital-embedded-component-integration#December 29, 2026 · Capital application component|Capital application component]]
- [[source-stripe-capital-getting-started]] — December 2026 Capital setup guide comparing offer email senders and notification options by market and integration, including Canadian embedded and no-code changes.
- [[source-stripe-capital-how-capital-for-platforms-works]] — Stripe — How Capital for Platforms Works
- [[source-stripe-capital-import-non-stripe-data]] — December 2026 Stripe Capital guide to historical and daily non-Stripe transaction imports for US connected accounts.
- [[source-stripe-capital-launch-checklist]] — Stripe — Capital Program Launch Checklist
- [[source-stripe-capital-marketing]] — December 2026 Stripe Capital for platforms marketing guide covering regional approval, no-code offer emails and country-specific disclosures.
- [[source-stripe-capital-mca-marketing-guidelines]] — Stripe — Marketing Capital Merchant Cash Advances
- [[source-stripe-capital-no-code-integration]] — Stripe — Set Up Capital Without Code
- [[source-stripe-capital-promotional-tile]] — Stripe Capital private-preview promotional tile for connected accounts, including refill display during active financing and live approval.
- [[source-stripe-capital-refills]] — Stripe — Capital Refill Financing
- [[source-stripe-capital-regulatory-compliance]] — Stripe — Capital Regulatory Compliance Guidelines
- [[source-stripe-capital-replacements]] — December 2026 Stripe Capital guide to US connected-account offer replacements, webhook handling and original-offer statuses.
- [[source-stripe-capital-reporting]] — Stripe — Capital Metrics and Platform Earnings
- [[source-stripe-capital-servicing]] — Stripe — Capital for Platforms Customer Support
- [[source-stripe-capital-testing]] — December 2026 Stripe Capital sandbox testing guide covering offer delivery, connected account access, simulated disbursement and separate live activation.

#### Stripe API changelog navigation

- [[source-stripe-api-changelog]] — Stripe API Changelog

### Stripe documentation S27

#### changelog

- [[source-stripe-api-v2-reporting-query-runs]] — April 2026 preview Reporting Query Runs API v2

### Stripe documentation S28

#### changelog

- [[source-stripe-api-issuing-settlements-object]] — Stripe Issuing Settlement Mastercard Support

### Stripe documentation S30

#### Checkout guides

- [[source-stripe-checkout-form-quickstart]] — December 2026 Stripe embedded form quickstart for Checkout Sessions, payment method selection and client confirmation

#### Stripe CLI website reference

- [[source-stripe-cli-reference]] — December 2026 Stripe CLI reference for sandbox creation, webhook forwarding and Connect resends, API testing, Stripe pay review, Terminal command removal and telemetry.
- [[source-stripe-cli-login]] — November 2026 Stripe CLI login
- [[source-stripe-cli-projects]] — Stripe Projects developer preview · December 29, 2026 · [[source-stripe-cli-projects#December 29, 2026 · Stripe Projects CLI|Stripe Projects CLI]]
- [[source-stripe-cli-resources-http-commands]] — Stripe CLI website reference for resource and HTTP commands, subscription cancellation prompts and JSON fixture dependencies.
- [[source-stripe-cli-webhooks]] — December 2026 Stripe CLI webhook command reference for snapshot and thin event forwarding, fixture triggers and Connect resends.

#### Climate guides

- [[source-stripe-climate-commitments]] — November 2026 Climate Commitments
- [[source-stripe-climate-orders-carbon-removal-inventory]] — November 2026 Climate Orders carbon removal inventory
- [[source-stripe-climate-orders-how-it-works]] — November 2026 Climate Orders lifecycle
- [[source-stripe-climate-orders-quickstart]] — Stripe Climate Orders quickstart for creating carbon removal orders after invoice payment, paid Checkout Sessions or successful bank top-ups.

#### Connect guides

- [[source-stripe-connect-1099-k]] — Stripe Connect’s December 2026 guide to 2026 Form 1099-K state thresholds, deadlines, filing responsibilities and fees.
- [[source-stripe-connect-1099-misc]] — December 2026 Stripe Connect guide to 1099-MISC state filing deadlines, thresholds, filing responsibility and required IDs for the 2026 tax season.
- [[source-stripe-connect-1099-nec]] — December 2026 Stripe Connect 1099-NEC guide to US state thresholds, filing responsibility, withholding exports, IDs and deadlines.
- [[source-stripe-connect-account-balances]] — November 2026 Connect account balances
- [[source-stripe-connect-account-debits]] — December 2026 Stripe Connect guide to debiting connected account balances, domestic eligibility and directed cross-border corridors.
- [[source-stripe-connect-account-emails-config]] — November 2026 Connect account emails
- [[source-stripe-connect-account-tokens]] — December 2026 Connect verification guide for Account and Person Tokens, French Accounts v1 and v2 requirements, key selection and agreement updates.
- [[source-stripe-connect-accounts-v2-connected-account-configuration]] — Accounts v2 connected account configuration · December 29, 2026 · [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Fee behavior on connected accounts|Fee behavior on connected accounts]] · [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Create and prefill the connected account|Create and prefill the connected account]] · [[source-stripe-connect-accounts-v2-connected-account-configuration#December 29, 2026 · Create connected accounts with Managed Risk|Create connected accounts with Managed Risk]]
- [[source-stripe-connect-accounts-v2-migrate-integration]] — Connect migration guide for staged Accounts v2 adoption, separate snapshot and thin webhook verification, and when platforms must close an Account through v2.
- [[source-stripe-connect-additional-verifications]] — November 2026 Connect additional verification
- [[source-stripe-connect-additional-verifications-identity-document]] — November 2026 Connect identity document verification
- [[source-stripe-connect-api-onboarding]] — Connect API onboarding · December 29, 2026 · [[source-stripe-connect-api-onboarding#December 29, 2026 · Service agreement types|Service agreement types]]
- [[source-stripe-connect-build-full-embedded-integration]] — November 2026 fully embedded Connect integration
- [[source-stripe-connect-calculation-methods]] — November 2026 Connect 1099 calculation and reconciliation
- [[source-stripe-connect-charges]] — Connect charge types · December 29, 2026 · [[source-stripe-connect-charges#December 29, 2026 · Migrate to a supported Connect configuration|Migrate to a supported Connect configuration]] · [[source-stripe-connect-charges#December 29, 2026 · Connect cross-border payouts|Connect cross-border payouts]] · [[source-stripe-connect-charges#December 29, 2026 · Share payment methods across multiple accounts for direct charges|Share payment methods across multiple accounts for direct charges]]

### Stripe documentation S31

#### Connect Dashboard and embedded components

- [[source-stripe-connect-embedded-payments-quickstart]] — Stripe Connect web quickstart for creating an `AccountSession` on the server and rendering Payments for a connected account with Connect.js.
- [[source-stripe-connect-customize-express-dashboard]] — Stripe Connect guide to configuring Express Dashboard features and updating connected-account transaction descriptions for destination charges or separate charges and transfers.
- [[source-stripe-connect-dashboard]] — November 2026 Connect Dashboard status badges and branding
- [[source-stripe-connect-dashboard-change-connected-account-owner]] — Stripe Connect Dashboard guide to determining who can transfer connected account ownership based on Dashboard access, owner availability and Express loss liability.
- [[source-stripe-connect-dashboard-grow-your-connect-business]] — November 2026 Connect Platform Growth Studio
- [[source-stripe-connect-dashboard-managing-individual-accounts]] — Use Stripe’s Connect Dashboard guide to review an individual connected account’s required actions and check regional eligibility before pulling funds through Account Debits.
- [[source-stripe-connect-dashboard-onboarding-insights]] — Use Stripe’s Connect compliance page to inspect funnel and page-level drop-off for hosted or embedded onboarding with platform controls enabled.
- [[source-stripe-connect-dashboard-review-actionable-accounts]] — November 2026 Connect actionable account review
- [[source-stripe-connect-dashboard-viewing-all-accounts]] — November 2026 Connect Dashboard connected account list
- [[source-stripe-connect-embedded-appearance-options]] — Stripe Connect web appearance reference for choosing shared styling variables, supported base font sizes and overlay types while retaining required authentication popups.
- [[source-stripe-connect-embedded-risk]] — November 2026 Connect embedded Managed Risk
- [[source-stripe-connect-embedded-support]] — November 2026 Connect embedded support
- [[source-stripe-connect-express-dashboard]] — Stripe Express Dashboard guide for platforms choosing Accounts v2 Dashboard Account Links or Accounts v1 login links, including required sandbox access routes.
- [[source-stripe-connect-integrate-express-dashboard]] — November 2026 Connect Express Dashboard Login Links

#### Connect verification and onboarding

- [[source-stripe-connect-tax-id-additional-verification]] — November 2026 Connect Tax ID Additional Verification
- [[source-stripe-connect-dashboard-remediation-links]] — November 2026 Connect Dashboard remediation links
- [[source-stripe-connect-embedded-onboarding]] — November 2026 embedded Connect onboarding
- [[source-stripe-connect-handle-verification-updates]] — November 2026 Connect verification updates
- [[source-stripe-connect-handling-api-verification]] — November 2026 Connect API verification handling
- [[source-stripe-connect-hosted-onboarding]] — November 2026 Stripe-hosted Connect onboarding
- [[source-stripe-connect-identity-verification]] — For connected accounts where the platform collects and submits KYC information, choose when to collect requirements and map business fields for Stripe Accounts v2 or v1.
- [[source-stripe-connect-marketplace-tasks-onboard]] — Stripe Connect marketplace onboarding guide for choosing hosted Account Links or embedded Account Sessions and verifying outstanding requirements after exit.
- [[source-stripe-connect-migrate-from-api-onboarding]] — Connect migration guide for platforms replacing API onboarding and requirement updates with Stripe-hosted forms, embedded components or a combination.
- [[source-stripe-connect-networked-onboarding]] — Stripe Connect networked onboarding

#### Connect charges, transfers and payouts

- [[source-stripe-connect-connected-account-reserves]] — December 2026 Stripe Connect guide to connected-account reserves, Dashboard tiers, private-preview API and fixed versus rolling plans.
- [[source-stripe-connect-cost-passthrough]] — November 2026 Connect cost passthrough
- [[source-stripe-connect-cross-border-payouts-to-recipients-compare-global-payouts]] — November 2026 Connect cross-border and Global Payouts comparison
- [[source-stripe-connect-currencies]] — November 2026 Connect multiple currencies
- [[source-stripe-connect-currencies-fx-quotes-api]] — November 2026 Connect FX Quotes
- [[source-stripe-connect-disputes]] — Connect payment disputes · December 29, 2026 · [[source-stripe-connect-disputes#December 29, 2026 · Handle refunds and disputes|Handle refunds and disputes]]
- [[source-stripe-connect-funds-segregation]] — Stripe Connect private-preview guide to segregating separate charges, transferring allocated funds and recovering reversed funds after a lost dispute.
- [[source-stripe-connect-instant-payouts]] — Connect Instant Payouts · December 29, 2026 · [[source-stripe-connect-instant-payouts#December 29, 2026 · Instant Payouts promotion|Instant Payouts promotion]]
- [[source-stripe-connect-invoices]] — November 2026 Connect invoicing
- [[source-stripe-connect-manage-connected-account-payouts]] — Stripe Connect guide to connected-account payout controls, cross-region payout options and failed payout recovery.
- [[source-stripe-connect-marketplace-tasks-accept-payment-destination-charges]] — Use Stripe-hosted Checkout for marketplace destination charges and check when the platform must set `on_behalf_of` for a connected account.
- [[source-stripe-connect-marketplace-tasks-accept-payment-separate-charges-and-transfers]] — December 2026 Stripe Connect marketplace guide to customer payments through Stripe-hosted Checkout, platform-owned charges, separate transfer creation and execution, funds segregation and regional limits.
- [[source-stripe-connect-marketplace-tasks-app-fees]] — November 2026 Marketplace application fees
- [[source-stripe-connect-marketplace-tasks-payout]] — November 2026 Marketplace payouts
- [[source-stripe-connect-marketplace-tasks-refunds-disputes]] — Stripe Connect marketplace guide to indirect-charge refunds, negative balances and dispute reversal timing.
- [[source-stripe-connect-multi-currency-settlement]] — Stripe Connect guide to regional eligibility, settlement currency controls, default currencies and non-primary settlement fees

#### Connect tax reporting

- [[source-stripe-connect-correct-tax-forms]] — December 2026 Stripe Connect guide to filed 1099 corrections, forms accepted with errors and rejection routing.
- [[source-stripe-connect-dashboard-understand-your-connect-business]] — November 2026 Connect Dashboard reporting and metrics
- [[source-stripe-connect-deliver-tax-forms]] — November 2026 Connect tax form delivery
- [[source-stripe-connect-enable-w8-w9-tax-forms]] — Connect W-8 and W-9 dashboard collection · December 29, 2026 · [[source-stripe-connect-enable-w8-w9-tax-forms#December 29, 2026 · W-8 and W-9 tax forms|W-8 and W-9 tax forms]] · [[source-stripe-connect-enable-w8-w9-tax-forms#December 29, 2026 · How connected accounts submit W-8 and W-9 forms|How connected accounts submit W-8 and W-9 forms]]
- [[source-stripe-connect-express-dashboard-taxes]] — Express Dashboard tax form e-delivery · December 29, 2026 · [[source-stripe-connect-express-dashboard-taxes#December 29, 2026 · Express 1099 troubleshooting and FAQ templates for platforms|Express 1099 troubleshooting and FAQ templates for platforms]] · [[source-stripe-connect-express-dashboard-taxes#December 29, 2026 · Express Dashboard 1099 walkthrough for platforms|Express Dashboard 1099 walkthrough for platforms]]
- [[source-stripe-connect-file-tax-forms]] — Connect tax form filing · December 29, 2026 · [[source-stripe-connect-file-tax-forms#December 29, 2026 · File tax forms with states|File tax forms with states]] · [[source-stripe-connect-file-tax-forms#December 29, 2026 · US tax reporting for Connect platforms|US tax reporting for Connect platforms]]
- [[source-stripe-connect-get-started-tax-reporting]] — Connect tax reporting setup · December 29, 2026 · [[source-stripe-connect-get-started-tax-reporting#December 29, 2026 · Configure tax form settings|Configure tax form settings]] · [[source-stripe-connect-get-started-tax-reporting#December 29, 2026 · Test 1099 integrations|Test 1099 integrations]]
- [[source-stripe-connect-identify-forms-missing-information]] — Stripe Connect 1099 remediation guide covering filing status, correction eligibility, state replacements and private-preview W-9 requests for missing or mismatched TINs.
- [[source-stripe-connect-margin-reports]] — December 2026 Stripe Connect margin reports guide for monthly platform, connected-account and transaction profitability analysis.
- [[source-stripe-connect-network-cost-passthrough-platforms]] — Connect network cost passthrough · December 29, 2026 · [[source-stripe-connect-network-cost-passthrough-platforms#December 29, 2026 · Network cost passthrough report|Network cost passthrough report]]

#### Connect platforms and marketplaces

- [[source-stripe-connect-custom-accounts]] — Legacy Stripe Connect Custom accounts guide for checking regional eligibility, choosing `country`, requesting capabilities and collecting verification information before payouts.
- [[source-stripe-connect-design-an-integration]] — Accounts v1 Connect design guide for onboarding, Dashboard access, regional charge restrictions and negative balance responsibility.
- [[source-stripe-connect-express-accounts]] — November 2026 legacy Express connected accounts
- [[source-stripe-connect-how-connect-works]] — November 2026 how Connect works
- [[source-stripe-connect-integrate-billing-connect]] — Billing with Connect · December 29, 2026 · [[source-stripe-connect-integrate-billing-connect#December 29, 2026 · SaaS platform quickstart|SaaS platform quickstart]]
- [[source-stripe-connect-integration-recommendations]] — November 2026 Connect integration recommendations
- [[source-stripe-connect-interactive-platform-guide]] — Use Stripe’s interactive Connect guide to choose a funds flow by business model and check the distinct regional exceptions for destination charges and separate transfers.
- [[source-stripe-connect-marketplace-quickstart]] — December 2026 Connect marketplace quickstart for recipient onboarding, a platform catalog and hosted Checkout destination routing with one-time and subscription fee examples.
- [[source-stripe-connect-merchant-of-record]] — November 2026 Connect merchant of record
- [[source-stripe-connect-migrate-to-stripe]] — November 2026 Connect migration to Stripe
- [[source-stripe-connect-oauth-reference]] — Stripe Connect OAuth reference for platforms requesting `read_write`, exchanging a one-use code, rotating exposed tokens and revoking Standard account access.
- [[source-stripe-connect-oauth-standard-accounts]] — Stripe Standard account OAuth guide for platforms requesting `read_write`, exchanging authorization codes and revoking access with appropriately permissioned keys.

### Stripe documentation S32

#### Connect onboarding and account verification

- [[source-stripe-connect-onboarding-quickstart]] — Connect onboarding quickstart choices · December 29, 2026 · [[source-stripe-connect-onboarding-quickstart#December 29, 2026 · Build a Connect integration|Build a Connect integration]]
- [[source-stripe-connect-required-verification-information]] — Stripe Connect verification lookup for Accounts v1 and v2 explains how to validate a setup and distinguish settlement-reserve holds from payout pauses.
- [[source-stripe-connect-setting-mcc]] — Stripe Connect guide to setting an MCC on an account the platform controls and identifying restricted codes that require contacting Stripe.

#### Connect payment and payout operations

- [[source-stripe-connect-payment-links]] — Stripe Connect Payment Links guide covering charge routing, application fees and Accounts v1 and v2 branding.
- [[source-stripe-connect-payouts-bank-accounts]] — Stripe Connect guide for viewing connected-account payout destinations and managing bank accounts or debit cards directly when the connected account lacks a Stripe-hosted Dashboard.
- [[source-stripe-connect-saas-tasks-accept-payment]] — Accept Direct Payments in Connect SaaS
- [[source-stripe-connect-saas-tasks-app-fees]] — Collect Stripe Connect SaaS application fees per transaction and check eligibility before deferring collection under the gross settlement private preview.
- [[source-stripe-connect-stablecoin-payouts]] — December 2026 Connect private-preview guide for eligible US platforms covering USDC wallet and local bank payouts, account types and destination enablement.
- [[source-stripe-connect-subscriptions]] — December 2026 Stripe Connect subscription guide covering charge models, Accounts v2 and Customers v1 billing, webhooks and disconnection.

#### Connect platform and SaaS configuration

- [[source-stripe-connect-platform-earnings-report]] — Connect platform earnings report
- [[source-stripe-connect-platform-pricing-tools]] — Stripe Connect Dashboard guide for configuring application fees on eligible payments and setting separate Instant Payout pricing rules for each currency under either loss-liability model.
- [[source-stripe-connect-platform-pricing-tools-pricing-groups]] — Stripe Connect pricing groups guide for platforms assigning eligible connected accounts by Dashboard CSV or Accounts v1, including how to preserve override rates before assignment.
- [[source-stripe-connect-platform-pricing-tools-pricing-schemes]] — Use Stripe Connect Dashboard pricing schemes to set ordered application fees and fallback pricing for eligible payments, with account overrides where supported for platforms that pay Stripe fees, excluding Standard Connect destination charges.
- [[source-stripe-connect-platform-pricing-tools-testing]] — Testing Connect platform pricing schemes
- [[source-stripe-connect-risk-management]] — Stripe Connect risk guide for assigning connected-account losses by charge type and checking automatic debiting before expecting external collection.
- [[source-stripe-connect-risk-management-api-managed-risk]] — API-based Managed Risk for Connect
- [[source-stripe-connect-risk-management-best-practices]] — Connect risk management guide covering Accounts v1 and v2 payout schedules, negative-balance debits, rejection notices and permanent account removal.
- [[source-stripe-connect-risk-management-managed-risk]] — Connect Managed Risk
- [[source-stripe-connect-risk-management-settlement-reserves]] — Stripe Connect settlement reserves guide covering restricted-key permissions, active plan lookup and release reconciliation.
- [[source-stripe-connect-saas-platforms-and-marketplaces]] — Use Stripe’s Connect SaaS and marketplace guide to compare payment flows and loss responsibility and check merchant-of-record configuration separately from charge type.
- [[source-stripe-connect-saas-tasks-enable-in-context-selling-on-ai-agents]] — Stripe Connect SaaS guide to US agent selling, connected-account catalog imports and checkout approval hooks

#### Connect platform tax operations

- [[source-stripe-connect-platform-tax-reporting]] — Non-US platform tax reporting for Connect
- [[source-stripe-connect-platform-tax-reporting-collection]] — Stripe Connect non-US private-preview guide to tax data collection, country-specific ID checks and enforcement for connected accounts.
- [[source-stripe-connect-platform-tax-reporting-dashboard]] — Non-US platform tax reporting Dashboard
- [[source-stripe-connect-platform-tax-reporting-delivery]] — Non-US Connect platform tax report delivery
- [[source-stripe-connect-platform-tax-reporting-generate-reports]] — Non-US platform tax report generation
- [[source-stripe-connect-platform-tax-reporting-get-started]] — December 2026 Stripe Connect non-US private-preview guide to importing quarterly seller totals by region and checking DAC-7 seller coverage and property rental exclusions.
- [[source-stripe-connect-platform-tax-reporting-missing-information]] — December 2026 non-US private-preview guide to resolving `Needs attention` forms and checking regional seller information.
- [[source-stripe-connect-platform-tax-reporting-modify]] — Modify Tax Reports (Non-US)
- [[source-stripe-connect-split-tax-forms]] — December 2026 Stripe Connect guide to splitting 1099 forms between payees, handling `Accepted with errors` and reporting a platform payer change.

#### Connect embedded component capabilities

- [[source-stripe-connect-supported-embedded-components-account-management]] — Enable `account_management` in a Stripe Connect Account Session to let connected accounts edit their details through Connect.js. Account Sessions v2 is in private preview.
- [[source-stripe-connect-supported-embedded-components-app-install]] — Stripe Connect App install private preview guide for Account Sessions v1 and v2, app selection and install state callbacks.
- [[source-stripe-connect-supported-embedded-components-app-viewport]] — Stripe Connect App viewport private preview guide for rendering installed apps with Account Sessions v1 or v2.
- [[source-stripe-connect-supported-embedded-components-business-profile-management]] — Stripe Connect private-preview guide for enabling profile creation and editing for connected accounts under platform controls using Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-supported-embedded-components-capital-financing-promotion]] — December 2026 Stripe Connect Capital promotion guide for embedded offers and applications using Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-supported-embedded-components-issuing-cards-list]] — December 2026 Stripe Connect guide to the account-wide Issuing cards list, Account Sessions v1 and private-preview v2, and virtual-card number display.
- [[source-stripe-connect-supported-embedded-components-payment-details]] — Use Stripe Connect Payment details to open a payment overlay and configure connected-account actions through Account Sessions v1 features or private-preview v2 scopes.
- [[source-stripe-connect-supported-embedded-components-payment-method-settings]] — Enable Payment method settings through Account Sessions v1 or private-preview v2 so connected accounts can customize checkout methods within platform controls.
- [[source-stripe-connect-supported-embedded-components-product-tax-code-selector]] — Stripe Connect private-preview product tax code selector guide for Account Sessions v1 and private-preview v2
- [[source-stripe-connect-supported-embedded-components-reporting-chart]] — Stripe Connect Reporting chart guide for enabling volume charts through Account Sessions v1 or private-preview v2 and rendering them with ConnectJS.
- [[source-stripe-connect-supported-embedded-components-tax-threshold-monitoring]] — Stripe Connect private-preview tax threshold monitoring for software platforms using Account Sessions v1 or private-preview v2.
- [[source-stripe-connect-supported-embedded-components-terminal-hardware-shop]] — Stripe Connect embedded Terminal hardware shop guide for reader selection, Account Sessions v1 and private preview v2.

### Stripe documentation S33

#### Connect testing and requirements

- [[source-stripe-connect-testing]] — November 2026 Connect sandbox testing
- [[source-stripe-connect-upcoming-requirements-updates]] — Connect v1 verification requirement programs · December 29, 2026 · [[source-stripe-connect-upcoming-requirements-updates#December 29, 2026 · Upcoming requirements updates|Upcoming requirements updates]]
- [[source-stripe-connect-update-verified-information]] — November 2026 Connect verified information updates

#### Connect top-ups and account events

- [[source-stripe-connect-top-ups]] — November 2026 Connect balance top-ups
- [[source-stripe-connect-top-ups-with-payment-method]] — Stripe Connect guide to funding a merchant balance with an external US bank account `PaymentMethod`
- [[source-stripe-connect-webhooks]] — Connect Webhooks

#### Connect tax administration

- [[source-stripe-connect-w8-w9-tax-forms-manage]] — Stripe Connect Dashboard guide to W-8 and W-9 request status, filtered withdrawal, export eligibility and job tracking.

#### Crypto onramp and identity verification

- [[source-stripe-crypto-onramp-embedded-components-error-codes]] — Stripe crypto onramp API error reference for request corrections, Ledger Live SDK removal and checkout retries
- [[source-stripe-crypto-onramp-fee-subsidization]] — Crypto Onramp Fee Subsidization
- [[source-stripe-crypto-onramp-upgrade-onramp-integration]] — Legacy Crypto Onramp Beta Integration Upgrade

#### Customer Portal, Dashboard and custom objects

- [[source-stripe-custom-objects]] — Stripe Custom Objects Overview
- [[source-stripe-custom-objects-apps-and-workflows]] — Stripe Custom Objects in Apps and Workflows
- [[source-stripe-custom-objects-dashboard]] — Stripe Custom Objects in Dashboard
- [[source-stripe-custom-objects-define]] — Defining Stripe Custom Objects
- [[source-stripe-custom-objects-events]] — Stripe Custom Object Thin Events
- [[source-stripe-custom-objects-get-started]] — Sandbox guide for Stripe accounts with custom objects private-preview access, covering private app upload and record creation through the API or generated Node.js SDK.
- [[source-stripe-custom-objects-how-it-works]] — Stripe Custom Object Architecture and Compatibility
- [[source-stripe-custom-objects-limitations]] — Stripe custom objects private-preview quotas, record management constraints and upload requirements after an app ID change.
- [[source-stripe-custom-objects-records]] — Stripe custom object records guide for direct API requests from `2026-10-28.preview` and the generated Node.js SDK, covering version selection and safe retries of Create, Update and Delete.
- [[source-stripe-custom-objects-search]] — Stripe Custom Object Search v2
- [[source-stripe-custom-objects-use-cases]] — Stripe Custom Object Use and Distribution
- [[source-stripe-custom-objects-versioning]] — Stripe custom object schema versioning and apps plugin `1.25.0` or later for subsequent uploads of versioned custom objects after an app ID change
- [[source-stripe-customer-management]] — December 2026 Stripe Customer Portal guide covering self-service setup, subscription changes and cancellation limits.
- [[source-stripe-customer-management-activate-no-code-customer-portal]] — Stripe no-code customer portal setup, email login matching and the Connect indirect-charge exception
- [[source-stripe-customer-management-configure-portal]] — Stripe Dashboard guide to customer portal subscription changes, cancellation offers, pause durations and billing settings
- [[source-stripe-customer-management-integrate-customer-portal]] — Stripe Customer Portal API integration guide for authenticated redirects, browser binding and subscription webhooks
- [[source-stripe-dashboard-basics]] — Stripe Web Dashboard Basics
- [[source-stripe-dashboard-console]] — Stripe Console public preview guide for eligible accounts — sign in to the Dashboard to query Stripe data and act on results.
- [[source-stripe-dashboard-mobile]] — Stripe Dashboard mobile app guide for choosing between live-mode Dashboard tasks on iOS or Android and dedicated in-person collection with the Terminal app.
- [[source-stripe-dashboard-search]] — Stripe Dashboard search guide for choosing account, customer and recipient filters when combined account search availability affects results.

#### Data Pipeline warehouse and storage delivery

- [[source-stripe-data-access-data-in-warehouse]] — Stripe Data Pipeline overview for choosing a sync model, checking warehouse and cloud storage delivery, and locating sandbox data.
- [[source-stripe-data-access-data-in-warehouse-cloud-storage]] — November 2026 Stripe Data Pipeline Cloud Storage Exports
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-aws-s3-storage]] — November 2026 Stripe Data Pipeline Delivery to Amazon S3
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-azure-blob-storage]] — November 2026 Stripe Data Pipeline Delivery to Azure Blob Storage
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection]] — Stripe Data Pipeline troubleshooting guide for cloud storage connections, Azure authentication checks and missing tables.
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-file-organization]] — December 2026 Stripe Data Pipeline guide to cloud storage directories, dataset SUCCESS files and refresh intervals.
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-google-cloud-storage]] — November 2026 Stripe Data Pipeline Delivery to Google Cloud Storage
- [[source-stripe-data-access-data-in-warehouse-data-warehouses]] — November 2026 Stripe Data Pipeline Cloud Data Warehouses
- [[source-stripe-data-data-pipeline-data-freshness]] — November 2026 Stripe Data Pipeline Delivery Freshness
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres]] — Use the Stripe Data Pipeline public-preview Postgres guide to select eligible tables and check which creates or updates can take up to 10 minutes.
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors]] — Stripe Data Pipeline troubleshooting guide for Supabase connection methods and Postgres sync errors, stale data and backfills.
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure]] — December 2026 Stripe Data Pipeline PostgreSQL setup guide covering provider version requirements, Supabase connection choices and managed schemas.
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema]] — November 2026 Stripe Data Pipeline PostgreSQL Sync Schema
- [[source-stripe-data-export-customizations]] — November 2026 Stripe Data Pipeline Export Customizations
- [[source-stripe-data-import-external-data-connectors-apple-app-store]] — December 2026 Stripe Apple App Store connector guide covering daily financial report imports and Revenue Recognition processing time.
- [[source-stripe-data-import-external-data-connectors-google-play]] — November 2026 Stripe Google Play Store External Data Connector
- [[source-stripe-data-import-external-data-connectors-s3]] — November 2026 Stripe Data Management Inbound Amazon S3 Connector

#### Data APIs and Connect analytics

- [[source-stripe-data-analytics]] — November 2026 Stripe Analytics API
- [[source-stripe-data-analytics-supported-metrics]] — Stripe Analytics API Supported Metrics · December 29, 2026 · [[source-stripe-data-analytics-supported-metrics#December 29, 2026 · Supported metrics|Supported metrics]]
- [[source-stripe-data-api]] — December 2026 Stripe Data API guide to choosing SQL or report runs, checking cached results and handling shared result data limits.
- [[source-stripe-data-api-query-runs]] — Ad-hoc Stripe Data API Query Runs · December 29, 2026 · [[source-stripe-data-api-query-runs#December 29, 2026 · Queries API|Queries API]]
- [[source-stripe-data-api-reports]] — Stripe Reports v2 preview guide for running financial report templates, retrieving results and handling shared result data limits.
- [[source-stripe-data-api-schemas]] — November 2026 Stripe Data API Schema Discovery
- [[source-stripe-data-api-search]] — Stripe `Data Search API` preview guide for finding account-accessible schemas, metrics and reports through the API or MCP.
- [[source-stripe-data-connect-analytical-data]] — November 2026 Stripe Connect Analytical Data Overview
- [[source-stripe-data-connect-analytical-data-financial-summary]] — Stripe Connect financial summary guide for aggregating hourly metrics by month, connected account and currency or filtering the pivot to one account.
- [[source-stripe-data-connect-analytical-data-merchants]] — Query Stripe’s `connect_merchants` table for connected account milestones and status, or segment active connections by configured behavior as a controlling platform.
- [[source-stripe-data-connect-analytical-data-payments]] — November 2026 Stripe Connect Analytical Payments Data

#### Sigma and Dashboard data analysis

- [[source-stripe-data-analyze-with-ai]] — December 2026 guide to read-only Stripe data analysis with AI agents, `Queries API` pricing and the seasonal dashboard removal warning.
- [[source-stripe-data-data-freshness]] — November 2026 Stripe Sigma Data Freshness
- [[source-stripe-data-how-sigma-works]] — November 2026 How Stripe Sigma Works in Dashboard
- [[source-stripe-data-migrate-queries]] — November 2026 Stripe Sigma Query Migration
- [[source-stripe-data-privy-analytical-data]] — November 2026 Stripe Privy Analytical Data
- [[source-stripe-data-query-all-fees-data]] — November 2026 Querying Stripe Itemized Fees Data
- [[source-stripe-data-query-billing-data]] — November 2026 Querying Stripe Billing Data with Sigma
- [[source-stripe-data-query-connect-data]] — November 2026 Querying Stripe Connect Data

### Stripe documentation S34

#### Sigma queries and data schemas

- [[source-stripe-data-query-disputes-and-fraud-data]] — Stripe — Query disputes and fraud data
- [[source-stripe-data-query-issuing-data]] — Stripe — Query card issuing data
- [[source-stripe-data-query-tax-data]] — Stripe — Query tax data
- [[source-stripe-data-query-transactions]] — Stripe transactional reporting guide covering partial capture across `2025-03-31.basil`, automatic payout reconciliation and Connect transfers.
- [[source-stripe-data-schedule-queries]] — Stripe — Schedule Sigma queries
- [[source-stripe-data-sigma-organizations]] — Stripe — Query organization accounts with Sigma
- [[source-stripe-data-write-queries]] — December 2026 Stripe Sigma guide to writing, saving and sharing Dashboard queries, exporting results and using the public-preview `Queries API`.

#### Developer tools and API behavior

- [[source-stripe-directory]] — Stripe Directory

#### Disputes and fraud prevention

- [[source-stripe-disputes-arbitration]] — Stripe dispute arbitration guide for eligible businesses handling Visa and Mastercard deadlines, submitting appeals and simulating outcomes in testing.

#### Events and webhook delivery

- [[source-stripe-event-destinations-eventbridge]] — Stripe Amazon EventBridge guide for partner source association, CloudWatch delivery checks, replay and response limits.
- [[source-stripe-event-destinations-eventgrid]] — Stripe Azure Event Grid setup guide covering partner authorization, topic activation, handler routing and response limits
- [[source-stripe-events-how-events-work]] — Stripe — How events work
- [[source-stripe-events-manage-webhook-endpoints]] — December 2026 Stripe webhook guide to delivery recovery, signature verification, destination permissions, secret rotation and thin-event handlers.
- [[source-stripe-events-set-up-events]] — December 2026 guide to choosing thin or snapshot webhook events, verifying requests, testing with the Stripe CLI and configuring a live Workbench destination.

#### Workflows and Stripe App extensions

- [[source-stripe-extensibility-terminal-for-pos-partners]] — Stripe Terminal for POS and PMS partners
- [[source-stripe-extensions-custom-actions-build-with-remote-function]] — Stripe Workflows guide to building a custom action with signed, self-hosted HTTP endpoints and handling execution retries.
- [[source-stripe-extensions-custom-actions-build-with-script]] — December 2026 guide to building Stripe Workflows custom actions with managed TypeScript scripts, handling retries and checking upload approval.
- [[source-stripe-extensions-custom-actions-how-custom-actions-work]] — Stripe Workflows custom action guide covering `get_form_state` value omission, full field configuration and dynamic output schemas.
- [[source-stripe-extensions-handle-errors]] — Stripe custom workflow actions guide to handling `endpointFetch` exceptions and distinguishing automatic call retries from example return flags.
- [[source-stripe-extensions-how-extensions-work]] — December 2026 Stripe extension guide covering implementation choices, account permissions, activation and script limitations.
- [[source-stripe-extensions-invoke-endpoints]] — Stripe — Invoke endpoints from a script
- [[source-stripe-extensions-manage-extension-lifecycle]] — Stripe — Deprecate and archive extensions
- [[source-stripe-extensions-scripts-build-prorations-extension]] — December 2026 Stripe Billing private preview guide to building, reviewing, installing and activating a `billing.prorations` script.
- [[source-stripe-extensions-scripts-define-config-and-schemas]] — Stripe extension scripts guide covering Dashboard configuration labels, defaults and validation, plus Workflows custom action input and output schemas.

#### Financial Connections

- [[source-stripe-financial-connections]] — Stripe Financial Connections overview for checking business and bank account geography before collecting accounts for ACH or Canadian PAD payments.
- [[source-stripe-financial-connections-ach-direct-debit-payments]] — December 2026 Stripe guide to ACH verification fallback, failed instant verification and Financial Connections data access.
- [[source-stripe-financial-connections-agents-financial-insights]] — Stripe Financial Connections — Financial insights for agents
- [[source-stripe-financial-connections-balances]] — Stripe Financial Connections — Account balances
- [[source-stripe-financial-connections-deployment-checklist]] — Stripe Financial Connections — Web deployment checklist
- [[source-stripe-financial-connections-fundamentals]] — Stripe Financial Connections fundamentals guide covering empty Session results and `automatic` verification for payment integrations when bank linking fails.
- [[source-stripe-financial-connections-inactive-accounts]] — Stripe Financial Connections guide to filtering accounts by estimated deactivation date and prompting customers to relink when `status_details.inactive.action` is `relink_required`.
- [[source-stripe-financial-connections-ownership]] — Stripe Financial Connections Account Ownership
- [[source-stripe-financial-connections-ownership-match]] — Stripe Financial Connections Ownership Match preview guide for requesting server-side match scores after collecting an Account with `ownership` permission.
- [[source-stripe-financial-connections-pre-collected-consent]] — Stripe Financial Connections Pre-Collected Consent
- [[source-stripe-financial-connections-relink]] — Stripe Financial Connections relink guide for choosing a hosted or embedded flow and restoring payment method use after TAN expiry.
- [[source-stripe-financial-connections-relink-api-data-products]] — Stripe Financial Connections Relink for Data Products
- [[source-stripe-financial-connections-relink-api-payments-or-payouts]] — Stripe Financial Connections API guide for relinking one eligible bank account for payments or payouts and deciding when to create new payment methods.
- [[source-stripe-financial-connections-relink-hosted]] — In the Dashboard hosted relink public preview, select eligible Financial Connections accounts and confirm **Request relink** so Stripe emails the customer associated with each selected account a repair link. API session creation is in private preview.
- [[source-stripe-financial-connections-testing]] — Stripe Financial Connections sandbox testing guide for Canadian PAD payments and setup, authentication, tokenized account numbers and relink.
- [[source-stripe-financial-connections-transactions]] — Stripe Financial Connections Transactions
- [[source-stripe-financial-connections-use-cases]] — Financial Connections use-case guide for ACH, Canadian PAD in public preview, Connect payouts and financial data access.

#### Accounts and organizations

- [[source-stripe-get-started-account-add-funds]] — Stripe Add Funds to Your Balance
- [[source-stripe-get-started-account-branding]] — Stripe Account Branding
- [[source-stripe-get-started-account-checklist]] — Stripe account checklist for securing an account before going live and identifying which payment checks Apps-only accounts without payments can skip.
- [[source-stripe-get-started-account-email-domain]] — Stripe Customer Email Domain
- [[source-stripe-get-started-account-linked-external-accounts]] — Stripe Dashboard Linked External Accounts
- [[source-stripe-get-started-account-multiple-accounts]] — Stripe Multiple Separate Accounts
- [[source-stripe-get-started-account-orgs]] — Stripe Organizations Overview
- [[source-stripe-get-started-account-orgs-build]] — Stripe Build an Organization
- [[source-stripe-get-started-account-orgs-setup]] — Stripe Supported Organization Setups
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods]] — Stripe Organization Customer and Payment Method Sharing
- [[source-stripe-get-started-account-orgs-sharing-customers-payment-methods-how-sharing-works]] — Stripe Organization Sharing Behavior
- [[source-stripe-get-started-account-orgs-sso]] — Stripe Organization-Level SSO
- [[source-stripe-get-started-account-orgs-sso-consolidation]] — Stripe Organization SSO Consolidation
- [[source-stripe-get-started-account-orgs-team]] — Stripe Organization Team Access
- [[source-stripe-get-started-account-profile]] — December 2026 Stripe profiles guide for adding an active Customers choose what to pay Payment Link and managing business profile visibility.
- [[source-stripe-get-started-account-set-up]] — Stripe account setup guide for verifying a business before live service use, including Apps-only accounts and optional live-mode CLI verification.
- [[source-stripe-get-started-account-sso]] — Stripe Account Single Sign-On
- [[source-stripe-get-started-account-sso-entra-id]] — Stripe SSO with Microsoft Entra ID lets you manage roles in the Dashboard even when SSO is required. Request private preview access for single logout.
- [[source-stripe-get-started-account-sso-google-workspace]] — Stripe Google Workspace SSO guide for choosing who manages team roles when SSO is **Required** and checking SAML attributes before switching back to Google.

### Stripe documentation S35

#### Account access and onboarding

- [[source-stripe-get-started-account-sso-okta]] — Stripe Dashboard SSO with Okta explains how to choose who manages roles under **Required** SSO and when switching back to Okta risks lockout.
- [[source-stripe-get-started-account-sso-onelogin]] — Stripe’s OneLogin SAML guide explains how to choose who manages Dashboard roles when SSO is Required and avoid lockouts when switching back to OneLogin.
- [[source-stripe-get-started-account-sso-other]] — Stripe SAML 2.0 SSO guide for choosing Dashboard or IdP role assignment under Required login and checking role claims before switching back to the IdP.
- [[source-stripe-get-started-account-sso-scim]] — Stripe SCIM Provisioning
- [[source-stripe-get-started-account-sso-troubleshooting]] — Troubleshoot Stripe SSO
- [[source-stripe-get-started-account-statement-descriptors]] — December 2026 Stripe statement descriptor guide covering Latin card suffix validation, truncation and post-payment verification.
- [[source-stripe-get-started-account-teams]] — Stripe account team guide for inviting members, editing roles after acceptance and reviewing security events in the Dashboard or through the `Activity Logs API`.
- [[source-stripe-get-started-account-teams-custom-roles]] — Stripe custom roles private preview guide for choosing supported permissions and determining who can create roles and where they can be assigned.
- [[source-stripe-get-started-account-teams-roles]] — Stripe account user roles guide for checking combined permissions, Connect payout destinations, identity data visibility and Terminal mobile app access before assigning roles.
- [[source-stripe-get-started-api-request]] — Stripe First API Request and Key Scope
- [[source-stripe-get-started-checklist-website]] — Stripe Business Website Checklist

#### Payment credential migration

- [[source-stripe-get-started-data-migrations-export-file-formats]] — Stripe Migration Export File Formats
- [[source-stripe-get-started-data-migrations-map-payment-data]] — Stripe Payment Data Migration Mapping
- [[source-stripe-get-started-data-migrations-overview]] — Stripe Payment Data Migration Planning
- [[source-stripe-get-started-data-migrations-pan-export]] — Stripe Payment Data Export
- [[source-stripe-get-started-data-migrations-pan-import]] — Stripe PAN Data Import
- [[source-stripe-get-started-data-migrations-payment-method-imports]] — December 2026 payment method import guide covering card and bank debit requirements, Bacs migration lead time and signed deed scheduling.
- [[source-stripe-get-started-data-migrations-supplementary-data]] — Stripe supplementary migration data guide covering PCI encryption, SFTP access and how to confirm an upload.

#### Terminal setup guides

- [[source-stripe-get-started-use-cases-in-person-payments]] — December 2026 direct-retail guide to S700/S710 server-driven payments, ready-made preview options and live reader registration.

#### Stripe Invoicing guides

- [[source-stripe-get-started-use-cases-invoices]] — Stripe Dashboard Invoicing Use Case
- [[source-stripe-invoicing-ach-direct-debit]] — November 2026 invoicing with ACH Direct Debit
- [[source-stripe-invoicing-apply-payments]] — November 2026 applying payments to a Stripe invoice
- [[source-stripe-invoicing-australia-invoicing]] — November 2026 Stripe invoicing in Australia
- [[source-stripe-invoicing-automatic-collection]] — Stripe Invoicing guide to configuring one-off invoice recovery and checking the scheduled time of an automatic retry.
- [[source-stripe-invoicing-bank-transfer]] — December 2026 Stripe invoice bank transfer guide covering setup, misapplied payment correction and the Connect partial-payment restriction.
- [[source-stripe-invoicing-customize]] — Stripe invoice customization guide covering Dashboard PDF templates and when finalization fixes the business name on an invoice.
- [[source-stripe-invoicing-dashboard]] — Stripe Dashboard invoicing guide — send a receipt for proof of payment and direct customers to the hosted invoice page for the remaining balance.
- [[source-stripe-invoicing-dashboard-credit-notes]] — Use the Stripe Dashboard to reduce a finalized open or paid invoice and choose how to allocate a paid-invoice credit note.
- [[source-stripe-invoicing-dashboard-manage-invoices]] — November 2026 managing Stripe invoices in Dashboard
- [[source-stripe-invoicing-e-invoicing]] — November 2026 Stripe electronic invoicing
- [[source-stripe-invoicing-group-line-items]] — Use Stripe Dashboard Invoice Templates to group lines on new or draft invoices or on future invoices from a subscription during the CEL preview.
- [[source-stripe-invoicing-hosted-invoice-page]] — Stripe Hosted Invoice Page guide on sharing payment links and updating the invoice business name before finalization.
- [[source-stripe-invoicing-hosted-invoice-page-scheduled-payments]] — November 2026 Hosted Invoice Page scheduled payments
- [[source-stripe-invoicing-integration]] — December 2026 Stripe Invoicing API guide for manual invoices, due-date options, Elements payments and fulfillment webhooks.
- [[source-stripe-invoicing-integration-automatic-advancement-collection]] — November 2026 automatic invoice advancement
- [[source-stripe-invoicing-integration-programmatic-credit-notes]] — Use Stripe’s Invoicing API to credit finalized invoices and allocate paid-invoice credits against `post_payment_amount`.
- [[source-stripe-invoicing-integration-workflow-transitions]] — Stripe invoice workflow guide covering when to finalize a draft and how to check the expanded PaymentIntent for asynchronous payments.
- [[source-stripe-invoicing-line-item-grouping]] — Stripe Invoice Summary Items
- [[source-stripe-invoicing-multi-currency-customers]] — Stripe Invoicing API guide to setting `currency` when billing an existing customer in a currency different from their default.
- [[source-stripe-invoicing-no-code-guide]] — Stripe No-Code Invoicing
- [[source-stripe-invoicing-overview]] — Stripe Invoicing lifecycle guide to reopening a paid invoice by unapplying payments and distinguishing paid status from a successful payment.
- [[source-stripe-invoicing-partial-payments]] — Stripe Invoicing guide to attaching a separate PaymentIntent for partial payment and using a credit note to reduce the remaining balance after payment.
- [[source-stripe-invoicing-payment-methods]] — December 2026 Stripe Invoicing guide to payment method eligibility, bank transfer defaults and collection restrictions.
- [[source-stripe-invoicing-send-email]] — Stripe Invoicing guide to sending one-off API email reminders only for invoices with `collection_method=send_invoice`.

#### Global Payouts guides

- [[source-stripe-global-payouts]] — December 2026 Stripe Global Payouts guide to Treasury setup, destination coverage, sender access and the Connect option for unsupported regions.
- [[source-stripe-global-payouts-manage-payouts]] — December 2026 Stripe Global Payouts guide to monitoring attempts, risk review, transaction reporting, cancellation and reversal eligibility.
- [[source-stripe-global-payouts-payout-methods]] — December 2026 Stripe Global Payouts guide to US and UK sender capabilities, expected arrival and sending and receiving limits.
- [[source-stripe-global-payouts-recipient-countries]] — December 2026 Stripe Global Payouts recipient country and currency lookup for US and UK senders, including conflicting preview markers for Bangladesh BDT and Brazil BRL Pix and the US-sender-only Pix restriction.
- [[source-stripe-global-payouts-recipient-creation]] — December 2026 Stripe Global Payouts guide to recipient onboarding, live API key permissions and payout capability checks.
- [[source-stripe-global-payouts-recipient-requirements]] — December 2026 Stripe Global Payouts recipient onboarding matrix by sender and recipient country, business type, currency and payout method, with a private-preview discrepancy for Bangladesh BDT and Brazil BRL Pix.
- [[source-stripe-global-payouts-send-money]] — December 2026 Stripe Global Payouts sending guide covering domestic US RTP, UK Confirmation of Payee, private-preview European Verification of Payee and scheduled payouts.
- [[source-stripe-global-payouts-send-money-link]] — November 2026 Stripe Global Payouts to Link
- [[source-stripe-global-payouts-send-money-paper-checks]] — December 2026 private preview guide for sending USD paper checks through `PayoutIntent` or `OutboundPayment` after both accounts’ paper check capabilities become `active`.
- [[source-stripe-global-payouts-send-money-stablecoins]] — December 2026 Stripe Global Payouts guide to public preview wallet payouts, `2026-12-16.preview` API monitoring and private preview stablecoin-funded bank payouts.
- [[source-stripe-global-payouts-supplemental-pricing-information]] — Use Stripe’s December 2026 Global Payouts guide to check cross-border fees by destination and rail, including Canada EFT at 0.50 CAD.
- [[source-stripe-global-payouts-tax-reporting]] — November 2026 US tax reporting for Global Payouts
- [[source-stripe-global-payouts-testing]] — Use Stripe’s December 2026 Global Payouts sandbox guide to test recipient verification and payout outcomes after enabling payouts and funding the sandbox financial account.

#### Stripe monitoring and operations

- [[source-stripe-health-alerts]] — Stripe health alerts guide for checking Advanced Link SMS delivery declines and testing alerts in Workbench without email.

#### Stripe Identity guides

- [[source-stripe-identity]] — November 2026 Stripe Identity
- [[source-stripe-identity-access-verification-results]] — Stripe Identity guide to choosing restricted key permissions for client image display or direct server downloads and accessing sensitive verification results.
- [[source-stripe-identity-before-going-live]] — November 2026 Stripe Identity production checklist
- [[source-stripe-identity-explaining-identity]] — November 2026 explaining Stripe Identity to customers
- [[source-stripe-identity-handle-verification-outcomes]] — November 2026 Stripe Identity verification outcomes
- [[source-stripe-identity-insights]] — November 2026 Stripe Identity insights
- [[source-stripe-identity-review-tools]] — November 2026 Stripe Identity review tools
- [[source-stripe-identity-use-cases]] — Stripe Identity eligibility guide for checking business location, intended use, industry restrictions and whom a business may verify.
- [[source-stripe-identity-verification-flows]] — November 2026 Stripe Identity verification flows
- [[source-stripe-identity-verification-sessions]] — Stripe Identity Verification Sessions API guide covering verification outcomes, retries and which webhook to expect when redacting a session in `requires_input`.

#### India payment guides

- [[source-stripe-india-accept-international-payments]] — November 2026 Stripe India international payments
- [[source-stripe-india-network-tokenization]] — November 2026 Stripe India network tokenization
- [[source-stripe-india-recurring-payments]] — November 2026 Stripe India recurring payments

### Stripe documentation S36

#### Invoice taxes

- [[source-stripe-invoicing-taxes]] — December 2026 Stripe Invoicing guide to automatic tax for Accounts v2 and Customers v1, finalization-time rates and filing-currency PDFs.
- [[source-stripe-invoicing-taxes-account-tax-ids]] — Stripe Invoicing guide to setting default account tax IDs and overriding them before invoice finalization.
- [[source-stripe-invoicing-taxes-manual-tax-amounts]] — Stripe Billing guide to setting externally calculated tax amounts on invoice line items before finalization and reading them from `taxes`.
- [[source-stripe-invoicing-taxes-tax-rates]] — Stripe Invoicing guide to assigning manual tax rates on draft invoices and overriding invoice defaults per item.

#### Stripe network infrastructure

- [[source-stripe-ips]] — Stripe domains and network address lists

#### Issuing authorization, authentication and risk

- [[source-stripe-issuing-3d-secure]] — Stripe Issuing cardholder authentication with 3D Secure
- [[source-stripe-issuing-controls-authorization-rules]] — December 2026 Stripe Issuing Dashboard guide to blocking authorizations and using Authorization risk level for calibrated fraud rules.
- [[source-stripe-issuing-controls-contact-info-change-alerts]] — Stripe Issuing — Cardholder phone number change alerts
- [[source-stripe-issuing-controls-fraud-challenges]] — December 2026 Stripe Issuing guide to cardholder verification by eligible GB/US SMS or worldwide private-preview email for Direct Treasury and Stablecoin Issuing cardholders only, followed by a separate purchase retry.
- [[source-stripe-issuing-controls-issuer-app-authentications]] — Stripe Issuing — Issuer-app authentication
- [[source-stripe-issuing-controls-radar]] — December 2026 Radar for Issuing guide on when to block or challenge `highest` fraud-risk authorizations and how to use numerical scores in custom models.
- [[source-stripe-issuing-controls-real-time-authentications]] — December 2026 Stripe Issuing guide to answering synchronous 3DS authentication requests for eligible, supported integrations and identifying the three-second timeout fallback.
- [[source-stripe-issuing-controls-real-time-authorizations]] — December 2026 Stripe Issuing guide to answering synchronous authorization requests and approving lower positive amounts when `pending_request.is_amount_controllable` is true.
- [[source-stripe-issuing-controls-real-time-authorizations-direct-webhook-migration]] — December 2026 Stripe Issuing migration guide for replacing deprecated `/approve` or `/decline` calls with direct `issuing_authorization.request` responses.
- [[source-stripe-issuing-controls-real-time-authorizations-quickstart]] — December 2026 Stripe Issuing quickstart for answering synchronous authorization requests within 2 seconds and testing sandbox forwarding with Stripe CLI v1.51.0 or later.
- [[source-stripe-issuing-controls-spending-controls]] — Stripe Issuing — Spending controls
- [[source-stripe-issuing-controls-token-management]] — Stripe Issuing — Network token management
- [[source-stripe-issuing-manage-fraud]] — Stripe Issuing — Manage fraud with Stripe Issuing controls and tools
- [[source-stripe-issuing-purchases-authorizations]] — December 2026 Stripe Issuing guide to setting partial approval amounts for fuel status checks versus estimated requests and interpreting uncaptured expiry by API version.

#### Issuing funding and settlement

- [[source-stripe-issuing-adding-funds-to-your-card-program]] — Stripe Issuing card program funding options
- [[source-stripe-issuing-credit-manage-account-obligations]] — December 2026 Stripe Issuing Credit guide to connected-account policy creation when the capability becomes active and recording repayments after collection.
- [[source-stripe-issuing-credit-available-credit]] — Stripe Issuing — Available credit and flow of funds
- [[source-stripe-issuing-credit-obligation-adjustments]] — December 2026 Stripe Issuing Credit preview guide for platforms recording connected-account obligation adjustments and combining card and off-card activity in a statement.
- [[source-stripe-issuing-funding-balance]] — December 2026 Stripe fiat Issuing balance guide for tracking available funds with Retrieve Balance and pending top-ups with List Top-ups.
- [[source-stripe-issuing-funding-post-fund]] — December 2026 Stripe Issuing guide for Connect platforms and Direct users paying daily obligations by each `due_at` and restoring `required_reserve_amount` after a reserve draw.
- [[source-stripe-issuing-funding-post-fund-with-dynamic-reserves]] — December 2026 Stripe Issuing guide for Connect and Direct programs on posting collateral, paying daily obligations and withdrawing Dynamic Reserves through `/v1/payouts` with `source_balance=issuing_credit_reserved`.

#### Issuing program setup and integrations

- [[source-stripe-issuing-agents]] — December 2026 Stripe Issuing for agents guide to choosing card-backed checkout credentials, counting approved authorizations and submitting disputes within 110 days of clearing.
- [[source-stripe-issuing-agents-mcp]] — December 2026 Stripe MCP guide to creating Issuing cardholders and cards with eligible accounts and authorized writes, including when to renew OAuth access.
- [[source-stripe-issuing-agents-programmatic-checkout]] — Stripe Issuing programmatic checkout with a Shared Payment Token
- [[source-stripe-issuing-connect]] — Stripe Issuing Connect setup with Accounts v1
- [[source-stripe-issuing-connect-v2]] — December 2026 Stripe Accounts v2 Connect guide for platforms creating an Issuing program on a connected account and checking capability activation.
- [[source-stripe-issuing-connect-funding]] — December 2026 Stripe Connect guide to funding a connected account’s Issuing balance before card use, including regional push instructions and the SEPA maximum.
- [[source-stripe-issuing-connect-inactive-accounts-management]] — December 2026 Stripe guide to connected-account inactivity and reactivating Issuing with renewed acceptance through `settings.card_issuing.tos_acceptance`.
- [[source-stripe-issuing-customer-support]] — Stripe — Customer support for Issuing and Treasury for platforms
- [[source-stripe-issuing-customize-your-program]] — Stripe Issuing — Customize your card program
- [[source-stripe-issuing-elements]] — Stripe Issuing — Using Issuing Elements
- [[source-stripe-issuing-for-your-business]] — December 2026 Stripe Issuing guide for businesses issuing their own cards, covering Standard reseller and fulfillment restrictions and when to record terms acceptance before activation.
- [[source-stripe-issuing-global]] — December 2026 Stripe Issuing guide for choosing local or cross-border programs and checking supported assets and networks for public-preview stablecoin-backed cards.
- [[source-stripe-issuing-how-issuing-works]] — Stripe Issuing — How Issuing works
- [[source-stripe-issuing-integration-guides-b2b-payments]] — Stripe Issuing — B2B payments integration guide
- [[source-stripe-issuing-integration-guides-embedded-finance]] — Stripe Issuing — Embedded Finance integration guide
- [[source-stripe-issuing-integration-guides-fleet]] — Stripe Issuing — Fleet integration guide
- [[source-stripe-issuing-issuing-watchlist]] — Stripe Issuing — Issuing watchlist
- [[source-stripe-issuing-marketing-guidance-europe-uk]] — Stripe Issuing — UK and Europe marketing guidelines
- [[source-stripe-issuing-migration-from-beta]] — Stripe Issuing — Historical beta API migration ending March 1, 2021
- [[source-stripe-issuing-processor-only-integration-guide]] — December 2026 Stripe processor-only Issuing guide to cardholder KYC and when to use `issuing_authorization.created` for outcomes and `issuing_transaction.created` for clearing.
- [[source-stripe-issuing-processor-only-issuing]] — December 2026 processor-only Issuing guide for operators using the synchronous authorization webhook to check external cardholder balances and funding issuer settlement from network clearing data.
- [[source-stripe-issuing-purchases-atm-usage]] — Stripe Issuing — Use cards at automated teller machines (ATMs)

#### Issuing stablecoin cards

- [[source-stripe-issuing-bridge-stablecoin-cards]] — Stripe Issuing stablecoin-backed cards with Bridge
- [[source-stripe-issuing-bridge-stablecoin-cards-contract-security]] — Stripe Issuing stablecoin card contract architecture and security
- [[source-stripe-issuing-bridge-stablecoin-cards-hold-details]] — December 2026 Stripe stablecoin-backed card guide for reading authorization holds with a preview API and reconciling settlement fees, including the 0.00 USD rounding exception.
- [[source-stripe-issuing-bridge-stablecoin-cards-noncustodial-wallets]] — Stripe Issuing non-custodial wallet approvals with Bridge

#### Issuing physical cards and fulfillment

- [[source-stripe-issuing-cards-artwork-templates]] — Stripe Issuing artwork templates and print specifications
- [[source-stripe-issuing-cards-choose-bundle]] — Stripe Issuing standard and custom physical bundles
- [[source-stripe-issuing-cards-physical]] — Stripe Issuing physical cards and launch options
- [[source-stripe-issuing-cards-physical-address-validation]] — Stripe Issuing physical card shipping address validation
- [[source-stripe-issuing-cards-physical-card-bundle-selections]] — Stripe Issuing custom card bundle design selections
- [[source-stripe-issuing-cards-physical-order-custom-bundle]] — Stripe Issuing custom physical bundle ordering
- [[source-stripe-issuing-cards-physical-ship-cards]] — Stripe Issuing physical card shipping and bulk fulfillment
- [[source-stripe-issuing-program-management]] — Stripe Issuing — Program management

#### Issuing cardholders and cards

- [[source-stripe-issuing-cards-create-payment-method]] — Stripe PaymentMethod creation from an Issuing Card
- [[source-stripe-issuing-cards-pin-management]] — December 2026 Stripe Issuing PIN guide — When using a physical card in an offline PIN region after an API PIN change, the cardholder must first complete a successful transaction with the previous PIN to update the chip. Supported ATM changes update both PINs immediately. Sandbox PINs stay `0000`.
- [[source-stripe-issuing-cards-virtual]] — December 2026 Stripe Issuing guide to creating virtual cards in the Dashboard or with `type=virtual` in the Issuing Cards API.
- [[source-stripe-issuing-connect-cardholders-and-cards]] — December 2026 Stripe Connect guide to managing Cardholders and Cards with `Stripe-Account` and providing a valid phone number or email for digital wallets.
- [[source-stripe-issuing-connect-cardholders-controls]] — December 2026 Stripe Issuing and Connect guide to when to wait for `issuing_cardholder.updated` or submit requested Cardholder details.

#### Issuing consumer credit and compliance

- [[source-stripe-issuing-commercial-compliance]] — Stripe US commercial Issuing and Treasury for platforms compliance guidance
- [[source-stripe-issuing-consumer-compliance]] — Stripe Issuing — Consumer Card Issuing marketing, design, and compliance guidelines
- [[source-stripe-issuing-consumer-issuing]] — Stripe Issuing — Consumer Credit Issuing private-preview overview
- [[source-stripe-issuing-consumer-issuing-data-schema]] — Stripe Issuing — Consumer Credit Issuing data schema
- [[source-stripe-issuing-consumer-issuing-email-configuration]] — Stripe Issuing — Consumer Credit Issuing email configuration
- [[source-stripe-issuing-consumer-issuing-how-it-works]] — Stripe Issuing — How Consumer Credit Issuing works
- [[source-stripe-issuing-consumer-issuing-integrate]] — December 2026 Consumer Credit Issuing integration guide for platforms setting up bank-sponsored consumer credit, statement PDF links and one-off or scheduled ACH repayments.
- [[source-stripe-issuing-consumer-issuing-onboarding]] — Stripe Issuing — Handle Consumer Credit Issuing onboarding
- [[source-stripe-issuing-consumer-issuing-spv-onboarding]] — Stripe Issuing — Consumer Credit Issuing Special Purpose Vehicle setup
- [[source-stripe-issuing-consumer-issuing-webhooks]] — Stripe Issuing — Consumer Credit Issuing webhook events
- [[source-stripe-issuing-consumer-prepaid-debit-cards]] — December 2026 Stripe consumer prepaid debit guide for platforms requesting connected-account configurations, checking capability activation before v1 issuance and funding consumer cards.
- [[source-stripe-issuing-credit]] — Stripe Issuing — Issuing Credit private-preview overview
- [[source-stripe-issuing-credit-connect-credit-setup]] — Stripe Issuing — Set up credit for connected accounts
- [[source-stripe-issuing-credit-manage-credit-terms]] — December 2026 Stripe Issuing Credit preview guide for platforms monitoring connected-account `CreditPolicy` creation at capability activation, changing credit terms and deactivating the policy before `funding_credit` revocation.
- [[source-stripe-issuing-credit-report-credit-decisions-and-manage-aans]] — December 2026 Stripe Issuing guide to reporting credit decisions, handling incomplete applications within 30 days and sending Charge Card adverse action notices.
- [[source-stripe-issuing-credit-report-required-regulatory-data-for-credit-decisions]] — Stripe Issuing — Report regulatory data for credit decisions
- [[source-stripe-issuing-credit-test-credit]] — Stripe Issuing — Test an Issuing Credit integration

#### Issuing disputes

- [[source-stripe-issuing-dispute-settlement-details]] — Stripe Issuing — Dispute Settlement Details

### Stripe documentation S37

#### Issuing disputes

- [[source-stripe-issuing-purchases-disputes]] — Stripe Issuing — Dispute captured card transactions
- [[source-stripe-issuing-purchases-disputes-dispute-reasons]] — December 2026 Stripe Issuing dispute guide covering when to select service for digital products and which return evidence to submit for canceled merchandise.
- [[source-stripe-issuing-purchases-disputes-fraud-liability]] — Stripe Issuing — Platform fraud liability debits
- [[source-stripe-issuing-purchases-disputes-how-to-submit]] — December 2026 Stripe Issuing guide to submitting disputes through the Dashboard or API. Contact Stripe Support immediately to request withdrawal. Stripe can withdraw a dispute only within 24 hours of submission to the card network.
- [[source-stripe-issuing-purchases-disputes-provisional-credits]] — Stripe Issuing — UK and EU dispute provisional credits

#### Issuing authorization, authentication and risk

- [[source-stripe-issuing-purchases-transactions]] — Stripe Issuing — Capture, refund and reconcile transactions

#### Issuing funding and settlement

- [[source-stripe-issuing-settlements]] — December 2026 Stripe Issuing guide to direct settlement when the network requires it and the `complete` status that marks transaction reconciliation.

#### Issuing stablecoin cards

- [[source-stripe-issuing-stablecoin-cards]] — Stripe Issuing — Stablecoin-backed card funding and availability
- [[source-stripe-issuing-stablecoin-cards-for-financial-accounts]] — Stripe Issuing — Stablecoin-backed cards for financial accounts
- [[source-stripe-issuing-stablecoin-cards-authorizations]] — Stripe Issuing — Stablecoin card authorizations and webhooks
- [[source-stripe-issuing-stablecoin-cards-funding-strategies]] — Stripe Issuing — Funding strategies for stablecoin-backed cards
- [[source-stripe-issuing-stablecoin-cards-manage]] — Stripe Issuing — Manage a stablecoin-backed card program
- [[source-stripe-issuing-stablecoin-cards-onboarding]] — December 2026 Stripe Issuing guide to choosing Managed or Bespoke stablecoin card onboarding, testing with internal employees and obtaining approval for external launch.
- [[source-stripe-issuing-stablecoin-cards-spending-restrictions]] — Stripe Issuing — Stablecoin card spending restrictions
- [[source-stripe-issuing-stablecoin-cards-testing]] — December 2026 stablecoin-backed card testing guide for linked Stripe and Bridge sandboxes, testnet reconciliation and local webhook forwarding with Stripe CLI v1.51.0 or later.

#### Stripe.js and Checkout client references

- [[source-stripe-js]] — Stripe.js browser reference · December 29, 2026 · [[source-stripe-js#December 29, 2026 · Stripe.js reference|Stripe.js reference]] · [[source-stripe-js#December 29, 2026 · Update Elements Options|Update Elements Options]] · [[source-stripe-js#December 29, 2026 · Confirm a Customer Balance payment|Confirm a Customer Balance payment]]
- [[source-stripe-js-appendix-payment-response]] — Stripe.js PaymentResponse appendix — call `complete(status)` when you have processed the token data to report the result to the browser. The call must occur within 30 seconds.
- [[source-stripe-js-appendix-update-details]] — Stripe.js `UpdateDetails` appendix for responding to `PaymentRequest` shipping address and option changes with `updateWith`, including Apple Pay deferred payment fields.
- [[source-stripe-js-confirmation-tokens]] — Stripe.js Confirmation Tokens
- [[source-stripe-js-confirmation-tokens-create-confirmation-token]] — Stripe.js Create a ConfirmationToken with Elements
- [[source-stripe-js-custom-checkout]] — December 29, 2026 Stripe.js browser reference for Checkout Sessions with composed Elements or an embedded form, including phone collection, confirmation and component events.
- [[source-stripe-js-custom-checkout-confirm]] — December 29, 2026 Stripe.js confirmation reference for when to pass `phoneNumber` and when to let Checkout use the Address Element’s value.
- [[source-stripe-js-custom-checkout-create-payment-element]] — December 29, 2026 Stripe.js Checkout Elements reference for creating a Payment Element, choosing its layout and ordering Checkout Session payment methods.
- [[source-stripe-js-custom-checkout-session-object]] — December 29, 2026 Stripe.js browser Session reference for reading the latest Checkout state with `getSession` or `change` and checking `canConfirm` before confirmation.
- [[source-stripe-js-custom-checkout-update-business-name]] — Stripe.js Update the Checkout Customer's business name

### Stripe documentation S38

#### Stripe.js browser API references

- [[source-stripe-js-elements-object]] — Stripe.js Elements object reference for choosing deferred creation inputs and checking `elements.update()` results or `update-end` for failures starting in `dahlia`.
- [[source-stripe-js-elements-object-create-payment-element]] — December 29, 2026 Stripe.js browser reference for creating a Payment Element and letting Stripe choose its layout with `layout: 'auto'`.
- [[source-stripe-js-payment-intents]] — Stripe.js browser Payment Intents · December 29, 2026 · [[source-stripe-js-payment-intents#December 29, 2026 · Payment Intents|Payment Intents]]

- [[source-stripe-ach-nacha-compliance]] — Nacha Compliance for Online Consumer Purchases

### Stripe documentation S39

#### Stripe.js React and SetupIntent references

- [[source-stripe-js-react-stripe-js]] — Stripe.js — React Stripe.js reference · December 29, 2026 · [[source-stripe-js-react-stripe-js#December 29, 2026 · React Stripe.js reference|React Stripe.js reference]]
- [[source-stripe-js-setup-intents]] — December 29, 2026 Stripe.js SetupIntent reference for browser confirmation, self-collected bank details and microdeposit verification failures.

### Stripe documentation S40

#### Stripe.js and SetupIntents

- [[source-stripe-js-setup-intents-confirm-cashapp-setup]] — Confirm a Cash App Pay setup with Stripe.js
- [[source-stripe-js-setup-intents-confirm-ideal-setup]] — Stripe.js `stripe.confirmIdealSetup` reference for preparing SEPA Direct Debit from iDEAL bank details, including self-collected inputs and authorization redirects.
- [[source-stripe-js-setup-intents-confirm-klarna-setup]] — Confirm a Klarna setup
- [[source-stripe-js-setup-intents-confirm-paypal-setup]] — Stripe.js — Confirm a PayPal setup
- [[source-stripe-js-setup-intents-confirm-payto-setup]] — Confirm a PayTo setup
- [[source-stripe-js-setup-intents-confirm-sepa-debit-setup]] — December 29, 2026 Stripe.js reference for SEPA Debit SetupIntent confirmation with an IBAN Element, self-collected IBAN or existing PaymentMethod.
- [[source-stripe-js-setup-intents-confirm-setup]] — Stripe.js — Confirm a setup
- [[source-stripe-js-setup-intents-confirm-sofort-setup]] — December 29, 2026 Stripe.js reference for confirming a SetupIntent with SOFORT bank details for future SEPA Direct Debit payments, including the nested bank country field and authorization redirects.
- [[source-stripe-js-setup-intents-confirm-twint-setup]] — Stripe.js — Confirm TWINT setup
- [[source-stripe-js-setup-intents-confirm-us-bank-account-setup]] — December 2026 Stripe.js reference for ACH Direct Debit SetupIntent confirmation, PaymentMethod reuse and manually collected bank account details.
- [[source-stripe-js-setup-intents-verify-microdeposits-for-setup]] — December 2026 Stripe.js reference for SetupIntent micro-deposit verification, call conditions, inputs and the `setup_intent.setup_failed` webhook.

#### API keys and permissions

- [[source-stripe-keys]] — December 29, 2026 Stripe API keys guide to client and server credentials, secret key scope, permissions, live-mode setup and access policies.
- [[source-stripe-keys-best-practices]] — Stripe’s December 2026 guide to server-side secret key permissions, exposure response and managed key rotation.
- [[source-stripe-keys-managed-api-keys]] — Stripe’s December 2026 account owner guide to hosting platform managed API keys, additional self-managed keys and revocation.
- [[source-stripe-keys-organization-api-keys]] — December 2026 Stripe guide to choosing organization API key permissions and setting request version and account context.
- [[source-stripe-keys-permissions-reference]] — December 29, 2026 Stripe secret API key permissions reference by request and Accounts v2 configuration, including Connect restrictions.
- [[source-stripe-keys-restricted-api-keys]] — Stripe’s December 2026 guide to creating restricted server-side API keys, reviewing elevated-risk permissions and retiring an unrestricted key after live verification.

#### Developer and platform guides

- [[source-stripe-localization]] — Localization
- [[source-stripe-managed-support]] — December 2026 Managed Support guide for Issuing and Treasury covering public-preview program requirements, service models and onboarding.
- [[source-stripe-mcp]] — December 29, 2026 guide to Stripe’s MCP server for AI agents, OAuth session expiry, API key migration and connected-account access.
- [[source-stripe-metadata-use-cases]] — December 2026 Stripe metadata guide covering Checkout placement and the `2026-12-16.endive` subscription invoice example.
- [[source-stripe-mobile-android-sources]] — Getting started with Sources in the Android SDK (deprecated)
- [[source-stripe-mobile-ios-sources]] — Getting started with Sources in the iOS SDK (deprecated)
- [[source-stripe-money-management]] — Money management
- [[source-stripe-network-sponsor-reporting]] — Network sponsor reporting
- [[source-stripe-payments]] — Payments Overview

#### Payment methods and account balances

- [[source-stripe-masterpass]] — [Deprecated] Masterpass guide
- [[source-stripe-open-banking]] — December 2026 Stripe open banking overview covering PSD2 access roles and EU and UK API documentation for Payments, Issuing and `FinancialAccounts`-based products.
- [[source-stripe-payment-links-post-payment]] — December 29, 2026 Payment Links guide covering post-payment tracking, fulfillment, Workflows alerts for delayed Checkout payment failures, redirects, analytics and refunds.
- [[source-stripe-payments-ach-direct-debit-blocked-bank-accounts]] — Blocked bank accounts
- [[source-stripe-payments-aeon-pay]] — AEON Pay payments
- [[source-stripe-payments-au-pay]] — au PAY payments
- [[source-stripe-payments-bacs-debit-email-customization]] — Bacs Direct Debit email notification requirements
- [[source-stripe-payments-bacs-debit-export-data]] — Export Bacs data from Stripe
- [[source-stripe-payments-bacs-debit-mandate-collection-requirements]] — Requirements for online Bacs Direct Debit mandate collection
- [[source-stripe-payments-bacs-debit-save-bank-details]] — Save Bacs Direct Debit bank details
- [[source-stripe-payments-balances]] — Stripe’s December 29, 2026 guide to balance availability, qualification for default settlement timing and separate first payout scheduling.
- [[source-stripe-payments-blik-recurring-payments]] — December 29, 2026 BLIK recurring payments guide covering Model O mandates, Connect permissions, automatic invoice collection and custom subscription labels.

#### No-code workflows

- [[source-stripe-no-code]] — No-code options for using Stripe
- [[source-stripe-no-code-customer-portal]] — December 29, 2026 Stripe no-code customer portal guide covering setup, subscription permissions, email matching and Connect restrictions.
- [[source-stripe-no-code-get-started]] — December 29, 2026 no-code guide to Payment Link pricing, recurring donations, quote review and conversion, and phone payment options.
- [[source-stripe-no-code-in-person]] — December 29, 2026 guide to no-code in-person payments for merchants operating in supported countries using Stripe Dashboard, the public-preview Terminal app or public-preview standalone mode on compatible Terminal readers.
- [[source-stripe-no-code-invoices]] — Use invoices without code
- [[source-stripe-no-code-payment-links]] — Create Payment Links
- [[source-stripe-no-code-payout]] — December 29, 2026 no-code Connect guide to Dashboard payouts and how transfer method and region affect settlement for refunds, disputes and negative balances.
- [[source-stripe-no-code-quotes]] — December 29, 2026 Stripe Dashboard guide to sending quote PDFs, recording acceptance and choosing an invoice, subscription or subscription schedule.
- [[source-stripe-no-code-subscriptions]] — Create and Manage Subscriptions Without Code

#### Partner Ecosystem

- [[source-stripe-partners]] — Partner Ecosystem
- [[source-stripe-partners-apps]] — Apps partners
- [[source-stripe-partners-payment-methods]] — Payment method partners
- [[source-stripe-partners-platforms]] — SaaS platform partners
- [[source-stripe-partners-services]] — Services partners
- [[source-stripe-partners-training-and-certification]] — Certification and training for partners

#### Authentication

- [[source-stripe-payments-3d-secure]] — 3D Secure authentication
- [[source-stripe-payments-3d-secure-data-only]] — Data Only 3D Secure
- [[source-stripe-payments-3d-secure-japan-exemptions]] — Japan 3DS mandate exemptions
- [[source-stripe-payments-3d-secure-standalone-3d-secure-3ri]] — December 2026 Stripe standalone 3RI guide covering prior authentication tokens, the cumulative amount limit and `succeeded` in both stages of the Visa sandbox test.

#### Checkout and payment integrations

- [[source-stripe-payments-accept-a-payment-intent-first]] — Create a PaymentIntent before collecting payment details
- [[source-stripe-payments-accept-a-payment-variant-66e2b44856]] — Accept a Payment with a Full Embedded Checkout Page
- [[source-stripe-payments-accept-a-payment-variant-4a413a7044]] — December 29, 2026 web guide to accepting payments with Stripe Checkout Sessions and the Payment Element in HTML and JavaScript or React, including endpoint protection and minimum SDK versions.
- [[source-stripe-payments-accept-a-payment-variant-28eac89300]] — Android mobile PaymentSheet guide for server-created PaymentIntents with or without saved payment methods
- [[source-stripe-payments-accept-a-payment-variant-ddefdc6c31]] — December 29, 2026 native iOS mobile PaymentSheet guide for server-created PaymentIntents, optional SwiftUI FlowController confirmation and delayed payment outcomes.
- [[source-stripe-payments-accept-a-payment-variant-bd83b80120]] — December 29, 2026 React Native mobile PaymentSheet guide for server-created PaymentIntents, CustomerSession credentials and optional separate in-app confirmation.
- [[source-stripe-payments-advanced-collect-names]] — Collect customer names with Checkout Elements
- [[source-stripe-payments-advanced-surcharge]] — Collect automatic surcharges with Checkout Sessions and the Payment Element
- [[source-stripe-payments-build-a-two-step-confirmation-legacy]] — Stripe’s December 29, 2026 legacy guide to unsupported two-step web confirmation, order review and the server-side ConfirmationToken alternative for BLIK.
- [[source-stripe-payments-card-element]] — December 29, 2026 deprecated Card Element quickstart for web and mobile PaymentIntent confirmation, Connect configuration and off-session card reuse.
- [[source-stripe-payments-cards-save-and-reuse]] — Save a card and charge it later
- [[source-stripe-payments-checkout-studio]] — Stripe — Checkout studio · December 29, 2026 · [[source-stripe-payments-checkout-studio#December 29, 2026 · Use Checkout studio to track analytics|Use Checkout studio to track analytics]]

#### Payments analytics

- [[source-stripe-payments-analytics]] — Payments analytics
- [[source-stripe-payments-analytics-acceptance]] — December 29, 2026 Dashboard guide to card and local payment method acceptance, processor limits, retry grouping and post-authorization Radar blocks.
- [[source-stripe-payments-analytics-authentication]] — Authentication analytics
- [[source-stripe-payments-analytics-disputes]] — Disputes analytics
- [[source-stripe-payments-analytics-payment-methods]] — Payment methods analytics

### Stripe documentation S41

#### Checkout and subscriptions

- [[source-stripe-payments-checkout-client]] — December 29, 2026 deprecated client-only Checkout guide for one-time card payments and local snapshot webhook testing with Stripe CLI v1.51.0 or later.
- [[source-stripe-payments-checkout-cross-sells]] — Cross-sells in Checkout
- [[source-stripe-payments-checkout-fee-coverage]] — December 29, 2026 private-preview guide to optional fee coverage for one-time US nonprofit donations, including Dashboard setup at Payment Link creation.
- [[source-stripe-payments-checkout-metronome-credit-purchases]] — December 29, 2026 private-preview guide to prepaid Metronome credits through Checkout, optional product mappings and entitlement verification.
- [[source-stripe-payments-checkout-migrating-prices]] — Checkout prices migration guide
- [[source-stripe-payments-checkout-migration]] — December 29, 2026 migration guide for six paths from legacy Stripe Checkout to hosted Checkout Sessions or Payment Links and the alternative for full checkout control.
- [[source-stripe-payments-checkout-multi-page-checkout]] — Build a multi-page checkout
- [[source-stripe-payments-checkout-subscriptions-update-payment-details]] — December 2026 Stripe Checkout guide to choosing payment methods in setup mode and updating Customer or Subscription defaults for future invoices.
- [[source-stripe-payments-checkout-surcharge-automatic-surcharge]] — Collect automatic surcharges with Checkout Sessions
- [[source-stripe-payments-checkout-trial-offers]] — December 2026 private preview guide for free or paid item-level Trial Offers in Stripe-hosted Checkout with flexible billing on `2026-09-30.preview`.

#### Currencies and bank transfers

- [[source-stripe-payments-currencies-settlement-payouts]] — Stripe guide to multi-currency settlement fee timing, bank account requirements and manual payout conversion.
- [[source-stripe-payments-customer-balance-ach-ct-automigration]] — Deprecated automatic migration from ACH Credit Transfers to Bank Transfers
- [[source-stripe-payments-customer-balance-direct-sepa-ct-sources-migration]] — Deprecated direct SEPA Credit Transfer migration to EUR bank transfers
- [[source-stripe-payments-customer-balance-direct-sources-migration]] — Deprecated direct ACH Credit Transfers migration to USD bank transfers
- [[source-stripe-payments-customer-balance-invoicing-migration]] — Migrating from ACH Credit Transfers to USD bank transfers with Invoicing or Billing (deprecated)
- [[source-stripe-payments-customer-balance-invoicing-sepa-ct-migration]] — Migrate from SEPA Credit Transfers to EUR bank transfers with Invoicing or Billing
- [[source-stripe-payments-customer-balance-migrating-from-sepa-credit-transfer]] — Deprecated migration from Sources-based SEPA Credit Transfer to EUR bank transfers
- [[source-stripe-payments-customer-balance-migrating-from-sources]] — Migrating Sources-based ACH Credit Transfers to USD Bank Transfers (deprecated)
- [[source-stripe-payments-customer-balance-sepa-ct-connect-migration]] — Deprecated EUR Bank Transfers migration guide for Standard Connect accounts
- [[source-stripe-payments-customer-balance-standard-connect-migration]] — Deprecated Standard Connect migration from ACH Credit Transfers to USD Bank Transfers

#### Payment methods

- [[source-stripe-payments-d-barai]] — d-Barai payments and early access
- [[source-stripe-payments-giropay]] — giropay payments (deprecated)
- [[source-stripe-payments-gopay]] — Stripe’s December 29, 2026 GoPay guide covers activation approval, Indonesian customer eligibility and private preview access for off-session payments.
- [[source-stripe-payments-link-instant-bank-payments-disputed-payments]] — Disputed Instant Bank Payments
- [[source-stripe-payments-meal-vouchers-fr-meal-vouchers-set-up-restaurant-api]] — Set up a restaurant for French meal vouchers with the Payment Locations API
- [[source-stripe-payments-merpay]] — Merpay payments and early access

#### Authentication and integration guides

- [[source-stripe-payments-electronic-commerce-indicator]] — Electronic Commerce Indicator on Card Payments
- [[source-stripe-payments-elements-build-a-payment-page]] — Build a payment page with multiple Elements
- [[source-stripe-payments-external-payment-methods]] — External payment methods in the Payment Element (deprecated)
- [[source-stripe-payments-flexible-payments]] — Flexible payment scenarios

#### Gift cards

- [[source-stripe-payments-gift-cards]] — December 2026 private-preview guide to US closed-loop gift card redemption, Fiserv ValueLink PIN restrictions, SVS partial authorization and Connect settlement.
- [[source-stripe-payments-gift-cards-decline-codes]] — Stripe private preview reference for gift card provider prerequisites and handling declined charges or operations.
- [[source-stripe-payments-gift-cards-operations]] — Stripe private-preview guide to non-payment gift card operations, provider eligibility, reload recovery and void limits.

#### Machine payments

- [[source-stripe-payments-machine-mpp-collect-customer-information]] — Collect customer information for machine payments
- [[source-stripe-payments-machine-mpp-sessions]] — December 2026 Stripe MPP sessions guide for OUSD escrow on Tempo, per-event billing and whole-cent settlement.

### Stripe documentation S42

#### Mobile payments

- [[source-stripe-payments-mobile-embedded-tap-to-add]] — Tap to Add Your Card for Payment Element
- [[source-stripe-payments-mobile-migrating-to-mobile-payment-element-from-basic-integration]] — Migrate from the Basic Integration to the Payment Sheet
- [[source-stripe-payments-mobile-quickstart]] — December 2026 native iOS and Android PaymentSheet quickstart for server-created PaymentIntents, Android API 23+ setup, delayed payments and optional off-session reuse.
- [[source-stripe-payments-mobile-tap-to-add]] — Tap to Add Your Card for Payment Sheet

#### Payment methods

- [[source-stripe-payments-momo]] — December 2026 Stripe MoMo guide for Vietnam covering US preview eligibility, private-preview off-session payments, mandate revocation and the 365-day refund limit.
- [[source-stripe-payments-mx-bank-transfers]] — Mexico bank transfer payments
- [[source-stripe-payments-payto-use-au-becs-customer-details-to-set-up-payto-agreements]] — Use existing AU BECS customer details to set up PayTo agreements
- [[source-stripe-payments-qris]] — Stripe’s December 2026 QRIS preview guide for Indonesian and US businesses accepting IDR payments from customers in Indonesia.
- [[source-stripe-payments-rakuten-pay]] — Rakuten Pay payments and early access
- [[source-stripe-payments-sofort-replace]] — Remove and replace SOFORT in your integration
- [[source-stripe-payments-sources-credit-transfers]] — Credit transfers through the deprecated Sources API
- [[source-stripe-payments-unionpay]] — December 2026 Stripe UnionPay guide covering Apple Pay eligibility, payment restrictions and EMV configuration on the web and iOS.

#### Payment integrations

- [[source-stripe-payments-payment-methods-migrate-from-legacy-cards-sources]] — December 2026 Stripe legacy card migration guide covering PaymentIntent confirmation, event mapping and private-preview conversion of saved Cards and Sources.

#### Payouts, reporting and integration planning

- [[source-stripe-plan-integration-get-started-reporting-reconciliation]] — Reporting and reconciliation
- [[source-stripe-plan-integration-get-started-server-side-integration]] — Server-side integration

#### Privacy and redaction

- [[source-stripe-privacy-deletion-requests]] — Handling customer deletion requests
- [[source-stripe-privacy-redaction]] — December 2026 public-preview Redaction Jobs guide covering validation retries, Run and Cancel eligibility, and irreversible transaction effects.
- [[source-stripe-privacy-redaction-integration]] — Redaction API integration guide
- [[source-stripe-privacy-redaction-example]] — Stripe sandbox guide to Customer redaction, incomplete PaymentIntent recovery, webhook tracking and overlapping job cancellation.

#### Projects and provisioning

- [[source-stripe-projects-facilitator-countries]] — Projects facilitator countries and indirect tax responsibilities
- [[source-stripe-projects-provider-intake]] — Provider intake for Stripe Projects
- [[source-stripe-projects-templates]] — Create a build template
- [[source-stripe-provisioning]] — Stripe Provisioning API platform guide for `2026-12-16.preview` covering live-only resource creation and linking, connected-account readiness and billing.

#### Products, integration guides and quotes

- [[source-stripe-quotes]] — December 29, 2026 Stripe guide to quote statuses, edit limits, numbering, acceptance outcomes and separate contract creation.
- [[source-stripe-quotes-clone]] — December 29, 2026 Dashboard and API guide to linked quote revisions, automatic cancellation and independent duplication.

#### Radar

- [[source-stripe-radar-account-farming]] — December 2026 Radar Pro preview guide to Dashboard enrollment, account farming risk signals and custom card payment blocking rules.
- [[source-stripe-radar-account-fraud-prevention]] — December 2026 Stripe Radar guide to Connect Dashboard risk reviews, account rejection and reversal, and private-preview Treasury reviews with optional holds.
- [[source-stripe-radar-account-security-events]] — Radar account security event reporting
- [[source-stripe-radar-customer-abuse-prevention]] — December 2026 Stripe Radar guide to signup and login assessments, trial and payment controls, and ongoing customer abuse risk.
- [[source-stripe-radar-customer-account-activity]] — December 2026 Stripe Radar guide to standalone registration and login reporting, web and native device capture, and sandbox verification.
- [[source-stripe-radar-customer-labeling]] — Radar Customer Labeling
- [[source-stripe-radar-customer-risk]] — December 2026 Radar Pro preview guide to Customer risk assessments, Dashboard payment controls, custom rules, Sigma and separately approved webhook updates.
- [[source-stripe-radar-payment-delinquency-exposure]] — December 2026 early-access guide to connected-account payment delinquency exposure, thin webhook retrieval, latest-signal filtering and sandbox testing.
- [[source-stripe-radar-refund-abuse]] — Radar refund abuse prevention

### Stripe documentation S43

#### API operations

- [[source-stripe-rate-limits]] — December 29, 2026 Stripe API rate limits guide covering account creation by version, payouts, claimable sandboxes and HTTP `429` handling.
- [[source-stripe-release-phases]] — Stripe product release phases guide covering access, breaking-change risk and support for private preview, public preview, GA and Frontier.
- [[source-stripe-search]] — API Search query language and limitations

#### Financial reports and analytics

- [[source-stripe-reports-activity-breakdown]] — December 2026 Stripe Dashboard guide to platform account transaction drilldowns and automatic payout trace IDs in Payout reconciliation.
- [[source-stripe-reports-all-fees]] — December 2026 Stripe Fees report guide to tax invoice reconciliation, transaction attribution, organization exports and version 2 report schemas.
- [[source-stripe-reports-api]] — How the Reports API works
- [[source-stripe-reports-balance]] — December 2026 Balance summary guide covering period reconciliation, export limits and Link funding sources in `balance_change_from_activity.itemized.7`.
- [[source-stripe-reports-balance-transaction-types]] — Balance transaction types
- [[source-stripe-reports-marketing-analytics]] — December 29, 2026 private preview guide to Google Ads and Meta Ads attribution, ROAS and optional conversion signals through Checkout Session or Customer creation.
- [[source-stripe-reports-metadata]] — Create custom columns using metadata
- [[source-stripe-reports-multiple-accounts]] — Reports for multiple accounts
- [[source-stripe-reports-options]] — Financial report configuration options
- [[source-stripe-reports-payout-reconciliation]] — December 2026 Stripe payout reconciliation guide covering automatic payout matching, balance transaction timing and Reporting API interval boundaries.
- [[source-stripe-reports-report-types-balance]] — Stripe Balance report reference covering versioned API parameters, CSV schemas, Link funding sources and Stripe Tax refresh timing.
- [[source-stripe-reports-report-types-commerce]] — Commerce report
- [[source-stripe-reports-report-types-connect]] — Stripe — Connect financial report types and CSV reconciliation · December 29, 2026 · [[source-stripe-reports-report-types-connect#December 29, 2026 · Connect report|Connect report]]
- [[source-stripe-reports-report-types-fees]] — Fees report schema and parameters
- [[source-stripe-reports-report-types-financial-accounts]] — Financial account report
- [[source-stripe-reports-report-types-payout-reconciliation]] — Stripe Payout reconciliation report reference for choosing versioned API parameters and matching payouts by balance-impact interval or payout ID.
- [[source-stripe-reports-report-types-tax]] — December 2026 Stripe Tax report reference covering export parameters, CSV schemas, itemized taxability reasons and restricted-key access.
- [[source-stripe-reports-reporting-categories]] — Stripe reporting categories guide covering partial-capture reconciliation before and from API version `2025-03-31.basil` and transfer reversal mappings.
- [[source-stripe-reports-reserves]] — Reserve releases report
- [[source-stripe-reports-select-a-report]] — How to select a financial report
- [[source-stripe-reports-v2-api]] — Deprecated Reports API v2 guide
- [[source-stripe-reports-v2-api-supported-reports]] — Deprecated v2 Reporting API supported reports

#### Revenue Recognition methods and settings

- [[source-stripe-revenue-recognition-activity-logs]] — Review Revenue Recognition activity
- [[source-stripe-revenue-recognition-api]] — Stripe Revenue Recognition API public preview guide for six versioned debit and credit reports, run parameters and CSV retrieval.
- [[source-stripe-revenue-recognition-chart-of-accounts]] — Stripe Revenue Recognition guide to GL mapping rules and the distinction between invoice credits, cash balances and billing credit grants.
- [[source-stripe-revenue-recognition-chart-of-accounts-bulk-account-mappings]] — Stripe Revenue Recognition guide to bulk CSV account mappings and recovery from partial or failed uploads.
- [[source-stripe-revenue-recognition-connect]] — Revenue Recognition for Connect platforms
- [[source-stripe-revenue-recognition-connect-charges-transfers]] — Revenue Recognition for separate charges and transfers
- [[source-stripe-revenue-recognition-connect-destination-charges]] — Revenue Recognition for destination charges
- [[source-stripe-revenue-recognition-connect-direct-charges]] — Revenue Recognition for Connect direct charges
- [[source-stripe-revenue-recognition-data-freshness]] — Revenue Recognition data freshness
- [[source-stripe-revenue-recognition-data-reconciliation]] — Reconcile your balance with Revenue Recognition
- [[source-stripe-revenue-recognition-get-started]] — Getting started with Revenue Recognition
- [[source-stripe-revenue-recognition-invite-accountant]] — Invite your accountant to Revenue Recognition
- [[source-stripe-revenue-recognition-methodology]] — December 29, 2026 Stripe Revenue Recognition methodology guide covering invoice recognition timing, bank transfer underpayments and the distinction between invoice credits, cash balances and billing credit grants.
- [[source-stripe-revenue-recognition-methodology-bank-transfers]] — Revenue Recognition with bank transfers
- [[source-stripe-revenue-recognition-methodology-multi-currency]] — Stripe Revenue Recognition multi-currency methodology guide covering exchange-rate timing, corrected refund journal entries and functional currency translation.
- [[source-stripe-revenue-recognition-methodology-refunds-and-disputes]] — Revenue Recognition with refunds and disputes
- [[source-stripe-revenue-recognition-methodology-subscriptions-and-invoicing]] — Revenue Recognition with subscriptions and invoicing
- [[source-stripe-revenue-recognition-overrides]] — Revenue Recognition transaction overrides
- [[source-stripe-revenue-recognition-performance-obligations-api]] — Revenue Recognition Performance Obligations API
- [[source-stripe-revenue-recognition-revenue-settings]] — Stripe Dashboard guide to Revenue Recognition settings, manual journal entry overrides, functional currency translation and long-term deferred revenue exclusions.
- [[source-stripe-revenue-recognition-revenue-settings-accounting-period-control]] — Revenue Recognition accounting period control
- [[source-stripe-revenue-recognition-revenue-settings-examples]] — Stripe Revenue Recognition settings examples covering recognition timing, recoveries, deferrals, currency conversion, discounts and separate refund reporting.
- [[source-stripe-revenue-recognition-rules]] — Revenue Recognition rules
- [[source-stripe-revenue-recognition-rules-create-a-rule]] — Stripe Dashboard guide to Revenue Recognition rules and the Cash and Exclusion entries for paid transactions.
- [[source-stripe-revenue-recognition-standalone-selling-price]] — December 2026 guide to standalone selling prices for bundles, with corrected warranty duration and invoice receivables in the desktop example.

#### Revenue Recognition data imports

- [[source-stripe-revenue-recognition-data-import]] — December 2026 guide to Stripe Revenue Recognition CSV imports, report verification, connector timing and duplicate exclusions.
- [[source-stripe-revenue-recognition-data-import-apple-app-store]] — December 2026 Apple App Store connector guide to subscription imports, reporting delays, duplicate prevention and subscriber audits.
- [[source-stripe-revenue-recognition-data-import-error-handling]] — Revenue Recognition data import error handling
- [[source-stripe-revenue-recognition-data-import-examples]] — Revenue Recognition data import examples
- [[source-stripe-revenue-recognition-data-import-google-play]] — Connector for Google Play in Revenue Recognition
- [[source-stripe-revenue-recognition-data-import-manage-imported-data]] — Manage imported data in Revenue Recognition

#### Revenue Recognition examples

- [[source-stripe-revenue-recognition-examples]] — Revenue Recognition examples
- [[source-stripe-revenue-recognition-examples-contra]] — Stripe Revenue Recognition contra examples covering customer invoice balance adjustments, refunds, voids, bad debt, recoveries, disputes, losses and cancellations.
- [[source-stripe-revenue-recognition-examples-credit-notes]] — Stripe Revenue Recognition credit note examples covering payment timing, line allocation, void reversals and corrected ending balances.
- [[source-stripe-revenue-recognition-examples-currency]] — Revenue Recognition FX and currency examples
- [[source-stripe-revenue-recognition-examples-exclusion]] — Revenue Recognition exclusion examples
- [[source-stripe-revenue-recognition-examples-other-examples]] — Revenue Recognition examples for external payments, refunds and fees
- [[source-stripe-revenue-recognition-examples-subscriptions]] — Revenue recognition for subscriptions
- [[source-stripe-revenue-recognition-examples-tax]] — Revenue Recognition tax examples

#### Revenue Recognition reports

- [[source-stripe-revenue-recognition-reports]] — December 2026 Revenue Recognition Dashboard guide to report setup, transaction audits and currency filters for CSV exports.
- [[source-stripe-revenue-recognition-reports-accounts-receivable-aging]] — Accounts receivable aging
- [[source-stripe-revenue-recognition-reports-activity-breakdown]] — Revenue Recognition activity breakdown and AR aging drilldown
- [[source-stripe-revenue-recognition-reports-audit-numbers]] — Audit your numbers in Revenue Recognition
- [[source-stripe-revenue-recognition-reports-balance-sheet]] — Revenue Recognition balance sheet
- [[source-stripe-revenue-recognition-reports-debits-and-credits]] — Revenue Recognition debits and credits report
- [[source-stripe-revenue-recognition-reports-income-statement]] — Revenue Recognition income statement
- [[source-stripe-revenue-recognition-reports-period-summary]] — Revenue Recognition period summary
- [[source-stripe-revenue-recognition-reports-sigma-and-sdp]] — Revenue Recognition reports in Sigma and SDP
- [[source-stripe-revenue-recognition-reports-trial-balance]] — Revenue Recognition trial balance
- [[source-stripe-revenue-recognition-reports-waterfall]] — Stripe Revenue waterfall guide to monthly booking and recognition reconciliation, voided-invoice adjustments and Stripe Sigma replication.

#### Sandboxes

- [[source-stripe-sandboxes]] — Stripe Sandboxes guide covering environment selection, anonymous coding-agent setup, CLI management under an existing live account and testing limits.
- [[source-stripe-sandboxes-claimable-sandboxes]] — Stripe guide to creating claimable sandboxes for app-building platform users, managing onboarding and tracking live app authorization.
- [[source-stripe-sandboxes-dashboard-manage]] — Stripe Dashboard and CLI guide to account-owned sandbox creation, API version defaults, session access and permanent deletion.
- [[source-stripe-sandboxes-dashboard-manage-access]] — Manage sandbox API keys and access
- [[source-stripe-sandboxes-dashboard-organizations]] — Stripe Dashboard guide to organization sandbox creation, move eligibility, role permissions and irreversible deletion.
- [[source-stripe-sandboxes-dashboard-sandbox-settings]] — Stripe Dashboard guide to sandbox configuration, live settings copied at creation and changing an existing sandbox’s default API version.

#### SDKs and versioning

- [[source-stripe-sdks]] — SDKs and API versioning
- [[source-stripe-sdks-community]] — Community SDKs
- [[source-stripe-sdks-ios]] — iOS SDK payment UI options
- [[source-stripe-sdks-mobile-sdk-versioning]] — Mobile SDK versioning and support policy
- [[source-stripe-sdks-react-native]] — React Native SDK payment UI options
- [[source-stripe-sdks-server-side]] — Introduction to server-side SDKs
- [[source-stripe-sdks-stripejs-esmodule]] — ES Module Stripe.js SDK installation and initialization
- [[source-stripe-sdks-stripejs-testing-assistant]] — Stripe.js testing assistant
- [[source-stripe-sdks-stripejs-versioning]] — Stripe.js versioning and support policy
- [[source-stripe-sdks-versioning]] — Stripe SDK versioning and runtime support guide covering .NET 9 retirement, PHP compatibility and `2026-12-16.preview` package selection.

### Stripe documentation S44

#### Security, identity, risk and agent tools

- [[source-stripe-security]] — Security at Stripe
- [[source-stripe-security-guide]] — Stripe integration security guide covering PCI compliance, TLS, webhook security and when Connect embedded components can omit the CSP style hash.
- [[source-stripe-security-python-client-pgp-key]] — Python client library PGP key
- [[source-stripe-service-principals]] — Service principals
- [[source-stripe-signals]] — Stripe Signals overview covering cross-processor risk assessment, failed payment retries and customer growth signals, with preview labels.
- [[source-stripe-skills]] — Skills for agents

#### Legacy payment methods with Sources

- [[source-stripe-sources-alipay]] — Alipay payments with Sources
- [[source-stripe-sources-bancontact]] — Bancontact payments with Sources
- [[source-stripe-sources-best-practices]] — Best practices for using Sources (deprecated)
- [[source-stripe-sources-connect]] — Connect platforms using the Sources API (deprecated)
- [[source-stripe-sources-customers]] — Sources and customers (deprecated)
- [[source-stripe-sources-giropay]] — Deprecated giropay payments with Sources
- [[source-stripe-sources-ideal]] — iDEAL payments with Sources
- [[source-stripe-sources-multibanco]] — Multibanco payments with Sources (deprecated)
- [[source-stripe-sources-p24]] — Deprecated Przelewy24 payments with Sources
- [[source-stripe-sources-sepa-credit-transfer]] — SEPA Credit Transfer payments with Sources (deprecated)
- [[source-stripe-sources-sepa-debit]] — SEPA Direct Debit payments with Sources
- [[source-stripe-sources-wechat-pay]] — WeChat Pay payments with Sources (deprecated)

#### Stablecoins and crypto

- [[source-stripe-stablecoins]] — Stablecoins and crypto
- [[source-stripe-stablecoins-availability]] — Supported stablecoin and crypto assets and networks
- [[source-stripe-stablecoins-concepts]] — Key stablecoin concepts
- [[source-stripe-stablecoins-ecosystem]] — Stablecoin ecosystem
- [[source-stripe-stablecoins-ecosystem-bridge]] — Stablecoin orchestration with Bridge
- [[source-stripe-stablecoins-ecosystem-ousd]] — Open USD (OUSD)
- [[source-stripe-stablecoins-ecosystem-privy]] — Wallet infrastructure with Privy
- [[source-stripe-stablecoins-ecosystem-tempo]] — Tempo blockchain for stablecoin payments
- [[source-stripe-stablecoins-hold]] — Hold and manage stablecoins
- [[source-stripe-stablecoins-use-cases]] — Stablecoin use cases

#### Standalone fee reporting

- [[source-stripe-standalone-fees]] — Standalone fees and reconciliation

#### Stripe Apps development and distribution

- [[source-stripe-apps]] — Apps overview and distribution options
- [[source-stripe-apps-analytics]] — App analytics for public marketplace apps
- [[source-stripe-apps-api-authentication]] — API authentication methods for Stripe Apps
- [[source-stripe-apps-api-authentication-managed-api-keys]] — December 2026 Stripe Apps preview guide to managed API key approval, creation, token encryption and connected-account events.
- [[source-stripe-apps-api-authentication-oauth]] — December 2026 Stripe Apps OAuth 2.0 guide covering public app installation, environment-specific code exchange, restricted key permissions and token rotation.
- [[source-stripe-apps-api-authentication-rak]] — Restricted API key authentication for Stripe Apps
- [[source-stripe-apps-build-backend]] — December 2026 Stripe Apps backend guide covering signed payload verification, account-scoped API calls and local webhook testing for private and Marketplace apps.
- [[source-stripe-apps-create-app]] — December 2026 Stripe Apps tutorial for creating and previewing a full-page Dashboard app, choosing drawer views and selecting an account or sandbox.
- [[source-stripe-apps-distribution-options]] — Apps distribution options

#### Stripe Apps views and UI components

- [[source-stripe-apps-app-settings]] — Add an app settings page
- [[source-stripe-apps-build-ui]] — Build a UI for Stripe Apps
- [[source-stripe-apps-component-hierarchy-constraints]] — Stripe Apps UI Extensions SDK guide to allowed component parents, viewport roots and `FocusView` placement.
- [[source-stripe-apps-component-prop-validation]] — Component prop validation
- [[source-stripe-apps-components]] — Apps UI components
- [[source-stripe-apps-deep-links]] — Add deep links to Dashboard apps
- [[source-stripe-apps-design]] — Stripe Apps design guide to Dashboard drawer and full-page placement, view roots, routing and branding.

#### Embedded Stripe Apps

- [[source-stripe-apps-embedded-apps]] — December 2026 private-preview guide to Connect embedded Stripe Apps installation with Account Sessions v1, viewport OAuth and transaction synchronization by charge type.
- [[source-stripe-apps-embedded-apps-accounting-integrations]] — Embedded accounting software integrations for QuickBooks Online and Xero

### Stripe documentation S45

#### Stripe Apps development and distribution

- [[source-stripe-apps-embedded-apps-marketing-integrations]] — Embedded marketing integrations with Mailchimp
- [[source-stripe-apps-enable-local-network-access]] — Enable local network access for app preview
- [[source-stripe-apps-enable-sandbox-support]] — Enable sandbox support for your public app
- [[source-stripe-apps-events]] — Apps webhook events and local testing
- [[source-stripe-apps-handling-modes]] — Handling app installation modes and sandbox webhooks
- [[source-stripe-apps-how-stripe-apps-work]] — December 2026 Stripe Apps architecture guide covering Dashboard viewports, installation limits, app-level webhook subscription requirements and permissions before upload.
- [[source-stripe-apps-install-links]] — Using install links for public apps
- [[source-stripe-apps-migrate-connect-extension]] — December 2026 Connect extension migration guide covering account selection, permission replacement and optional full-page Dashboard views.
- [[source-stripe-apps-plugins-decide-migration]] — Migrating a plugin to Stripe Apps or Stripe Connect
- [[source-stripe-apps-plugins-oauth]] — Migrate a plugin to an OAuth 2.0 app
- [[source-stripe-apps-plugins-rak]] — Migrate a plugin to a restricted API key app
- [[source-stripe-apps-post-install-actions]] — Enable post-install actions and configurations
- [[source-stripe-apps-promote-app]] — Promote your app
- [[source-stripe-apps-publish-app]] — How to publish an app to the Stripe App Marketplace
- [[source-stripe-apps-reference-app-manifest]] — Stripe Apps v1 JSON and v2 YAML manifest reference covering registered ID changes, subsequent uploads and migration.
- [[source-stripe-apps-reference-cli]] — December 2026 Stripe Apps CLI reference covering plugin setup, local development, app ID changes, local manifest updates with Apps plugin 1.29.0 or later and upload for review.
- [[source-stripe-apps-reference-permissions]] — December 2026 Stripe Apps permissions reference for manifest and CLI requests, object expansions, app subscription requirements and destination payload access.
- [[source-stripe-apps-review-requirements]] — December 2026 Stripe App Marketplace review checklist for full-page navigation, routing and URL continuity across upgrades.
- [[source-stripe-apps-store-secrets]] — December 2026 Stripe Apps Secret Store guide covering credential access, the 25-secret limit per account or user scope and automatic deletion.
- [[source-stripe-apps-test-app]] — External testing for public apps
- [[source-stripe-apps-upload-install-app]] — December 2026 Stripe Apps guide to sandbox and live installation, Marketplace transition and upload recovery after an app ID change.
- [[source-stripe-apps-versions-and-releases]] — December 2026 Stripe Apps guide to changing an app ID before upload, testing versions and publishing live releases.

#### Stripe Apps views and UI extensions

- [[source-stripe-apps-experimental-ui-components]] — Experimental UI components
- [[source-stripe-apps-how-ui-extensions-work]] — How UI extensions work
- [[source-stripe-apps-in-app-analytics]] — In-app analytics and error monitoring
- [[source-stripe-apps-next-ui-components]] — Next generation UI components
- [[source-stripe-apps-onboarding]] — App onboarding in the Dashboard
- [[source-stripe-apps-pkce-oauth-flow]] — Stripe Dashboard UI extension guide to third-party PKCE OAuth, redirect registration across app ID changes and user-scoped token storage.
- [[source-stripe-apps-reference-extensions-sdk-api]] — Stripe Apps UI Extension SDK API reference for Dashboard view context, full-page routing, permissions and utility functions.
- [[source-stripe-apps-reference-viewports]] — Apps Dashboard viewports reference
- [[source-stripe-apps-route-descriptors]] — Navigate within the Dashboard using route descriptors
- [[source-stripe-apps-routing]] — Stripe Apps full-page routing guide covering preview path validation, route layouts, cross-viewport navigation, URL search state and redirects.
- [[source-stripe-apps-style]] — Style your app
- [[source-stripe-apps-ui-extension-developer-tools]] — UI extension developer tools
- [[source-stripe-apps-ui-testing]] — Apps UI testing
- [[source-stripe-apps-upgrade-stripes-ui-extension-sdk]] — Stripe Apps UI extension SDK upgrade guide covering v9 breaking changes and the stable `ListPage` import in 9.5.0.
- [[source-stripe-apps-using-roles-in-ui-extensions]] — Using roles in UI extensions

#### Stripe Apps interface patterns

- [[source-stripe-apps-patterns-action-buttons]] — Action buttons for Stripe Apps
- [[source-stripe-apps-patterns-additional-context]] — Additional context before sign-in for Stripe Apps
- [[source-stripe-apps-patterns-back-link]] — Back links for Stripe Apps
- [[source-stripe-apps-patterns-chart-layout]] — Chart layout for Stripe Apps
- [[source-stripe-apps-patterns-communicating-state]] — Stripe Apps design guide to choosing Toast or Banner and placing messages in drawer views and full-page apps.
- [[source-stripe-apps-patterns-demo]] — Demo content for Stripe Apps
- [[source-stripe-apps-patterns-empty-state]] — Stripe Apps empty-state guide for full-page lists, embedded tables, individual sections and rendering order, with the stable `ListPage` import from SDK `9.5.0`.
- [[source-stripe-apps-patterns-filter-controls]] — Stripe Apps guide to choosing `ListPage` filters for full-page lists or `Chip` filter bars for tables within other layouts.
- [[source-stripe-apps-patterns-full-page-apps]] — Stripe Apps full-page Dashboard guide to choosing `FullPageView`, `ListPage` or `DetailPage` and routing from tabs and tables to details.
- [[source-stripe-apps-patterns-lists]] — Stripe Apps guide to choosing a dedicated `ListPage`, an embedded `DataTable` or a compact `List` and configuring row interactions.
- [[source-stripe-apps-patterns-loading]] — Loading patterns for Stripe Apps
- [[source-stripe-apps-patterns-onboarding-experience]] — Stripe Apps onboarding guide covering modal launch options, full-page setup checks, completion routing and external sign-in safeguards.
- [[source-stripe-apps-patterns-progress-stepping]] — Stripe Apps design guide to multi-step tasks and how `FocusView` preserves users’ place in full-page apps.
- [[source-stripe-apps-patterns-redirects]] — Return users to the Dashboard after an external flow
- [[source-stripe-apps-patterns-settings-signin]] — Settings page sign-in for Stripe Apps
- [[source-stripe-apps-patterns-sign-in]] — Stripe Apps sign-in template covering `SignInView`, credential safety and how to require sign-in across full-page app URLs.
- [[source-stripe-apps-patterns-sign-out]] — Stripe Apps sign-out design guide covering drawer and full-page link placement and restricted settings access.
- [[source-stripe-apps-patterns-waiting-screens]] — Stripe Apps design guide to onboarding waiting screens and choosing `ContextView` or `FullPageView` for the app layout.

#### Developer tools, payments and reporting

- [[source-stripe-fee-credits]] — December 29, 2026 Stripe fee credits guide covering organization-wide viewing, individual-account activation, eligibility and reconciliation by issuance date.
- [[source-stripe-reports]] — Reporting overview
- [[source-stripe-vscode]] — Visual Studio Code extension
- [[source-stripe-stripebot-crawler]] — The Stripebot web crawler
- [[source-stripe-strong-customer-authentication-connect-platforms]] — SCA migration guide for Connect platforms

#### Stripe Tax calculation, registration and filing

- [[source-stripe-tax]] — Tax compliance and payment integrations
- [[source-stripe-tax-address-resolution]] — Stripe Tax Address Resolution API preview guide with `2026-12-16.preview` examples for checking tax-rate precision and collecting missing address fields.
- [[source-stripe-tax-ai]] — December 2026 Stripe Tax guide for AI product classification and preparation for California’s January 1, 2027 software tax changes.
- [[source-stripe-tax-calculating]] — December 2026 Stripe Tax calculation guide covering registration, origin and destination examples for shipped goods, and performance locations.
- [[source-stripe-tax-calculating-adaptive-pricing]] — December 2026 Adaptive Pricing and Stripe Tax guide to indirect tax, corrected German VAT presentment amounts, filing currencies and refunds.
- [[source-stripe-tax-connect]] — Using Stripe Tax with Connect
- [[source-stripe-tax-customer-locations]] — December 2026 Stripe Tax guide to customer address selection, Accounts v2 and Customer v1 validation, regional minimums and invoice recovery.
- [[source-stripe-tax-digital-products]] — December 2026 Stripe Tax guide to digital product classification and preparation for California’s January 1, 2027 tax changes on covered software sales.
- [[source-stripe-tax-exemptions]] — December 2026 Stripe Tax guide to Dashboard customer exemptions, the private-preview Tax Exemptions API and California software MPU allocations.
- [[source-stripe-tax-file-with-stripe]] — December 2026 US sales tax filing guide covering TaxJar enrollment, remittance, transaction exclusions and deadlines for requesting changes.
- [[source-stripe-tax-file-with-stripe-outside-us]] — December 2026 merchant filing guide for Canadian simplified GST/HST and Irish Non-Union OSS, including multi-account enrollment checks and quarterly payment responsibilities.
- [[source-stripe-tax-file-with-taxually]] — File with Taxually
- [[source-stripe-tax-filing]] — Tax filing and remittance
- [[source-stripe-tax-how-tax-works]] — How Stripe Tax works
- [[source-stripe-tax-imports]] — December 2026 Stripe Tax public preview guide to external sales CSV imports, item ID uniqueness, date limits and reporting delays.
- [[source-stripe-tax-location-sales]] — Tax location-based sales
- [[source-stripe-tax-manual-rules-fallback]] — Manual rules as a fallback for automatic tax
- [[source-stripe-tax-monitoring]] — December 2026 Stripe Tax guide to live-mode registration threshold monitoring, outside sales, Connect liability and approaching or exceeded threshold emails.
- [[source-stripe-tax-off-stripe]] — December 2026 Stripe Tax API guide to calculating tax, recording externally processed sales and correcting refund reversals.
- [[source-stripe-tax-optional-tax-location-integration-guide]] — Tax in-person sales at a specific location

#### Stripe Tax with Checkout

- [[source-stripe-tax-checkout]] — December 2026 Checkout tax guide covering setup, hosted and embedded pages, Elements, native mobile tax display and digital product liability under Managed Payments.
- [[source-stripe-tax-checkout-automatic-tax-default]] — Enable tax by default for Checkout Sessions
- [[source-stripe-tax-checkout-elements]] — Collect tax with Elements
- [[source-stripe-tax-checkout-page]] — December 2026 Checkout guide to automatic tax on full hosted and embedded full pages for one-time and recurring purchases, with a separate one-time-only no-code preview.
- [[source-stripe-tax-checkout-tax-ids]] — December 2026 Checkout guide to business tax ID collection across hosted, embedded and Elements integrations, Account and Customer tax ID retrieval, verification and Uzbekistan tax treatment.

#### Stripe Tax with Invoicing

- [[source-stripe-tax-invoicing-automatic-tax-default]] — Enable tax by default for invoices
- [[source-stripe-tax-invoicing-refunds]] — Refunds and credit notes on taxed invoices
- [[source-stripe-tax-invoicing-tax-ids]] — December 2026 Invoicing guide to account tax ID selection, customer verification events and Uzbekistan TIN tax calculation impact.

#### Stripe Tax with Payment Intents

- [[source-stripe-tax-payment-intent]] — December 2026 Stripe Tax guide to PaymentIntent amounts and the choice between Basic and Custom Stripe Tax API transaction recording and refund reversals.
- [[source-stripe-tax-payment-intent-custom]] — December 2026 custom Stripe Tax API guide for PaymentIntents covering manual transaction recording, calculation expiry and line-item refund reversals.
- [[source-stripe-tax-payment-intent-simplified]] — December 2026 basic Stripe Tax API guide for PaymentIntents covering server-side calculation linkage, Payment Element updates, automatic recording and Connect restrictions.
- [[source-stripe-tax-payment-intent-tax-ids]] — December 2026 Payment Intents guide to business tax ID collection, Accounts v2 and Customer v1 session examples on `2026-12-16.preview`, verification and calculation impact.

### Stripe documentation S46

#### Stripe Tax settings, reports and transactions

- [[source-stripe-tax-payment-links]] — Automatically collect tax on Payment Links
- [[source-stripe-tax-physical-goods]] — Tax for physical goods
- [[source-stripe-tax-products-prices-tax-codes-tax-behavior]] — December 2026 Stripe Tax guide to product and shipping codes, currency-specific pricing and API limits on changing tax behavior.
- [[source-stripe-tax-registering]] — December 29, 2026 Stripe Tax guide to sales tax, VAT and GST registration assistance, collection schedules, location statuses and regional registration types.
- [[source-stripe-tax-remittance]] — How tax remittance works
- [[source-stripe-tax-reports]] — December 2026 Stripe Tax reporting guide to CSV selection, US and Canadian reversal periods, California software exports and reported tax balances.
- [[source-stripe-tax-reports-choosing-a-report]] — December 2026 Stripe Tax report selection guide for worldwide exports and US or Canadian location reports, including import warnings and reversal periods.
- [[source-stripe-tax-reports-tax-amounts]] — How tax amounts work
- [[source-stripe-tax-set-up]] — December 29, 2026 Stripe Tax setup guide covering Dashboard and API activation, registration, optional Stripe MCP and CLI checks, filing and disabling collection.
- [[source-stripe-tax-ship-from-address]] — Tax ship-from addresses
- [[source-stripe-tax-standalone-tax-api]] — December 2026 standalone Tax APIs guide for PaymentIntents and off-Stripe payments, including v2 Account lookup, line-item pricing and IP estimate limits.

#### Stripe Tax and subscriptions

- [[source-stripe-tax-subscription-schedules-automatic-tax-default]] — Enable tax by default for subscription schedules
- [[source-stripe-tax-subscriptions-automatic-tax-default]] — Enable tax by default for subscriptions
- [[source-stripe-tax-subscriptions-pricing-plans-tax-codes-behavior]] — December 2026 Billing Meters pricing plan guide to product tax codes, automatic tax setup with `2026-12-16.preview` examples and tax presentation defaults.
- [[source-stripe-tax-subscriptions-rate-card-tax-codes-tax-behavior]] — December 2026 Billing Meters rate card guide covering item tax codes, tax behavior defaults and overrides, with `2026-12-16.preview` API examples.
- [[source-stripe-tax-subscriptions-rate-cards]] — December 2026 Billing Meters rate card tax guide covering Accounts v2 and Customer v1 location validation and `2026-12-16.preview` Billing cadences.

#### Regional Stripe Tax coverage

- [[source-stripe-tax-supported-countries]] — December 2026 Stripe Tax country coverage guide for business and customer locations, product codes, tax types, support dates and private-preview manual fallback rules.
- [[source-stripe-tax-supported-countries-africa]] — December 2026 Stripe Tax guide to remote seller eligibility, country-specific calculation limits, transaction exports and seller filing responsibilities in Africa.
- [[source-stripe-tax-supported-countries-asia-pacific]] — December 2026 Stripe Tax guide to Asia Pacific seller and product eligibility, registration, cross-border treatment and transaction exports for filing.
- [[source-stripe-tax-supported-countries-canada]] — December 2026 Canada tax guide covering provincial registration, transaction exports, location report coverage and simplified GST/HST filing eligibility.
- [[source-stripe-tax-supported-countries-europe]] — December 2026 Stripe Tax guide to seller and product eligibility, registration and transaction exports in supported European countries outside the EU.
- [[source-stripe-tax-supported-countries-european-union]] — December 2026 Stripe Tax guide to EU VAT registration, non-EU business criteria, country-specific transaction exports and OSS filing.
- [[source-stripe-tax-supported-countries-latin-america-and-caribbean]] — December 2026 Stripe Tax regional guide to Mexico and remote seller coverage, Brazil’s pending CBS and IBS obligations for non-resident digital service sellers, and transaction exports.
- [[source-stripe-tax-supported-countries-united-states]] — December 2026 Stripe Tax guide to US sales tax registration, sourcing exceptions, tax holidays, transaction exports and location report coverage.

#### Tax codes, platform integrations and registration

- [[source-stripe-tax-tax-codes]] — Stripe — Product tax codes · December 29, 2026 · [[source-stripe-tax-tax-codes#December 29, 2026 · Product tax codes|Product tax codes]]
- [[source-stripe-tax-tax-customizations]] — December 2026 Stripe Tax Dashboard guide to product tax code overrides, location report coverage by period and Connect account restrictions.
- [[source-stripe-tax-tax-for-marketplaces]] — December 2026 Stripe Tax guide for liable Connect marketplaces covering product and shipping defaults, price tax behavior and withholding by charge type.
- [[source-stripe-tax-tax-for-platforms]] — December 2026 Stripe Tax guide for software platforms with liable connected accounts, covering readiness checks and charge-specific tax defaults.
- [[source-stripe-tax-tax-rates]] — December 2026 guide to manual tax rates for invoices, subscriptions and one-time Checkout payments, remittance reporting, legacy migration and manual tax rules notifications.
- [[source-stripe-tax-testing]] — Testing Stripe Tax
- [[source-stripe-tax-third-party-apps]] — Use Avalara or Anrok to calculate tax
- [[source-stripe-tax-third-party-apps-agentic-commerce]] — Third-party tax for agentic commerce
- [[source-stripe-tax-third-party-apps-supported-integrations]] — Tax calculation providers by integration and feature
- [[source-stripe-tax-use-stripe-to-register-outside-united-states]] — Use Stripe to register for tax outside the United States
- [[source-stripe-tax-use-stripe-to-register-united-states]] — US sales tax registration through Stripe
- [[source-stripe-tax-use-taxually-to-register]] — Register outside the US with Taxually
- [[source-stripe-tax-zero-tax]] — Zero tax amounts and reverse charges

#### Terminal integration and payment features

- [[source-stripe-terminal-features-gift-cards]] — US Terminal private preview guide for SVS and Fiserv ValueLink gift card reader operations and PaymentIntent redemption with `2026-02-25.preview`.
- [[source-stripe-terminal-features-locale-config]] — December 2026 Stripe Terminal guide to Android and iOS API error localization, same-language matching and cardholder display rules.
- [[source-stripe-terminal-features-multicapture]] — Terminal multicapture for card-present payments
- [[source-stripe-terminal-features-operate-offline-network-transitions]] — Network transitions on cellular readers
- [[source-stripe-terminal-features-operate-offline-test-offline]] — December 2026 Stripe Terminal sandbox guide to offline payment simulation, Tap to Pay on iPhone testing limits and the revised Swift network status callback.
- [[source-stripe-terminal-features-print-content]] — Terminal embedded printing on the Verifone V660p
- [[source-stripe-terminal-features-saving-payment-details-tap-on-consumer-device]] — Save payment details with Tap on consumer device

#### Terminal fleet management

- [[source-stripe-terminal-fleet-organization-deployments]] — Terminal app deployments across an organization

#### Terminal payments and ready-made apps

- [[source-stripe-terminal-payments-ready-made-apps]] — December 2026 Stripe Terminal guide to no-code reader and mobile payments, app downloads, feature limits, receipts and refund controls.
- [[source-stripe-terminal-payments-ready-made-apps-connect]] — December 2026 Stripe Terminal standalone mode guide for Connect platforms covering reader registration, Dashboard payment routing and platform fees.
- [[source-stripe-terminal-payments-ready-made-apps-customization]] — December 2026 Stripe Terminal guide to default and location-specific settings for standalone readers and the Stripe Terminal app, including capture, descriptors, refunds and reader tipping.

#### Terminal readers and accessories

- [[source-stripe-terminal-payments-setup-reader-bbpos-chipper2xbt]] — Terminal BBPOS Chipper 2X BT setup
- [[source-stripe-terminal-payments-setup-reader-stripe-reader-t600]] — Reader T600 setup
- [[source-stripe-terminal-payments-stripe-reader-t600-accessories]] — Reader T600 accessories

#### Existing guides referenced in S46

- [[source-stripe-terminal-design-custom-pos]] — Stripe Terminal: Design a Custom POS Integration
- [[source-stripe-terminal-example-applications]] — Stripe Terminal: Example Applications · December 29, 2026 · [[source-stripe-terminal-example-applications#December 29, 2026 · Example applications|Example applications]]
- [[source-stripe-terminal-connect]] — Stripe Terminal: Use Terminal with Connect
- [[source-stripe-terminal-moto]] — Stripe Terminal: Mail Order and Telephone Order (MOTO) Payments
- [[source-stripe-terminal-moto-payments]] — Stripe Terminal: Process MOTO Payments (All SDK Platforms)
- [[source-stripe-terminal-moto-save-card]] — Stripe Terminal: Save a Card with MOTO for Future Payments
- [[source-stripe-terminal-offline-collect-card-payments]] — Stripe Terminal: Collect Card Payments While Offline
- [[source-stripe-terminal-offline-payments]] — Stripe Terminal: Accept Offline Payments
- [[source-stripe-terminal-network-requirements]] — Stripe Terminal: Terminal Network Requirements
- [[source-stripe-terminal-how-it-works]] — December 29, 2026 guide to Stripe Terminal setup, ready-made app preview status, reader locations and encryption guidance.
- [[source-stripe-terminal-collect-card-payment]] — Stripe Terminal: Collect Card Payments (All Platforms)
- [[source-stripe-terminal-global-availability]] — December 2026 Stripe Terminal guide to country previews, payment methods, reader compatibility and China UnionPay access.
- [[source-stripe-terminal-connect-reader]] — Stripe Terminal: Connect to a Reader (All Platforms)
- [[source-stripe-terminal-setup-integration]] — Stripe Terminal: Set Up Your Integration (All SDK Platforms)
- [[source-stripe-terminal-select-reader]] — Stripe Terminal: Select Your Reader
- [[source-stripe-terminal-setup-wisepad3]] — Stripe Terminal: Set Up BBPOS WisePad 3
- [[source-stripe-terminal-setup-wisepos-e]] — Stripe Terminal: Set Up BBPOS WisePOS E
- [[source-stripe-terminal-setup-m425]] — Stripe Terminal: Set Up Verifone M425
- [[source-stripe-terminal-setup-p630]] — Stripe Terminal: Set Up Verifone P630
- [[source-stripe-terminal-setup-reader-m2]] — Stripe Terminal: Set Up Stripe Reader M2
- [[source-stripe-terminal-setup-reader-s700-s710]] — Stripe Terminal: Set Up Stripe Reader S700/S710
- [[source-stripe-terminal-setup-ux700]] — Stripe Terminal: Set Up Verifone UX700
- [[source-stripe-terminal-setup-v660p]] — Stripe Terminal: Set Up Verifone V660p
- [[source-stripe-terminal-setup-verifone]] — December 2026 Stripe Terminal Verifone setup guide covering four models, regional previews, ordering and reader software `2.47.4.0`.
- [[source-stripe-terminal-s700-s710-accessories]] — Stripe Terminal: Stripe Reader S700/S710 Accessories

### Stripe documentation S47

#### Terminal readers, SDKs and integration testing

- [[source-stripe-terminal-quickstart]] — Stripe — Terminal quickstart for accepting in-person payments · December 29, 2026 · [[source-stripe-terminal-quickstart#December 29, 2026 · Accept in-person payments|Accept in-person payments]]
- [[source-stripe-terminal-readers-bbpos-chipper2xbt]] — BBPOS Chipper 2X BT reader diagnostics and software releases
- [[source-stripe-terminal-readers-reference-m425]] — Troubleshoot the Verifone M425
- [[source-stripe-terminal-readers-reference-p630]] — Troubleshoot the Verifone P630
- [[source-stripe-terminal-readers-reference-ux700]] — Verifone UX700 troubleshooting and reader software
- [[source-stripe-terminal-readers-reference-v660p]] — Troubleshoot the Verifone V660p
- [[source-stripe-terminal-readers-stripe-reader-t600]] — Reader T600 product reference
- [[source-stripe-terminal-references-sdk-versioning]] — December 2026 Stripe Terminal mobile SDK support reference covering reader connection deadlines, React Native 6.0.0 general availability and earlier beta upgrade paths.
- [[source-stripe-terminal-unattended-readers]] — Terminal unattended readers

#### Terraform provider

- [[source-stripe-terraform-install]] — Stripe Terraform installation guide covering local setup with `0.4.0`, the Billing v2 private preview version cutoff, workspaces and rate limits.
- [[source-stripe-terraform-resources]] — Terraform provider supported resources

#### Testing, TLS and API changes

- [[source-stripe-testing]] — Stripe sandbox testing guide for simulating payments and disputes and using webhook results to decide when to fulfill delayed payments.
- [[source-stripe-testing-use-cases]] — Stripe payment QA guide covering sandbox selection, simulated dispute outcomes and version-specific setup for PaymentIntent requests in Postman.
- [[source-stripe-testing-overview]] — Stripe pre-launch testing overview covering general sandbox selection, legacy test mode access, simulated payments and webhook checks.
- [[source-stripe-tls-certificates]] — TLS certificates
- [[source-stripe-transfer-payout-split]] — Transfer and Payout Split for API Version 2017-04-06

#### Treasury for businesses

- [[source-stripe-treasury]] — December 2026 Stripe Treasury overview for businesses managing their own funds, covering multiple accounts, regional previews, stablecoin restrictions and US deposit insurance.
- [[source-stripe-treasury-add-funds]] — December 2026 Stripe Treasury funding guide covering EU currency support, payments balance transfers, wallet deposits, bank funding and reconciliation.
- [[source-stripe-treasury-agents]] — December 2026 Treasury for agents guide covering public preview MCP tools, permissions, OAuth expiry and live money movement approvals.
- [[source-stripe-treasury-balance-rewards]] — December 2026 Stripe Treasury guide to inclusive fee credit thresholds, qualifying balances and monthly issuance for US and Australian businesses.
- [[source-stripe-treasury-cards]] — December 2026 Stripe Treasury Dashboard guide to creating and managing business cards, responding to fraud alerts and checking spending limits.
- [[source-stripe-treasury-cashback]] — December 2026 Stripe Treasury guide to US, UK and EU card cashback rates, qualifying networks, exclusions and the stablecoin-backed card private preview.
- [[source-stripe-treasury-convert-funds]] — December 2026 Stripe Treasury guide to converting balances in the Dashboard, checking eligibility and distinguishing conversion from transfers between financial accounts.
- [[source-stripe-treasury-direct-debits]] — December 2026 Stripe Treasury Dashboard guide to external debits from a business’s own financial accounts under the US ACH public preview and UK Bacs private preview.
- [[source-stripe-treasury-savings]] — Earn interest with a savings financial account
- [[source-stripe-treasury-send-instant-transfers]] — December 2026 Treasury guide to instant transfers between businesses’ Stripe financial accounts, currency limits and fee and delivery checks in `stripe pay`.
- [[source-stripe-treasury-stablecoins]] — December 2026 Stripe Treasury guide to stablecoin preview eligibility, irreversible balance setup, wallet transfers and fiat conversion.
- [[source-stripe-treasury-store-funds]] — December 2026 Stripe Treasury guide to managing currencies across financial accounts, stablecoin restrictions, conversion and account closure.

#### Treasury for platforms and connected accounts

- [[source-stripe-treasury-connect]] — December 2026 Treasury for platforms overview covering eligible connected accounts, regional preview classifications and feature-specific access requirements.
- [[source-stripe-treasury-connect-account-management-connected-accounts]] — Stripe Treasury for platforms Accounts v2 preview guide to connected account eligibility, capability activation, recipient payout methods and sandbox Confirmation of Payee tests.
- [[source-stripe-treasury-connect-account-management-financial-accounts]] — December 2026 Stripe Treasury for platforms v2 guide to connected-account balances, multiple-address reconciliation in private preview, account types and permanent closure.
- [[source-stripe-treasury-connect-build-an-integration]] — Stripe Treasury for platforms v2 preview sandbox guide to connected account and recipient request contexts, simulated funding and third-party bank payouts.
- [[source-stripe-treasury-connect-disclosure-component]] — Treasury disclosure component
- [[source-stripe-treasury-connect-examples-closed-loop-respend-wallet]] — Marketplace closed-loop respend wallet
- [[source-stripe-treasury-connect-examples-cross-border-and-automatic-transfer-rules]] — Stripe Treasury for platforms `2026-12-16.preview` sandbox guide to scheduled GBP transfers, received-credit events and a UK-to-Norway landlord payout.
- [[source-stripe-treasury-connect-examples-multi-currency-financial-accounts-and-currency-conversion]] — Stripe Treasury for platforms `2026-06-24.preview` sandbox example covering multi-currency storage, GBP funding and funds availability, GBP-to-EUR conversion and supplier payout preparation.
- [[source-stripe-treasury-connect-examples-multi-financial-accounts]] — Stripe Treasury for platforms `2026-06-24.preview` sandbox example for US restaurant onboarding, simulated ACH funding and transfers between two restaurant-owned USD storage accounts.
- [[source-stripe-treasury-connect-fraud-guide]] — December 2026 Stripe Treasury for platforms and Issuing fraud guide covering inbound transfer holds, return risk, APP scams and private-preview Radar controls.
- [[source-stripe-treasury-connect-handle-complaints]] — Handling complaints for Treasury for platforms and Issuing
- [[source-stripe-treasury-connect-how-treasury-for-platforms-works]] — How Treasury for platforms works

#### Legacy Treasury v1 accounts and features

- [[source-stripe-treasury-connect-legacy-v1]] — Treasury for platforms — legacy v1
- [[source-stripe-treasury-connect-legacy-v1-access]] — Get started with API access to Treasury for platforms (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-account-management-accounts-structure]] — Treasury for platforms legacy v1 account structure
- [[source-stripe-treasury-connect-legacy-v1-account-management-connected-accounts]] — Working with connected accounts in Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-financial-account-features]] — Treasury for platforms legacy v1 financial account features
- [[source-stripe-treasury-connect-legacy-v1-account-management-financial-accounts]] — Working with financial accounts in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-issuing-cards]] — Working with Issuing cards in Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-platform-financial-account]] — Platform financial accounts in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-account-management-supportability]] — Treasury for platforms legacy v1 connected account supportability
- [[source-stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions]] — Working with balances and transactions in Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-cash-rewards]] — Platform cash rewards for legacy Treasury v1

#### Legacy Treasury v1 examples, support and compliance

- [[source-stripe-treasury-connect-legacy-v1-examples-financial-accounts]] — Legacy Treasury for platforms v1 and Issuing financial account and card setup
- [[source-stripe-treasury-connect-legacy-v1-examples-fraud-guide]] — Treasury for platforms fraud guide (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-examples-moving-money]] — Moving money with Treasury for platforms legacy v1
- [[source-stripe-treasury-connect-legacy-v1-examples-onboarding-guide]] — Treasury for platforms legacy v1 connected account onboarding guide
- [[source-stripe-treasury-connect-legacy-v1-examples-sample-app]] — Issuing and Treasury for platforms sample app
- [[source-stripe-treasury-connect-legacy-v1-examples-webhooks]] — Webhooks for Issuing and Treasury for platforms (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-fifth-third]] — Integrate with Fifth Third Bank
- [[source-stripe-treasury-connect-legacy-v1-fifth-third-get-started]] — Treasury for platforms legacy v1 with Fifth Third Bank
- [[source-stripe-treasury-connect-legacy-v1-handling-complaints]] — Handling complaints for Treasury for platforms (legacy v1) and Issuing
- [[source-stripe-treasury-connect-legacy-v1-how-financial-accounts-for-platforms-works]] — How Treasury for platforms works (legacy v1)
- [[source-stripe-treasury-connect-legacy-v1-marketing-financial-accounts]] — Treasury for platforms messaging for legacy v1

#### Legacy Treasury v1 money movement and migration

- [[source-stripe-treasury-connect-legacy-v1-money-movement-timelines]] — Treasury for platforms v1 money movement timelines
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-credit-reversals]] — Moving money using CreditReversal objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-inbound-transfers]] — Treasury for platforms legacy v1 inbound transfers
- [[source-stripe-treasury-connect-legacy-v1-moving-money-into-received-credits]] — December 2026 legacy Stripe Treasury for platforms v1 guide to connected-account `ReceivedCredit` retrieval, RTP finality, testing and webhooks.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-into-financial-accounts]] — Moving money into financial accounts with Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-moving-money-out]] — Moving money out of Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-noc-sec-handling]] — ACH NOC and SEC handling for Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-debit-reversals]] — December 2026 Stripe Treasury for platforms legacy v1 guide to reversing eligible received debits, ACH deadlines and conflicting retrieval and list status examples.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-payments]] — Moving money using OutboundPayment objects in legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-outbound-transfers]] — Moving money using OutboundTransfer objects
- [[source-stripe-treasury-connect-legacy-v1-moving-money-out-of-received-debits]] — Stripe Treasury for platforms legacy v1 guide to tracking `ReceivedDebit` withdrawals, identifying late `InboundTransfer` returns and simulating debits in sandboxes.
- [[source-stripe-treasury-connect-legacy-v1-moving-money-payouts]] — Treasury for platforms v1 payouts and platform top-ups
- [[source-stripe-treasury-connect-legacy-v1-moving-money-regulatory-receipts]] — Treasury for platforms v1 regulatory receipts
- [[source-stripe-treasury-connect-legacy-v1-moving-money-working-with-bankaccount-objects]] — Working with SetupIntents, PaymentMethods, and BankAccounts in Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-requirements]] — Treasury for platforms requirements for legacy v1
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-manage-external-recipients]] — Manage external recipients using v2 APIs with legacy Treasury for platforms v1
- [[source-stripe-treasury-connect-legacy-v1-using-v2-with-v1-outbound-payments]] — Stripe Treasury for platforms legacy v1 guide to `2026-12-16.preview` v2 OutboundPayments, domestic US RTP and private-preview paper checks.

#### Treasury for platforms transactions, payments and embedded finance

- [[source-stripe-treasury-connect-marketing]] — Treasury for platforms messaging
- [[source-stripe-treasury-connect-money-movement-timelines]] — Stripe Treasury for platforms timing guide covering network cutoffs, SEPA Instant limits and manual payouts to financial accounts through `POST /v1/payouts`.
- [[source-stripe-treasury-connect-moving-money-fund-a-financial-account]] — December 2026 Stripe Treasury for platforms funding guide covering v1 payouts and Balance Settings, v2 bank funding, Bacs mandates, check capture and received credits.
- [[source-stripe-treasury-connect-moving-money-out-of-outbound-payments]] — December 2026 Treasury for platforms v2 guide to third-party payouts, separately owned financial accounts, US private-preview paper checks and recipient capabilities.
- [[source-stripe-treasury-connect-moving-money-out-of-outbound-transfers]] — December 2026 Stripe Treasury for platforms v2 guide to same-owner outbound transfers, regional payee checks and US private-preview wire capability and delivery settings.
- [[source-stripe-treasury-connect-moving-money-received-debits]] — December 2026 Treasury for platforms v2 guide to received debits, US ACH controls, Bacs and SEPA mandates and network-specific disputes (`2026-12-16.preview` examples).
- [[source-stripe-treasury-connect-onboard-with-card-creator]] — Enable financial account-funded Issuing
- [[source-stripe-treasury-connect-prebuilt-embedded-finance]] — US private preview guide to embedding Stripe Treasury and Issuing with Connect Accounts v2, connected account updates and capability onboarding.
- [[source-stripe-treasury-connect-prebuilt-embedded-finance-aff]] — Administrative facilitation fee
- [[source-stripe-treasury-connect-requirements]] — December 2026 Stripe Treasury for platforms requirements guide covering regional previews, B2B eligibility, fraud controls and business restrictions.
- [[source-stripe-treasury-connect-transactions-statements]] — Treasury monthly financial account statements
- [[source-stripe-treasury-connect-transactions-working-with-transactions]] — Stripe Treasury for platforms v2 preview guide to tracking transaction creation and updates, tracing balance changes and providing regulatory receipts.

#### Existing guides referenced in S47

- [[source-stripe-terminal-verifone-accessories]] — Stripe Terminal: Verifone Accessories

### Stripe documentation S48

#### Treasury for businesses

- [[source-stripe-treasury-transfer]] — December 2026 Stripe Treasury guide to transfers between owned accounts, bank limits, stablecoin wallet checks and recurring payout percentages.
- [[source-stripe-treasury-yc-offer]] — Treasury offer for YC companies

#### Stripe integrations

- [[source-stripe-use-stripe-apps]] — Directory of Stripe-maintained business apps covering Shopify subscriptions, tax imports and private previews for Campfire, QuickBooks Online and Rillet.

#### Adobe Commerce and Magento Open Source

- [[source-stripe-use-stripe-apps-adobe-commerce]] — Plugins for Adobe Commerce and Magento Open Source
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-additional-metadata]] — Add additional metadata to Adobe Commerce payments
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-add-custom-events]] — Add custom webhook events in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-disable-express-checkout-payment-methods]] — Disable specific shipping methods in Express Checkout modals
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-enable-manual-capture]] — Enable manual capture in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-external-payment-methods]] — Add external payment methods to the Adobe Commerce payment form
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-hide-terms]] — Hide payment method terms in the Adobe Commerce PaymentElement
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-style-payment-element]] — Style the payment form at the checkout
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-tax-additional-fees]] — Adobe Commerce cookbook on Stripe Tax observers for custom fees, invoice tax results and corrected credit memo refund examples.
- [[source-stripe-use-stripe-apps-adobe-commerce-cookbooks-test-specific-method]] — Test why a specific payment method doesn't appear
- [[source-stripe-use-stripe-apps-adobe-commerce-payments]] — Payments, Billing, and Tax plugin for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-admin]] — Adobe Commerce admin guide for Stripe refunds, delayed card capture, phone orders and invoice payment requests.
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-configuration]] — Configure the Stripe Plugin for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-custom-storefront]] — Build a custom storefront for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-fraud-disputes]] — Manage fraud and disputes in Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-install]] — Installing, upgrading and uninstalling the payments module for Adobe Commerce (Magento 2)
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-subscriptions]] — Use Stripe Billing to enable subscriptions for Adobe Commerce
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-tax]] — Automating tax calculation and reporting with the Adobe Commerce payments plugin
- [[source-stripe-use-stripe-apps-adobe-commerce-payments-troubleshooting]] — Troubleshooting the Adobe Commerce payments plugin
- [[source-stripe-use-stripe-apps-adobe-commerce-standalone-tax]] — Standalone Tax Plugin for Adobe Commerce

#### Aptos One

- [[source-stripe-use-stripe-apps-aptos-aptos-one-app-settings]] — App settings and navigation for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-configuration]] — Configure the Payment Sidecar app for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-installation]] — Installing the Stripe app for Aptos One
- [[source-stripe-use-stripe-apps-aptos-aptos-one-overview]] — App for Aptos One (Payment Sidecar)

#### BigCommerce

- [[source-stripe-use-stripe-apps-bigcommerce]] — Stripe Tax for BigCommerce merchant guide to tax setup, order reporting, duplicate prevention and sandbox testing.

#### Cegid

- [[source-stripe-use-stripe-apps-cegid-configuration]] — Configure the Stripe app for Cegid Y2 Back Office
- [[source-stripe-use-stripe-apps-cegid-installation]] — Installing the Stripe app for Cegid
- [[source-stripe-use-stripe-apps-cegid-overview]] — App for Cegid
- [[source-stripe-use-stripe-apps-cegid-troubleshooting]] — Troubleshooting the Stripe app for Cegid

#### commercetools

- [[source-stripe-use-stripe-apps-commercetools-connect]] — Apps for Commercetools Connect
- [[source-stripe-use-stripe-apps-commercetools-connect-install-and-configure]] — Merchant Center installation guide for Stripe Payment for Composable Commerce custom checkout, including authentication and session URL defaults, capture modes and webhook mappings.
- [[source-stripe-use-stripe-apps-commercetools-connect-install-and-configure-checkout]] — Installation guide for Stripe Payment for Checkout in the prebuilt Commercetools Checkout UI, including authentication and session URLs, capture settings and webhook transaction rules.
- [[source-stripe-use-stripe-apps-commercetools-connect-use-subscriptions]] — Using Stripe Billing for Commercetools subscriptions

#### Guidewire

- [[source-stripe-use-stripe-apps-guidewire]] — Accelerator apps for Guidewire BillingCenter and ClaimCenter

#### Mirakl marketplaces

- [[source-stripe-use-stripe-apps-mirakl]] — App for Mirakl marketplaces
- [[source-stripe-use-stripe-apps-mirakl-configuration]] — Stripe’s Mirakl configuration guide for marketplace operators covers preinstallation credentials, seller and operator webhooks, payment switches and alerts.
- [[source-stripe-use-stripe-apps-mirakl-install]] — Install the Mirakl app
- [[source-stripe-use-stripe-apps-mirakl-onboarding-sellers]] — Onboard sellers for Mirakl marketplaces
- [[source-stripe-use-stripe-apps-mirakl-payments]] — Payments and payouts using the Mirakl app
- [[source-stripe-use-stripe-apps-mirakl-reference]] — Mirakl connector scheduled jobs and notifications

#### NetSuite payments and accounting

- [[source-stripe-use-stripe-apps-netsuite-auto-pay-setup]] — Set up the NetSuite Auto Pay workflow
- [[source-stripe-use-stripe-apps-netsuite-configure-app]] — Configure and test the Full Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-configure-taxes]] — Configure taxes with Stripe and NetSuite
- [[source-stripe-use-stripe-apps-netsuite-credit-notes-credit-memos]] — Credit notes and NetSuite credit memos
- [[source-stripe-use-stripe-apps-netsuite-custom-payment-application]] — Custom payment application with the Stripe Connector for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page]] — Stripe Connector for NetSuite customer payment page guide covering balance payments, URL generation and reuse, invoice allocation and payment method consent.
- [[source-stripe-use-stripe-apps-netsuite-customer-payment-page-setup]] — Stripe Connector for NetSuite Customer Payment Page setup guide covering GUID backfill, single-account and multi-subsidiary formulas, activation and Checkout validation.
- [[source-stripe-use-stripe-apps-netsuite-deposit-automation]] — Deposit automation in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-error-resolution]] — Stripe Connector for NetSuite troubleshooting guide for record and payout sync, payment page errors, duplicate payments and bulk retries.
- [[source-stripe-use-stripe-apps-netsuite-field-mappings]] — Connector for NetSuite field mappings
- [[source-stripe-use-stripe-apps-netsuite-fields-references]] — NetSuite fields and record references

#### NetSuite invoice collection

- [[source-stripe-use-stripe-apps-netsuite-invoice-automation]] — Billing and Invoicing automation with NetSuite
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-installation]] — Stripe Connector for NetSuite invoice payment link installation guide covering self-serve setup, SuiteSync token selection, GUID backfill and Checkout validation.
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-overview]] — NetSuite invoice payment link
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-link-payment-method-rules]] — Payment method rules for NetSuite invoice payment links
- [[source-stripe-use-stripe-apps-netsuite-invoice-payment-page]] — NetSuite invoice payment page

#### SuiteSync migration

- [[source-stripe-use-stripe-apps-netsuite-migration-get-started]] — SuiteSync migration guide covering the April 13, 2027 deadline, NetSuite access token application selection and coordinated live cutover.

#### NetSuite setup and workflows

- [[source-stripe-use-stripe-apps-netsuite-multiple-currencies]] — Multiple currencies with Stripe and NetSuite
- [[source-stripe-use-stripe-apps-netsuite-multiple-subsidiaries]] — Multiple NetSuite subsidiaries
- [[source-stripe-use-stripe-apps-netsuite-netsuite-initiated-refunds-setup]] — Set up the NetSuite-Initiated Refunds workflow
- [[source-stripe-use-stripe-apps-netsuite-onboarding]] — Prepare for NetSuite connector onboarding
- [[source-stripe-use-stripe-apps-netsuite-overview]] — Connector for NetSuite overview
- [[source-stripe-use-stripe-apps-netsuite-paid-out-of-band-setup]] — Set up the Paid Out of Band workflow in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-payment-linker-setup]] — Payment Linker workflow setup for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-revenue-recognition]] — Revenue recognition with the NetSuite connector
- [[source-stripe-use-stripe-apps-netsuite-setup-invoice-automation]] — Stripe Connector for NetSuite Invoice Automation setup for Stripe Billing and Invoicing, including customer invoice balance credits.
- [[source-stripe-use-stripe-apps-netsuite-setup-netsuite-initiated-payments]] — Set up NetSuite-initiated payment workflows
- [[source-stripe-use-stripe-apps-netsuite-setup-stripe-initiated-payments]] — Set up Stripe-initiated payments in Stripe Connector for NetSuite

#### Stripe activity in NetSuite

- [[source-stripe-use-stripe-apps-netsuite-stripe-charges-netsuite]] — Charges in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-connect-netsuite]] — Connect reconciliation in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-connector-add-ons]] — Install and configure the Stripe Connector Add-ons bundle for NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-customers-netsuite]] — Customers and customer balances in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-disputes-netsuite]] — Disputes in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-invoices-netsuite]] — Stripe Connector for NetSuite guide to syncing Stripe invoices, customer invoice balance adjustments and unpaid invoice closure.
- [[source-stripe-use-stripe-apps-netsuite-stripe-payouts-netsuite]] — Payouts in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-prices-coupons-netsuite]] — Prices and coupons in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-stripe-refunds-netsuite]] — Refunds in NetSuite
- [[source-stripe-use-stripe-apps-netsuite-sync-data]] — Sync Stripe data to NetSuite

#### Oracle OPERA

- [[source-stripe-use-stripe-apps-oracle-opera-configuration]] — Configure the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-installation]] — Install the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-overview]] — App for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-troubleshooting]] — Troubleshooting the app for Oracle Opera
- [[source-stripe-use-stripe-apps-oracle-opera-web-interface]] — Access and administer the Oracle Opera app web interface

#### Oracle Simphony

- [[source-stripe-use-stripe-apps-oracle-simphony-configuration]] — Configure the app for Oracle Simphony
- [[source-stripe-use-stripe-apps-oracle-simphony-installation]] — Oracle Simphony and Pay at Table app installation
- [[source-stripe-use-stripe-apps-oracle-simphony-overview]] — App for Oracle Simphony
- [[source-stripe-use-stripe-apps-oracle-simphony-web-interface]] — Oracle Simphony app web interface

### Stripe documentation S49

#### Oracle Xstore

- [[source-stripe-use-stripe-apps-oracle-xstore-installation]] — Oracle Xstore app installation
- [[source-stripe-use-stripe-apps-oracle-xstore-overview]] — App for Oracle Xstore
- [[source-stripe-use-stripe-apps-oracle-xstore-web-interface]] — Oracle Xstore app web interface

#### PrestaShop

- [[source-stripe-use-stripe-apps-prestashop]] — Module for PrestaShop
- [[source-stripe-use-stripe-apps-prestashop-configuration]] — Install and configure the Stripe module for PrestaShop

#### Salesforce Billing and extensions

- [[source-stripe-use-stripe-apps-salesforce-billing-extension]] — Salesforce Billing Extension
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-configuration]] — Salesforce Billing Extension configuration
- [[source-stripe-use-stripe-apps-salesforce-billing-extension-install]] — Install the Salesforce Billing Extension
- [[source-stripe-use-stripe-apps-salesforce-billing-bestpractices]] — Best practices for using Stripe with Salesforce Billing
- [[source-stripe-use-stripe-apps-salesforce-billing-configuration]] — Configure the Stripe app for Salesforce Billing

#### Salesforce B2C Commerce Cloud

- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud]] — App for Salesforce B2C Commerce Cloud
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-component-overview]] — Salesforce B2C Commerce Shopfront cartridge component overview
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-implementation-guide]] — Salesforce B2C Commerce implementation guide
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-testing]] — Testing the Salesforce B2C Commerce Cloud SFRA integration
- [[source-stripe-use-stripe-apps-salesforce-commerce-cloud-user-guide]] — Salesforce Commerce Cloud cartridge user guide

#### Salesforce Order Management

- [[source-stripe-use-stripe-apps-salesforce-order-management]] — App for Salesforce Order Management
- [[source-stripe-use-stripe-apps-salesforce-order-management-installation]] — Install the Stripe app for Salesforce Order Management
- [[source-stripe-use-stripe-apps-salesforce-order-management-overview]] — How the App for Salesforce Order Management works
- [[source-stripe-use-stripe-apps-salesforce-order-management-testing]] — Testing the app for Salesforce Order Management

#### SAP Digital Payments

- [[source-stripe-use-stripe-apps-sap-digital-payments]] — Adapter for SAP Digital Payments add-on

#### Shopify

- [[source-stripe-use-stripe-apps-shopify]] — Tax for Shopify
- [[source-stripe-use-stripe-apps-shopify-subscriptions]] — Stripe Subscriptions for Shopify setup and operations guide covering recurring billing, Stripe Sigma metadata tables and fulfillment under direct Stripe processing.

#### Shopware 6

- [[source-stripe-use-stripe-apps-shopware6]] — App for Shopware 6
- [[source-stripe-use-stripe-apps-shopware6-configuration]] — Install and configure the Stripe app for Shopware 6
- [[source-stripe-use-stripe-apps-shopware6-user-guide]] — Shopware 6 app user guide

#### Salesforce Platform

- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configuration]] — App for Salesforce Platform configuration
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-configure-events]] — Configuring events in the app for Salesforce Platform
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-installation-guide]] — App for Salesforce Platform installation
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-overview]] — App for Salesforce Platform overview
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-agnostic]] — Salesforce Platform AgnosticInvocable examples
- [[source-stripe-use-stripe-apps-stripe-app-for-salesforce-training-code-examples-invocations]] — Salesforce Platform app invocation examples

#### Stripe Billing Flows Extension

- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension]] — Billing Flows Extension for Salesforce Platform
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-configuration]] — Billing Flows Extension configuration for Salesforce
- [[source-stripe-use-stripe-apps-stripe-billing-flows-extension-install]] — Install the Billing Flows Extension for Salesforce Platform

#### Workflows for Slack

- [[source-stripe-use-stripe-apps-stripe-workflows-slack]] — Workflows for Slack

#### WooCommerce

- [[source-stripe-use-stripe-apps-woocommerce]] — Tax Extension for WooCommerce
- [[source-stripe-use-stripe-apps-woocommerce-configuration]] — Installing and configuring the Stripe Tax Extension for WooCommerce
- [[source-stripe-use-stripe-apps-woocommerce-troubleshooting]] — Testing and troubleshooting the Stripe Tax Extension for WooCommerce

#### Stripe Verified

- [[source-stripe-verified]] — Verified enrollment and tier benefits
- [[source-stripe-verified-verified-for-platforms]] — Verified for platforms

#### Visa Checkout

- [[source-stripe-visa-checkout]] — Visa Checkout deprecation and historical web integration

#### Webhooks

- [[source-stripe-webhooks]] — Stripe webhook receiving guide for snapshot and Clover+ thin handlers, Connect and organization scopes, signature verification, testing and delivery recovery.
- [[source-stripe-webhooks-migrate-snapshot-to-thin-events]] — Stripe webhook migration guide covering parallel snapshot and thin destinations, retry-safe key handling and snapshot retirement.
- [[source-stripe-webhooks-quickstart]] — Interactive Stripe webhook quickstart for thin notifications, signature verification, SDK retrieval and sandbox CLI event selection.
- [[source-stripe-webhooks-versioning]] — Stripe guide to snapshot webhook API version upgrades, creating a disabled Dashboard destination and preserving rollback retries.

#### Workbench

- [[source-stripe-workbench-event-destinations]] — Manage event destinations in Workbench
- [[source-stripe-workbench-guides]] — Workbench use cases
- [[source-stripe-workbench-health]] — Workbench health alerts and insights
- [[source-stripe-workbench-overview]] — Stripe Workbench Dashboard guide to tracing object changes, upgrading the account’s default API version and using Shell safely in live mode and sandboxes.
- [[source-stripe-workbench-shell]] — Shell and API Explorer

#### Workflows

- [[source-stripe-workflows]] — Workflows overview
- [[source-stripe-workflows-custom-actions]] — Custom actions in Workflows
- [[source-stripe-workflows-define-workflows]] — Stripe Dashboard Workflows guide covering list results, per-item loops and event waits with timeout and cancellation rules.
- [[source-stripe-workflows-loops]] — Loop over collections
- [[source-stripe-workflows-set-up]] — Set up workflows
- [[source-stripe-workflows-triggers]] — Stripe Workflows guide to choosing a trigger, scheduling runs, invoking on-demand workflows and checking outcomes.
- [[source-stripe-workflows-use-cases]] — Stripe Dashboard Workflows guide to large-payment Slack alerts, VIP customer tagging and Radar early fraud warning refunds or review.

#### Workload Identity Federation

- [[source-stripe-workload-identity-federation]] — Workload Identity Federation
- [[source-stripe-workload-identity-federation-aws]] — AWS Workload Identity Federation private-preview guide covering IAM role setup, Stripe service principals, Node.js and Ruby support, and Node.js testing.
- [[source-stripe-workload-identity-federation-google-cloud]] — Workload Identity Federation with Google Cloud

#### Training Scenarios

- [[source-stripe-worksheets]] — Training Scenarios

## [2026-11-08] Stripe S01 documentation curation

The approved S01 update revises 48 existing Billing/subscription source summaries and 31 existing concepts. Thirty-two November captures provide factual evidence; sixteen variant indexes remain navigation only while older functional guidance stays dated. No source pages were added. Start with [[stripe-subscriptions]], [[source-stripe-billing-apis]], [[source-stripe-subscriptions-migration-toolkit]], and [[stripe-usage-based-billing]].

## [2026-11-09] Stripe S02 documentation curation

The approved update revises 86 existing source summaries from 91 reviewed contributions and audits 29 existing concepts. New factual evidence and navigation-only captures stay distinct; historical raw references and dated qualifications remain. No source pages were added. See [[source-stripe-payment-links]], [[stripe-inapp-payments]], [[stripe-declines]] and [[stripe-crypto-onramp]].

## [2026-11-15] Stripe S03 documentation curation

The approved S03 update revises 98 existing source summaries from 97 raw contributions and audits 45 existing concepts. Fifty-four November captures provide factual evidence; 43 variant indexes remain navigation only while earlier functional guidance stays dated. No source pages were added and the recorded source count is unchanged. Start with [[stripe-bank-redirects]], [[stripe-bnpl]], [[stripe-checkout]], and [[stripe-customer-balance]].
