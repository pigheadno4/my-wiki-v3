---
title: "GitHub: stripe/stripe-terminal-android"
type: source
date_ingested: 2026-08-31
date_updated: 2026-12-30
original_format: github-repo
raw_files:
  - "github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/manifest.json"
  - "github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/manifest.json"
  - "github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/manifest.json"
  - "github/stripe/stripe-terminal-android/snapshots/2026-10-26-abb16f5/manifest.json"
  - "github/stripe/stripe-terminal-android/snapshots/2026-10-26-846d401/manifest.json"
  - "github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/manifest.json"
tags: [stripe, terminal, android, kotlin, java, mobile, sdk, card-present, tap-to-pay, offline-payments, github-repository]
---

## Overview

`stripe/stripe-terminal-android` distributes Stripe's proprietary Android SDK for custom in-person checkout. This cumulative page establishes the approved `stripeterminal@5.8.0` baseline at exact commit `b3de15b57201df0aa0e0235ccbe8e81bf9abaa8f` from generated public API documentation, the open-source Kotlin and Java examples, support policy, and release history.

Additive ingests on 2026-10-26 preserve the 5.8.1/5.8.2 maintenance deltas and the full 6.0.0 major boundary. General sections retain the historical v5 baseline; the explicit v6 section below qualifies incompatible APIs and defaults without replacing older knowledge.

Repository: <https://github.com/stripe/stripe-terminal-android>

## Evidence Boundary

- Stripe states that the SDK implementation is proprietary and closed source. The retained generated API documentation defines the public contract, while the example applications show integration patterns rather than internal runtime behavior.
- The initial v5 capsule retains 447 files and assigned 88 evidence paths. The 6.0.0 capsule retains 450 files; its approved full assignment expands to 94 paths. Tests and proprietary implementation source are not evidence here. The focused-reading exception is documented per release below.
- API presence does not prove merchant eligibility, country or currency availability, preview access, device certification, reader firmware compatibility, or account configuration.
- SDK callbacks do not independently prove capture, settlement, or fulfillment. Manual-capture integrations must notify their backend to capture and reconcile authoritative server-side state.

## Package Status

| Package | Latest ingested release | Exact SHA | Evidence status |
| --- | --- | --- | --- |
| `com.stripe:stripeterminal` v6 | `6.2.0` | `523074fa8dd5108c074054331800e9396ab1b156` | Full additive, including five API supplements; 6.1.0 and earlier history preserved |
| `com.stripe:stripeterminal` v5 | `5.8.2` | `abb16f502cbe0fcc82f673c246c86c883a5c2fdc` | Approved delta; 5.8.0/5.8.1 preserved |

This table reports wiki ingest progress, not the latest release published upstream.

## Platform and Installation (v5 Baseline)

- The SDK supports Android API level 26 and later, Kotlin, and Java 8. Decreasing `minSdkVersion` does not bypass Stripe's runtime API-level validation.
- Standard reader integrations use `implementation("com.stripe:stripeterminal:5.8.0")`.
- Tap to Pay replaces that dependency with matching versions of `com.stripe:stripeterminal-taptopay:5.8.0` and `com.stripe:stripeterminal-core:5.8.0`. Mixed Terminal artifact versions are unsupported.
- The Kotlin example also uses the optional `stripeterminal-ktx` module, introduced in version 5 for suspend wrappers around asynchronous Terminal APIs.

## Android Permissions and Lifecycle

Location access must remain enabled for reader use and payments. At `5.8.0`, `ACCESS_COARSE_LOCATION` is sufficient for SDK location reporting. The SDK declares its reader-discovery Bluetooth permissions; applications that derive physical location from Bluetooth scans or otherwise need precise location must explicitly declare and request their own fine-location permissions.

The SDK is application-lifecycle aware. A custom `Application` subclass must call `TerminalApplicationDelegate.onCreate(this)` from `Application.onCreate`, and the manifest must name that subclass. The Java and Kotlin examples request location and relevant Bluetooth permissions before initializing Terminal.

## Initialization and Backend Boundary

Initialize the singleton with `Terminal.init(...)` using the application context, a log level, a `TokenProvider`, a `TerminalListener`, an optional `OfflineListener`, and a `LocaleConfig`. The overload without `LocaleConfig` is deprecated. `Terminal.getInstance()` is valid only after initialization.

The example backend supplies `/connection_token`, `/create_location`, `/capture_payment_intent`, and `/cancel_payment_intent`. Secret-key operations and authoritative reconciliation remain server responsibilities. Switching account context requires disconnecting the reader, clearing cached credentials while disconnected, changing backend identity, and acquiring a token for the new account.

## Reader Discovery and Connection

The retained examples route among Bluetooth, internet, Tap to Pay, and USB discovery. Mobile and Tap to Pay readers require a Stripe Terminal Location. `discoverReaders` returns a cancelable operation; `easyConnect` combines discovery and connection for supported flows.

Applications must model discovery, connection, reconnecting, disconnection, and reader-software update states explicitly. One Terminal instance connects to one reader and performs one operation at a time. Reader discovery and successful connection do not by themselves prove the merchant or device is eligible for every exposed reader type.

## Payment Lifecycle

Two payment patterns coexist:

