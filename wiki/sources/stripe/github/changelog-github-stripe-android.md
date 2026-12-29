---
title: "GitHub changelog: stripe/stripe-android"
type: source
date_ingested: 2026-07-31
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
tags: [stripe, android, kotlin, mobile, sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `stripe/stripe-android`. Durable architecture and integration knowledge belongs in [[source-github-stripe-android]] and the linked immutable evidence.

## `stripe-android@24.3.0` - Change Set `954f10e`

Focused delta from `stripe-android@24.2.0` to `stripe-android@24.3.0`, SHA `954f10eb1691d215bd041f0a0e4e8f2a45b05024`. Published 2026-12-19 UTC; ingested 2026-12-29.

**Impact:** Check missing Link billing details, conflicting addresses and the difference between wallet selection and confirmation. The billing fix does not change the stored Link record. Android preselection is not the iOS Embedded saved-card prompt. See [[stripe-link]] and [[source-github-stripe-ios]].

**Other changes:** Private-preview per-item discounts, announced PaymentSheet usability fixes, Identity capture help and conditional PayPay app routing. Check direct references to removed generated UI symbols; the alternate sheet launcher is not enabled in release builds. The manual bank-entry fix stays attributed to 24.2.0.

Updated the 24.3.0 integration section and history in [[source-github-stripe-android]] and [[stripe-android-sdk]]. Evidence: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-954f10e/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.3.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.3.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.2.0--24.3.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.2.0--24.3.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-68fbdfd791271580a225/attachment.json). Supplemental source: [PreselectLinkExperiment.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/common/analytics/experiment/PreselectLinkExperiment.kt), [DefaultLinkConfirmationHandler.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/confirmation/DefaultLinkConfirmationHandler.kt), [LinkApiRepository.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/repositories/LinkApiRepository.kt), [LinkAttachedBillingDetails.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/link/utils/LinkAttachedBillingDetails.kt), [LinkPassthroughConfirmationDefinition.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/link/LinkPassthroughConfirmationDefinition.kt), [EmbeddedPaymentMethodVerticalLayoutInteractorFactory.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/content/EmbeddedPaymentMethodVerticalLayoutInteractorFactory.kt), [InitialPaymentOptionsScreenFactory.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/InitialPaymentOptionsScreenFactory.kt), [PaymentOptionsWalletsInteractor.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/PaymentOptionsWalletsInteractor.kt), [SheetSubmitter.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/embedded/sheet/SheetSubmitter.kt), [DefaultPaymentSheetLauncher.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/DefaultPaymentSheetLauncher.kt), [PaymentElementLoader.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/state/PaymentElementLoader.kt), [FeatureFlags.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-954f10e-b45c0544/files/stripe-core/src/main/java/com/stripe/android/core/utils/FeatureFlags.kt).

## `stripe-android@24.2.0` - Change Set `9a5ba9f`

Focused delta from `stripe-android@24.1.0` to `stripe-android@24.2.0`, SHA `9a5ba9fba30c9e0bbadbb92656faa95b896e6f68`. Published 2026-12-14 UTC; ingested 2026-12-29.

**Impact:** Test activity restoration across PaymentSheet and both Google Pay launchers. Missing data produces a failure, not a retry instruction. The Connect banner leaves private preview. Session-enabled instant microdeposits verify accounts, not payment settlement. No new merchant confirmation call is required.

**History:** The changelog adds a pre-configuration Onramp error under 24.1.0 retrospectively. See [[stripe-crypto-onramp]].

Updated the 24.2.0 integration section and history in [[source-github-stripe-android]] and [[stripe-android-sdk]]. Evidence: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-9a5ba9f/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.2.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.2.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.1.0--24.2.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.1.0--24.2.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-efcd38bf296aa6d84380/attachment.json). Supplemental source: [GooglePayLauncherContract.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayLauncherContract.kt), [GooglePayPaymentMethodLauncherContractV2.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/payments-core/src/main/java/com/stripe/android/googlepaylauncher/GooglePayPaymentMethodLauncherContractV2.kt), [IntentUtils.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-9a5ba9f-c8c2af97/files/stripe-core/src/main/java/com/stripe/android/core/utils/IntentUtils.kt).

## `stripe-android@24.1.0` - Change Set `4ce684e`

Focused delta from `stripe-android@24.0.0` to `stripe-android@24.1.0`, SHA `4ce684ed0db97ff638b9f3c80a5bba3c0bbded66`. Published 2026-12-08 UTC; ingested 2026-12-29.

**Impact:** Test reconfiguration after logout and customer switches, cleared billing fields and Google Pay tax recalculation. Check configuration results. CustomerSheet gains method filters; PaymentSheet's existing lists should mirror the server. See [[stripe-checkout]] and [[stripe-link]]. The upstream changelog heading is December 7; publication was December 8.

> [!warning] Contradiction
> The cumulative notes date public KYC to 24.0.0. The retained presenter loses its library restriction and the public callback declarations appear in 24.1.0. See [[stripe-crypto-onramp]].

