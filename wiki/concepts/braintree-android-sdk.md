---
title: "Braintree Android SDK"
type: concept
category: technology
tags: [braintree, android, mobile, kotlin, paypal, venmo, cards, 3d-secure]
---

## Braintree Android SDK

Braintree Android is a modular native SDK for accepting card and alternative payments in Android applications. Payment-specific clients create authorization requests, launch any required wallet, browser, or app-switch experience, and tokenize successful returns into Braintree payment-method nonces for server processing.

## Current Baseline

The first retained modular baseline is `braintree-android@5.30.0` at exact SHA `51f183a48557d0fd00eefa541712df0c4f21ee28`. It supports Android API 23+, Java 11, and Kotlin 1.9.10.

The source includes Card, PayPal, Venmo, Google Pay, Local Payment, SEPA, 3D Secure, Data Collector, Shopper Insights, PayPal Messaging, American Express, and UIComponents modules. Capability in source does not prove merchant or buyer eligibility.

## Redirect and Nonce Model

Redirect-capable modules use a request, launcher, and result pattern. The merchant application must preserve the pending payment request, handle the app-link or deep-link return, and then tokenize the successful result. The resulting nonce belongs to a Braintree server flow, not a direct PayPal Orders API integration.

## PayPal and Venmo Boundary

PayPal and Venmo are separate Braintree modules:

- PayPal supports checkout, vault, checkout-with-vault billing agreements, recurring-billing metadata, and optional PayPal app switch with browser fallback.
- Venmo supports the Venmo app or mobile browser, single-use and multi-use requests, and conditional vaulting with a customer-scoped client token.

Venmo is not a PayPal funding-source enum in this SDK. This Braintree Venmo path is also independent from `paypal/paypal-android@2.3.0`, which does not expose a native Venmo integration in its retained source.

## `5.31.0` PayPal App-Switch Device Context

Compared with the retained 5.30.0 baseline, `braintree-android@5.31.0` automatically adds device model and available/total memory to `app_switch_context.device_info` on the PayPal authorization request. This happens only after app-switch enablement survives installed-app/resolution checks and an app-link return URL exists. Memory values are integer conversions after division by 1024 squared. If ActivityManager is unavailable, the base request is returned unchanged.

This shared path serves checkout and vault authorization; it does not change nonce/server processing or guarantee that the PayPal server selects app switch. The new helper does not inspect hasUserLocationConsent; the existing separate DataCollector request still receives that flag. This code distinction is not a privacy/compliance conclusion. See [[source-github-braintree-android]].

> [!warning] Contradiction
> The 5.31.0 release notes report Browser Switch 3.6.0, while that exact snapshot's unchanged DEPENDENCIES.md lists 3.5.1. BraintreeCore/build.gradle uses the libs.browser.switch alias, but its version catalog is outside the capsule. The resolved version and dependency behavior are therefore not independently established. Both raw authorities are linked in [[source-github-braintree-android]]; no build or runtime test was performed.

## `5.32.0` Campaigns, Recommendations and Wallet Integration

`braintree-android@5.32.0` adds optional `PayPalCheckoutRequest.campaigns` (default empty), serialized as `paypal_campaigns` containing ID objects. Beta Shopper Insights v2 adds optional `CustomerSessionRequest.payPalCampaigns`, serialized as GraphQL `paypalCampaigns` for session create/update and recommendation generation with a request object. Empty lists are omitted. These inputs associate existing campaign IDs; they do not establish campaign provisioning, eligibility or a guaranteed offer.

Shopper Insights now checks a nonempty GraphQL `errors` array before reading `data` in session and recommendation parsers. It uses the first error's message, and existing API/client handling returns a Failure. `CustomerRecommendations.expiresAt` is an optional ISO-8601-documented string, not SDK-enforced expiration or automatic refreshing. Applications should handle failures and recommendation staleness separately; do not expose unsanitized upstream errors. The feature remains beta.

The vaulted Venmo nonce branch now reads `details.commonId` into `externalId` when present, fixing one previously empty-ID path. A later `payerInfo.externalId` assignment can overwrite it, so a nonempty ID is not guaranteed. Vault authorization requirements remain unchanged.