1. Split flow: create or retrieve a PaymentIntent, call `collectPaymentMethod`, then call `confirmPaymentIntent`.
2. Combined flow: call `processPaymentIntent`, introduced in version 5 to combine collection and confirmation.

The examples create or retrieve the Intent through the SDK, collect and confirm it, and then call the merchant backend to capture when the confirmed Intent is in a manual-capture state. Unknown callback outcomes require server-side retrieval before retrying or creating a replacement payment.

Collection configuration controls customer cancellation, offline behavior, tipping, and whether the PaymentIntent is updated with collected details. Reader cart-display data is presentational and does not determine the amount charged.

## Saving Payment Details

SetupIntents support split `collectSetupIntentPaymentMethod` plus `confirmSetupIntent` and combined `processSetupIntent` flows. The integration must obtain cardholder consent and provide `AllowRedisplay`; collection alone is not evidence that a reusable PaymentMethod was stored or attached to the intended Customer.

The SDK can create or retrieve SetupIntents, cancel an in-progress SetupIntent, and forward offline SetupIntents when supported. Customer ownership and later off-session charging remain backend concerns.

## Refunds (v5 Baseline)

`processRefund` is the maintained combined path for in-person refund flows. The older `collectRefundPaymentMethod` and `confirmRefund` split methods remain in the API but are deprecated. Ordinary refunds that do not require cardholder presence remain server-side or Dashboard operations.

Refund failures and timeouts require reconciliation rather than blind retries. API availability does not remove payment-method-specific requirements such as in-person Interac refund handling.

## Offline Payments

The SDK exposes offline status, an `OfflineListener`, per-collection offline behavior, simulated offline configuration, and forwarding callbacks. The Java and Kotlin examples record forwarded offline PaymentIntents, then call their backend to capture when the forwarded Intent requires capture and no further upload is pending.

Offline Intents may begin without a Stripe ID, so applications need durable local and merchant identifiers for reconciliation. Clearing app data can remove unresolved local evidence. Version `5.7.0` fixed a data-loss bug introduced in `5.6.0` that could permanently delete stored offline payments when upgrading from `4.1.0` or earlier; affected integrations should upgrade directly to a fixed version rather than deploying `5.6.0` as an intermediate step.

## Tap to Pay on Android

Tap to Pay has its own matched Maven artifacts and discovery/connection path. The API also exposes Tap to Pay UX configuration. Device certification, Android version, NFC, Google Mobile Services, hardware security, security-patch age, merchant country, and account enablement remain external prerequisites that this repository capsule does not prove.

Version `5.8.0` fixes PIN collection failures on certain device models. That fix is patch-specific and does not establish universal PIN or Tap to Pay availability.

## Reader Operations and Updates

The public surface supports available-update installation, reader update callbacks, reader settings, printing, reboot, barcode scanning, display updates, structured input collection, and preview data collection. Integrations must keep update progress and completion visible and must not assume every reader supports every operation.

At `5.8.0`, supported readers expose current and maximum buzzer volume and accept low, high, or exact values. Printing can fail with `PRINTER_LOW_BATTERY`. These symbols do not prove support on a particular deployed reader or firmware version.

## Version History

### `stripeterminal@5.8.0`

Adds low-battery printing failure, buzzer-volume settings, coarse-location sufficiency, and revised Bluetooth manifest declarations. It fixes initialization crashes on unsupported Android Keystore implementations, slow-network reader-update timeouts, and Tap to Pay PIN failures on some devices.

### Version 5 Major Boundary

Version `5.0.0` introduced combined payment, SetupIntent, and refund process APIs; Kotlin coroutine wrappers; `easyConnect`; and an explicit `RECONNECTING` state. It also changed initialization, credential clearing, connected-reader timing, customer-cancellation defaults, cancellation completion, and several configuration names. Upgrading from 4.x requires a migration review rather than a package-number substitution.

### Accumulated `5.1.0--5.7.0` Context

The retained history adds mobile-reader QR payments, locale-configured API errors, overcapture status, Tap to Pay surcharging preview, and numerous reader, cancellation, offline-forwarding, generated-card, and Keystore fixes. These are cumulative-history findings from the `5.8.0` snapshot, not exact repository comparisons for every intermediate release.

## Support Lifecycle

Major versions receive roughly one year each of active development, maintenance, and deprecation before hard blocking. The retained schedule places 5.x in active development with patch support through October 2027 and a hard block in October 2028. Version 4.x is in maintenance and is scheduled for hard block in October 2027; versions 1.x through 3.x are scheduled for hard block in January 2027.

After a hard block, affected versions cannot discover or connect readers or process payments. Tap to Pay can require upgrades sooner than the general schedule.

## Integration Guidance

- Keep ConnectionToken creation, capture, cancellation, and authoritative reconciliation on the backend.
- Request Android permissions before Terminal initialization and keep the application delegate wired for the whole process lifecycle.
- Persist identifiers needed to reconcile unknown and offline outcomes before retrying.
- Treat reader type, firmware, device certification, country, account enablement, and preview enrollment as runtime prerequisites separate from API symbols.
- Review migration notes before every major upgrade and avoid Android `5.6.0` as an intermediate upgrade for installations with offline records from `4.1.0` or earlier.
- Test Java or Kotlin callbacks, cancellation, background transitions, disconnect/reconnect, required updates, offline forwarding, capture, and physical-reader behavior independently.