Updated the 24.1.0 integration section and history in [[source-github-stripe-android]] and [[stripe-android-sdk]]. Evidence: [snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-12-28-4ce684e/manifest.json), [release](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.1.0/2026-12-28/manifest.json), [notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/24.1.0/2026-12-28/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.0.0--24.1.0/comparison.json), [patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/24.0.0--24.1.0/diff.patch), [supplement](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/manifest.json), [attachment](../../../../tracking/github/repos/stripe/stripe-android/evidence-attachments/github-190f151c40123261c97a/attachment.json). Supplemental source: [CheckoutGooglePayPaymentDataUpdateCallback.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/checkout/CheckoutGooglePayPaymentDataUpdateCallback.kt), [GooglePayConfirmationDefinition.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/gpay/GooglePayConfirmationDefinition.kt), [CheckoutSessionConfirmationInterceptor.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentelement/confirmation/intent/CheckoutSessionConfirmationInterceptor.kt), [FlowControllerConfigurationHandler.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/flowcontroller/FlowControllerConfigurationHandler.kt), [CompleteFormFieldValueFilter.kt](../../../../raw/github/stripe/stripe-android/supplements/2026-12-28-4ce684e-51e10eab/files/paymentsheet/src/main/java/com/stripe/android/paymentsheet/forms/CompleteFormFieldValueFilter.kt).

## `stripe-android@24.0.0` - Change Set `6046498`

Approved full additive ingest with focused reading from `stripe-android@23.26.0` to `stripe-android@24.0.0`, SHA `6046498c7a6699251e1f56201146d0c1b3805751`, ingested 2026-12-06. Released 2026-11-30 UTC. Earlier entries remain version-qualified and unchanged.

**Migration:** Android API 24 minimum; SDK 37 compile/target; Kotlin 2.3.21. Deferred PaymentSheet payments require explicit capture mode and the low-level confirmation models drop the `returnUrl` setters. Intent builders replace several optional constructor patterns; callers must not rely on the removed getters or parceling. Google Places API key parameters are removed but autocomplete remains. External Payment Methods are deprecated in favor of Custom Payment Methods. Mobile Checkout Elements and Stripe balance are private previews, not general availability.

> [!warning] Contradiction
> Release notes name `2026-09-30.endive`; the tagged Android default request code uses `2026-10-28.endive`. See [[source-github-stripe-android]] for the static header path and its limits. No HTTP or payment test was run.

Evidence: [snapshot](raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/manifest.json), [migration guide](raw/github/stripe/stripe-android/snapshots/2026-12-06-6046498/files/MIGRATING.md), [release](raw/github/stripe/stripe-android/releases/stripe-android/24.0.0/2026-12-06/manifest.json), [notes](raw/github/stripe/stripe-android/releases/stripe-android/24.0.0/2026-12-06/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.26.0--24.0.0/comparison.json). Updated [[source-github-stripe-android]] and [[stripe-android-sdk]].

## `stripe-android@23.26.0` - Change Set `e65b11a` (changelog date 2026-11-09)

Approved delta from `stripe-android@23.25.2` to `stripe-android@23.26.0`, SHA `e65b11abde0b3e19124c605d77b6a5bcdb91e836`, ingested 2026-11-25. Published 2026-11-09 UTC.

**Changes:** The PaymentSheet/FlowController builder moves from library restriction to `ApiConfigurationPreview`; the internal copy path preserves betas. The generated inventory adds Klarna options and a private-preview marker, not verified token serialization. The bank visibility and warm-up Activity retention fixes are announcements. Financial Connections explicitly supplies automatic theme internally; LiteRT changes declaration without a version bump.

The `23.26.0` focused delta verifies both 52-file snapshots (9 modified, 43 unchanged) and the packet/comparison hashes. Reviewed changed authored code, affected prior source, API declaration blocks and release/patch content; checked unchanged inventory and raw history mechanically. The raw changelog retains all 4,931 older lines and inserts 11. The packet classifies 9 retained and 424 excluded upstream changes. No SDK build, device or payment testing.

Evidence: [snapshot](raw/github/stripe/stripe-android/snapshots/2026-11-24-e65b11a/manifest.json), [release](raw/github/stripe/stripe-android/releases/stripe-android/23.26.0/2026-11-24/manifest.json), [notes](raw/github/stripe/stripe-android/releases/stripe-android/23.26.0/2026-11-24/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.2--23.26.0/comparison.json). See [[source-github-stripe-android]].

## `stripe-android@23.25.2` - Change Set `ecd20c3` (changelog date 2026-11-04)

Approved delta from `stripe-android@23.25.1` to `stripe-android@23.25.2`, SHA `ecd20c389efea8869be1420ae69577dd4f8d2a71`, ingested 2026-11-25. Published 2026-11-04 UTC.

**Changes:** PaymentSheet warm-up freeze fix is release-note evidence only in this capsule. Onramp `createPresenter()` stops calling `callbackStore.restore()` and documents successful `configure()` first; the builder still registers the callbacks. Identity removes direct legacy/navigation declarations and view binding but retains its API floor. The generated Link API addition is not a supported merchant API.