A new public `GooglePayLauncher(ActivityResultRegistry, LifecycleOwner, Context, callback)` constructor provides a Compose-compatible entry point without requiring the existing Fragment/Activity constructor. Its KDoc requires initialization before the owner's CREATED state and launch only once CREATED is reached. It is not a new composable payment button or proof of a tested Compose flow.

PayPal/Venmo client and button KDoc now specifies a bare deep-link fallback scheme matching AndroidManifest.xml, not a full URL; this delta does not add a runtime validator. See [[source-github-braintree-android]] and [[changelog-github-braintree-android]] for exact evidence and preserved 5.30.0/5.31.0 history, including the unresolved Browser Switch discrepancy. No SDK build or payment test was performed.

## `5.33.0` Compose Card Fields

`braintree-android@5.33.0` adds a Compose `CardFields` form for number, expiration and CVV, paired with `rememberCardFieldsController(authorization, request)`. The controller exposes isFormValid and submit(callback); submission copies the entered fields into the optional Card request, calls CardClient.tokenize and returns CardFieldsResult.Success with a nonce or Failure. Merchant server processing is still required; this is not a transaction, 3DS challenge or Drop-in replacement.

The application owns its submit button and should gate it with isFormValid: controller.submit itself does not guard against invalid fields or duplicate submission. Input sanitization, brand-aware lengths, focus advancement and blur-based validation share the existing card-field validation model. Display formatting is separate from raw card values; CVV digits are masked with a 1.5-second reveal of a newly typed digit.

The controller uses rememberSaveable/TextFieldValue.Saver for number, expiration and CVV and restores ViewModel validation state. These source-level mechanics are not proof of secure storage, compliance, successful process restoration or sensitive-data clearing; submit contains no field-clearing step. Multiple forms within the same default ViewModel owner are not shown to be isolated by this helper. Before deployment, inspect host saved-state/lifecycle handling rather than treat masking as protection of underlying data. See [[source-github-braintree-android]] and [[changelog-github-braintree-android]]. No Android build, UI or payment test was performed; older evidence and unresolved dependency gaps remain intact.

## `5.34.0` Launcher Keys and Google Pay Attempt IDs

`braintree-android@5.34.0` lets Google Pay and 3D Secure launchers register a custom `resultKey`. Give each live launcher in one Activity a different key and reuse that key after process recreation. The original constructors still use a fixed key per payment method. For a Fragment, register after its view exists and before `STARTED`.

Google Pay's optional `transactionId` identifies an attempt in the payment sheet request, not a callback, nonce or server idempotency key. The new SEPA registry constructor supports Compose hosts; they still need to preserve the pending mandate request and process its return. No PayPal or Venmo implementation changed. [[source-github-braintree-android]] [[changelog-github-braintree-android]]

> [!warning] Contradiction
> For Activity-based Google Pay and 3DS launchers the v5 migration guide uses `onCreate`, but the constructor comments say to register before Activity creation. Check the host lifecycle rather than applying the Fragment rule. See [[source-github-braintree-android]].

## `5.35.0` Wallet Returns and Pay Later

In `braintree-android@5.35.0`, a PayPal or Venmo browser return can reach the replacement launcher after Android recreates the Activity. A custom integration needs **both** a stable, per-launcher `resultKey` for the registry and the saved pending request string for Browser Switch. Re-register under the same key, call `restorePendingRequest` before `handleReturnToApp`, then tokenize a successful authorization. The managed Compose buttons perform this restoration internally. XML hosts must still save and supply the started request.

The new XML and Compose `PayLaterButton` use a `PayPalCheckoutRequest`, not a vault-only request. XML mutates `shouldOfferPayLater` on assignment; Compose does so on click. Give ordinary PayPal and Pay Later separate request objects. The flag requests an offer for qualifying buyers; it does not enable credit, vaulting or recurring billing. Venmo's existing multi-use, client-token and customer requirements remain unchanged.

Use the tokenization callback, not the loading indicator, to decide when a nonce is available. XML PayPal and Pay Later wait for that callback after a successful return; Compose and XML Venmo can re-enable earlier. A nonce still requires server processing. [[source-github-braintree-android]] [[changelog-github-braintree-android]]