## `stripeterminal@5.8.1` Tap to Pay Delta

Delta-ingested 2026-10-26 from 5.8.0 at SHA `846d401d1f7bc686a2c12d6def4342471c25a625`, release date 2026-09-14. The exact-SHA changelog announces China UnionPay payment-method support in Hong Kong for Tap to Pay on Android. This does not establish broader geographic availability, card/device/account eligibility, or inspected proprietary implementation.

There are 341 modified and 106 unchanged retained files. All 337 modified generated API pages are byte-identical to the prior version after replacing only the release version string. Other changes are the changelog, README dependency examples and the Java/Kotlin Gradle dependency versions; retained application implementation is unchanged. Keep Tap to Pay/core artifacts matched, now at 5.8.1, and preserve the Android API 26 minimum and existing permission/lifecycle obligations.

User-approved focused reading fully covered changed authored files, new changelog text, affected prior code and cumulative wiki history; version-only docs, unchanged history and inventories were checked mechanically. Both 447-file snapshots match their hashes/sizes; prior raw changelog history from 5.8.0 is identical. No SDK build, emulator/device, reader or payment execution. All prior wiki knowledge remains.

### Located Grounding

Under `raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-846d401/files/`:

- `CHANGELOG.md:12`: "Added China Union Pay payment method support in Hong Kong for Tap to Pay on Android."
- `README.md:9`: "The Stripe Terminal Android SDK is compatible with apps supporting Android API level 26* and above."
- `Example/javaapp/build.gradle.kts:46`: `val stripeTerminalVersion = "5.8.1"`.

## `stripeterminal@5.8.2` UnionPay Maintenance Delta

Delta-ingested 2026-10-26 after 5.8.1 completed, SHA `abb16f502cbe0fcc82f673c246c86c883a5c2fdc`, released 2026-10-02. The exact-SHA changelog reports a fix for payment failures with China UnionPay cards in Tap to Pay. It does not announce new countries or a public API migration. This is a proprietary SDK fix statement, not a locally reproduced transaction result.

As in 5.8.1, 341 retained files are modified and 106 unchanged; all 337 changed API pages differ only by release version strings, and other changes are README, two example Gradle files and changelog. Matched artifacts advance to 5.8.2. The changelog also edits the old 5.8.1 wording from "Union Pay" to "UnionPay"; this spelling correction is not a newly introduced capability. The original quote and historical attribution above remain intact.

Focused reading covered all changed authored content, affected prior code, comparison and cumulative wiki history. Raw hashes, version-only docs and generated inventories were mechanically verified. Historical raw changelog differs only by that spelling correction plus the new entry. No SDK/device/payment execution; all prior knowledge preserved.

### Located Grounding

Under `raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-abb16f5/files/`:

- `CHANGELOG.md:11`: "Fixed an issue that caused payment failures for China UnionPay cards."
- `README.md:29`: `implementation("com.stripe:stripeterminal:5.8.2")`.
- `Example/javaapp/build.gradle.kts:46`: `val stripeTerminalVersion = "5.8.2"`.

## `stripeterminal@6.0.0` Additive Full Ingest

Full-ingested 2026-10-26 after completing both patch ingests, exact SHA `0829be9e77842bc12a6ba56d64fd152b53506025`, released 2026-10-07. This is additive public API/example knowledge; it is not proprietary runtime inspection or a successful SDK/device/payment test. All older source sections, quotes and release identities remain available.

### Reading and Evidence Boundary

Relative to 5.8.2: 341 modified, eight added, five removed and 101 unchanged retained files. Effective full assignment: 94 paths / 6,520,286 bytes, including a 5,166,982-byte generated comparison. The user approved focused reading for all three releases: fully read changed authored files, semantic API changes, affected prior code, new changelog material and cumulative wiki history; mechanically verify unchanged/version-only evidence, history and generated inventories/diffs. The review covered all changed authored files, including event/model files outside the normal reading selectors, all 105 current API pages with changed main-content text and the five removed prior pages. HTML was parsed structurally for content reads; exact raw HTML and the original diff remain immutable.

All 1,791 retained files across baseline and three updates match size, SHA-256 and Git blob IDs. New release bodies only contain dependency instructions and links to mutable master; version claims below instead use the exact-SHA raw changelog, API pages and example evidence.

Some announced model/configuration types are outside this bounded capsule. Their migration summaries are attributed to the exact release changelog, not a claim to have inspected every property or proprietary implementation. Deep implementation questions may require a separately approved exact-SHA supplement. No new collection or registry policy was introduced during ingest.

### Android Build, Permissions and Lifecycle

The release requires compile SDK 35+ and says SDK dependencies move to Kotlin 2.3.21. This is not a requirement for every device to run Android 15: retained README and example build settings still specify minimum API 26. Standard Terminal and Tap to Pay/core artifacts must stay version-matched, now at 6.0.0. The example still targets Java 8 bytecode.