The `23.25.2` focused delta verifies both 52-file snapshots (8 modified, 44 unchanged) and the packet/comparison hashes. Reviewed changed authored files and affected prior code, API declarations in context and the release/patch; checked unchanged inventories and raw history mechanically. All 4,926 earlier raw changelog lines remain with five new lines. The packet classifies 8 retained and 998 excluded upstream changes. No SDK build, device or payment testing.

Evidence: [snapshot](raw/github/stripe/stripe-android/snapshots/2026-11-24-ecd20c3/manifest.json), [release](raw/github/stripe/stripe-android/releases/stripe-android/23.25.2/2026-11-24/manifest.json), [notes](raw/github/stripe/stripe-android/releases/stripe-android/23.25.2/2026-11-24/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.1--23.25.2/comparison.json). See [[source-github-stripe-android]].

## `stripe-android@23.25.1` - Change Set `bb0d8d0` (changelog date 2026-10-26)

Approved serial delta from 23.25.0 after its completion, ingested 2026-10-27, SHA `bb0d8d09289cec10d303557e7300f6f5d58b9c06`. Publication 2026-10-27 04:25 China time.

**Changes/impact:** announces a PaymentSheet error-visibility fix after Link return; actual error/return code is excluded. The retained payments-core build adds AndroidX WebKit via libs.androidx.webkit without exposing its resolved version. All retained APIs/launchers/examples and platform requirements remain unchanged; no new authentication/payment capability or merchant API/migration is inferred. Test affected UI paths and retain server-owned payment reconciliation.

**Reading/history:** approved focused reading of changed short/authored content, complete prior/current build, comparison and cumulative history; unchanged API/history/manifests mechanically verified and relevant shared context read. Five modified/47 unchanged files; all 104 identities checked. All 170 upstream dispositions classified, zero gaps. Raw history preserves all 4,921 prior lines with five inserted release lines. Android concept first, cumulative source/changelog, company/catalog/logs; earlier history and source count retained. No extra collection, build/device/payment tests, commit or push.

Evidence: [snapshot](raw/github/stripe/stripe-android/snapshots/2026-10-27-bb0d8d0/manifest.json), [release](raw/github/stripe/stripe-android/releases/stripe-android/23.25.1/2026-10-27/manifest.json), [notes](raw/github/stripe/stripe-android/releases/stripe-android/23.25.1/2026-10-27/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.25.0--23.25.1/comparison.json). Complete version-qualified findings: [[source-github-stripe-android]].

## `stripe-android@23.25.0` - Change Set `b792b5d` (changelog date 2026-10-21)

Approved serial delta from 23.24.0, ingested 2026-10-27, SHA `b792b5d72f208d155cb7564bcac239cfa87e1eb6`. Publication 2026-10-22 08:30 China time.

**Changes:** TouchNGo/TrueMoney type and static/Companion creation declarations; announced Touch 'n Go PaymentSheet payments/setup and TrueMoney PaymentSheet support; announced address-discard confirmation. Onramp PaymentMethodDisplayData adds getCardFunding. Generated verification Compose accessors change. No new merchant call sequence or retained platform-floor change is documented.

**Limits/history:** method routing/eligibility/fields, address-confirmation UI and Onramp model internals are excluded. Do not infer TrueMoney setup support, funding authorization or React Native bindings. Changelog inserts Link email OTP/MFA under 23.24.0 retrospectively, not a new 23.25.0 feature; source/concept warn and retain prior evidence. All 4,911 earlier raw changelog lines survive with ten insertions.

**Reading/validation:** approved focused reading of changed declarations/authored content, affected prior context, release/comparison and cumulative source/changelog; unchanged APIs/history/manifests mechanically verified and relevant shared sections read. Seven modified/45 unchanged retained files; all 104 prior/current identities pass. All 206 upstream dispositions classified without gaps. Android/Onramp concepts first, cumulative source/history, company/catalog/logs; source count and older history preserved. No build/device/payment tests, extra collection, commit or push.

Evidence: [snapshot](raw/github/stripe/stripe-android/snapshots/2026-10-27-b792b5d/manifest.json), [release](raw/github/stripe/stripe-android/releases/stripe-android/23.25.0/2026-10-27/manifest.json), [notes](raw/github/stripe/stripe-android/releases/stripe-android/23.25.0/2026-10-27/release-notes.md), [comparison](tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.24.0--23.25.0/comparison.json). Located API quotes and full boundaries: [[source-github-stripe-android]].

## `stripe-android@23.24.0` - Change Set `51f27a7` (upstream date 2026-10-19)

| Package | From | To | Exact SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `stripe-android` | `23.23.0` | `23.24.0` | `51f27a791f68ff1f007b4179768ca5caf6c205b8` | Additive full override, approved focused reading |

Published 2026-10-20 03:03 China time; collected and ingested 2026-10-20. The packet recommended delta/high; full override was approved for the preview annotation's package migration.