> [!warning] Contradiction
> The 5.35.0 README's standard XML snippets use `setLaunchCallback` and `buttonColor`. The actual properties are `payPalLaunchCallback` and `venmoLaunchCallback`; the resource attribute is `paymentButtonColor`. Treat the snippets as illustrative. See [[source-github-braintree-android]].

## Drop-in Boundary

Website customization guidance warns against enabling Vault Manager for recurring-billing integrations because customers could delete payment methods associated with subscriptions. This is a Drop-in configuration warning, not evidence of subscription cancellation behavior or exact package compatibility. [[source-braintree-drop-in-customization-android-v5]]

`drop-in@6.17.0` is a separately versioned prebuilt UI pinned to Braintree Android `4.50.0`, not the retained modular `5.30.0` source. It presents eligible cards, PayPal, Venmo, and Google Pay and returns a nonce plus device data for server processing.

At this Drop-in baseline, PayPal defaults to vaulting, Venmo defaults to single use, and Venmo visibility requires remote enablement plus an available Venmo app switch. Saved-method retrieval and deletion require a customer-scoped client token. These statements must not be replaced with newer modular-SDK behavior without a compatible Drop-in release.

### Drop-in v6 lifecycle at `default-branch@279ec67`

Braintree deprecated Android Drop-in v6 on **October 1, 2026**. The notice ends SDK updates but allows one year of processing support. On **October 1, 2027** assistance ends and Braintree may suspend processing at any time. Migrate to the modular Braintree Android SDK before then. This README revision does not release `6.17.1` or change the `drop-in@6.17.0` dependency on Braintree Android 4.50.0. [[source-github-braintree-android-drop-in]] [[changelog-github-braintree-android-drop-in]]

> [!warning] Contradiction
> **Dates reconciled 2026-12-28.** The README notice and v6 table at `279ec67` replace the September dates and Inactive label at `72c0586` and `55fc0bd`. They agree with the [[source-braintree-docs-guides-drop-in-overview-android-v5|December overview]] and [[source-braintree-docs-start-hello-client-android-v5|client setup guide]]. The July 2025/2026 dates in the older [[source-braintree-3d-secure-advanced-options-android-v5|3DS capture]] are historical, not evidence that payments stopped.

### Historical Drop-in lifecycle at `default-branch@72c0586`

The Android Drop-in repository's exact 2026-04-23 commit `72c05861a0e903e19bc9baca8bc0740b0b1ed57c`, collected and delta-ingested on 2026-10-20, adds a README notice scheduling deprecation for 2026-09-01 and unsupported status for 2027-09-01. The notice says updates stop at deprecation, processing support continues for one year, and processing can be suspended at any time once unsupported. It recommends migration to the separately versioned modular Braintree SDK. These are captured policy statements, not an observed payment outage or a tested replacement integration. [[source-github-braintree-android-drop-in]]

> [!warning] Contradiction
> The older retained `6.17.0` README listed v6 as Active with dates TBA and an invalid certificate-expiry date of June 31, 2025. The pinned later README supplies the 2026/2027 lifecycle dates and changes the certificate warning to March 30, 2026 for Drop-in 5.4.2 through 6.15.0, directing upgrades to 6.16.0+. As of this 2026-10-20 ingest, the scheduled deprecation date has passed, although the captured table still says Inactive. Preserve that stale wording as historical evidence; do not interpret it as extending support or as a new modular-SDK version requirement. The same discrepancy is recorded in [[source-github-braintree-android-drop-in]].

HEAD build metadata says `6.17.1-SNAPSHOT`, not a new stable release; the accepted release baseline remains `drop-in@6.17.0`. This boundary changes README/build metadata, not payment implementation, and still pins Braintree Android modules to 4.50.0. Its unchanged v6 migration guide describes Drop-in v5-to-v6 migration, not migration from Drop-in to the modular SDK. Earlier nonce, vaulting and dependency boundaries remain intact. [[changelog-github-braintree-android-drop-in]]

### Drop-in Tooling at `default-branch@55fc0bd`