`Terminal.init` now requires `LocaleConfig`; the old overload without it is removed. The Java example explicitly supplies `LocaleConfig.HardcodedLocale.Builder("en-US").build()`. Location permission and `TerminalApplicationDelegate` lifecycle wiring remain necessary. Tap to Pay's deprecated location-ID connection constructor is removed; use `TapUseCase.Pay(locationId)` for that use case.

Tap to Pay adds a `MODIFY_AUDIO_SETTINGS` permission requirement so payment audio is not muted. The retained app manifests do not explicitly declare it; no merged SDK manifest or runtime permission proof was produced, so absence there alone does not prove that the final app lacks it. Review the merged manifest in a real integration. Consumer Proguard changes are upstream release statements, not locally validated shrinker results.

### Capture Default and Example Caution

SDK-side `PaymentIntentParameters.Builder` changes its default to `CaptureMethod.AutomaticAsync`, replacing `Manual`. Explicit Manual is required for receipt tipping and incremental/extended authorization. The Java and Kotlin event fragments now explicitly select Manual when extended/incremental authorization is requested. This builder change does not retroactively redefine every backend-created PaymentIntent.

> [!warning] Contradiction
> The v6 changelog specifies automatic-async capture, but retained `confirm-payment-intent.html` still unconditionally says confirmation only authorizes and requires synchronous backend capture; `PaymentIntent.captureMethod` documentation lists only automatic/default and manual. Those old descriptions are incomplete for the new builder default. Apply manual-flow guidance only where appropriate, choose capture explicitly and inspect authoritative state. [[stripe-terminal]] records the reciprocal conflict.

The Java event example's successful process callback calls `ApiClient.capturePaymentIntent` whenever an Intent ID exists, without checking `REQUIRES_CAPTURE`. That code is unchanged around the new default, so it must not be copied as universally correct for automatic-async payments. This is a static integration risk, not a reproduced SDK defect or proof of a duplicate charge. The changed Kotlin event flow stores the processed Intent rather than capturing inline; it is not evidence that every manual payment has been captured. Backend reconciliation and fulfillment checks remain mandatory.

`TerminalRepository` in the retained Kotlin example is an in-memory Intent/refund ledger with merchant metadata, not durable backend storage. Its transaction IDs aid local lookup but do not alone establish restart-safe reconciliation of offline/unknown payments.

### Consent and Data-Model Migration

| Area | v6 migration |
| --- | --- |
| SetupIntent consent | `allowRedisplay` moves into required `CollectSetupIntentConfiguration`; pass `config` to collect or `collectConfig` to process. The demos construct `Builder(AllowRedisplay.ALWAYS)`; real consent must determine the value. The separate method argument/default empty configuration is removed. |
| Charges/invoice | Replace `getCharges()` with nullable `latestCharge`/`latestChargeId`; invoice relationship must be retrieved through the server API. The ledger-card example uses `latestCharge` for card brand/last4. |
| Card-present parent models | Release notes split the top-level type into reusable `PaymentMethod.CardPresent` and transaction-specific `Charge.CardPresent`. Instrument details keep networks, add brandProduct and nullable expiry; transaction details retain receipt and authorization-lifecycle information, not instrument networks. |
| SetupAttempt details | `SetupIntentPaymentMethodDetails` and `SetupIntentCardPresentDetails` become `SetupAttemptPaymentMethodDetails` and `SetupAttemptCardPresentDetails`; the detail type property becomes public per note. |
| Refund models | `RefundParameters` becomes `ProcessRefundParameters`, including `ByChargeId`/`ByPaymentIntentId`; `Refund.id` is nullable. |
| Reader support/errors | `ReaderSupportResult.NotSupported` exceptions are restricted to TerminalException per note. General `READER_BATTERY_LOW` replaces printer-specific low battery. |

Many regenerated model pages stop displaying property initializers such as `= null` or `= 0` while keeping types and descriptions. That presentation change alone does not prove a runtime default/nullability change. Constructor defaults remain visible where specified. Android migrations are not interchangeable with iOS class/property names or its enum-to-string changes.

### Payment UI, Cancellation and Tap to Pay

For mobile readers, move `onQrCodeDisplayRequired` and `onPaymentMethodSelectionRequired` out of `MobileReaderListener`. Implement separate `ReaderPaymentInteractionListener.onInteractionRequired`, inspect the concrete PaymentInteraction, display the required UI and invoke its callback. Bluetooth, USB and external-USB connection configurations gain an optional listener alongside the status listener. Its default is null, but a transaction fails if it needs an interaction and no listener was supplied. This is not an innocuous optional callback for QR/selection flows. The listener API and connection contract, rather than unchanged examples, define this migration; do not transplant iOS connection wiring into Android Tap to Pay.

Reader-originated cancellation now reports `CANCELED_BY_READER`; programmatic SDK cancellation remains `CANCELED`. Audit both cases without treating operation cancellation as proof that a PaymentIntent was canceled. Tap to Pay expired-session attestation now uses `SESSION_EXPIRED` instead of generic connection error.

`TapToPayReaderListener.onUpdateRequirementsAvailable` reports upcoming requirements during or after connection. Requirements identify the minimum update version and enforcement timestamp per note. The retained method docs explicitly make the callback advisory: surface a non-blocking scheduling warning; it does not install an update, change connection state or itself block payment acceptance. Future enforcement and this notification are distinct.