**Changes:** old paymentelement.ApiConfigurationPreview declaration disappears from the retained PaymentSheet inventory; Embedded example imports core.ApiConfigurationPreview and adds helper/result opt-ins. Six retained module builds opt into the new core annotation. Compiled payments-core adds Mondu, NgBankTransfer, NgUssd and NgWallet Type values and matching static/Companion create overloads. Notes announce PaymentIntent PaymentSheet support. Experimental Onramp Presenter adds library-group-restricted fulfillKycRequirements delegation; generated AdditionalKycScreen declarations become KycScreen. Wallet funding-type labels, saved-address country autofill and Identity bundled-image test-mode uploads are release announcements with excluded implementation.

**Impact/migration:** update preview imports and compiler opt-in strings, recompile consumers and review direct references to removed/generated classes. The new annotation definition is excluded; no general-availability, tenant-isolation or universal binary-failure claim follows. Review exhaustive payment-type switches; method field requirements, currencies, eligibility, SetupIntent/recurring support and complete routing are unverified. Restricted KYC is not a general merchant API. The Embedded example's server-owned Intent flow and retained module floors remain unchanged. No Android build, device, camera/upload, wallet or payment tests were performed.

**Historical attribution:** raw changelog 4,887 -> 4,911 lines, 27 inserted/three removed. Eighteen lines introduce this release; older edits add brandColor and move the Identity/Onramp API 24 note from 23.15.0 to 23.17.0, add manual capture under 23.14.0 and image-upload/privacy-link fixes under 23.7.0. Preserve old wiki/raw labels and the observed 23.16.0 -> 23.17.0 build/styling boundary separately. Source and both relevant concepts carry this contradiction/attribution distinction; these are not new 23.24.0 changes.

**Scope/updates:** 52 files per snapshot, fifteen modified/37 unchanged; all 104 stored hashes/sizes verified. All 602 upstream paths classified (15 retained/587 policy exclusions), no packet gaps/unclassified changes. Effective full list 61 paths/1.68 MB. Explicit one-release focused exception covers changed implementation/API sections, affected prior code, release/comparison/short content and complete cumulative wiki pages; unchanged source/API/history/inventories mechanically checked. Concepts first, cumulative source/changelog, company/catalog/index/logs; source count and every older version section retained. No extra collection or cross-company comparison warranted.

**Evidence:**
- [Release identity](../../../../raw/github/stripe/stripe-android/releases/stripe-android/23.24.0/2026-10-20/manifest.json) and [release notes](../../../../raw/github/stripe/stripe-android/releases/stripe-android/23.24.0/2026-10-20/release-notes.md)
- [Exact-SHA snapshot](../../../../raw/github/stripe/stripe-android/snapshots/2026-10-20-51f27a7/manifest.json)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.23.0--23.24.0/comparison.json) and [retained patch](../../../../tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.23.0--23.24.0/diff.patch)
- [[source-github-stripe-android]] - complete versioned findings, exact source paths, five grounding excerpts and implementation limits

## `stripe-android@23.23.0` - Change Set `e6f4a67` (2026-10-12)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.22.0` | `stripe-android@23.23.0` | 2026-10-12 | `e6f4a675f899d7a61a54b09e1ad74c669479f50c` | Additive full, approved focused reading |

**Changes:** security/error announcements cover browsable intent URL resolution, invalid-secret redaction and legacy next-action errors. Retained Stripe.kt forwards raw client-secret strings instead of constructing wrappers in four Activity/Fragment call sites; delegated validation/redaction/resolver implementations are excluded. Adds NgCard/GCash/Qris/ShopeePay API declarations with announced Naira one-time, GCash and QRIS/ShopeePay PaymentIntent PaymentSheet support. Header removal, address prefill and optional-phone validation are announced. Onramp now restores its callback store before presenter creation and updates it in Builder. Financial Connections wraps unchanged public key/account inputs in internal ApiConfiguration.State. Identity gains restricted styles; generated declarations and test/debug tooling change.

**Impact/migration:** regression-test authentication/invalid-secret results, applicable new methods, Onramp host reuse and address flows. Do not assume missing test banners mean live mode; keep secrets out of app logs. Caller changes are not independent proof of redacted errors, resolver enforcement, restored delivery or isolation. New types do not establish merchant eligibility/required request fields; restricted Identity styles are not general merchant APIs. No production minimum change is observed in retained builds.

**Historical attribution:** current CHANGELOG inserts the missing-Onramp-callback fix under 23.22.0, whose retained coordinator lacks the new restore/store calls. Preserve the retrospective label separately from the observed 23.22.0 -> 23.23.0 code boundary. All 4,865 prior changelog lines remain with 22 insertions.

**Scope/updated:** 52 files per capsule, sixteen modified/36 unchanged, 104 verified hashes/sizes, 3,521 classified upstream dispositions. Approved full mode for unbounded security impact with focused reading: changed implementation/API blocks/affected prior context reviewed; unchanged expanded inventories/history checked mechanically. Android/Onramp concepts first, cumulative source/changelog/company/index/logs; older knowledge/source count preserved. No extra collection, build/device/security/payment tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.23.0/2026-10-13/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-e6f4a67/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.22.0--23.23.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - retained caller/declaration paths, grounding excerpts and implementation limits

