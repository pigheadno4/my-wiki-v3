---
title: "GitHub: stripe/stripe-android"
type: source
date_ingested: 2026-05-13
date_updated: 2026-12-29
original_format: github-repo
raw_files:
  - "github/stripe/stripe-android/snapshots/2026-12-28-954f10e/manifest.json"
  - "github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/manifest.json"
  - "github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/manifest.json"
  - "github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-12-06-6046498/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-11-24-ecd20c3/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-a074a95/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/manifest.json"
  - "github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/manifest.json"
  - "github-stripe-android.md"
tags: [stripe, android, kotlin, mobile, sdk, payments, payment-sheet, embedded-payment-element, google-pay, connect, identity, financial-connections, crypto-onramp, github-repository]
---

## Overview

`stripe/stripe-android` publishes Stripe's official native Android SDK. This cumulative page preserves the legacy `23.8.0` manual capsule and adds the approved `stripe-android@23.13.1` full baseline at commit `dc874ce7c62dd433664ec4e312efeb9300c21795`.

Repository: <https://github.com/stripe/stripe-android>

## Evidence Boundary

- `24.3.0` focused delta from `24.2.0`: 14 modified and 45 unchanged retained files, 12 exact-SHA supplements. Reviewed changed source, affected prior code and signatures, examples, comparison and 12 supplemental files. Used the exact cached tags for additional prior context; the prior supplemental paths are not new raw captures. Checked snapshot and attachment hashes, generated inventories and unchanged history mechanically. No SDK build, device or payment test.

- `24.2.0` focused delta from `24.1.0`: 12 modified and 47 unchanged retained files, 3 exact-SHA supplements. Reviewed affected code, prior branches, API and release changes, the comparison and all three supplemental files. Checked snapshot and attachment hashes, generated inventories and unchanged history mechanically. No SDK build, device or payment test.

- `24.1.0` focused delta from `24.0.0`: 10 modified and 49 unchanged retained files, 5 exact-SHA supplements. Reviewed the changed implementation and API sections, prior context, release notes, comparison and five complete supplements. Checked snapshot and attachment hashes, generated inventories and unchanged history mechanically. No SDK build, device or payment test.

- The `24.0.0` additive baseline uses approved focused reading of migration guidance, changed implementation and public declarations, with mechanical verification of both manifests and unchanged evidence. Relative to `23.26.0`, 21 retained files changed, seven were newly retained, and 31 were unchanged. The separately inspected request-header files are exact-tag upstream references, not files retained in the packet. No SDK build, HTTP trace, device test, or payment execution was performed.
- The `23.26.0` focused delta verifies both 52-file snapshots (9 modified, 43 unchanged) and the packet/comparison hashes. Reviewed changed authored code, affected prior source, API declaration blocks and release/patch content; checked unchanged inventory and raw history mechanically. The raw changelog retains all 4,931 older lines and inserts 11. The packet classifies 9 retained and 424 excluded upstream changes. No SDK build, device or payment testing.

- The `23.25.2` focused delta verifies both 52-file snapshots (8 modified, 44 unchanged) and the packet/comparison hashes. Reviewed changed authored files and affected prior code, API declarations in context and the release/patch; checked unchanged inventories and raw history mechanically. All 4,926 earlier raw changelog lines remain with five new lines. The packet classifies 8 retained and 998 excluded upstream changes. No SDK build, device or payment testing.

- `23.24.0` uses approved additive full mode with a one-release focused-reading exception for the preview annotation's package migration. All 104 prior/current hashes/sizes match across two 52-file capsules: fifteen modified/37 unchanged, 602 upstream dispositions (15 retained, 587 policy exclusions), no packet gaps/unclassified changes. Changed implementation/API sections, affected prior code, short content/builds, release/comparison and complete cumulative wiki pages read; unchanged expanded inventory/source/API/history mechanically checked. Effective full list is 61 paths, not a claim of 61 complete semantic file reads. Core annotation definition, method routing/serialization, autofill, Identity test-mode upload and Onramp KYC/label internals remain excluded. No supplemental collection, build/device/payment tests or replacement of older history.
- `23.23.0` uses approved additive full mode with focused reading because security impact is not bounded by this capsule. All 104 hashes/sizes match across two 52-file snapshots: sixteen modified/36 unchanged, 3,521 classified upstream dispositions. Changed caller implementations, affected prior code/API blocks, builds and content reviewed; unchanged expanded inventory/history checked mechanically. Payment controller/client-secret models/intent resolver, new-method routing, address/header UI and Onramp callback store remain excluded. Security/error announcements are not independent implementation proof. No build/device/payment tests; older knowledge retained.
- `23.22.0` uses approved additive full override with focused reading for FlowController callback wiring and generated compatibility removals. Both 52-file capsules match all 104 hashes/sizes: ten modified/42 unchanged, 491 classified upstream dispositions. Changed implementation/API blocks, affected prior code, short content and release/comparison reviewed; unchanged expanded inventory/history checked mechanically. Wallet/KYC/cache, method routing, Embedded processing guards and concrete FlowController factory/registry remain excluded. No build/device/payment tests; older knowledge preserved.
- `23.21.0` uses explicitly approved additive full mode with focused reading for callback/lifecycle architecture and compiled compatibility changes. All 104 prior/current retained hashes match: 52 files per capsule, twelve modified/40 unchanged, 757 classified upstream dispositions. Changed source/context, short files, API blocks and affected prior code reviewed; expanded unchanged full inventory/history mechanically checked. Concrete callback registry/launcher, Embedded credentials processing, consent/terms persistence, card/Bizum/MB WAY routing and Financial Connections error mapping remain excluded. No build/device/payment tests; all older wiki knowledge preserved.
- `23.20.0` is a contained approved delta with focused reading: complete current/prior GooglePayLauncher, changed short files, added API declarations in enclosing context and release/patch content reviewed. Both 52-file capsules match all 104 hashes; eight modified/44 unchanged and 712 classified upstream dispositions. Unchanged inventories/history checked mechanically; Bizum/Alipay routing and GooglePayConfig/repository internals are excluded. No build/device/payment tests.
- `23.19.0` uses explicitly approved additive full mode with focused reading for the revised returning-user Link entry contract. All 104 prior/current retained hashes match; 52 files per capsule, five modified/47 unchanged, 942 classified upstream dispositions. Changed short files, release/patch content and complete prior/current LinkConfiguration blocks read; unchanged expanded full inventory/history checked mechanically. Link detection/rendering, locale resources and race-fix implementation remain excluded; no build/device/payment proof.
- `23.18.0` is an explicitly approved additive full-mode override with focused reading. Both 52-file capsules have matching hashes (104 checks): nine modified/43 unchanged, 954 classified upstream dispositions. Changed implementation, short files, API additions/context and affected prior evidence reviewed; unchanged full-mode inventory/history checked mechanically. PaymentSheet method implementations, autocomplete requests/fallback and Onramp KYC model/request internals remain excluded. No build/device/payment tests; all older knowledge preserved.
- `23.17.1` uses approved additive full mode with focused reading for a removed compiled public generated binding class. All 104 prior/current hashes matched: 52 files per capsule, six modified/46 unchanged; 263 upstream dispositions. Changed short files, release/comparison patch and API class context reviewed; unchanged full-mode inventory/history checked mechanically. Klarna/Wero billing and Link 2FA logout implementations remain excluded. No build/device/payment or session-isolation tests.
- `23.17.0` is an approved additive full-mode override with focused reading for incompatible Identity copy signatures and module-floor changes. All 104 retained hashes matched; 52 files per snapshot, 12 modified/40 unchanged; 762 upstream dispositions. Changed implementation/API context, migration additions, dependency/build declarations and release/patch content reviewed; unchanged raw/history mechanically carried forward. Autocomplete networking, Alipay next-action and guided selfie implementation remain excluded. No Android build/device/payment tests.
- `23.16.0` has an explicitly approved full-mode override with focused reading, not a complete reread of unchanged code. Changed declarations and implementation context, affected prior code, short files, release notes and retained patch were read; unchanged history and expanded full-mode inventories were checked mechanically. Both 52-file capsules have matching hashes (104 checks): ten modified/42 unchanged, 577 upstream dispositions. Autocomplete implementation, downstream Link rendering and Onramp deletion/network internals remain excluded. Earlier baselines and deltas are preserved; no build/device/payment tests.
- The approved `23.15.0` delta uses the standing nine-update focused-reading exception. Changed short files/builds and release/diff content read fully; changed API declarations/enclosing blocks and affected prior declarations read; unchanged history/inventories mechanically checked. Both capsules have 52 files: seven modified, 45 unchanged. All 104 retained hashes matched. All 545 upstream paths have dispositions, not full semantic implementation coverage. Samsung Pay configuration/availability/credential/error internals, FPX list/order and Link funding-source handling are excluded; announcements and signatures are distinguished. No Android build/device/payment tests.
- The approved `23.14.0` delta uses focused reading: changed API declarations in complete enclosing blocks, affected prior declarations, changed short files and release/diff content; unchanged cumulative history and inventories checked mechanically. Both capsules have 52 files: six modified, 46 unchanged, none added/removed. All 104 prior/current retained hashes matched. The packet classifies 337 upstream paths, but excluded paths are not semantically reviewed. Current Link appearance/billing implementation, CryptoOnramp network/request plumbing, Checkout internals and changed Google Pay helpers remain excluded. No Android build, device/payment or eligibility tests.
- The `23.13.1` capsule retains 52 production, public-signature, build, documentation, and example files. Tests, fixtures, screenshot trees, generated docs, CI, and general tooling are excluded by policy.
- This is a bounded public-source capsule, not a full repository mirror. A later query that needs excluded implementation requires an immutable supplement tied to the exact SHA.
- The legacy `23.8.0` evidence is a manually selected 10-file capsule. No automated comparison exists from its SHA to `23.13.1`, so retained baseline findings are not represented as a complete file-by-file diff.
- Public source proves SDK contracts, not merchant eligibility, enabled payment methods, geographic availability, preview access, or server API behavior.
- `PaymentSheetResult.Completed` does not prove that funds moved. Fulfillment remains gated by a successful server-side Stripe payment event.

## Grounding Excerpts

> "We provide powerful and customizable UI elements that can be used out-of-the-box to collect your users' payment details. We also expose the low-level APIs that power those UIs so that you can build fully custom experiences."
>
> `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/README.md:12`

> "This means sensitive data is sent directly to Stripe instead of passing through your server."
>
> `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/README.md:34`

> "The SDK now requires Android 6.0+ (API level 23+)"
>
> `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/MIGRATING.md:3-7`

> "The payment may still be processing at this point; don't assume money has successfully moved."
>
> `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheetResult.kt:14-20`