The later October 20, 2026 commit `55fc0bd3a43299af800a5d94a71f8c9853069818`, ingested October 29, changes only root/library Gradle tooling: Dokka becomes 1.9.20, both doc-plugin configurations declare jsoup 1.23.1/freemarker 2.3.35, two old publishing classpath entries disappear, and test-only JUnit becomes 4.13.2. Braintree Android remains pinned to 4.50.0, Android API levels remain 34/21/35, and project metadata remains 6.17.1-SNAPSHOT. This is not a new stable Drop-in release or a change to payment APIs/implementation. Dependency resolution and Android/device/payment behavior were not executed. [[source-github-braintree-android-drop-in]] [[changelog-github-braintree-android-drop-in]]

> [!warning] Contradiction
> October 20 tooling maintenance came after both the September 1, 2026 date in that commit's README and the corrected October 1, 2026 deprecation date at `279ec67`. The Gradle changes did not extend SDK support, release a new version or establish merchant payment availability. [[source-github-braintree-android-drop-in]]

## Version Boundary

Release `5.30.0` makes the principal Kotlin suspend functions public, removes the unsupported Visa Checkout module, deprecates its remaining configuration fields, targets Android API 37 for compilation, and fixes PayPal/Venmo button sizing. Historical migration and removal notes remain context until their exact versions are separately retained.

## Related

For the corrected dates and the earlier schedule, see [[source-github-braintree-android-drop-in|Android Drop-in lifecycle]] and the [[source-braintree-docs-guides-3d-secure-step-by-step-integration-android-v5|December 3DS guide]]. The unsupported date is not an automatic payment cutoff.

- [[source-braintree-docs-guides-drop-in-overview-android-v5]] - 2026-12-26 · Drop-in overview on the Android v5 documentation path. Android SDK v5 excludes Drop-in UI. See the Hello Client guide for the v4 setup route and the migration warning.
- [[source-braintree-docs-guides-hosted-fields-overview-android-v5]] - 2026-12-26 · Android v5 Hosted Fields overview limits Hosted Fields to JavaScript, directs Android developers to Card Fields and requires the PayPal privacy disclosure at or before collection
- [[source-braintree-docs-start-hello-client-android-v5]] - 2026-12-26 · Android v5 client setup guide excluding Drop-In UI, directing developers to v4 setup documentation and covering certificate upgrades and Drop-in migration deadlines

- [[source-braintree-docs-guides-hosted-fields-styling-android-v5]] - 2026-09-16 Android v5-routed styling-page snapshot whose captured body only says Hosted Fields is available for JavaScript; route/body mismatch evidence, not native Android styling behavior, current exact-package support, hosted rendering, tokenization or payment execution


- [[source-braintree-docs-guides-hosted-fields-examples-android-v5]] - 2026-09-16 Android v5-routed Examples snapshot whose retained body only says Hosted Fields is available for JavaScript; route/body mismatch evidence, not native Android examples, exact-package support, current availability or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-events-android-v5]] - 2026-09-16 Android v5-routed website snapshot whose only substantive body statement says Hosted Fields is available only for JavaScript; route and availability navigation only, not native Android Hosted Fields event behavior, current exact-package support, lifecycle or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-faq-android-v5]] - 2026-09-16 Android v5-routed troubleshooting/FAQ snapshot whose captured body only says Hosted Fields is available for JavaScript; route/body mismatch evidence and navigation, not an Android FAQ, native API, current exact-package support or payment-execution proof

- [[source-braintree-docs-guides-hosted-fields-upgrading-from-custom-android-v5]] - 2026-09-16 Android v5-routed website snapshot whose captured body only says Hosted Fields is available for JavaScript; route/body mismatch evidence, not native Android behavior or current exact-package support

- [[source-braintree-docs-guides-paypal-mobile-checkout-android-v5]] - 2026-09-16 Android v5-routed website snapshot of cross-platform PayPal Mobile Checkout eligibility, captured Android/iOS version floors, regional standard-web fallback, and Drop-in/JavaScript, point-of-sale and multi-seller exclusions; not current package support, exact native/GitHub behavior, merchant or buyer eligibility, server lifecycle, or payment-execution evidence

- [[source-braintree-docs-guides-paypal-paypal-credit-android-v5]] - 2026-09-16 deprecated Android v5-routed website overview of PayPal Credit checkout presentment and PayPal integration prerequisites; its generic body and unread `3.17.2` Javadoc navigation do not establish current Android SDK support, account enablement, financing availability, server processing or payment execution