## `stripe-android@23.22.0` - Change Set `ec79c21` (2026-10-05)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.21.0` | `stripe-android@23.22.0` | 2026-10-05 | `ec79c2195abda2a38cd253ca1ed699f4bca96b84` | Additive full override, approved focused reading |

**Changes:** FlowController Activity/Fragment builder/deprecated creation paths now use host-owned saved callback identifiers. Onramp exposes contact getters, country hint, contact opt-in, recoverable account-change error and Celo declaration; pre-auth wallet collection/contact-only prefill is announced, while token creation still requires a crypto customer. GoPay/MoMo PaymentIntent and Pix PaymentIntent/SetupIntent PaymentSheet support is announced with retained creation/type/next-action declarations. Financial Connections adds session-ID declarations. Restricted Identity consent source requires a second Boolean; two generated primary-button bindings are removed. HTTP cache removal and Embedded processing guards are announcements.

**Impact/migration:** regression-test callback lifecycle and applicable payment/wallet flows; review exhaustive enums and direct generated binding references. Host-scoped ID is not per-instance isolation or restored callback proof. Contact prefill is not KYC submission, authentication or checkout. Request/eligibility/routing/cache/processing-guard and concrete factory/registry internals are excluded; no complete native Pix subscription recipe is inferred.

**Historical attribution:** new cumulative notes put Financial Connections session-ID and Pix bindings under 23.21.0 retrospectively; the earlier retained API lacked them. Keep that label separate from the observed 23.21.0 -> 23.22.0 API boundary. All 4,843 prior changelog lines remain with 22 insertions.

**Scope/updated:** 52 files per capsule, ten modified/42 unchanged, 104 matching hashes/sizes, 491 upstream dispositions. Expanded full inventory checked under approved focused reading; changed implementation/API blocks and affected prior context read, unchanged inventories/history checked mechanically. Android/Onramp/Pix concepts first, cumulative source/changelog/company/index/logs; older knowledge/source count retained. No extra collection or build/device/payment tests; no commit/push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.22.0/2026-10-13/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-10-13-ec79c21/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.21.0--23.22.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - exact implementation/declaration paths, quotes and limitations

## `stripe-android@23.21.0` - Change Set `a074a95` (2026-09-28)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.20.0` | `stripe-android@23.21.0` | 2026-09-28 | `a074a9500e14932f00ce9cef250a3c63940f9837` | Additive full override, approved focused reading |

**Changes:** host-owned ViewModel/SavedStateHandle callback identifiers replace the shared PaymentSheet default in affected constructor/builder paths. Embedded Payment Element announces preview API configuration; the retained example opts in and supplies a server-returned publishable key, while PaymentSheet's related setters remain library-group restricted. Financial Connections adds prior-collected-consent forwarding and announces no-eligible-accounts/telemetry error changes. Experimental Onramp adds authenticated conditional terms methods, callbacks and result declarations. MB WAY and mixed-PAN-length BIN fixes are announced; MB WAY enum declarations are retained.

**Impact/migration:** host-scoped callback wiring is not proof of per-instance isolation or restored callback delivery. Review generated public API references and custom CollectBankAccountLauncher implementers: removed/changed generated declarations and added abstract consent overloads carry compatibility risk. Preview credentials are not a general merchant PaymentSheet API or proof of tenant isolation. Consent forwarding does not establish consent-screen skipping; Onramp acceptance does not establish checkout completion. Routing, error, terms enforcement and other excluded internals remain evidence gaps.

**Historical attribution:** current CHANGELOG adds Identity background-color notes under 23.20.0 and terms-method notes under 23.19.0, and moves the KYC note from 23.17.1 to 23.18.0. Preserve prior raw/wiki history; these labels do not override the observed retained API boundaries. The 4,823-line prior changelog becomes 4,843 lines with 23 insertions and three moved/deleted lines, not insert-only preservation.

**Scope/updated:** twelve modified/40 unchanged retained files per 52-file capsule; 104 matching hashes and 757 classified upstream dispositions. Effective full inventory checked under the approved focused-reading exception: changed implementation/content, affected declarations and prior context read; unchanged source/history and inventories checked mechanically. Android/Onramp concepts first, cumulative source/changelog/company/index/logs; older knowledge and source count retained. No extra collection, build/device/payment testing, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.21.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.21.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a074a95/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.20.0--23.21.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - contracts, grounding excerpts, example and exact raw paths

## `stripe-android@23.20.0` - Change Set `d47cf89` (2026-09-21)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.19.0` | `stripe-android@23.20.0` | 2026-09-21 | `d47cf89930d90601526f74eb6d6ab66b8fdc7e83` | Delta, approved focused reading |

**Changes:** Bizum PaymentSheet announcement and observed Bizum/AwaitAuthorization enum additions; Alipay+ and Alipay SDK redirect fix announcement. GooglePayLauncher now explicitly supplies GooglePayConfig(context) to repository factories in four host paths while keeping readiness/currency gates. Generated NFC accessor and test-only Financial Connections Compose dependency added.