Tap to Pay UX models are no longer Parcelable. Migrate DarkMode to Theme and colors/darkMode accessors/builders to colorScheme/theme; the theme default changes from LIGHT to SYSTEM. These are compile/serialization and presentation changes, not evidence of broader payment eligibility. MOTO authorization-code support on smart readers requires firmware 2.45+ per note. Deprecated simulator update fields/enums are replaced with connection `testReaderUpdate` on Bluetooth/USB; live-mode update simulation remains invalid.

### Refund Preview, History and Limits

The old split refund collection/confirmation methods are removed. In-person refunds continue through `processRefund(ProcessRefundParameters, ...)`; Interac cardholder-presence requirements are unchanged. The new **private-preview** `confirmRefund(ConfirmRefundParameters, RefundCallback)` is a different, non-collecting API, with a Unit/void return rather than the removed cancelable overload. A successful callback can still return `requires_action`; display `Refund.nextAction` instructions. If a failure has no attached Refund, reconcile with the backend before creating another one. The release announces mobile/Tap to Pay/internet-reader availability within preview, not universal merchant access. The bounded evidence does not establish every parameter or justify copying iOS's reader-authentication assumptions.

The v6 cumulative changelog retrospectively adds known-issue notes for missing `generated_card` in 5.4.0–5.6.0 and clarifies that 5.7.0 fixed it. These are historical clarifications, not newly fixed v6 behavior. Existing offline database-loss history is preserved separately. All other prior raw history changes were mechanically checked; the old wiki attribution is retained.

Retained SUPPORT.md is unchanged and still ends its dated schedule at v5. Do not invent a v6 hard-block date. No Android MSI/Swish feature or SPM/CocoaPods distribution policy is inferred from the iOS release. Preview access, supported reader/firmware, device certification, network and merchant/account prerequisites remain independent.

### Located Grounding

Under `raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/`:

- `CHANGELOG.md:49-50`: "now defaults `captureMethod` to `CaptureMethod.AutomaticAsync` instead of" / "`CaptureMethod.Manual`."
- `CHANGELOG.md:59`: "a `compileSdkVersion` set to 35 (Android 15) or above."
- `docs/external/com.stripe.stripeterminal.external.models/-connection-configuration/-bluetooth-connection-configuration/reader-payment-interaction-listener.html:76`: "A transaction fails if it requires an interaction and no listener is provided."
- `docs/external/com.stripe.stripeterminal.external.callable/-tap-to-pay-reader-listener/on-update-requirements-available.html:76`: "It does not install an update, change the reader connection state, or block payment acceptance."
- `Example/javaapp/src/main/java/com/stripe/example/javaapp/fragment/event/EventFragment.java:142`: `ApiClient.capturePaymentIntent(paymentIntentId);` (inside successful callback, without a capture-state guard).

## stripeterminal@6.1.0 (2026-12-01)

Delta from `6.0.0` at `0829be9` to `v6.1.0` at `2258aaa89a69686fc3f4429dc8ac4687147d3547`, ingested 2026-12-29. Focused review covered 65 assigned paths including two supplemental API documents. Of 450 retained files, 105 are unchanged; 340 differ only in the displayed SDK version. The remaining five are the changelog, README, two example builds and shared Gradle settings. The fix is reported by Stripe, not reproduced against a binary or device.

### WisePad 3 and example upgrades

- The release fixes a WisePad 3 crash when the next `collectPaymentMethod` starts with tipping enabled and a card still “inserted from the previous transaction” (CHANGELOG.md:11-12). Test a second sale before removing the first card. This is not a change to tip calculation, capture mode or payment eligibility.
- Align the reader SDK or the Tap to Pay and core dependencies at 6.1.0. The Kotlin app also aligns `stripeterminal-ktx`. The example's Android Kotlin plugin changes from 1.9.25 to 2.3.0 (Example/settings.gradle.kts:18); this is not the Kotlin dependency version from the 6.0.0 SDK notes or a new device minimum.
- The same cumulative changelog adds JCB in Japan for Tap to Pay on Android **under 5.8.0** (lines 105, 139). Do not date that support to 6.1.0 or interpret the country mention as exclusive. Removing empty 6.0.0 headings is not a feature removal.

### Line-item models before the release announcement

Both supplemental pages identify themselves as 6.1.0. `AmountDetailsParameters.lineItemsParametersList` documents “at most 200 line items” (line 126). Arithmetic validation is enforced by default. Setting `enforceArithmeticValidation` to false surfaces errors through `AmountDetails.error` and withholds invalid item data from card networks.

`LineItemList.data` returns “up to ten inline items” (line 111). When `hasMore` is true, request the rest on the backend; the SDK does not paginate this list. The tagged API models document the contract, but the 6.1.0 release note only identifies the reader crash fix. These pages alone do not establish production processing in 6.1.0.

## stripeterminal@6.2.0 (2026-12-11)

Full additive ingest on 2026-12-30 from `6.1.0` (`2258aaa`) to `v6.2.0` (`523074fa8dd5108c074054331800e9396ab1b156`). Focused reading covered the effective 100-path assignment, including five exact-SHA supplements. Of 453 retained files, 3 were added, 346 modified and 104 unchanged. Of the 349 differences, 332 are SDK version labels only. The other changes span six authored files and eleven API pages. These are public contracts, sample code and Stripe's reported fixes; no proprietary runtime, transaction or reader was tested.