> "Fixed an issue where the SDK could fail to correctly reconcile and close out an Alipay payment in test mode."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.13.1/2026-07-31/release-notes.md:1-2`

## Package Status

| Package | Latest ingested release | Exact SHA | Evidence status |
| --- | --- | --- | --- |
| `stripe-android` | `24.3.0` | `954f10eb1691d215bd041f0a0e4e8f2a45b05024` | Focused delta with 12 supplemental files; all earlier releases retained |

This table reports wiki ingest progress, not the latest release published upstream.

## `stripe-android@24.3.0` Integration Delta

### Link billing defaults: what reaches confirmation

With `billingDetailsCollectionConfiguration.attachDefaultsToPaymentMethod` (default `false`) enabled, the SDK can now attach merchant defaults when confirming from saved Link details. Ordinary form prefill and the 24.1.0 fix for an intentionally cleared field are separate. The confirmed PaymentMethod receives the fallback values; the buyer's stored Link record is not rewritten.

| Field | Rule in the reviewed Android and iOS 27.2.0 paths |
| --- | --- |
| Name | Preserve a populated Link name. Otherwise use a nonblank merchant default. |
| Phone | Use a supplied confirmation phone before the default phone. |
| Address | Replace as a whole only if the default matches every populated field and adds at least one. Trim and compare case-insensitively. Do not mix conflicting addresses. |
| Country only | If Link holds only a country, a default country plus another field can replace it even when the countries differ. The original may have come from the device region. |

For example, if the Link postal code differs from the merchant's postal code, the SDK retains the Link address but can still use a missing phone default. The helper adds no email fallback.

**Two confirmation paths:** the handler either builds Link PaymentMethod parameters or passes the selected overrides through `sharePaymentDetails`, including nonempty address fields and a separate phone parameter. An already-created PaymentMethod follows a different branch. The handler also checks the total before confirming and stops for review if it changes. On success without the Link attestation endpoints, it attempts logout asynchronously; logout failure does not reverse the success result. None of this is a new merchant vaulting operation.

### Selecting Link versus selecting a saved card

1. The loader checks the customer's default payment method when that feature is enabled; otherwise it considers the remembered selection. A remembered Link-origin method no longer attached to the customer can lead back to Link.
2. Fallback order is the first merchant-saved method, then ready Google Pay if wallet buttons are not external, then the existing Link experiment. A remembered Link choice can therefore precede Google Pay.
3. The experiment selects the **wallet**, not a specific saved card. It excludes complete PaymentSheet, external wallet buttons, nonautomatic Link display and sessions eligible for the separate inline verification experiment. Only treatment returns a Link selection. This is context, not a new 24.3.0 selection feature.

**iOS comparison:** [[source-github-stripe-ios]] and [[changelog-github-stripe-ios]] document a separate 27.2.0 Embedded card-form experiment, "Choose a saved card", which can return a selection for subsequent confirmation. The reviewed Android factories disable their inline list, and the reviewed Android code shows no equivalent card-form prompt. This does not rule out picking a card in the Android Link wallet. See [[stripe-link]].

### PaymentSheet and Google Pay

In the Embedded options sheet, wallet taps are ignored while processing or editing. `Continue` stores a selection and advances; `Confirm` starts a confirmation attempt. Eligible Google Pay can appear in the header for a confirming sheet or a direct form, and otherwise as an option. The ordinary complete and custom samples still use `presentWithPaymentIntent` and separate FlowController selection and `confirm()` respectively. The sample edits concern Compose status messages.

The PaymentSheet result reader now checks an Embedded result before falling back to the 24.2.0 reader. Confirmed, cancelled and error results map to completed, canceled and failed. A selection-only or manage-close result in this **confirmation** contract is unexpected, reported and mapped to failure. The alternate launcher uses `paymentSheetUsesSheetActivity`; its flag is false in non-debug builds. Do not assume a production-wide UI change or treat a returned selection as payment success.

### Checkout, compatibility and release notes

- Private-preview [[stripe-checkout]] exposes a one-time item's `amountDetails.discount`. Subtotal precedes discounts and exclusive tax. The promotion-code call stays library-restricted; an optional passive check runs during the mutation and the backend decides acceptance.
- Stripe announces last-field keyboard scrolling, a verification-code overflow crash fix and Identity capture help with switching or upload. **PayPay**, distinct from Google Pay, is announced to open the app on Android 11+ with PayPay installed and the default SDK return URL; otherwise the browser handles the redirect. Routing and those UI fixes were not exercised. See [[stripe-wallets]].
- Compiled inventories drop generated Compose and preview entries and two menu overrides on `PaymentAuthWebViewActivity`. Check direct dependencies on these symbols or transitive UI libraries. PaymentSheet drops view-binding configuration and several UI/tooling dependencies. These changes do not show removal of authentication, card verification or saved methods. The 24.2.0 bank-search note moves within the older changelog section; it is not a second fix.

**Grounding excerpts**

- `if (linkHasOnlyCountry && defaultHasCountryAndMore) {` ([LinkAttachedBillingDetails.kt:73](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/utils/LinkAttachedBillingDetails.kt#L73))
- `billingPhone = billingPhone ?: attachedBillingDetails?.phone,` ([DefaultLinkConfirmationHandler.kt:217](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/confirmation/DefaultLinkConfirmationHandler.kt#L217))
- `?: preselectLinkExperiment.getSelection(` ([PaymentElementLoader.kt:833](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/state/PaymentElementLoader.kt#L833))
- `if (mode == EventReporter.Mode.Complete) return null` ([PreselectLinkExperiment.kt:32](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/common/analytics/experiment/PreselectLinkExperiment.kt#L32))
- `is EmbeddedActivityResult.Confirmed -> PaymentSheetResult.Completed()` ([PaymentSheetContract.kt:92](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheetContract.kt#L92))

## `stripe-android@24.2.0` Integration Delta

### PaymentSheet and Google Pay after activity restoration

AndroidX can save an undeliverable result and replay it after recreating the host. Without the right extras class loader, reading a Stripe `Parcelable` can throw `BadParcelableException`. Instead of the old direct read, the shared result helper sets the expected class's loader and uses `IntentCompat.getParcelableExtra`. This targets that restoration problem, not every possible parsing failure. It is internal and does not require an app to call the helper.

| Result path | What a missing or null result now returns |
| --- | --- |
| PaymentSheet | `PaymentSheetResult.Failed`; the failure fallback already existed |
| Google Pay Intent confirmation | `GooglePayLauncher.Result.Failed` with an illegal-state error |
| Google Pay PaymentMethod collection | `GooglePayPaymentMethodLauncher.Result.Failed` with `INTERNAL_ERROR` |

Identity and card scanning also use the helper. The notes name PaymentLauncher and CustomerSheet failure callbacks; their parsers are not in this evidence. A missing result is not buyer cancellation, a new authorization attempt or proof that the original payment failed. Test host recreation while the wallet is open and reconcile the existing Intent on the backend before retrying.

### Connect, bank verification and UI

- Stripe announces general availability of the Connect notification banner for open connected-account tasks. The manager's `createNotificationBannerView` loses its preview annotation, not its arguments. The notes also name props and listener types. The React Native export has its own timeline in [[source-github-stripe-react-native]].
- Financial Connections announces manual entry after empty or failed institution searches. Enabled sessions can verify manually entered US accounts in-flow by entering two instant microdeposit amounts. The compiled screens alone do not establish eligibility, timing or payment settlement. See [[stripe-ach-direct-debit]].
- The Embedded intrinsic-height crash fix, GoPay icon and Rescan card label are announced. A generated inline Link verification class does not establish a live saved-card selector. The preview discount model now documents an empty label without a coupon name or promotion code. Turbine is added for instrumentation tests, not runtime.

**Historical note:** The new cumulative changelog inserts `onramp_not_configured` under 24.1.0. The earlier notes lack it. Preserve that attribution separately from this release's payment fixes; no retained Onramp implementation changed here. See [[stripe-crypto-onramp]].

**Grounding excerpts**

- `setExtrasClassLoader(clazz.classLoader)` ([IntentUtils.kt:19](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/stripe-core/src/main/java/com/stripe/android/core/utils/IntentUtils.kt#L19))
- `GooglePayLauncher.Result::class.java` ([GooglePayLauncherContract.kt:28](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncherContract.kt#L28))
- `GooglePayPaymentMethodLauncher.INTERNAL_ERROR` ([GooglePayPaymentMethodLauncherContractV2.kt:36](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayPaymentMethodLauncherContractV2.kt#L36))
- `val paymentResult = intent?.getParcelableResultExtra(EXTRA_RESULT, Result::class.java)?.paymentSheetResult` ([PaymentSheetContract.kt:29](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheetContract.kt#L29))
- `fun createNotificationBannerView(` ([EmbeddedComponentManager.kt:127](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/connect/src/main/java/com/stripe/android/connect/EmbeddedComponentManager.kt#L127))

## `stripe-android@24.1.0` Integration Delta

### Returning customers and billing

Call `PaymentSheet.resetCustomer(context)` when a customer logs out. In addition to clearing the Link store, this advances a reset generation. On the next configuration, FlowController checks it **before** deciding that an identical request can be skipped. When stale state is discarded, it clears any Link selection and requires a successful reload. It requests remote logout only on the reset path, with a discarded account and prior Link configuration, and does not wait for it. A routine customer change clears local Link state without logging out remotely. Regression-test logout followed by an identical request and switching between two customer IDs. See [[stripe-link]].

With `attachDefaultsToPaymentMethod` enabled, blanking a visible field no longer silently reattaches the prefill. The filter fills only missing keys after excluding hidden fields. A cleared required field remains incomplete. This is form validation, not a rule for filling missing values on a saved Link card.

### Google Pay in private-preview Mobile Checkout Elements

1. The launcher requests a full billing address for explicit full collection, or automatic collection when tax requires it. This is not a blanket change to every Google Pay launch.
2. Initialization clears the previous expected amount. Shipping and payment-method changes can update the shipping and billing tax regions respectively. The callback stores a total only on a successful mapping with a non-null price.
3. A completed Google Pay method result advances to confirmation. The Checkout Session uses the last successful amount override or its own amount if absent. Valid final wallet shipping overrides the earlier controller shipping. Required next actions and session completion remain separate from wallet success.
4. The same interceptor can receive a **new** card with an ID from Link inline sign-up. It preserves the merchant save choice only when the session offers saving and the Intent is a PaymentIntent. A genuinely saved method has no new choice. This is not automatic vaulting.

The preview controller clears its prior state before loading a different successfully parsed secret, even if that load later fails. A changed editable email clears the held Link account before reload. The serialized mutation path rejects completed sessions. Check the result of `configure`: the controller now has `@CheckResult`; the release notes also name Embedded Payment Element and LinkController. See [[stripe-checkout]].

### API changes and dated history

`CustomerSheet.IntentConfiguration.Builder` adds allowed and excluded payment-method type lists. PaymentSheet already had those setters in 24.0.0. Its new guidance is to mirror the corresponding server Intent lists and leave unset parameters unset. The release also announces text-field autofill for address dropdowns and new ShopeePay / SPayLater branding. Generated Compose accessor changes do not document new integration calls.

> [!warning] Contradiction
> The 24.1.0 changelog places public Onramp KYC under 24.0.0. The earlier presenter still had the library restriction; 24.1.0 removes it, adds `fulfillKycRequirements()` to the public inventory and exposes the KYC callback and five result types. See [[stripe-crypto-onramp]]. The separate retrospective entries for Checkout Elements and PaymentSheet lists agree with 24.0.0 evidence. Two older CustomerSession documentation links also changed.

**Grounding excerpts**

- `CustomerResetGeneration(context).advance()` ([PaymentSheet.kt:4991](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt#L4991))
- `// A routine customer change never logs out remotely. Only an explicit reset does.` ([FlowControllerConfigurationHandler.kt:162](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/flowcontroller/FlowControllerConfigurationHandler.kt#L162))
- `if (entry.key !in processedFieldsMap && !entry.value.isNullOrBlank()) {` ([CompleteFormFieldValueFilter.kt:52](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/forms/CompleteFormFieldValueFilter.kt#L52))
- `expectedAmountOverride = onPaymentDataChangedCallback?.onComplete(),` ([GooglePayConfirmationDefinition.kt:133](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/gpay/GooglePayConfirmationDefinition.kt#L133))
- `savePaymentMethod = savePaymentMethod.takeIf { intent is PaymentIntent },` ([CheckoutSessionConfirmationInterceptor.kt:100](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/intent/CheckoutSessionConfirmationInterceptor.kt#L100))

## `stripe-android@24.0.0` Additive Baseline

### Build and app compatibility

The tagged migration guide requires Android 7.0/API 24, compile and target SDK 37, Kotlin 2.3.21, and minimum AGP 9.1.1 and Gradle 9.3.1. The tagged SDK's own build pins AGP 9.4.0 and Gradle 9.6.0; these are not the minimum consumer requirements. It also declares Jetpack Compose 1.12.1 and AndroidX Lifecycle 2.11.0. An app upgrading from the API 23 floor should explicitly review its supported device population and release strategy.

### Client API version discrepancy

> [!warning] Contradiction
> The GitHub release notes report `2026-09-30.endive` replacing `2020-08-27`. In the exact Android Git tags, `ApiVersion.kt` instead defines `2026-10-28.endive` in v24 and `2020-03-02` in v23.26.0. These are separate evidence claims; do not copy the release-note pin into Android configuration or infer a backend migration requirement.

Static review of the [v24 repository default](https://github.com/stripe/stripe-android/blob/6046498c7a6699251e1f56201146d0c1b3805751/payments-core/src/main/java/com/stripe/android/networking/StripeApiRepository.kt#L160), [request factory](https://github.com/stripe/stripe-android/blob/6046498c7a6699251e1f56201146d0c1b3805751/stripe-core/src/main/java/com/stripe/android/core/networking/ApiRequest.kt#L127) and [header builder](https://github.com/stripe/stripe-android/blob/6046498c7a6699251e1f56201146d0c1b3805751/stripe-core/src/main/java/com/stripe/android/core/networking/RequestHeadersFactory.kt#L91) traces the default to the `Stripe-Version` header, where configured beta tokens can be appended. This establishes the default code path, not the header of every endpoint or a published artifact's behavior on a device. Stripe states the server can keep its current API version.

### Integration changes

Low-level `ConfirmPaymentIntentParams.returnUrl` and `ConfirmSetupIntentParams.returnUrl` are read-only; review Kotlin assignments and Java setter calls. Deferred PaymentSheet payments require an explicit `CaptureMethod` matching the server-created PaymentIntent; choose `Automatic` to retain the old default. IntentConfiguration builders support payment-method lists and other optional fields; the new builders do not replace the removed getters, Parcelable support or value semantics. Audit code that passes these objects through Android state containers or compares them by value.

External Payment Methods still work but are deprecated. Migrate configuration to the Dashboard-created Custom Payment Method ID, update explicit payment method ordering, and switch both the confirmation callback and result handler. The Google Places API key argument is removed from PaymentSheet and AddressLauncher, not autocomplete. Stripe also deprecates the shipping-address availability toggle and announces explicit light/dark theme selection. Mobile Checkout Elements remains private preview, consistent with the retained controller annotation. Stripe balance is a separate private preview and requires a CustomerSession for the announced sheet flows. The retained Onramp configuration exposes separate Link and Google Pay card-brand acceptance options; the release-note logout fix and eligibility still need separate evidence.

**Grounding excerpts**

> `const val API_VERSION_CODE: String = "2026-10-28.endive"`
>
> `raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/files/stripe-core/src/main/java/com/stripe/android/core/ApiVersion.kt:33`

> `override val returnUrl: String? = null,`
>
> `raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/files/payments-core/src/main/java/com/stripe/android/model/ConfirmPaymentIntentParams.kt:61`

> `@CheckoutSessionPreview`
>
> `raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutElementsController.kt:73`

## `stripe-android@23.26.0` Integration Delta

### Public-preview API configuration

`PaymentSheet.Configuration.Builder.apiConfiguration(ApiConfiguration)` changes from `LIBRARY_GROUP` restriction to `@ApiConfigurationPreview` and is added to the retained compiled API inventory. It builds/stores the supplied configuration and is documented for PaymentSheet and FlowController. When not supplied, the documented fallback remains the credentials initialized via `PaymentConfiguration`. This extends the earlier Embedded Payment Element preview rather than reclassifying older releases. The internal `newBuilder()` path copies stored beta values along with the publishable key and connected-account ID. The underlying API configuration/network implementation is excluded, so this does not establish exact header encoding, request-wide coverage, or tenant isolation.

### Klarna, fixes and build wiring

The retained payments-core API adds `PaymentMethodOptionsParams.Klarna` with overloads taking SetupFutureUsage or two strings plus SetupFutureUsage, and includes the `KlarnaSdkPrivatePreview` marker. Stripe's release notes identify interoperability and partner confirmation tokens as private preview. The token parameter handling and serialization are outside the capsule; this is not an integration recipe or proof of merchant access.

The announced bank-payment-method visibility and Activity retention fixes are distinct from the `23.25.2` application-not-responding fix. The changed implementation is not retained; no eligibility rule, memory-leak mechanism or device behavior is established here. Financial Connections' internal configuration now explicitly passes `ThemeMode.Automatic` without changing the public signature, not proof of how dark mode renders. The dependency catalog replaces `litert-support` with `litert-support-api` at the same declared LiteRT 1.4.1; no resolved build or runtime claim follows.

Located evidence:

- `raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt:1279`: `@ApiConfigurationPreview`.
- `raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt:1356`: `.betas(it.betas)`.
- `raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/files/payments-core/api/payments-core.api:3020`: `public final class com/stripe/android/model/PaymentMethodOptionsParams$Klarna : com/stripe/android/model/PaymentMethodOptionsParams {`.
- `raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/files/financial-connections/src/main/java/com/stripe/android/financialconnections/FinancialConnectionsSheet.kt:80`: `themeMode = ThemeMode.Automatic,`.

## `stripe-android@23.25.2` Integration Delta

Stripe announces a fix for an application-not-responding (ANR) condition during passive CAPTCHA warm-up in PaymentSheet. The changed warm-up implementation is outside the retained capsule. This is not a verified root cause or a device-tested fix.

The experimental Onramp coordinator's `createPresenter(activity)` now documents calling `configure()` successfully first, and no longer calls `callbackStore.restore()` before building the presenter. The builder still updates the callback store. Preserve the earlier restore path as historical code; the retained caller does not show whether restoration happens elsewhere or verify redelivery on host recreation.

Identity removes direct AndroidX legacy support, Navigation Fragment and Navigation UI dependencies and disables its explicit view-binding setting; Compose and the API 24 floor remain. Onramp adds a test-only parameter-injector dependency, not a runtime requirement. The generated PaymentSheet API inventory adds a no-funding-sources Compose singleton with generated lambdas; it does not establish a new merchant API or user-visible behavior. The README, VERSION and gradle.properties otherwise advance the release number.

Located evidence:

- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.2/2026-11-24/release-notes.md:2`: “Fixed an ANR during passive CAPTCHA warm-up in PaymentSheet.”
- `raw/github/stripe/stripe-android/snapshots/2026-11-24-ecd20c3/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt:205`: `Call [configure] successfully before creating the presenter.`
- `raw/github/stripe/stripe-android/snapshots/2026-11-24-ecd20c3/files/paymentsheet/api/paymentsheet.api:483`: `public final class com/stripe/android/link/ui/nofundingsources/ComposableSingletons$NoFundingSourcesScreenKt {`

## `stripe-android@23.25.1` Integration Delta

Approved serial delta `github-3630ef97f4ea4cfafb7b` after 23.25.0 completed, exact SHA `bb0d8d09289cec10d303557e7300f6f5d58b9c06`; ingested 2026-10-27. Changelog date 2026-10-26; release publication 2026-10-27 04:25 China time. No earlier version knowledge is replaced.

### Link Return Error Display and Dependency Declaration

The release announces a fix for error messages disappearing from PaymentSheet after returning from Link. Relevant view-model/Link/return implementations are outside the capsule, so this is announcement-qualified, not independently reproduced behavior or proof of the root cause. It does not introduce Link itself, email OTP/MFA, a new merchant return API or a payment-status change. Preserve the previous retrospective OTP/MFA annotation separately. Test error display after returning from Link and continue to reconcile authoritative payment status server-side.

The complete retained payments-core build comparison adds only `implementation libs.androidx.webkit`. It is a production dependency declaration, not an exact resolved version or proof of a particular WebView feature, security fix, device floor or build success. The alias/version catalog is not retained; dependencies.gradle, migration guide, all compiled API inventories and retained merchant launcher/examples remain unchanged. README/VERSION/gradle.properties advance to 23.25.1. No new merchant call sequence or migration is documented.

### Reading, History and Located Grounding

Each snapshot retains 52 files: five modified and 47 unchanged; all 104 size/SHA-256/Git blob identities verified. All 170 upstream paths have dispositions (five retained, 165 exclusions), with zero gaps/unclassified changes. Raw changelog adds five release lines to its prior 4,921 lines, preserving every prior line and the retrospective Link note unchanged. User-approved focused reading covers complete changed short/authored content, prior/current build, comparison and cumulative wiki history; unchanged history, APIs and inventories mechanically verified and relevant shared context read. No extra collection, dependency resolution, SDK build/device/payment test, raw edit, commit or push.

Located excerpts:

- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.1/2026-10-27/release-notes.md:2`: "Fixed an issue where error messages could disappear from the PaymentSheet after returning from Link."
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/files/payments-core/build.gradle:29`: `implementation libs.androidx.webkit`.
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/files/gradle.properties:27`: `VERSION_NAME=23.25.1`.

## `stripe-android@23.25.0` Integration Delta

Approved serial delta `github-f18b69e5db01f4521d42`, from 23.24.0 to exact SHA `b792b5d72f208d155cb7564bcac239cfa87e1eb6`; ingested 2026-10-27. Raw changelog labels the release 2026-10-21; publication was 2026-10-22 08:30 China time. All older histories remain version-qualified below.

### New Payment-Method Declarations and Announcements

Compiled payments-core adds `PaymentMethod.Type.TouchNGo` and `TrueMoney`. Both PaymentMethodCreateParams and Companion expose matching creation overloads: no arguments; BillingDetails; BillingDetails plus Map; and those plus AllowRedisplay. Synthetic default helpers appear on Companion. No earlier payments-core inventory line is removed. Review exhaustive enum switches, but do not treat a no-argument overload as proof that every server-side required field is optional.

Release notes announce Touch 'n Go bindings and PaymentSheet support for payments and setup. TrueMoney is announced as bindings plus PaymentSheet support without explicitly specifying setup support. Model serialization, payment-method eligibility/forms, required fields, currencies, mandates, redirects and account enablement are outside the retained implementation. Neither symbol presence nor the Touch 'n Go setup announcement is proof of a complete recurring-payment integration or successful payment.

### Display Metadata and UI Evidence

Experimental Onramp's compiled PaymentMethodDisplayData adds `getCardFunding()` returning CardFunding; existing label/sublabel/icon/type members remain. This does not establish nullability, default funding type, wallet-specific population or formatting: model/interactor internals are excluded. OnrampCoordinator and its build file remain unchanged. This declaration is distinct from the earlier `23.24.0` wallet-label announcement and does not imply new React Native support. [[stripe-crypto-onramp]]

AddressElement asks before discarding unsaved changes according to release notes; its implementation is excluded. Generated Link VerificationBody Compose accessors are replaced/added; these compiler-generated names are not supported merchant integration APIs, and their changes do not prove OTP/MFA behavior. Retained merchant PaymentSheet/FlowController/Embedded examples, public launcher source, module floors, dependencies and migration guide are unchanged. README/VERSION/gradle.properties advance the release version; no mandatory merchant call-sequence migration is stated. No SDK build, device/UI, authentication or payment test was performed.

### Retrospective Link Note and Reading Scope

> [!warning] Contradiction
> The newer raw changelog inserts native Link email OTP and MFA support under `23.24.0`. That note is absent from the earlier retained `23.24.0` changelog/release notes. Preserve the later label separately from older evidence; do not attribute this as a new `23.25.0` feature or infer its exact first runtime release. Changed verification implementations are excluded. [[stripe-android-sdk]] records the same distinction.

All 4,911 prior changelog lines remain: nine inserted lines introduce 23.25.0 and one inserts the retrospective Link note, yielding 4,921 lines. Each capsule retains 52 files: seven modified, 45 unchanged, none added/removed. All 104 raw sizes, SHA-256 and Git blob IDs verified. The packet classifies 206 upstream paths (seven retained, 199 policy exclusions) with no gaps/unclassified changes; classification does not mean semantic inspection of excluded code.

User approved focused reading for both serial deltas: changed API declarations in affected context, authored content, release/comparison and cumulative wiki history read; unchanged API/changelog ranges and manifests mechanically verified, relevant shared pages read. This item is completed before starting 23.25.1. No extra collection, raw modification, cross-provider comparison, commit or push.

### Located Grounding

Under `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/files/`:

- `payments-core/api/payments-core.api:2200`: `public static final field TouchNGo Lcom/stripe/android/model/PaymentMethod$Type;`
- `payments-core/api/payments-core.api:2495`: `public static final fun createTrueMoney ()Lcom/stripe/android/model/PaymentMethodCreateParams;`
- `crypto-onramp/api/crypto-onramp.api:671`: `public final fun getCardFunding ()Lcom/stripe/android/model/CardFunding;`

## `stripe-android@23.24.0` Additive Full Ingest

### Preview Annotation Migration

Release notes direct preview users to replace `com.stripe.android.paymentelement.ApiConfigurationPreview` with `com.stripe.android.core.ApiConfigurationPreview`. The old annotation declaration disappears from the retained PaymentSheet API inventory. The complete prior/current Embedded example shows the new import and explicit opt-ins on checkout() and CheckoutResult; its server request, optional prefetch, configuration and confirmation flow otherwise remain unchanged. Six retained module Gradle files add the new opt-in (Crypto Onramp, Financial Connections, messaging, payments-core, PaymentSheet and card scanning).

```kotlin
// 23.24.0: replace the old paymentelement annotation import.
import com.stripe.android.core.ApiConfigurationPreview

@OptIn(ApiConfigurationPreview::class)
fun previewIntegrationBoundary() {
    // Keep the existing server-created Intent and Embedded configuration flow.
}
```

This import-only illustration was not compiled or run. Update compiler opt-in strings as well as source imports where applicable, recompile preview consumers and check dependent binaries. The old fully qualified annotation is not retained as an alias in the PaymentSheet API inventory; this is a compatibility change, not proof that every old binary fails or that all merchants must adopt the preview. The new core definition and ApiConfiguration implementation are excluded. Do not infer general availability, credential rotation or tenant isolation, or promote the separately restricted PaymentSheet configuration setter to a supported merchant API.

### Four Method Declarations and Support Announcements

Compiled payments-core adds `PaymentMethod.Type.Mondu`, `NgBankTransfer`, `NgUssd` and `NgWallet`. Matching `createMondu`, `createNgBankTransfer`, `createNgUssd` and `createNgWallet` static and Companion overloads accept no arguments, BillingDetails, BillingDetails plus Map, or those plus AllowRedisplay; synthetic default helpers are present. Existing declarations remain. Notes announce Naira bank transfer, USSD, Wallet and Mondu support for PaymentIntents in PaymentSheet.

These are observed API declarations plus upstream support announcements, not complete integration recipes. Parameter names/defaults, required fields, serialized codes, method selection/forms, redirect/next-action handling, eligibility, supported currencies and SetupIntent/recurring behavior are not established by this capsule. Review exhaustive enum switches and independently test applicable enabled methods. The prior `23.23.0` NgCard/GCash/QRIS/ShopeePay record remains separate; do not merge all methods into one introduction release.

### Restricted Onramp KYC and Announcement-Only Behavior

The complete OnrampCoordinator comparison adds `Presenter.fulfillKycRequirements()` with `@RestrictTo(RestrictTo.Scope.LIBRARY_GROUP)`. Its body only calls `coordinator.fulfillKycRequirements()`. Documentation describes collecting/submitting outstanding requirements and results through OnrampCallbacks. Presenter coordinator, callback model, document/camera/upload/network implementations are excluded. This is not a general merchant API or proof of authentication enforcement, complete KYC, callback delivery or persistence. The existing 23.23.0 callback-store restoration remains unchanged. Compiled generated AdditionalKycScreen singleton/accessors are replaced by KycScreen singleton/accessors; direct references carry compatibility risk, but these generated declarations are not supported merchant UI APIs. See [[stripe-crypto-onramp]].

Notes announce wallet card sublabels containing Credit/Debit/Prepaid with Card fallback, saved-address country-dropdown autofill, and Identity test-mode upload of bundled document/selfie images. Those implementations are outside the retained capsule. Identity public configuration/presentation source and its API inventory are unchanged; no new merchant test-mode switch or production identity-verification recipe is inferred. No device, camera, upload, wallet or payment flow was executed.

Retained production module floors are unchanged: the general README still says API 23+, while Identity/Onramp retain their scoped API 24 requirement. README, VERSION and gradle.properties advance the version. Other changed retained build content concerns preview opt-in, not new minimum versions, resolved dependencies or proof of a successful build. MIGRATING.md and dependency declarations are unchanged.

### Historical Attribution and Reading Scope

The raw cumulative changelog changes from 4,887 to 4,911 lines: 27 insertions and three removals, not insert-only history. Eighteen inserted lines introduce 23.24.0. It adds brandColor and moves the Identity/Onramp API 24 note into 23.17.0, removes that note's older Identity block from 23.15.0, adds manual document capture under 23.14.0, and adds image-upload crash/privacy-link fixes under 23.7.0.

> [!warning] Contradiction
> Earlier retained changelogs attributed the API 24 requirement to 23.15.0 retrospectively; this version moves it to 23.17.0. The observed retained build/styling boundary remains 23.16.0 -> 23.17.0. Preserve the older raw/wiki attribution and the new label separately; neither establishes a different first implementation release. The older capture/upload/privacy notes are retrospective announcements, not newly introduced 23.24.0 behavior. [[stripe-android-sdk]] and [[stripe-crypto-onramp]] preserve the same distinction.

Approved full mode overrides the packet's delta/high recommendation because the preview annotation changes package. Focused reading covers changed implementation/API sections and affected prior code, release/patch/build/short content and complete cumulative wiki pages; unchanged source/API inventories/history and both manifests were checked mechanically. Both 52-file snapshots match all hashes/sizes. No whole-upstream-tree audit, extra raw collection, cross-company comparison or Android build/device/payment test is claimed. This full ingest adds knowledge without replacing any earlier version section.

### `23.24.0` Grounding Excerpts

> `import com.stripe.android.core.ApiConfigurationPreview`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/playground/embedded/EmbeddedExampleActivity.kt:35`

> `public static final field Mondu Lcom/stripe/android/model/PaymentMethod$Type;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/payments-core/api/payments-core.api:2174`

> `public static final fun createNgUssd ()Lcom/stripe/android/model/PaymentMethodCreateParams;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/payments-core/api/payments-core.api:2423`

> `@RestrictTo(RestrictTo.Scope.LIBRARY_GROUP)`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt:294`

> `coordinator.fulfillKycRequirements()`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt:296`

## `stripe-android@23.23.0` Additive Full Ingest

### Authentication and Client-Secret Error Boundary

Release notes announce browsable activity resolution for intent URLs during payment authentication; helpful invalid PaymentIntent/SetupIntent client-secret errors without including the supplied value; and errors from legacy next-action APIs instead of uncaught exceptions. Retained Stripe.kt shows four Activity/Fragment handleNextActionForPayment/handleNextActionForSetupIntent methods replacing local ClientSecret(...).value construction with direct clientSecret forwarding to paymentController.startAuth inside lifecycleScope.launch. Request options and Intent-type forwarding remain unchanged; merchant method signatures do not change.

This proves removal of local wrapper validation, not disabled validation everywhere or independently verified error handling/redaction. PaymentController, client-secret model validation and authentication intent resolver are excluded. No supported result API migration, exact error text, comprehensive secret-safety guarantee or arbitrary deep-link safety follows from the retained caller alone. Keep secrets out of application logs and regression-test invalid credentials/authentication results; no device/security/payment tests were performed.

### Method Bindings and UI Announcements

Compiled payments-core adds Type.GCash, NgCard, Qris and ShopeePay plus static/Companion createGCash/createNgCard/createQris/createShopeePay overloads. PaymentMethod adds ngCard and Builder.setNgCard; NgCard declares brand/last4 and its Brand enum contains Amex, Mastercard, Unknown, Verve and Visa. Notes announce Naira card one-time PaymentSheet support, GCash support and QRIS/ShopeePay PaymentIntent support. These are declarations plus announcements, not proof of method eligibility, currency/account constraints, required fields, serialization, 3DS, redirects or SetupIntent support for those new methods. Review exhaustive type/brand switches and enabled payment flows.

Case-insensitive country/state prefill, rejecting incomplete optional Address Element phone numbers, and removing test-mode headers from PaymentSheet/CustomerSheet/Embedded Payment Element and Financial Connections are announcements with excluded implementation. Missing banners do not establish live credentials or payment success; explicitly verify backend/SDK environment.

### Retained Lifecycle and Internal Configuration Changes

- OnrampCoordinator now receives OnrampCallbackStore. Builder updates it with the built callbacks; createPresenter calls restore before creating presenter launchers. The caller comment explains that finished hosts remove global registrations and launchers may synchronously redeliver results. The prior builder wrote directly to global references and the prior presenter path lacked restoration. Store/component cleanup is excluded, so restored delivery, per-coordinator isolation and process-death safety remain unverified. Generated AdditionalKycScreen Compose declarations are not a supported new merchant KYC API; see [[stripe-crypto-onramp]].
- FinancialConnectionsSheet.Configuration.toInternal now wraps publishableKey/stripeAccountId in ApiConfiguration.State, still forwarding session client secret and optional preCollectedConsent. Public Configuration/present signatures remain unchanged. ApiConfiguration/internal configuration/network implementations are excluded; this does not prove key/account validation, credential rotation or tenant isolation.
- Identity source adds nullable primaryButtonStyle/secondaryButtonStyle properties and restricted parcelable color/shape/style types. Fields cover light/dark colors, radius/height, elevation, uppercase and secondary border. They are LIBRARY_GROUP-restricted, not general merchant APIs; rendering/validation is excluded. The public compiled Configuration signatures remain unchanged; generated DebugScreen class/BottomSheet accessor removal and PaymentSheet generated lambda replacements are compatibility observations, not removal of supported payment/Identity products.
- Build changes upgrade Paparazzi alpha tooling, exclude sdk-common from its root classpath, remove a root Emerge plugin declaration, and add Onramp debug/test/resources and payments-core test dependencies. No production module minimum change is observed; declarations do not prove build success or execution of upstream tests. README/VERSION/gradle.properties only advance the version.

> [!warning] Contradiction
> The new cumulative changelog places the reused-OnrampCoordinator/missing-callback fix under 23.22.0 retrospectively. That retained coordinator lacks the restoration/store changes. Preserve the upstream label and observed 23.22.0 -> 23.23.0 code boundary separately; neither establishes an earlier first implementation release.

All 4,865 prior changelog lines remain with 22 insertions (21 new-release lines and one retrospective note). Full ingest adds these facts without replacing the 23.22.0 or older histories.

### `23.23.0` Grounding Excerpts

> "Restricted intent URLs in payment authentication to browsable activity resolution."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/release-notes.md:2`

> "Return helpful errors for invalid PaymentIntent and SetupIntent client secrets without including the supplied value."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/release-notes.md:3`

> "Added Naira card API bindings and PaymentSheet support for one-time payments."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/release-notes.md:8`

> `callbackStore.restore()`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt:213`

> `apiConfiguration = ApiConfiguration.State(`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/financial-connections/src/main/java/com/stripe/android/financialconnections/FinancialConnectionsSheet.kt:75`

## `stripe-android@23.22.0` Additive Full Ingest

### FlowController Callback Ownership

Activity/Fragment Builder.build and all eight deprecated create overloads now obtain StoreViewModel from the host's ViewModelProvider under FLOW_CONTROLLER_STORE_KEY. They pass paymentElementCallbackIdentifier to FlowControllerFactory; paths configuring optional callbacks store them under that same identifier rather than FLOW_CONTROLLER_DEFAULT_CALLBACK_IDENTIFIER. StoreViewModel reuses PAYMENTSHEET_ID from SavedStateHandle or generates/stores a UUID. This extends the earlier 23.21.0 PaymentSheet change, not a new required merchant parameter.

The fixed owner/key can share a ViewModel across controllers. Do not infer per-instance isolation, persisted callback objects, process-restoration correctness or concrete factory cleanup. The Compose builder still delegates to internalRememberPaymentSheetFlowController; its implementation is excluded. Test deferred/external callbacks, host recreation and multiple-controller lifecycles before relying on the internal change.

### Payment and Specialized Module Changes

- Compiled payments-core adds GoPay, MoMo and Pix Type values, static/Companion createGoPay/createMoMo/createPix overloads, and DisplayPixDetails. Notes announce GoPay/MoMo PaymentIntent support and Pix PaymentIntent/SetupIntent support in PaymentSheet. Signatures do not establish request fields/defaults, serialization, mandates, method eligibility or a native subscription recipe; see [[stripe-pix]].
- Experimental Onramp adds KycInfo email/phone/rawPhone getters and constructor overloads while retaining earlier constructors, countryHint, SamsungPayConfig.collectContactInformation and PlatformPayAccountChangedException implementing StripeCryptoOnrampError. Release notes announce contact-only wallet prefill (validated E.164 phone and original rawPhone), not KYC submission; pre-authentication Google Pay/Samsung Pay collection; crypto-customer requirement for token creation; and repeated collection after account change. These changed internals are excluded, while the retained coordinator is unchanged. Celo is newly present in CryptoNetwork without proving serialized value or geographic/merchant availability; see [[stripe-crypto-onramp]].
- FinancialConnectionsEvent adds getFinancialConnectionsSessionId and component3. Event timing is only announced in the new cumulative historical note, not verified in the excluded event sender.
- Library-group-restricted Identity BiometricConsentConfiguration adds hideDeclineButton as a required second Boolean without a default; this changes that restricted source contract, not the general merchant Configuration constructor. The retained compiled identity inventory is unchanged.
- Compiled PaymentSheet removes generated StripeAndroidPrimaryButtonBinding and StripeFragmentPrimaryButtonContainerBinding declarations. Direct references carry compatibility risk; removal is not evidence that primary buttons or PaymentSheet were removed.
- Stopping the process-wide HTTP response cache and disabling Embedded saved-method View more/Edit during processing are release announcements. Cache/network and actual button-guard implementations are excluded. No runtime or device behavior was tested.

> [!warning] Contradiction
> The new cumulative changelog places Financial Connections session-ID and Pix bindings under 23.21.0 retrospectively, absent from that earlier retained API/notes. This comparison observes their 23.21.0 -> 23.22.0 declaration addition. Preserve both the later label and older immutable evidence; neither establishes the exact first implementation release.

README, VERSION and gradle.properties advance the release version without changing retained platform requirements. All 4,843 prior changelog lines remain with 22 insertions (18 new-release lines, four retrospective lines). Full mode is additive; no older sections are replaced.

### `23.22.0` Grounding Excerpts

> "These fields are not submitted with KYC."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/release-notes.md:4`

> "Creating a crypto payment token still requires a crypto customer."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/release-notes.md:6`

> "Added Pix support for PaymentIntents and SetupIntents in PaymentSheet."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/release-notes.md:14`

> `initializeCallbacks(storeViewModel.paymentElementCallbackIdentifier)`
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt:4231`

> "Whether to hide the decline button below the primary action."
>
> `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt:56`

## Architecture

The retained repository evidence separates the Android SDK into these principal layers:

1. `paymentsheet` owns PaymentSheet, FlowController, Embedded Payment Element, configuration, and public result contracts.
2. `payments-core` owns the `Stripe` client, Intent confirmation and next-action handling, Google Pay, PaymentLauncher, models, and public API signatures.
3. Product modules expose Connect embedded components, Financial Connections, Identity, Crypto Onramp, Payment Method Messaging, and card scanning.
4. Example applications demonstrate complete PaymentSheet, custom FlowController, and embedded-element lifecycles with server-created client secrets.

The build includes more modules than the bounded capsule retains. Module names in `settings.gradle` are inventory evidence, not a claim that every module is publicly supported or independently installable.

## Core Payment Surfaces

### PaymentSheet

PaymentSheet is the prebuilt collect-and-confirm UI. The preferred `PaymentSheet.Builder` registers result and optional custom/external/deferred-confirmation callbacks before building for an Activity, Fragment, or Compose host. Direct constructors remain available but are deprecated.

PaymentSheet supports three broad initialization patterns:

- an existing PaymentIntent client secret;
- an existing SetupIntent client secret; or
- `IntentConfiguration`, where a merchant callback creates or confirms the Intent on its server after payment details are collected.

`PaymentSheet.Configuration` controls merchant display, customer credentials, Google Pay, Link, appearance, billing/shipping collection, delayed methods, ordering, wallets, custom methods, and external methods. These options configure the client surface; account and payment-method eligibility still come from Stripe configuration and server-created resources.

### FlowController

FlowController supports merchant-owned checkout composition. The app configures the controller, presents payment options, renders the returned `PaymentOption`, and calls `confirm()` from its own buy button. The retained custom-flow example gets a PaymentIntent client secret from a backend before configuration.

### Embedded Payment Element

`EmbeddedPaymentElement` puts selectable payment UI directly in a Compose layout. Its contract includes configure, current option, clear, state restoration, and confirm operations. Result handling is explicit: `Completed`, `Canceled`, or `Failed`. The retained playground demonstrates both one-step completion and two-step navigation that returns updated element state.

### Direct Intent APIs

The `Stripe` entry point exposes PaymentIntent and SetupIntent confirmation, retrieval, and next-action handling, PaymentMethod creation, Sources, and Tokens. `PaymentLauncher` provides a narrower lifecycle-aware Intent confirmation surface for Activity, Fragment, and Compose.

The direct APIs use publishable keys, connected-account IDs, and client secrets. Secret-key creation of Intents, customers, sessions, and ephemeral credentials remains on the backend.

## `stripe-android@23.14.0` Integration Delta

LinkController private preview gains LinkAppearance with fluent lightColors/darkColors, primaryButton, reduceLinkBranding and style setters. Colors exposes primary, contentOnPrimary and borderSelected; primary-button configuration exposes nullable Float cornerRadiusDp and heightDp; style enumerates AUTOMATIC, ALWAYS_LIGHT and ALWAYS_DARK. Configuration adds appearance and billingDetailsCollectionConfiguration alongside existing identity/payment-method setters. The compiled API proves declarations only, not Kotlin parameter names, defaults, bounds, actual rendering or downstream collection behavior. No incompatible retained signature removal was observed.

CryptoNetwork adds Tempo. Internal CryptoOnramp preview API-version pinning is a release announcement, not independently verified request behavior: serializers, request implementation and current presenter internals are excluded. Do not infer account/network eligibility or promote private preview to general availability.

The cumulative changelog preserves all 4,733 prior lines and inserts eleven lines, including a billingDetailsCollectionConfiguration note under 23.13.1. That older retained API/notes did not contain this addition. Record the upstream retrospective attribution separately from the observed 23.13.1 -> 23.14.0 signature boundary; neither proves the exact first implementation release. README/gradle.properties/VERSION changes only advance the version; no deployment-floor change is established.

### Grounding excerpts

> "`LinkController` now supports appearance customization via `LinkAppearance` (private preview)."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.14.0/2026-09-29/release-notes.md` - PaymentSheet bullet

> `public final class com/stripe/android/link/LinkAppearance {`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/paymentsheet/api/paymentsheet.api:234`

> `public final fun billingDetailsCollectionConfiguration (Lcom/stripe/android/paymentsheet/PaymentSheet$BillingDetailsCollectionConfiguration;)Lcom/stripe/android/link/LinkController$Configuration;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/paymentsheet/api/paymentsheet.api:290`

> `public static final field Tempo Lcom/stripe/android/crypto/onramp/model/CryptoNetwork;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/crypto-onramp/api/crypto-onramp.api:186`

## `stripe-android@23.15.0` Integration Delta

Crypto Onramp adds SamsungPayConfig constructor overloads, a samsungPayConfig setter, samsungPayIsReadyCallback, PaymentMethodSelection.SamsungPay, SamsungPay payment/display enum cases and Available/Unavailable result types. Unavailable exposes SamsungPayException. The exception exposes reason, optional Integer Samsung Pay error code, underlying error, code/documentation/developer/user messages; reasons distinguish configuration, SDK, readiness, presentation, platform-key, credential, setup, app-update, temporary and general operation failures.

These are compiled declarations, not verified behavior or complete Kotlin call recipes: signatures omit parameter names and generic callback types. Do not infer units/defaults, SDK version constraints, supported card brands, credential serialization or automatic retries. The release requires the merchant app to provide the Samsung Pay SDK. Configuration/availability/request/error implementation is excluded. Collection is not checkout/settlement, and this Onramp API does not establish Samsung Pay support in ordinary PaymentSheet.

Release notes announce LinkController returning an error when no funding sources exist rather than silently falling back to card, and Agrobank/MBSB Bank/Bank of China FPX support with alphabetical ordering. Retained implementation does not verify either finding. Crypto build adds a test Turbine dependency; PaymentSheet build adds Pixel 2/API 33/google_apis managed test-device configuration. These test settings do not raise the merchant minimum Android version or prove test execution. README/VERSION/gradle.properties only bump the release. All 4,744 prior changelog lines survive with nine new release lines.

### Grounding excerpts

> "Integrators must provide the Samsung Pay SDK in their application."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.15.0/2026-09-29/release-notes.md` - CryptoOnramp bullet

> `public final class com/stripe/android/crypto/onramp/model/OnrampConfiguration$SamsungPayConfig {`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/files/crypto-onramp/api/crypto-onramp.api:368`

> `public final fun getError ()Lcom/stripe/android/crypto/onramp/exception/SamsungPayException;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/files/crypto-onramp/api/crypto-onramp.api:673`

## `stripe-android@23.16.0` Additive Full Ingest

### Link Entry-Point Control

`PaymentSheet.LinkConfiguration.Display` adds `WalletButtonHidden`. The retained configuration maps `Automatic` to Link enabled/button shown, `Never` to Link disabled/button hidden, and `WalletButtonHidden` to Link enabled/button hidden. The new value's documentation retains returning-user and inline-signup flows; the analytics value is `wallet_button_hidden`. The public constructor and builder still default to `Automatic`. This proves configuration logic and the documented contract, not every downstream rendering or payment result. Review exhaustive enum switches when upgrading.

```kotlin
val linkConfiguration = PaymentSheet.LinkConfiguration.Builder()
    .display(PaymentSheet.LinkConfiguration.Display.WalletButtonHidden)
    .build()
// Supply this through the existing PaymentSheet configuration integration.
// Hiding the wallet entry is not the same as disabling Link.
```

### Address Defaults and Historical Attribution

Release notes announce inline address autocomplete enabled by default in PaymentSheet, FlowController and AddressElement. Its implementation is excluded, so credential/prerequisite handling, supported locations, fallback behavior and the exact first implementation release are not independently established. The new cumulative changelog repeats the announcement under 23.15.0 as a later annotation, absent from the retained 23.15.0 notes/changelog. Preserve both dated records rather than silently backdating the earlier ingest. Applications should regression-test billing/shipping collection; the announcement does not establish removal of Google Places requirements.

### Authenticated Onramp Wallet Deletion

Experimental `OnrampCoordinator.deleteWalletAddress(walletId: String)` is documented to delete the specified crypto wallet from the current Link account and require an authenticated Link user. The method delegates to `interactor.deleteWalletAddress(walletId)`. Public signatures expose `OnrampDeleteWalletAddressResult.Completed` and `Failed`, with the latter carrying a Throwable. The interactor/request/model implementation is excluded; no claims about authorization enforcement, idempotency, deletion propagation or retries are established. Registered-wallet deletion is not a crypto transfer or Link-account deletion.

### Compatibility and Evidence Limits

README/VERSION/gradle.properties advance to 23.16.0 without changing the documented baseline platform floors. PaymentSheet build adds a testParameterInjector test dependency, not a merchant runtime requirement or proof that tests ran. Compiled inventories add a generated Financial Connections lambda accessor and remove a generated NFC lambda accessor; these are recorded as generated UI artifacts, not promoted as merchant API recipes. All 4,753 prior changelog lines remain, with 16 insertions including the retrospective annotation. Full mode adds this knowledge to existing history; it does not replace earlier versions.

### Grounding excerpts

> "Inline address autocomplete is now enabled by default in PaymentSheet and FlowController."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.16.0/2026-09-29/release-notes.md` - PaymentSheet bullet

> "Requires an authenticated Link user."
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt` - deleteWalletAddress documentation

> `Display.Never, Display.WalletButtonHidden -> false`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - shouldShowButton getter

## `stripe-android@23.17.0` Additive Full Ingest

### Keyless Address Autocomplete Migration

The migration guide directs removal of `PaymentSheet.Configuration.Builder.googlePlacesApiKey`, `AddressLauncher.Configuration.Builder.googlePlacesApiKey`, or Google Places key constructor arguments. They are deprecated, not yet removed, and the guide says autocomplete continues without the merchant key, including for integrations that never supplied one. Retained PaymentSheet source adds a deprecation message and keeps the old setter callable; compiled AddressLauncher signatures retain existing overloads and add a shorter overload. Complete AddressLauncher implementation and autocomplete networking are excluded, so detailed provider/request/fallback behavior is not established.

```kotlin
// 23.17.0 migration: remove the old .googlePlacesApiKey(...) call.
val configuration = PaymentSheet.Configuration.Builder(merchantDisplayName)
    .build()
// Keep the rest of the merchant's customer/wallet/billing configuration.
```

The earlier 23.16.0 section records that release's narrower evidence and remains historical. The explicit keyless contract is now supported by the 23.17.0 migration guide; it does not prove the exact first runtime implementation release.

### Identity Styling and Binary Compatibility

`IdentityVerificationSheet.Configuration` adds `@get:ColorInt val brandColor: Int? = null`, documented for native primary-action buttons, alongside brandLogo. `@JvmOverloads` preserves the one-argument constructor. Compiled `copy(Uri)` and `copy$default` are replaced with signatures including nullable Integer, while component2/getBrandColor are added. Optional Kotlin source syntax does not make the old binary copy ABI compatible: recompile dependent artifacts and review Java calls. Rendering implementation is excluded.

```kotlin
val identityConfiguration = IdentityVerificationSheet.Configuration(
    brandLogo = logoUri,
    brandColor = android.graphics.Color.rgb(20, 110, 80),
)
// Existing one-argument construction remains available.
```

### Scoped Platform Floors and Announcements

Both `identity/build.gradle` and `crypto-onramp/build.gradle` set `minSdkVersion 24`. Identity adds MediaPipe Tasks Vision; dependencies.gradle defines version 0.10.35. This is a production module requirement, unlike earlier managed test-device configuration, and must not be generalized to all SDK modules: the top-level README still documents API 23 for the general SDK. Integrators using Identity or Onramp should update their app floor and test the affected flow.

Release notes announce guided 3D selfie capture with left/right poses for supported verification sessions and Alipay SetupIntent support through direct APIs. The selfie capture and Alipay implementation are excluded, so exact eligible session types, capture/permission/failure details and direct confirmation recipes are not proven by this evidence. A generated Express Checkout lambda declaration is not a supported merchant entry-point recipe; generated Identity selfie UI declarations disappear without proving the flow was removed.

### Historical Attribution

The new cumulative changelog inserts the Identity/Onramp API 24 statement under 23.15.0, absent from that older retained build evidence. Record the later attribution separately from the observed 23.16.0 -> 23.17.0 build boundary. All 4,769 prior changelog lines survive with 14 insertions; all prior migration content survives with five inserted lines. Older knowledge is retained rather than replaced.

### Grounding excerpts

> "Address autocomplete continues to work without a Google Places API key, and integrations that did not provide one receive autocomplete automatically."
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/MIGRATING.md` - Migrating from versions < 23.17.0

> `@get:ColorInt val brandColor: Int? = null`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt` - Configuration

> `minSdkVersion 24`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/identity/build.gradle` and `crypto-onramp/build.gradle` - defaultConfig

## `stripe-android@23.17.1` Additive Full Ingest

### Announced Checkout Fixes

The release notes announce three PaymentSheet fixes:

- Klarna billing-address fields update after a country change.
- Wero no longer displays duplicate country fields during full billing-address collection.
- Selecting `Not you?` during Link 2FA fully logs out the previous account, fixing blocked subsequent logins.

These are upstream announcements, not independently verified implementation behavior: changed billing-form and Link logout internals are excluded. Regression-test the affected address/account-switch paths; no additional assumptions about backend sessions, credential invalidation, retries or settlement follow from these notes.

### Generated Binding Compatibility

The compiled PaymentSheet inventory removes `com.stripe.android.paymentsheet.databinding.StripeGooglePayButtonBinding` entirely, including Google Pay layout/button fields, bind/inflate methods and getRoot. A direct caller's old references are no longer represented in the retained public inventory; that concrete source/binary risk justified the approved full-mode override. Do not adopt generated binding classes as merchant integration entry points. This removal is not evidence that Google Pay support was removed: the existing public launcher evidence remains unchanged, and this release's README still lists Google Pay.

Identity's compiled inventory adds `ComposableSingletons$IdentityTopAppBarKt` and its generated lambda accessor; that alone establishes no new merchant-facing feature. README/VERSION/gradle.properties advance to 23.17.1. Prior platform, keyless-address, Identity styling/copy and module-floor findings remain version-qualified. All 4,783 prior changelog lines remain with seven inserted lines; no retrospective edit was found in this comparison.

### Grounding excerpts

> "Fixed an issue where Klarna billing address fields did not update when the country changed."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/release-notes.md:2`

> "Fixed an issue where Wero displayed duplicate country fields when collecting a full billing address."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/release-notes.md:3`

> `public final class com/stripe/android/paymentsheet/databinding/StripeGooglePayButtonBinding : androidx/viewbinding/ViewBinding {`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/paymentsheet/api/paymentsheet.api:2212` - prior declaration; absent from the current API inventory

## `stripe-android@23.18.0` Additive Full Ingest

### Six PaymentSheet Support Announcements and API Additions

Release notes announce support for SeQura, PAYCO, Korean cards, Naver Pay, Kakao Pay and Scalapay. The compiled payments-core API directly adds `PaymentMethod.Type.Sequra`, `Payco`, `KrCard`, `NaverPay`, `KakaoPay` and `Scalapay`. `PaymentMethodCreateParams` and its Companion expose matching `createSequra`, `createPayco`, `createKrCard`, `createNaverPay`, `createKakaoPay` and `createScalapay` overloads: no arguments, BillingDetails, BillingDetails plus Map, and BillingDetails plus Map plus AllowRedisplay. Companion also exposes synthetic default helpers. No prior payments-core inventory line was removed.

These signatures establish API presence, not default argument values, field requirements, serialized codes or a complete integration recipe. Actual PaymentSheet selection, form generation, redirect/next-action handling and current model serialization are excluded. Merchant enablement, country/currency and recurring/mandate eligibility must not be inferred. Review exhaustive enum switches and test applicable configured payment methods. General BNPL and Korean-method knowledge stays in [[stripe-bnpl]] and [[stripe-korea-payment-methods]] rather than being rewritten from SDK declarations.

### Address Provider and Build Changes

AddressElement release notes now specify Stripe-hosted autocomplete by default. Preserve this provider-specific announcement alongside 23.16.0's default-inline-autocomplete record and 23.17.0's explicit keyless migration. The request/fallback implementation remains excluded; this does not prove the exact first provider-switch release, universal address coverage or fallback behavior.

`dependencies.gradle` changes `com.google.android.gms:play-services-wallet` from 19.5.0 to 20.0.0. It is a dependency declaration, not proof of a changed minimum Android floor or runtime Google Pay behavior. The root build removes a TapToAdd instrumentation-test exclusion; that is test configuration, not a payment feature or evidence of test execution. README/VERSION/gradle.properties advance to 23.18.0; earlier scoped Identity/Onramp API 24 floors remain historical.

### Onramp KYC Types and Identity Restriction

The compiled Onramp inventory adds `IdType` values CanadianSocialInsuranceNumber, ColombianTaxIdentificationNumber, PhilippinesTaxpayerIdentificationNumber and SocialSecurityNumber. `KycInfo` gains getIdType and constructor overloads containing IdType while retaining previous constructors. Signatures alone do not establish parameter names/defaults, identifier format validation, serialization or supported geography: model/request internals remain excluded. See [[stripe-crypto-onramp]].

Identity's retained source adds nullable `Configuration.biometricConsent`, default null, documented to use the default consent header when null. Its getter/setter and nested Parcelable `BiometricConsentConfiguration(hideBrandingHeader: Boolean)` are restricted to LIBRARY_GROUP. This is not a supported general merchant API; excluded rendering code is not independently verified. The property lives outside Configuration's primary constructor, so this source does not place it in the generated data-class copy/equality contract. Existing brandLogo/brandColor construction and prior version-qualified copy-compatibility findings are retained.

### Historical Attribution

All 4,790 prior cumulative changelog lines survive, with sixteen inserted lines. Thirteen introduce 23.18.0; three add an Onramp KYC note under 23.17.1. Those IdType/getIdType declarations and that note were absent from the retained 23.17.1 evidence. Preserve the later upstream attribution separately from the observed 23.17.1 -> 23.18.0 API boundary; neither proves the exact first implementation release. Additive full ingest retains all previous version knowledge.

### Grounding excerpts

> "Added support for SeQura."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/release-notes.md:2`

> "Use Stripe-hosted address autocomplete by default."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/release-notes.md:10`

> `public final fun getIdType ()Lcom/stripe/android/crypto/onramp/model/IdType;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/crypto-onramp/api/crypto-onramp.api:258`

## `stripe-android@23.19.0` Additive Full Ingest

### Returning-User Link Visibility Contract

The retained `PaymentSheet.LinkConfiguration.Display.WalletButtonHidden` documentation now says Link remains enabled, including automatic verification and inline sign-up, and its button/row is shown when an existing Link user is detected but hidden otherwise. `shouldDisplay` continues to return true for this mode and false for Never; constructor/builder defaults remain Automatic. The earlier internal `shouldShowButton` getter, which returned false for WalletButtonHidden, is removed. Compiled public API inventories are unchanged: this is not an observed public signature break.

> [!warning] Contradiction
> The earlier 23.16.0 through retained 23.18.0 source documented an always-hidden Link button/row. The 23.19.0 source documents conditional visibility for detected existing users. Preserve the older section and code example as historical; do not infer that the enum name guarantees unconditional hiding in 23.19.0. [[stripe-android-sdk]] records the same version distinction.

Detection and downstream rendering implementation remain excluded. The declaration/documentation change does not prove how users are detected, when UI updates, what happens on account switching or whether a specific device shows the button. Regression-test existing-user, new-user and account-switch cases; do not equate enabled Link or SDK completion with successful payment/settlement. [[stripe-link]] holds the native contract separately from web integration behavior.

### Localization, Race Fix and Resource Shrinking

Release notes announce Welsh (United Kingdom), Arabic (Saudi Arabia), and a rare PaymentSheet race-condition fix for a half-visible sheet. README adds Welsh to its localization list but omits Arabic; this is differing documentation coverage, not proof that Arabic is absent from the SDK. Locale resources and presentation/race-fix internals are excluded, so translations, RTL behavior and the actual fix are not independently verified.

Gradle sets `android.r8.optimizedResourceShrinking=true` and updates VERSION_NAME; README/VERSION advance to 23.19.0. This is build-configuration evidence, not a measured app-size improvement, successful release build, changed device floor or verified runtime behavior. All 4,806 prior raw changelog lines survive with nine inserted release lines and no retrospective rewrite in this comparison. Full mode adds the new contract and preserves all older knowledge.

### Grounding excerpts

> "Its button or row is shown when an existing Link user is detected and hidden otherwise."
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt:3769`

> "Added Arabic (Saudi Arabia) localization."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/release-notes.md:3`

> "Fixed a rare race condition which could result in the payment sheet being half-visible on screen."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/release-notes.md:6`

## `stripe-android@23.20.0` Integration Delta

### Bizum and Next-Action Declarations

PaymentSheet release notes announce Bizum support. The compiled payments-core API adds `PaymentMethod.Type.Bizum` and `StripeIntent.NextActionType.AwaitAuthorization`, without removing prior declarations. These are observed enum additions, not proof that every account supports Bizum or that AwaitAuthorization always belongs to Bizum. Model serialization, next-action processing and PaymentSheet forms/routing are excluded. Review exhaustive switches and independently verify merchant enablement and flow prerequisites; no authorization timeout, recurring eligibility or payment/settlement guarantee follows from these signatures.

Release notes also announce fixes for Alipay+ and Alipay SDK redirects. Their changed implementations are excluded, so exact redirect/fallback/callback behavior is not independently verified. Preserve the earlier version-qualified Alipay findings rather than merging distinct fixes.

### Google Pay Repository Configuration

The complete current/prior GooglePayLauncher source shows a new explicit `googlePayConfig = GooglePayConfig(context)` argument in four repository-factory paths: ordinary Activity, library-group-restricted React Native Activity, Fragment and Compose. Existing readiness initialization remains asynchronous through `repository.isReady().first()`; presentation still checks `isReady`, and SetupIntent presentation still requires a currency code. Public launcher signatures are unchanged. This is an internal construction change, not a new merchant call requirement.

GooglePayConfig and DefaultGooglePayRepository implementations are not retained. Do not infer exact publishable-key/connected-account handling, tokenization data, the prior constructor default, or changed readiness outcomes. Regression-test affected wallet paths; no device or payment execution was performed.

Financial Connections adds `testImplementation testLibs.androidx.composeUi`; this is test configuration, not a merchant runtime dependency or new device floor. README/VERSION/gradle.properties advance the release version. PaymentSheet API adds a generated NFC close-button lambda accessor, not a merchant-facing integration feature. All 4,815 prior raw changelog lines survive with eight inserted release lines and no retrospective edits; all older wiki history remains intact.

### Grounding excerpts

> "Added support for Bizum."
>
> `raw/github/stripe/stripe-android/releases/stripe-android/23.20.0/2026-09-29/release-notes.md:5`

> `public static final field AwaitAuthorization Lcom/stripe/android/model/StripeIntent$NextActionType;`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/files/payments-core/api/payments-core.api:3687`

> `googlePayConfig = GooglePayConfig(context),`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncher.kt:89` - also at 134, 183 and 423

## `stripe-android@23.21.0` Additive Full Ingest

### Host-Owned PaymentSheet Callback Identity

Activity and Fragment constructors/builders now retrieve StoreViewModel from the host ViewModelProvider. Its getter reuses a SavedStateHandle value or generates a UUID, saves it under PAYMENTSHEET_ID and returns it. The identifier is passed to DefaultPaymentSheetLauncher and used as the PaymentElementCallbackReferences key; the prior source used PAYMENT_SHEET_DEFAULT_CALLBACK_IDENTIFIER. FlowController's callback setter still uses its separate default identifier. Public constructor/builder signatures remain represented in the compiled inventory.

This is host-owned identity, not evidence that every PaymentSheet instance gets an independent key. Multiple sheets under the same owner can retrieve the same ViewModel; do not claim guaranteed isolation, callback redelivery or successful process restoration. The concrete launcher, callback registry and internal Compose helper are excluded. Preserve lifecycle registration and test deferred/custom/external callbacks across recreation, navigation and multiple hosts; no device execution was performed.

Generated public inventories also remove ComposableSingletons$UserAttestationScreenKt and replace the ExpressCheckoutElementContentKt lambda getter (Function4 -> Function5 with a changed generated name), while adding an NFC scanning accessor. Direct references have source/binary compatibility risk; generated classes are not merchant entry points. Their removal is not evidence that user attestation or Express Checkout features were removed.

### Embedded API Configuration Preview

Release notes announce EmbeddedPaymentElement.Configuration.apiConfiguration in public preview for publishable key and Stripe account ID. The compiled builder adds apiConfiguration(ApiConfiguration) and ApiConfigurationPreview. The retained example opts into the preview, fetches checkout data before configure on its optional preview path, skips global PaymentConfiguration.init on that path and supplies ApiConfiguration from the returned publishable key. It keeps the prefetched CreateIntentResult for its existing deferred callback. The default non-preview path still initializes global configuration through checkout.

```kotlin
// Excerpt of the retained preview example; not a complete checkout integration.
@OptIn(ApiConfigurationPreview::class)
fun configureEmbedded(publishableKey: String) =
    EmbeddedPaymentElement.Configuration.Builder("Powdur")
        .apiConfiguration(ApiConfiguration(publishableKey))
        .build()
```

This illustrative excerpt was not compiled or run. The example does not supply a connected-account ID; announcement and API presence do not prove its detailed request behavior. ApiConfiguration implementation and EmbeddedPaymentElement configuration/request internals are excluded. Do not infer automatic credential rotation or tenant isolation.

PaymentSheet source separately adds internal nullable ApiConfiguration.State, initialized to null, a library-group-restricted builder setter, forwarding during build and reconstruction in newBuilder. Its documentation states that omitted configuration uses PaymentConfiguration credentials. This restricted PaymentSheet/FlowController surface is not the publicly announced Embedded preview API; it is not a supported general merchant customization recipe.

### Financial Connections Consent and Error Contracts

FinancialConnectionsSheet adds present(configuration, preCollectedConsent: FinancialConnectionsPreCollectedConsent?). The old present(configuration) remains and delegates with null. Source documentation describes previously merchant-collected consent to link an account; conversion forwards it into internal configuration without changing the retained key/session/account fields. The consent type, legal sufficiency, validation, persistence and server propagation are excluded: do not infer skipped consent UI or universal eligibility.

Compiled CollectBankAccountLauncher adds consent-taking PaymentIntent/SetupIntent overloads plus default helpers, retaining old calls. New abstract interface methods mean custom implementers should recompile/review implementations; signature additions alone are not blanket compatibility proof. The launcher implementation is excluded. Financial Connections also exposes NO_ELIGIBLE_ACCOUNTS. Notes announce preserving no_eligible_accounts instead of unexpected_error in onEvent and suppressing background authorization-session telemetry failures from those callbacks. Error mapping/telemetry implementation is excluded; treat these as announcements, not independently executed results.

### Onramp, Payment Methods and Historical Attribution

Experimental OnrampCoordinator.Presenter adds presentTermsAndConditionsIfNeeded and presentTermsOfServiceIfNeeded. Both require an authenticated Link user by documentation; call the first before checkout and the second during onboarding after authentication. They delegate to the presenter coordinator and use corresponding OnrampCallbacks. Compiled API adds those hooks and OnrampPartnerTermsResult variants Accepted, Cancelled, Failed with Throwable, and NotRequired. Enforcement, persistence, UI, versioned acceptance and retry internals are excluded. See [[stripe-crypto-onramp]]; terms acceptance is not payment completion.

Notes announce MB WAY support and a fix for rejecting valid card numbers in BIN ranges with differing PAN lengths, including some 16-digit UnionPay cards. Compiled payments-core directly adds PaymentMethod.Type.MbWay and StripeIntent.NextActionType.MbWayAwaitAuthorization. Selection/next-action/card-validation implementations are excluded, so eligibility, waiting duration and the exact validation algorithm are not established. Review exhaustive enum switches and test configured methods; don't assume authorization or settlement merely from SDK completion.

The current raw changelog has 4,843 lines versus 4,823 previously: 23 inserted lines and three removed/moved lines. Thirteen introduce 23.21.0; three add an Identity background-color fix under 23.20.0; four add Onramp terms methods under 23.19.0; three place the KYC note under 23.18.0, removing the identical three-line block from 23.17.1. The Identity fix implementation is excluded. README/VERSION/gradle.properties only advance the release; earlier scoped module floors remain intact.

> [!warning] Contradiction
> The 23.18.0 ingest above records the earlier raw changelog's retrospective KYC attribution to 23.17.1. The 23.21.0 raw changelog moves it to 23.18.0 and backdates terms methods to 23.19.0, although retained terms API/source through 23.20.0 lacked them. Keep those prior records and the observed 23.20.0 -> 23.21.0 terms boundary separately; neither label alone proves the exact first implementation release. [[stripe-android-sdk]] and [[stripe-crypto-onramp]] record the same distinction.

### Grounding excerpts

> `savedStateHandle[ID_KEY] = storeId`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt:4587`

> "Call this before checkout."
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt:288`

> `present(configuration = configuration, preCollectedConsent = null)`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/financial-connections/src/main/java/com/stripe/android/financialconnections/FinancialConnectionsSheet.kt:49`

> `@OptIn(ApiConfigurationPreview::class)`
>
> `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/playground/embedded/EmbeddedExampleActivity.kt:64`

## Google Pay

`GooglePayLauncher` checks device readiness before it can present. It confirms PaymentIntents or SetupIntents and returns `Completed`, `Canceled`, or `Failed`. SetupIntent use requires a currency code for the Google Pay request even though Stripe's SetupIntent object does not require one.

Configuration includes environment, merchant country/name, email and billing-address collection, existing-method readiness, credit-card acceptance, and selected extra networks. `GooglePayPaymentMethodLauncher` supports PaymentMethod-only collection for custom flows.

## Specialized Product Modules

### Connect

`EmbeddedComponentManager` is initialized with a publishable key and a callback that fetches a server-created client secret. It creates Account Onboarding, Payments, and Payouts components and can update appearance. Activity lifecycle registration is mandatory for every Activity that hosts an embedded component. The cumulative changelog records Payments and Payouts as generally available in `23.12.0`.

### Financial Connections

`FinancialConnectionsSheet` presents bank-account linking and returns session data or token-oriented results. Its launcher must be registered unconditionally during Activity or Fragment initialization. Configuration includes a Financial Connections session client secret, publishable key, and optional connected-account ID.

### Identity

`IdentityVerificationSheet` supports Activity, Fragment, and Compose hosts. Presentation requires a verification-session ID and ephemeral-key secret, both supplied from a merchant backend. Results are `Completed`, `Canceled`, or `Failed`.

### Crypto Onramp

The experimental `OnrampCoordinator` covers Link account discovery and authentication, KYC, compliance identifiers, wallet registration and ownership challenges, payment-method collection, crypto payment-token creation, and checkout. Public source does not imply general merchant access.

### Payment Method Messaging

The public-preview Compose element displays BNPL promotional messaging. Amount and currency are required; locale, country, and Affirm/Afterpay-Clearpay/Klarna selection are optional. Configuration can succeed with content, succeed with `NoContent`, or fail.

### Card Scanning

The retained direct `CardScanSheet` types are library-group restricted. The changelog records Stripe card scanning returning in public preview in `23.6.0` through Stripe UI surfaces. This is distinct from treating the restricted classes as a supported direct merchant API.

## Platform and Migration Requirements

| Requirement | `23.13.1` baseline |
| --- | --- |
| Android | 6.0 / API 23+ |
| `compileSdkVersion` | 36+ |
| Android Gradle Plugin | 8.13.2 |
| Gradle | 9.3.1 |
| Kotlin | 2.3.10 |
| Jetpack Compose | 1.10.x for SDK 23.x |

The v23 migration raises the Android and SDK floors. The v22 migration removes legacy payment methods and token-oriented APIs, 3DS1, old Google Pay launchers, and accidentally public internals while moving public configuration toward builders. The v21 migration removes Basic Integration in favor of Mobile Payment Element.

## Version History

### `stripe-android@24.3.0`

Published 2026-12-19 UTC. Opt-in Link billing defaults match iOS 27.2.0 in the reviewed confirmation paths. Saved-card selection, wallet confirmation and per-item discount reporting are distinct. See [[changelog-github-stripe-android]].

### `stripe-android@24.2.0`

Published 2026-12-14 UTC. PaymentSheet and Google Pay handle restored result extras; Connect's banner leaves preview and Financial Connections announces instant microdeposit verification. See [[changelog-github-stripe-android]].

### `stripe-android@24.1.0`

Published 2026-12-08 UTC. FlowController invalidates stale Link state, visible fields respect clearing, and private-preview Google Pay confirmation can use the recalculated total. See [[changelog-github-stripe-android]].

### `stripe-android@24.0.0`

Full additive major baseline: Android toolchain floor, PaymentSheet breaking changes, private-preview Checkout Session UI, and the source-versus-notes API-version discrepancy. See [[changelog-github-stripe-android]].

### `stripe-android@23.24.0`

Upstream changelog date 2026-10-19; publication 2026-10-20 03:03 China time. Approved additive full mode with focused reading for preview-annotation migration; adds four payment-method declarations and restricted KYC delegation with announcement-only behavior explicitly qualified. Retrospective Identity attribution changes and all older histories remain preserved. See [[changelog-github-stripe-android]].

### `stripe-android@23.23.0`

Published 2026-10-12; approved additive full mode with focused reading for unbounded security impact. Adds legacy next-action caller changes, Onramp callback restoration and method/internal-style declarations; security/UI announcements and implementation gaps remain explicit. Older history and retrospective labels retained; see [[changelog-github-stripe-android]].

### `stripe-android@23.22.0`

Published 2026-10-05; approved additive full override with focused reading. Adds FlowController host-owned callback wiring, wallet/contact and method declarations; announcements and excluded implementation remain qualified. Older history and retrospective attribution are retained; see [[changelog-github-stripe-android]].

### `stripe-android@23.21.0`

Published 2026-09-28; additive full override with focused reading approved for callback/lifecycle and generated compatibility changes. Adds Embedded preview example, consent/terms contracts and qualified payment/error announcements. Preserves moved/retrospective changelog attribution and all earlier knowledge; see [[changelog-github-stripe-android]].

### `stripe-android@23.20.0`

Published 2026-09-21; approved focused-reading delta adds Bizum/next-action declarations and explicit internal Google Pay configuration, distinguishing Alipay announcements from retained implementation. Older history remains; see [[changelog-github-stripe-android]].

### `stripe-android@23.19.0`

Published 2026-09-15; approved additive full mode with focused reading for revised returning-user Link visibility. Public signatures remain unchanged; conditional UI contract, qualified localization/race-fix announcements and resource-shrinking setting are recorded without replacing earlier history. See [[changelog-github-stripe-android]].

### `stripe-android@23.18.0`

Published 2026-09-08; approved additive full mode with focused reading for six announced PaymentSheet methods and the address provider default. Adds directly observed API/KYC declarations and restricted Identity source contract, with implementation gaps and retrospective attribution kept explicit. Older history remains intact. See [[changelog-github-stripe-android]].

### `stripe-android@23.17.1`

Published 2026-08-31; approved full override with focused reading for generated binding binary removal. Records announcement-qualified Klarna/Wero/Link fixes without replacing prior architecture or history. See [[changelog-github-stripe-android]].

### `stripe-android@23.17.0`

Published 2026-08-24; full override with focused reading approved for Identity binary-copy incompatibility and Identity/Onramp API 24 floors. Adds keyless-autocomplete migration and styling contracts, qualified Alipay/selfie announcements and historical attribution notes. Earlier findings remain queryable. See [[changelog-github-stripe-android]].

### `stripe-android@23.16.0`

Published 2026-08-18; additive full mode approved over the generated delta recommendation because of announced defaults across three UI surfaces. Focused reading preserves unchanged evidence and all older knowledge. Adds Link entry-point control and wallet-deletion contracts; autocomplete remains announcement-qualified. See [[changelog-github-stripe-android]].

### `stripe-android@23.15.0`

Published 2026-08-10; approved focused-reading delta from stripe-android@23.14.0. Adds optional Onramp wallet contracts and clearly qualified release announcements. Older knowledge remains; see [[changelog-github-stripe-android]].

### `stripe-android@23.14.0`

Published 2026-08-03. Approved bounded delta from stripe-android@23.13.1 with focused reading; records additive preview contracts and distinguishes the later historical annotation. Earlier knowledge remains intact. See [[changelog-github-stripe-android]]; this is ingest progress, not a latest-upstream claim.

### `stripe-android@23.13.1`

The exact patch fixes Alipay test-mode reconciliation and closeout. It does not introduce the broader baseline architecture summarized above.

### Accumulated `23.9.0--23.13.0` Context

- `23.9.2` enriches payment/setup confirmation errors with error code, decline code, and error type and expands Crypto Onramp diagnostics.
- `23.10.0--23.11.0` adds Identity manual capture and changes EU Crypto Onramp compliance/attestation contracts.
- `23.12.0` marks Connect Payments and Payouts embedded components generally available and adds a private-preview standalone Link controller.
- `23.13.0` localizes declined-card errors from 3DS2 flows and changes private-preview Link SetupIntent confirmation to an explicit post-selection step.

These milestones come from the retained cumulative changelog, not automated comparisons against every intermediate release.

### Legacy `stripe-android@23.8.0`

The May 2026 manual capsule established PaymentSheet, FlowController, CustomerSheet, Embedded Payment Element, the `Stripe` client, Google Pay, 3DS2 configuration, models, and the platform requirements. Those findings remain queryable and are extended rather than replaced by this baseline.

## Integration Guidance

- Prefer PaymentSheet for a maintained prebuilt checkout, FlowController for merchant-owned confirmation UI, and Embedded Payment Element for inline payment-method UI.
- Create Intents and session credentials on the backend; return only publishable configuration and client secrets to the app.
- Treat `Completed` as completion of the SDK interaction, not settlement evidence; fulfill from successful server-side events.
- Register Activity Result based launchers during the host initialization path, before attempting presentation.
- Verify payment-method, country, currency, connected-account, and preview eligibility independently of public API presence.
- Review `MIGRATING.md` before a major upgrade and regression-test Compose, Google Pay, 3DS, delayed methods, and process recreation.
- For Android digital goods, verify current Google Play and regional billing policy in addition to SDK capability.

## Related

- Company: [[stripe]]
- Concept: [[stripe-android-sdk]]
- Native counterpart: [[source-github-stripe-ios]]
- React Native bridge: [[source-github-stripe-react-native]]
- History: [[changelog-github-stripe-android]]

## Raw Sources

- `stripe-android@24.3.0`: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.3.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.3.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.2.0--24.3.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.2.0--24.3.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-68fbdfd791271580a225/attachment.json).
- Tagged files: [PaymentSheet.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt), [PaymentSheetContract.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheetContract.kt), [CheckoutElementsController.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutElementsController.kt), [CompleteFlowActivity.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/samples/ui/paymentsheet/complete_flow/CompleteFlowActivity.kt), [CustomFlowActivity.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/samples/ui/paymentsheet/custom_flow/CustomFlowActivity.kt), [paymentsheet.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/api/paymentsheet.api), [payments-core.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/payments-core/api/payments-core.api), [identity.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/identity/api/identity.api), [build.gradle](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/paymentsheet/build.gradle), [CHANGELOG.md](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/files/CHANGELOG.md).
- Supplemental files: [PreselectLinkExperiment.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/common/analytics/experiment/PreselectLinkExperiment.kt), [DefaultLinkConfirmationHandler.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/confirmation/DefaultLinkConfirmationHandler.kt), [LinkApiRepository.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/repositories/LinkApiRepository.kt), [LinkAttachedBillingDetails.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/utils/LinkAttachedBillingDetails.kt), [LinkPassthroughConfirmationDefinition.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/link/LinkPassthroughConfirmationDefinition.kt), [EmbeddedPaymentMethodVerticalLayoutInteractorFactory.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/content/EmbeddedPaymentMethodVerticalLayoutInteractorFactory.kt), [InitialPaymentOptionsScreenFactory.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/InitialPaymentOptionsScreenFactory.kt), [PaymentOptionsWalletsInteractor.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/PaymentOptionsWalletsInteractor.kt), [SheetSubmitter.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/SheetSubmitter.kt), [DefaultPaymentSheetLauncher.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/DefaultPaymentSheetLauncher.kt), [PaymentElementLoader.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/state/PaymentElementLoader.kt), [FeatureFlags.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/stripe-core/src/main/java/com/stripe/android/core/utils/FeatureFlags.kt).

- `stripe-android@24.2.0`: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.2.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.2.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.1.0--24.2.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.1.0--24.2.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-efcd38bf296aa6d84380/attachment.json).
- Tagged files: [PaymentSheetContract.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheetContract.kt), [IdentityVerificationSheet.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt), [CardScanSheet.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/stripecardscan/src/main/java/com/stripe/android/stripecardscan/cardscan/CardScanSheet.kt), [EmbeddedComponentManager.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/connect/src/main/java/com/stripe/android/connect/EmbeddedComponentManager.kt), [financial-connections.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/financial-connections/api/financial-connections.api), [paymentsheet.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/paymentsheet/api/paymentsheet.api), [CheckoutElementsController.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutElementsController.kt), [CHANGELOG.md](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/files/CHANGELOG.md).
- Supplemental files: [GooglePayLauncherContract.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncherContract.kt), [GooglePayPaymentMethodLauncherContractV2.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayPaymentMethodLauncherContractV2.kt), [IntentUtils.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/stripe-core/src/main/java/com/stripe/android/core/utils/IntentUtils.kt).

- `stripe-android@24.1.0`: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.1.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.1.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.0.0--24.1.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.0.0--24.1.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-190f151c40123261c97a/attachment.json).
- Tagged files: [PaymentSheet.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt), [CheckoutElementsController.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutElementsController.kt), [paymentsheet.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/paymentsheet/api/paymentsheet.api), [OnrampCoordinator.kt](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt), [crypto-onramp.api](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/crypto-onramp/api/crypto-onramp.api), [CHANGELOG.md](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/files/CHANGELOG.md).
- Supplemental files: [CheckoutGooglePayPaymentDataUpdateCallback.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutGooglePayPaymentDataUpdateCallback.kt), [GooglePayConfirmationDefinition.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/gpay/GooglePayConfirmationDefinition.kt), [CheckoutSessionConfirmationInterceptor.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/intent/CheckoutSessionConfirmationInterceptor.kt), [FlowControllerConfigurationHandler.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/flowcontroller/FlowControllerConfigurationHandler.kt), [CompleteFormFieldValueFilter.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/forms/CompleteFormFieldValueFilter.kt).

- `raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/manifest.json` - exact-SHA 24.0.0 capsule
- `raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/files/MIGRATING.md` - tagged migration guide
- `raw/github/stripe/stripe-android/releases/stripe-android/24.0.0/2026-12-06/manifest.json` - package release identity and date
- `raw/github/stripe/stripe-android/releases/stripe-android/24.0.0/2026-12-06/release-notes.md` - release announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.26.0--24.0.0/comparison.json` - exact-SHA comparison

- `raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/manifest.json` - exact-SHA 23.26.0 capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.26.0/2026-11-24/manifest.json` - package release identity and date
- `raw/github/stripe/stripe-android/releases/stripe-android/23.26.0/2026-11-24/release-notes.md` - release announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.2--23.26.0/comparison.json` - exact-SHA comparison

- `raw/github/stripe/stripe-android/snapshots/2026-11-24-ecd20c3/manifest.json` - exact-SHA 23.25.2 capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.2/2026-11-24/manifest.json` - package release identity and date
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.2/2026-11-24/release-notes.md` - release announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.1--23.25.2/comparison.json` - exact-SHA comparison

- `raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/manifest.json` - 23.25.1 exact-SHA capsule; all identities checked against 23.25.0
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.1/2026-10-27/manifest.json` - package-qualified publication identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.1/2026-10-27/release-notes.md` - Link-return error-display fix announcement
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.0--23.25.1/comparison.json` - adjacent comparison.md and diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/files/payments-core/build.gradle` - complete prior/current dependency comparison
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/files/CHANGELOG.md` - five-line release insertion; prior history mechanically verified

- `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/manifest.json` - 23.25.0 exact-SHA capsule; all prior/current identities checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.0/2026-10-27/manifest.json` - package-qualified publication identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.25.0/2026-10-27/release-notes.md` - support and address-confirmation announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.24.0--23.25.0/comparison.json` - adjacent comparison.md and diff.patch; API additions and historical annotation
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/files/payments-core/api/payments-core.api` - changed method declarations in prior/current context
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/files/crypto-onramp/api/crypto-onramp.api` - card-funding getter declaration
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/files/paymentsheet/api/paymentsheet.api` - changed generated verification accessors
- `raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/files/CHANGELOG.md` - release and retrospective Link additions; unchanged history mechanically verified

- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/manifest.json` - exact-SHA 23.24.0 capsule; 52 current files hash/size verified against the prior 52-file capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.24.0/2026-10-20/manifest.json` - package-qualified release/publication identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.24.0/2026-10-20/release-notes.md` - full support/migration/UI/test-mode announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.23.0--23.24.0/comparison.json` - adjacent comparison.md/diff.patch; selected changes and all 602 upstream dispositions in the review packet
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/playground/embedded/EmbeddedExampleActivity.kt` - complete current/prior example and moved preview import
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt` - complete current/prior source; restricted KYC delegation and unchanged callback-store context
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/payments-core/api/payments-core.api` - new method types/factories in affected declaration context; unchanged inventory mechanically verified
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/paymentsheet/api/paymentsheet.api` - removed old preview annotation and prior declaration context
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/crypto-onramp/api/crypto-onramp.api` - generated KYC singleton/accessor changes
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/CHANGELOG.md` - changed release and historical-attribution sections; unchanged history mechanically checked
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/README.md` - full current platform/installation context
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/crypto-onramp/build.gradle` - core preview opt-in and preserved API 24 floor; affected prior build context compared
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/financial-connections/build.gradle` - core preview opt-in
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/payment-method-messaging/build.gradle` - core preview opt-in
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/payments-core/build.gradle` - core preview opt-in
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/paymentsheet/build.gradle` - core preview opt-in
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/stripecardscan/build.gradle` - core preview compiler argument
- `raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/files/gradle.properties` - version metadata; VERSION also advances to 23.24.0

- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/manifest.json` - exact-SHA 23.23.0 capsule; all inventory hashes/sizes verified
- `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/manifest.json` - package-qualified release identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/release-notes.md` - full security/payment/UI announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.22.0--23.23.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/payments-core/src/main/java/com/stripe/android/Stripe.kt` - complete affected next-action methods and prior context at ec79c21
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt` - complete coordinator source and affected prior callback paths
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/financial-connections/src/main/java/com/stripe/android/financialconnections/FinancialConnectionsSheet.kt` - complete source and prior internal-configuration block
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt` - complete source/restricted styles and prior configuration
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/payments-core/api/payments-core.api` - affected new-method declarations and prior inventory
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/identity/api/identity.api` - generated declaration removals
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/paymentsheet/api/paymentsheet.api` - affected generated lambda blocks
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/crypto-onramp/api/crypto-onramp.api` - generated AdditionalKycScreen declarations
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/CHANGELOG.md` - release/retrospective additions; unchanged history mechanically checked
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/build.gradle` - root tooling/classpath changes
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/dependencies.gradle` - test tooling dependency declaration
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/crypto-onramp/build.gradle` - debug/test additions; API 24 floor retained
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/files/payments-core/build.gradle` - test-only dependency addition
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/manifest.json` - exact-SHA 23.22.0 capsule; all inventory hashes/sizes verified
- `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/manifest.json` - package-qualified release identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/release-notes.md` - complete release announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.21.0--23.22.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - affected complete FlowController/store blocks and prior context at a074a95
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt` - restricted consent source contract
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/crypto-onramp/api/crypto-onramp.api` - affected wallet/KYC/configuration/network declarations
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/payments-core/api/payments-core.api` - affected method/next-action declarations
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/financial-connections/api/financial-connections.api` - event declarations
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/paymentsheet/api/paymentsheet.api` - removed generated bindings; prior declarations retained at a074a95
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/files/CHANGELOG.md` - added release/retrospective notes; unchanged history mechanically checked
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/manifest.json` - exact-SHA 23.21.0 capsule; unchanged expanded inventory hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.21.0/2026-09-29/manifest.json` - package release/publication identity
- `raw/github/stripe/stripe-android/releases/stripe-android/23.21.0/2026-09-29/release-notes.md` - payment/preview/error announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.20.0--23.21.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - affected constructor/builder/configuration/store blocks; prior context at d47cf89
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/paymentsheet/api/paymentsheet.api` - preview and generated compatibility declarations in enclosing blocks
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/playground/embedded/EmbeddedExampleActivity.kt` - complete current/prior Embedded example
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/financial-connections/src/main/java/com/stripe/android/financialconnections/FinancialConnectionsSheet.kt` - complete current source and prior affected consent-free path
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/financial-connections/api/financial-connections.api` - consent/error declarations in enclosing blocks
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/payments-core/api/payments-core.api` - method/next-action/bank-collection declarations in enclosing blocks
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt` - complete current source and prior Presenter context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/crypto-onramp/api/crypto-onramp.api` - terms hooks/results in enclosing blocks
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/files/CHANGELOG.md` - release additions and moved/backdated notes; unchanged history mechanically checked
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/manifest.json` - exact-SHA 23.20.0 capsule; unchanged inventory hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.20.0/2026-09-29/manifest.json` - package-qualified release/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.20.0/2026-09-29/release-notes.md` - Bizum and Alipay redirect announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.19.0--23.20.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncher.kt` - complete current/prior launcher read; prior source at a95cc0e
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/files/payments-core/api/payments-core.api` - new enum declarations in enclosing blocks
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/files/financial-connections/build.gradle` - test-only dependency
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/manifest.json` - exact-SHA 23.19.0 snapshot; unchanged full inventory hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/manifest.json` - package-qualified release/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/release-notes.md` - announced localization and presentation fix
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.18.0--23.19.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - complete changed LinkConfiguration block; prior block read from 23.18.0
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/files/README.md` - localization list and unchanged platform requirements
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/files/gradle.properties` - resource-shrinking declaration
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/manifest.json` - exact-SHA 23.18.0 snapshot; unchanged full inventory hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/manifest.json` - package release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/release-notes.md` - PaymentSheet methods and AddressElement provider announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.17.1--23.18.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/payments-core/api/payments-core.api` - new method declarations in retained context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/crypto-onramp/api/crypto-onramp.api` - IdType/KycInfo declarations; affected prior block compared
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt` - restricted consent-header source contract; prior source read
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/dependencies.gradle` - Play Services Wallet declaration
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/build.gradle` - removed test exclusion
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/files/CHANGELOG.md` - additions reviewed; unchanged history mechanically preserved
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/manifest.json` - exact-SHA 23.17.1 snapshot; unchanged evidence hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/manifest.json` - package release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/release-notes.md` - announced checkout fixes
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.17.0--23.17.1/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/files/paymentsheet/api/paymentsheet.api` - removed binding boundary; affected prior declaration read in full
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/files/identity/api/identity.api` - added generated top-app-bar declaration
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/files/README.md` - release version and Google Pay listing
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/manifest.json` - 23.17.0 snapshot; unchanged evidence hash-checked
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.0/2026-09-29/manifest.json` - package release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.0/2026-09-29/release-notes.md` - migration and capability announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.16.0--23.17.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/MIGRATING.md` - new migration section; unchanged history mechanically checked
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/identity/src/main/java/com/stripe/android/identity/IdentityVerificationSheet.kt` - configuration/source contract
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/identity/api/identity.api` - changed configuration signatures
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/identity/build.gradle` - module floor and production dependency
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/crypto-onramp/build.gradle` - scoped module floor
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/files/dependencies.gradle` - changed MediaPipe declarations in retained context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/manifest.json` - exact-SHA 23.16.0 capsule; unchanged content hash-checked under the exception
- `raw/github/stripe/stripe-android/releases/stripe-android/23.16.0/2026-09-29/manifest.json` - release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.16.0/2026-09-29/release-notes.md` - announced defaults and additions
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.15.0--23.16.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - changed LinkConfiguration context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/crypto-onramp/src/main/java/com/stripe/android/crypto/onramp/OnrampCoordinator.kt` - wallet-deletion contract/delegation
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/crypto-onramp/api/crypto-onramp.api` - changed result signatures in context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/files/README.md` - unchanged platform requirements and updated dependency version
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/manifest.json` - exact-SHA 23.15.0 capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.15.0/2026-09-29/manifest.json` - release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.15.0/2026-09-29/release-notes.md` - announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.14.0--23.15.0/comparison.json` - adjacent comparison.md/diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/files/crypto-onramp/api/crypto-onramp.api` - changed Samsung Pay declarations in context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/files/crypto-onramp/build.gradle` - test dependency
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/files/paymentsheet/build.gradle` - managed test-device configuration
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/manifest.json` - exact-SHA 23.14.0 capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.14.0/2026-09-29/manifest.json` - release identity/publication
- `raw/github/stripe/stripe-android/releases/stripe-android/23.14.0/2026-09-29/release-notes.md` - announcements
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.13.1--23.14.0/comparison.json` - comparison; adjacent comparison.md and diff.patch
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/paymentsheet/api/paymentsheet.api` - changed Link declarations in context
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/crypto-onramp/api/crypto-onramp.api` - Tempo enum declaration
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/files/CHANGELOG.md` - release block and later historical annotation
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/manifest.json` - exact-SHA `23.13.1` bounded source capsule
- `raw/github/stripe/stripe-android/releases/stripe-android/23.13.1/2026-07-31/manifest.json` - package-qualified release record
- `raw/github/stripe/stripe-android/releases/stripe-android/23.13.1/2026-07-31/release-notes.md` - exact upstream release note
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/README.md` - purpose, security boundary, requirements, installation, and supported surfaces
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/MIGRATING.md` - major-version migration requirements
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/CHANGELOG.md` - cumulative upstream release history
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet/api/paymentsheet.api` - compiled public PaymentSheet signatures
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/payments-core/api/payments-core.api` - compiled public payments signatures
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/PaymentSheet.kt` - PaymentSheet and FlowController source contract
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/payments-core/src/main/java/com/stripe/android/Stripe.kt` - low-level Stripe client
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncher.kt` - Google Pay lifecycle
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/samples/ui/paymentsheet/complete_flow/CompleteFlowViewModel.kt` - backend-prepared complete-flow example
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/samples/ui/paymentsheet/custom_flow/CustomFlowActivity.kt` - custom FlowController example
- `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/paymentsheet-example/src/main/java/com/stripe/android/paymentsheet/example/playground/embedded/EmbeddedPlaygroundActivity.kt` - embedded-element lifecycle example
- `raw/github-stripe-android.md` - legacy `23.8.0` capsule pointer