**Impact/migration:** review exhaustive enum switches; test enabled Bizum, Alipay and Google Pay paths. Declarations do not establish eligibility or authorization timing. GooglePayConfig/repository and Bizum/Alipay implementation remain excluded; no new merchant launcher call or key/account/tokenization behavior is inferred. Earlier floors/contracts/history retained.

**Scope/updated:** eight modified/44 unchanged files in each 52-file capsule; all 104 hashes match, 712 upstream dispositions. Complete current/prior launcher and changed short content/declaration blocks reviewed; inventories/history mechanically checked. All 4,815 prior changelog lines remain with eight insertions. Android concept first, source/changelog/company/index/logs; source count unchanged. No extra collection, build/device/payment testing, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.20.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.20.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-d47cf89/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.19.0--23.20.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - contracts, exact raw paths and limitations

## `stripe-android@23.19.0` - Change Set `a95cc0e` (2026-09-15)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.18.0` | `stripe-android@23.19.0` | 2026-09-15 | `a95cc0edd5154f91251fe3881c7c943048c6399c` | Full override, approved focused reading |

**Changes:** WalletButtonHidden documentation now permits a visible Link entry for detected existing users while keeping automatic verification/inline sign-up enabled. Internal shouldShowButton getter removed; shouldDisplay remains true and public compiled inventories unchanged. Release notes announce Welsh/Arabic localization and a half-visible-sheet race fix. Gradle enables optimized resource shrinking.

**Impact/migration:** do not rely on the enum name for unconditional button hiding; test existing/new/account-switch cases. Earlier always-hidden contract remains version-qualified, not deleted. Link detection/rendering, translations/RTL and race-fix internals are excluded; no runtime guarantees. README lists Welsh but omits Arabic without disproving its release announcement. Shrinking setting is not app-size/build/device proof.

**Scope/updated:** 52 files per capsule, five modified/47 unchanged, 104 matching hashes, 942 upstream dispositions. Explicit full override with focused reading; complete affected current/prior LinkConfiguration blocks and changed short content reviewed; unchanged expanded inventory/history checked mechanically. All 4,806 prior changelog lines remain with nine insertions. Android/Link concepts first, source/changelog/company/index/logs; older knowledge/count retained. No extra collection, build/device/payment tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.19.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a95cc0e/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.18.0--23.19.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - old/new contract distinction and exact raw links

## `stripe-android@23.18.0` - Change Set `f5e7f5c` (2026-09-08)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.17.1` | `stripe-android@23.18.0` | 2026-09-08 | `f5e7f5ceb26a194f38a561c8c687265ef5fcc16d` | Full override, approved focused reading |

**Changes:** PaymentSheet announces six methods (SeQura, PAYCO, Korean cards, Naver Pay, Kakao Pay, Scalapay); compiled API adds corresponding type/creation declarations. AddressElement announces Stripe-hosted autocomplete by default. Onramp adds IdType/KycInfo declarations. Identity adds library-group-restricted biometric consent header configuration; Play Services Wallet dependency advances to 20.0.0.

**Impact/migration:** review exhaustive method/IdType switches and test applicable address/payment flows. Signatures do not establish eligibility, serialization, defaults, mandate handling or complete integration recipes. Earlier keyless migration and scoped module floors remain intact; restricted Identity controls are not general merchant APIs. Root build change removes a test exclusion, not a runtime feature.

**Historical attribution:** the new changelog places KYC types under 23.17.1 retrospectively, absent from that retained release's API/notes. Preserve the label separately from the observed 23.17.1 -> 23.18.0 declaration boundary. All 4,790 prior changelog lines remain with sixteen insertions.

**Scope/updated:** 52 files per capsule, nine modified/43 unchanged; 104 matching hashes, 954 upstream dispositions. Approved full mode with focused reading: changed source/declarations/context and prior affected evidence reviewed; unchanged inventory/history checked mechanically. Android/Onramp/BNPL/Korean-method concepts first, source/changelog, company/index/logs; older knowledge/count preserved. PaymentSheet, autocomplete and KYC request internals excluded. No extra collection, build/device/payment tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.18.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f5e7f5c/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.17.1--23.18.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - declarations, restricted contract and limitations

## `stripe-android@23.17.1` - Change Set `c5f31a3` (2026-08-31)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.17.0` | `stripe-android@23.17.1` | 2026-08-31 | `c5f31a3043aaafe2904441d59619a4f2c8c40291` | Full override, approved focused reading |

**Changes:** announced Klarna billing-country refresh, Wero duplicate-country and Link 2FA Not you? logout fixes. Their implementation remains excluded. Compiled PaymentSheet removes the generated public StripeGooglePayButtonBinding class; Identity adds a generated top-app-bar accessor.

**Impact/migration:** direct binding references have source/binary compatibility risk; the removal does not establish removal of Google Pay and generated classes should not be treated as supported merchant integration APIs. Regression-test the announced address/account-switch fixes. Earlier module floors, keyless migration and Identity contracts remain version-qualified. All 4,783 prior changelog lines remain with seven new lines.