### Reader events and Bluetooth discovery

- `InternetReaderListener` now extends `ReaderListenable`. For smart readers, implement `onReportReaderEvent` for `CARD_INSERTED` and `CARD_REMOVED`. Stripe specifies "reader software version `2.48` or later" (CHANGELOG.md:22). No initial event is sent for an empty slot. A restored connection reports only a change made while disconnected. A slot event is not authorization, and silence does not prove the slot is empty.
- Both examples distinguish coarse location for SDK reporting from Bluetooth scanning (DiscoveryFragment.java:240-254; DiscoveryFragment.kt:200-214). They additionally request `ACCESS_FINE_LOCATION` for scans on Android 11 or earlier, or `BLUETOOTH_SCAN` and `BLUETOOTH_CONNECT` on Android 12+. Neither checked-in app manifest declares fine location. Inspect the **merged** manifest and test discovery on both OS families; the source alone does not prove a runtime failure.
- The README still targets API 26+. Use `stripeterminal:6.2.0` or the matching `stripeterminal-taptopay` and `stripeterminal-core` pair. The Kotlin example matches `stripeterminal-ktx`. Both examples add JUnit 4.13.2 for tests only. The Android support table still ends at v5; do not infer a v6 hard-block date from it.

### PaymentIntent items and error handling

- Stripe now explicitly documents `AmountDetailsParameters` at creation and `PaymentIntent.amountDetails.lineItems` on creation or retrieval (CHANGELOG.md:11-12). The two 6.1.0 model pages above predate this announcement. The 6.2.0 supplements confirm up to 200 submitted items and up to 10 inline in `LineItemList.data`. If `hasMore`, fetch additional pages on the backend. This data is separate from the reader's cart display.
- An arithmetic error fails with HTTP 400 if `enforceArithmeticValidation` is omitted or true. With false, inspect the response for errors even on success. Invalid card item data is not sent to networks. This is distinct from `ApiError.declinedLineItems`, which can identify items affected by a local fleet restriction or issuer decline.
- The public PaymentIntent model adds nullable `hooks` (persisted configuration supplied via `PaymentIntentHooksParameters`) and `paymentDetails`. The `@EncodeDefault` annotation on `paymentMethodTypes` does not by itself establish new method support. For Greek AADE, the reader reference now documents `{deviceType}_{readerId}` for the provider signature rather than the prior serial-number formula. The identifier is null if an input is unavailable.
- If a Stripe API response lacks a message, `TerminalException.errorMessage` now includes the HTTP status and request ID. Keep branching on the error code and `apiError`, which do not change. After an earlier setup attempt, `cancelSetupIntent` no longer reports a decoding failure for an already successful cancellation.

### Surcharge consent on readers and Tap to Pay

Build `SurchargeConfiguration` only for a positive amount. With `ConfirmPaymentIntentConfiguration.surcharge` and `SurchargeConsentCollection.ENABLED`, a supported simulated reader without a consent screen reads `SimulatorConfiguration.simulatedSurchargeConsentResult` when confirmation runs. Exercise acceptance, decline and timeout on simulated S700, WisePOS E and WisePad 3 readers.

"Simulated Tap to Pay ignores it and shows the consent screen." (simulated-surcharge-consent-result.html:76.) Test the notice at collection and the separate sliding consent screen at confirmation. Canceling `confirmPaymentIntent` now dismisses it. Smart-reader consent timeouts now return `CARD_READ_TIMED_OUT`, not `CANCELED`. Other reader errors such as `CARD_REMOVED` retain their codes instead of becoming `UNEXPECTED_SDK_ERROR`.

### Refunds and private previews

- `Terminal.confirmRefund(parameters, callback)` extends to **Apps on Devices**. The 6.0.0 preview already covered mobile readers, Tap to Pay and Internet readers. Build `ConfirmRefundParameters.Builder(paymentIntentId, clientSecret)` for the original payment. Optional inputs include amount in minor units, reason, metadata, instructions email and Connect-only `refundApplicationFee` and `reverseTransfer`.
- This flow does not recollect a payment method. Wait for the callback, check `Refund.status` for `requires_action` and display `nextAction` instructions. On failure without a Refund, reconcile the unknown outcome on the backend before retrying. Use `processRefund` when in-person presentation is required, for example Interac Debit.
- Alipay+ and money services are separate **private previews**. The latter covers account funding and debt repayment with sender and beneficiary details at Intent creation. Verify access before enabling any preview.

### Android and iOS at 6.2.0