- [[source-braintree-docs-guides-paypal-paypal-sdk-migration-guide-android-v5]] - 2026-09-16 Android v5-routed website snapshot whose retained body is only a JavaScript v3 custom PayPal migration availability notice that explicitly excludes Android, iOS, Drop-in, JavaScript v2 and new web integrations; not an Android migration procedure, current SDK-support evidence or exact-version implementation evidence

- [[source-braintree-docs-deprecated-client-side-encryption-android-library]] - 2026-09-16 historical website snapshot for the deprecated Android client-side encryption library, its jar/library-project installation routes, and quick-start field-encryption example; not current Android SDK or GitHub support, server-flow, or payment-execution proof

- [[source-braintree-docs-guides-google-pay-configuration-android-v5]] - 2026-09-16 Android v5-routed website configuration guide for environment-specific Control Panel enablement, merchant-account activation routing, separate Google production work and PayPal-via-Google-Pay dual enablement; preserves a dated mobile-certificate warning and is not exact-package, current account/eligibility, client/server lifecycle or payment-execution proof

- [[source-braintree-docs-guides-google-pay-testing-go-live-android-v5]] - 2026-09-16 Android v5-routed Google Pay testing/go-live snapshot for sandbox nonce behavior, production Control Panel enablement and Google's separate production-access/app-review route; preserves a dated mobile-certificate warning and is not current eligibility, enablement, exact package/runtime, review-approval or payment-execution proof

- [[source-braintree-docs-guides-paypal-checkout-with-vault-android-v5]] - 2026-09-16 Android v5-routed website guide for one checkout that both charges and requests Billing Agreement consent for future merchant-initiated payments, with optional recurring detail fields and documented exclusions; not current exact-package support, eligibility, enablement, runtime or payment-execution proof

- [[source-braintree-docs-guides-shopper-insights-android-v5]] - 2026-09-16 Android v5-routed Shopper Insights beta guide for customer-session creation/update and consent-conditioned PayPal-or-Venmo recommendation retrieval, required Client Token initialization, recommendation presentment and presented/selected event calls; preserves the captured mobile-certificate warning and is not current availability, customer-eligibility, recommendation, event-receipt or payment-execution proof

- [[source-braintree-docs-guides-unionpay-client-side-android-v5]] - 2026-09-16 Android v5-routed website guide for UnionPay card-capability checks, client-token authorization, conditional SMS enrollment and tokenization; preserves post-enrollment field immutability and validation conditions, and is not current environment, certificate, package-support, eligibility or payment-execution proof

- [[source-braintree-docs-guides-google-pay-client-side-android-v5]] - 2026-09-16 Android v5-routed website guide for Google Pay readiness gating, authorization-request launch and callback tokenization into a nonce; preserves a request-versus-result tokenization wording mismatch and dated mobile-certificate warning, and is not current package-support, merchant/device eligibility, server-transaction, or payment-execution proof

- [[source-braintree-docs-guides-paypal-messaging-android-v5]] - 2026-09-16 Android v5-routed website guide for eligible merchants adding Pay Later offer messaging with request/view rendering and optional lifecycle callbacks; excludes Drop-in and preserves internal constructor/callback naming conflicts; not current package-support, merchant-eligibility, offer-availability, credit-approval or payment-execution evidence

- [[source-braintree-docs-guides-paypal-pay-later-offers-android-v5]] - 2026-12-26 · Android v5 guide to PayPal Pay Later eligibility, the XML and Compose checkout button from SDK 5.35.0, and the manual request flag

- [[source-braintree-docs-guides-paypal-client-side-android-v5]] - 2026-09-16 Android v5-routed website guide for PayPal account/return-routing prerequisites, direct client initialization, and SDK-managed XML or Compose button tokenization into a nonce; includes a dated mobile-certificate warning and is not current package-support, eligibility, or payment-execution proof

- [[source-braintree-docs-guides-paypal-testing-go-live-android-v5]] - 2026-09-16 Android v5-routed Braintree PayPal testing/go-live snapshot for mocked versus linked sandbox testing, eligibility-conditioned app-switch fallback, sandbox/production isolation, server credential transition and limited real-payment production checks; not current eligibility, SDK/runtime behavior, linked-account state or execution/settlement/deposit proof