**Scope/updated:** 52 files per capsule, six modified/46 unchanged, 104 matching hashes, 263 upstream dispositions. Explicit full override with focused reading; changed short content/API class context and prior removed declaration reviewed, unchanged full inventory/history mechanically checked. Android concept first, cumulative source/changelog, company/index/logs; old knowledge/count retained. No extra collection, runtime tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.1/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-c5f31a3/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.17.0--23.17.1/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - prior declaration, current boundary and limitations

## `stripe-android@23.17.0` - Change Set `93ef69a` (2026-08-24)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.16.0` | `stripe-android@23.17.0` | 2026-08-24 | `93ef69a77a4fa528db4a5e95714394c4dcb2463c` | Full override, approved focused reading |

**Changes/impact:** keyless-autocomplete migration deprecates Google Places configuration without removing existing setters; Identity adds optional brandColor, preserving one-argument construction but changing compiled copy/default-copy signatures. Recompile callers. Identity/Onramp production builds require API 24, not every SDK module; Identity adds MediaPipe Tasks Vision 0.10.35. Alipay SetupIntent/direct API and supported-session guided 3D selfie capture are release announcements with implementation gaps.

**Migration/history:** remove Places key call/argument as directed by MIGRATING.md and test address collection; review app floor for affected modules and dependent binaries. New cumulative changelog labels API 24 under 23.15.0 retrospectively; preserve that later label separately from the observed 23.16.0 -> 23.17.0 build change. All 4,769 prior changelog lines remain with 14 insertions; prior migration content remains with five insertions.

**Scope/updated:** 52 files per capsule, 12 modified/40 unchanged, 104 verified hashes and 762 upstream dispositions. Full override approved, effective expanded inventory checked under the focused-reading exception. Changed source/API/build/migration context and affected prior code reviewed; unchanged history carried forward mechanically. Android/Onramp concepts first, cumulative source/history, company/index/logs; source count and old knowledge retained. No extra collection, build/device/payment tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.17.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-93ef69a/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.16.0--23.17.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - contracts, compatibility and exact raw paths

## `stripe-android@23.16.0` - Change Set `a8d0e74` (2026-08-18)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.15.0` | `stripe-android@23.16.0` | 2026-08-18 | `a8d0e742fa6eb7ba637ce9968d03ce5b4c75dbf0` | Full override, approved focused reading |

**Changes:** Link WalletButtonHidden keeps Link enabled while hiding its button, with returning-user/inline-signup contract retained; authenticated Onramp deleteWalletAddress delegates by wallet ID and exposes Completed/Failed result signatures. Release notes announce default inline address autocomplete across PaymentSheet, FlowController and AddressElement; underlying implementation remains excluded.

**Impact/migration:** hiding Link is not disabling it. Review enum switches and regression-test address collection; do not infer removed Places prerequisites. Onramp deletion requires authenticated Link context by contract; request authorization, propagation, idempotency and retries are unverified. README platform floors are unchanged; build additions are test-only.

**Historical attribution:** the new changelog also inserts autocomplete announcements under 23.15.0, absent from that earlier retained release evidence. Preserve the later label without claiming a proven first implementation release. All 4,753 prior changelog lines survive with 16 insertions.

**Scope/updated:** additive full mode explicitly approved for broad announced defaults; focused reading covers changed implementation/declarations and affected prior context, unchanged evidence mechanically verified. 52 files per capsule, ten modified/42 unchanged, 104 matching hashes, 577 upstream dispositions. Android/Onramp concepts first, cumulative source/history, company/index/logs; all older knowledge retained. No extra collection, build/device/payment tests, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.16.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.16.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-a8d0e74/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.15.0--23.16.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - exact implementation context, signatures and limitations

## `stripe-android@23.15.0` - Change Set `03dc31c` (2026-08-10)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.14.0` | `stripe-android@23.15.0` | 2026-08-10 | `03dc31c4dad8d94f08153e87b9782095fdb8036f` | Delta, approved focused reading |

**Changes:** optional Crypto Onramp Samsung Pay declarations: configuration/readiness, selection/display, availability and typed errors. App must provide Samsung Pay SDK. Signature-only evidence does not establish parameter meanings/defaults, SDK version compatibility, readiness/credential/error mapping or ordinary PaymentSheet support. Release-note-only Link no-funding-sources fix and three FPX banks/alphabetic ordering remain explicit implementation gaps.

**Impact/migration:** Onramp integrators must supply the optional wallet SDK and handle new availability/error/enum variants without equating collection with checkout or settlement. No mandatory general merchant migration or minimum Android change is established. Build changes are test tooling/device configuration, not proof of execution. All 4,744 prior changelog lines survive with nine insertions.

**Scope:** 52 files, seven modified/45 unchanged, 545 upstream dispositions; approved focused reading, both retained capsules hash-verified. No SDK/device/payment or eligibility testing. Updated Android/Onramp concepts first, cumulative source/changelog, company/index and logs; older knowledge/source count retained.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.15.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.15.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-03dc31c/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.14.0--23.15.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - exact declarations and limitations