Compare with [[source-github-stripe-terminal-ios#StripeTerminal@6.2.0 (2026-12-07)]] and [[changelog-github-stripe-terminal-ios]]. These are version-specific changes, not a claim that the other SDK lacks a feature.

| Area | Android 6.2.0 | iOS 6.2.0 |
| --- | --- | --- |
| Reader connectivity | Card-slot events on smart readers with software 2.48+; sample Bluetooth permission changes. | Fixes hung Bluetooth connections, reader-switch failures and stale state after disconnection. |
| Offline payments | No new offline path. The Kotlin forwarding listener emits a capture candidate only for `REQUIRES_CAPTURE` with no upload pending. | Tap to Pay fixes address stale amounts after cancellation, reconnect and failures reported despite local storage. Reconcile before creating another sale. |
| Refunds | No-recollection preview expands to Apps on Devices. | Late or failed refund confirmations no longer clear another active transaction. The existing linked refund still needs reader authentication. |
| Line items | Creation and retrieval documented; 200 submitted, 10 inline, backend pagination. | Same limits. The demo also retrieves a backend-created Intent by client secret. |
| Surcharge | Simulated Tap to Pay requires UI interaction; supported simulated hardware can use a preset. | Preset responses without a consent screen; migrate to `consent` and `setSurcharge:`. The 94-character collection and 220-character consent limits are iOS evidence, not established here for Android. |

**Offline eligibility:** [[source-stripe-terminal-select-reader]] distinguishes physical readers from phone-only Tap to Pay. Stripe's [offline guide](https://docs.stripe.com/terminal/features/operate-offline/overview?reader-type=tap-to-pay) (checked 2026-12-29) excludes Tap to Pay on Android and limits iPhone offline use to US private preview. A simulator setting is not live eligibility.

> [!warning] Contradiction
> The 6.2.0 tag dates 6.1.0 to November 30 (CHANGELOG.md:45). The 6.1.0 tag and GitHub release record give December 1. Retain December 1 as the publication date and keep the WisePad 3 fix under 6.1.0. See [[changelog-github-stripe-terminal-android]].

## Related

- Company: [[stripe]]
- Concept: [[stripe-terminal]]
- Affected concepts: [[stripe-terminal-save-payment-details]], [[stripe-terminal-refunds]], [[stripe-terminal-tipping]], [[stripe-terminal-incremental-authorizations]], [[stripe-terminal-extended-authorizations]], [[stripe-payment-line-items]], [[stripe-terminal-apps-on-devices]], [[stripe-surcharge]], [[stripe-payment-intents]]
- iOS counterpart: [[source-github-stripe-terminal-ios]]
- History: [[changelog-github-stripe-terminal-android]]

## Raw Sources

- [6.2.0 snapshot](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/manifest.json), [release](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.2.0/2026-12-29/manifest.json), [release notes](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.2.0/2026-12-29/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/6.1.0--6.2.0/comparison.json), [patch](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/6.1.0--6.2.0/diff.patch), [tagged changelog](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/CHANGELOG.md).
- [6.2.0 evidence attachment](tracking/github/repos/stripe/stripe-terminal-android/evidence-attachments/github-9917fa74b745f26768f1/attachment.json), [supplement manifest](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/manifest.json), [AmountDetailsParameters](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/files/docs/external/com.stripe.stripeterminal.external.models/-amount-details-parameters/index.html), [ConfirmRefundParameters](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/files/docs/external/com.stripe.stripeterminal.external.models/-confirm-refund-parameters/index.html), [LineItemList](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/files/docs/external/com.stripe.stripeterminal.external.models/-line-item-list/index.html), [Simulated consent](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/files/docs/external/com.stripe.stripeterminal.external.models/-simulator-configuration/simulated-surcharge-consent-result.html), [SurchargeConfiguration.Builder](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-523074f-df137f27/files/docs/external/com.stripe.stripeterminal.external.models/-surcharge-configuration/-builder/index.html).
- 6.2.0 builds and reader setup: [README](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/README.md), [Gradle settings](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/settings.gradle.kts), [Java example build](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/javaapp/build.gradle.kts), [Kotlin example build](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/kotlinapp/build.gradle.kts), [Java discovery](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/javaapp/src/main/java/com/stripe/example/javaapp/fragment/discovery/DiscoveryFragment.java), [Java manifest](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/javaapp/src/main/AndroidManifest.xml), [Kotlin discovery](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/kotlinapp/src/main/java/com/stripe/example/fragment/discovery/DiscoveryFragment.kt), [Kotlin manifest](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/kotlinapp/src/main/AndroidManifest.xml), [Kotlin offline forwarding](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/Example/kotlinapp/src/main/java/com/stripe/example/TerminalOfflineListener.kt), [support schedule](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/SUPPORT.md).
- 6.2.0 API contracts: [InternetReaderListener](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.callable/-internet-reader-listener/index.html), [PaymentIntent](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.models/-payment-intent/index.html), [hooks](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.models/-payment-intent/hooks.html), [payment details](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.models/-payment-intent/payment-details.html), [payment method types](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.models/-payment-intent/payment-method-types.html), [declined items](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.api/-api-error/declined-line-items.html), [AADE ID](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/external/com.stripe.stripeterminal.external.models/-reader/aade-terminal-id.html), [confirmRefund](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/core/com.stripe.stripeterminal/-terminal/confirm-refund.html), [processRefund](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/core/com.stripe.stripeterminal/-terminal/process-refund.html), [cancelSetupIntent](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-523074f/files/docs/core/com.stripe.stripeterminal/-terminal/cancel-setup-intent.html).

- [6.1.0 snapshot](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/manifest.json), [release](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.1.0/2026-12-29/manifest.json), [release notes](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.1.0/2026-12-29/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/6.0.0--6.1.0/comparison.json), [patch](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/6.0.0--6.1.0/diff.patch), [tagged changelog](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/files/CHANGELOG.md).
- 6.1.0 build and integration: [README](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/files/README.md), [Gradle settings](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/files/Example/settings.gradle.kts), [Java example build](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/files/Example/javaapp/build.gradle.kts), [Kotlin example build](raw/github/stripe/stripe-terminal-android/snapshots/2026-12-29-2258aaa/files/Example/kotlinapp/build.gradle.kts).
- [6.1.0 evidence attachment](tracking/github/repos/stripe/stripe-terminal-android/evidence-attachments/github-3c601720cdeb41ecdc25/attachment.json), [supplement manifest](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-2258aaa-d4c6dc51/manifest.json), [AmountDetailsParameters](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-2258aaa-d4c6dc51/files/docs/external/com.stripe.stripeterminal.external.models/-amount-details-parameters/index.html), [LineItemList](raw/github/stripe/stripe-terminal-android/supplements/2026-12-29-2258aaa-d4c6dc51/files/docs/external/com.stripe.stripeterminal.external.models/-line-item-list/index.html).

- [6.0.0 snapshot](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/manifest.json), [release](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.0.0/2026-10-26/manifest.json), [release body](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/6.0.0/2026-10-26/release-notes.md), [exact changelog](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/CHANGELOG.md), and [5.8.2 to 6.0.0 comparison](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/5.8.2--6.0.0/comparison.json).
- [v6 README](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/README.md), [build requirements](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/Example/build.gradle.kts), [Java event example](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/Example/javaapp/src/main/java/com/stripe/example/javaapp/fragment/event/EventFragment.java), [Kotlin event example](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/Example/kotlinapp/src/main/java/com/stripe/example/fragment/event/EventFragment.kt), [Kotlin processing](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/Example/kotlinapp/src/main/java/com/stripe/example/viewmodel/EventViewModel.kt), and [Kotlin in-memory ledger](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/Example/kotlinapp/src/main/java/com/stripe/example/TerminalRepository.kt).
- [v6 collect SetupIntent](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/core/com.stripe.stripeterminal/-terminal/collect-setup-intent-payment-method.html), [process SetupIntent](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/core/com.stripe.stripeterminal/-terminal/process-setup-intent.html), [capture-comment evidence](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/core/com.stripe.stripeterminal/-terminal/confirm-payment-intent.html), [capture-property text](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/external/com.stripe.stripeterminal.external.models/-payment-intent/capture-method.html), and [preview refund](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/core/com.stripe.stripeterminal/-terminal/confirm-refund.html).
- [v6 interaction listener](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/external/com.stripe.stripeterminal.external.callable/-reader-payment-interaction-listener/on-interaction-required.html), [connection obligation](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/external/com.stripe.stripeterminal.external.models/-connection-configuration/-bluetooth-connection-configuration/reader-payment-interaction-listener.html), [Tap to Pay update notification](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/docs/external/com.stripe.stripeterminal.external.callable/-tap-to-pay-reader-listener/on-update-requirements-available.html), and [support schedule](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-0829be9/files/SUPPORT.md).
- [5.8.2 snapshot](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-abb16f5/manifest.json), [release](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.2/2026-10-26/manifest.json), [release body](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.2/2026-10-26/release-notes.md), [exact changelog](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-abb16f5/files/CHANGELOG.md), and [comparison](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/5.8.1--5.8.2/comparison.json).
- [5.8.1 snapshot](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-846d401/manifest.json), [release](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.1/2026-10-26/manifest.json), [release body](raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.1/2026-10-26/release-notes.md), [exact changelog](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-846d401/files/CHANGELOG.md), [README](raw/github/stripe/stripe-terminal-android/snapshots/2026-10-26-846d401/files/README.md), and [comparison](tracking/github/repos/stripe/stripe-terminal-android/comparisons/stripeterminal/5.8.0--5.8.1/comparison.json).
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/manifest.json` - exact-SHA bounded source capsule
- `raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.0/2026-08-31/manifest.json` - package-qualified release record
- `raw/github/stripe/stripe-terminal-android/releases/stripeterminal/5.8.0/2026-08-31/release-notes.md` - exact `5.8.0` release note
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/README.md` - requirements, installation, lifecycle, Tap to Pay dependencies, and closed-source boundary
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/SUPPORT.md` - support lifecycle and hard-block schedule
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/CHANGELOG.md` - cumulative package history
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/docs/core/com.stripe.stripeterminal/-terminal/index.html` - public Terminal API surface
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/Example/kotlinapp/src/main/java/com/stripe/example/StripeTerminalApplication.kt` - Kotlin initialization and lifecycle integration
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/Example/kotlinapp/src/main/java/com/stripe/example/TerminalRepository.kt` - Kotlin in-memory Intent/refund ledger and merchant metadata
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/Example/javaapp/src/main/java/com/stripe/example/javaapp/fragment/PaymentFragment.java` - Java payment and backend capture flow
- `raw/github/stripe/stripe-terminal-android/snapshots/2026-08-31-b3de15b/files/Example/javaapp/src/main/java/com/stripe/example/javaapp/OfflineModeHandler.java` - Java offline forwarding and capture handling