- [[source-braintree-docs-guides-paypal-recurring-payments-android-v5]] - 2026-09-16 Android v5-routed website guide for constructing a PayPal recurring Billing Agreement request with plan metadata and routing its token to later Braintree server payment operations; not current package-support, direct PayPal or transaction-outcome evidence

- [[source-braintree-docs-guides-venmo-client-side-android-v5]] - 2026-09-16 Android v5 website guide for SDK-managed buttons and custom Venmo request/launch/return/tokenization, with usage-scoped consent and vaulting, order-summary compliance, device-data and server-handoff conditions; not current SDK support or payment-execution proof

- [[source-braintree-docs-guides-paypal-checkout-with-paypal-android-v5]] - 2026-09-16 Android v5 website guide for PayPal one-time checkout request, launch, activity-return handling, tokenization and eligibility-conditioned app-switch browser fallback; nonce receipt is a client handoff, not current package-support or transaction-lifecycle proof
- [[source-braintree-premium-fraud-management-tools-client-side-android-v5]] - Android v5-routed Data Collector guide for device-data collection, server-request handoff, consent and location-disclosure responsibility, plus a historical mobile-certificate notice; not current package-support or named fraud-product evidence
- [[source-braintree-3d-secure-advanced-options-android-v5]] - 2026-12-26 · Android v5 advanced 3DS guide covering issuer challenge requests, client liability flags, eligible Google Pay cards, SCA exemptions and data-only verification
- [[source-braintree-drop-in-customization-android-v5]] - Android v5-routed Drop-in customization guide for saved-method, Vault Manager, card-form, and fraud-tool configuration; source-specific lifecycle and package-version boundaries apply
- [[source-braintree-drop-in-setup-and-integration-android-v5]] - Android v5-routed Drop-in setup snapshot for client authorization, method-specific prerequisites, customer-scoped saved-method lookup, browser-switch overrides, and its source-specific 2026/2027 lifecycle notice; not proof of modular v5 package compatibility or current support

- [[source-braintree-credit-cards-client-side-android-v5]] - 2026-12-26 · Android v5 Card Fields for XML views and Jetpack Compose, the guide’s `ui-components` 5.29.0+ requirement and nonce handoff

> [!info] Component and feature versions
> The December 26 website guide gives 5.29.0 as the first SDK release with `ui-components` (line 34). The retained Android release history places Compose Card Fields in 5.33.0. The component minimum alone does not establish Compose availability. See [[source-braintree-credit-cards-client-side-android-v5]].

- [[source-braintree-authorization-tokenization-key-android-v5]] - historical Android v5 client-authorization guide for static reduced-privilege tokenization keys, their lifecycle, environment binding, and capability limits; not current SDK-support evidence
- [[source-braintree-client-sdk-setup-android-v5]] - historical Android client SDK v5 setup snapshot for captured environment requirements, modular dependencies, return routing, authorization choices, and the dated mobile-certificate warning; not current package support
- [[source-braintree-client-sdk-migration-android-v5]] - historical website guide for migrating Braintree Android SDK v4 integrations to v5; not current package-support evidence
- [[source-braintree-client-sdk-deprecation-policy-android-v5]] - historical website-policy snapshot for Android client-SDK semantic versioning, release-time platform support, and status/deprecation-date lookup; current package support remains under separate GitHub evidence
- [[source-braintree-paypal-messaging-javascript-v3]] - snapshot route whose retained body states Pay Later Messaging availability for merchants using the latest native iOS and Android SDKs, requires native-app integration eligibility and excludes Drop-in

- [[source-github-braintree-android]] - cumulative exact-SHA implementation evidence
- [[changelog-github-braintree-android]] - package-qualified release ledger
- [[source-github-braintree-android-drop-in]] - independently versioned prebuilt Android Drop-in baseline
- [[changelog-github-braintree-android-drop-in]] - package-qualified Android Drop-in release ledger
- [[braintree-web-sdk]] - independently versioned browser SDK
- [[braintree-web-drop-in]] - independently versioned prebuilt browser UI
- [[paypal-android-sdk]] - standalone PayPal Android SDK and Venmo contradiction boundary
- [[braintree]] - company page