## `stripe-android@23.14.0` - Change Set `f286cb8` (2026-08-03)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | `stripe-android@23.13.1` | `stripe-android@23.14.0` | 2026-08-03 | `f286cb86cdd9be1b90913c12a7194ce04758de12` | Delta, approved focused reading |

**Changes/impact:** private-preview Link appearance contracts and billing-collection configuration setter; CryptoNetwork.Tempo declaration and announced internal preview API-version pinning. Signatures establish callable surfaces, not defaults, rendering, serialization or merchant eligibility. No general migration or deployment-floor change is established; preview users should check styling/collection assumptions and retain payment-event fulfillment gates.

**Historical annotation:** billingDetailsCollectionConfiguration is inserted under 23.13.1 in the newer changelog, absent from the earlier retained API/notes. Preserve that later attribution rather than retroactively changing old evidence. All 4,733 prior changelog lines survive with eleven insertions.

**Scope:** 52 files, six modified/46 unchanged; 337 upstream dispositions. Approved focused reading includes changed declarations/enclosing blocks and affected prior code; unchanged history/inventories mechanically checked. Link UI/billing, Onramp request/network and current Checkout/Google Pay internals remain excluded. No build/device/payment tests.

**Updated:** Android and Crypto Onramp concepts first; cumulative source/status/history, changelog, company/catalog/index and logs. Older knowledge/source count unchanged; no comparison page.

**Evidence:**
- `raw/github/stripe/stripe-android/releases/stripe-android/23.14.0/2026-09-29/manifest.json`
- `raw/github/stripe/stripe-android/releases/stripe-android/23.14.0/2026-09-29/release-notes.md`
- `raw/github/stripe/stripe-android/snapshots/2026-09-29-f286cb8/manifest.json`
- `tracking/github/repos/stripe/stripe-android/comparisons/stripe-android/23.13.1--23.14.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-android]] - durable contracts, quotes and exact API evidence

## `stripe-android@23.13.1` - Change Set `dc874ce` (2026-07-24)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `stripe-android` | Legacy retained `23.8.0` context | `23.13.1` | 2026-07-24 | `dc874ce7c62dd433664ec4e312efeb9300c21795` | Full |

**Exact release change:** fixes an Alipay test-mode issue where the SDK could fail to reconcile and close out a payment.

**Developer or merchant impact:** teams testing Alipay should upgrade before relying on test-mode completion and reconciliation behavior. The full baseline also exposes the current builder-first PaymentSheet, direct Intent, Google Pay, Connect, Identity, Financial Connections, Crypto Onramp, messaging, and card-scan contracts, but those broader findings are not attributed to this patch.

**Migration action:** no release-specific API migration is documented for `23.13.1`. Existing integrations should run Alipay test flows and retain their server-side event and reconciliation checks. Applications moving from pre-v23 must also satisfy Android API 23, SDK 36, Gradle, AGP, Kotlin, and Compose requirements in `MIGRATING.md`.

**Updated source sections:** evidence boundary; package status; architecture; payment surfaces; Google Pay; specialized modules; requirements; version history; integration guidance; Stripe Android concept; Stripe company; provider index.

**Evidence boundary:** there is no automated comparison from the legacy manual `23.8.0` capsule. The exact patch note is release-specific; other `23.9.0--23.13.0` milestones are cumulative changelog context.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-android/releases/stripe-android/23.13.1/2026-07-31/manifest.json`
- Release notes: `raw/github/stripe/stripe-android/releases/stripe-android/23.13.1/2026-07-31/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/manifest.json`
- Migration guide: `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/MIGRATING.md`
- Cumulative upstream history: `raw/github/stripe/stripe-android/snapshots/2026-07-31-dc874ce/files/CHANGELOG.md`

## Accumulated `23.9.0--23.13.0` Context

| Release | Retained milestone |
| --- | --- |
| `23.9.2` | Richer payment/setup confirmation errors plus expanded Crypto Onramp diagnostics |
| `23.10.0` | Identity manual document capture and updated Crypto Onramp compliance identifiers |
| `23.11.0` | Renamed Crypto Onramp EU attestation APIs |
| `23.12.0` | Connect Payments and Payouts embedded components marked GA; standalone Link controller added in private preview |
| `23.13.0` | Localized declined-card errors from 3DS2; explicit post-selection Link SetupIntent confirmation |

These entries are release-history context, not complete automated comparisons against the old manual capsule.

## Legacy `stripe-android@23.8.0` Context (2026-05-13 review)

The legacy 10-file capsule established PaymentSheet, FlowController, CustomerSheet, Embedded Payment Element, low-level Intent APIs, Google Pay, 3DS2 customization, and Android/Compose requirements. The `23.13.1` baseline extends those findings instead of replacing them.

**Evidence:**

- Legacy capsule pointer: `raw/github-stripe-android.md`
- Legacy retained files: `raw/github-stripe-android/`
