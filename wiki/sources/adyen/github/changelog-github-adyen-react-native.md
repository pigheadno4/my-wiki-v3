---
title: "GitHub changelog: Adyen/adyen-react-native"
type: source
date_ingested: 2026-10-04
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/adyen/adyen-react-native/releases/react-native/2.15.2/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.15.1/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/manifest.json"
  - "github/adyen/adyen-react-native/supplements/2026-12-27-ec0e6d5-c05f5e11/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.15.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/manifest.json"
  - "github/adyen/adyen-react-native/supplements/2026-12-27-b925612-42eec38f/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.14.1/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/manifest.json"
  - "github/adyen/adyen-react-native/supplements/2026-12-27-5a2f918-00aabfa3/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-12-27/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/manifest.json"
  - "github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-10-04/manifest.json"
  - "github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/manifest.json"
tags: [adyen, react-native, mobile-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `Adyen/adyen-react-native`. Cumulative implementation knowledge belongs in [[source-github-adyen-react-native]] and the linked immutable evidence.

## `@adyen/react-native@2.15.2` (2026-12-23)

`@adyen/react-native@2.15.1` to `@adyen/react-native@2.15.2` at `97a0ca4781ae8073bb62e8b4d694d4ee866dc590`. Delta with focused reading, ingested 2026-12-27 (`github-b5607a25afd0e40e475b`).

- Fixes Android Advanced Drop-in hanging after Pay on RN `0.86+`. The wrapper registers the JS task that native code already tried to keep alive, tracks it independently of the current module and stops it on hide or activity result.
- A late `onComplete` with `PresentToShopper` can still follow `hide()`. Ignore late completions for the closed attempt, not every voucher result. The callback is not a reason to resubmit a payment.
- Four retained files changed and 306 were unchanged. Native dependencies remain iOS `5.27.0` and Android `5.22.0`. This is a wrapper lifecycle fix, separate from the R8 release check.

- 2.15.2: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.2/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.2/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/manifest.json).
- [2.15.1 to 2.15.2](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/diff.patch).
- [JS task](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/src/modules/dropin/AdyenDropIn.ts), [native task](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/component/dropin/DropInModule.kt), [result callbacks](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/component/dropin/DropInCallbackHandler.kt), [lifecycle](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/docs/Architecture.md), [Advanced completion](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/util/messaging/base/AdvancedMessengerImpl.kt), [Sessions completion](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/util/messaging/base/SessionMessengerImpl.kt), [event listeners](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/src/components/utils/startEventListeners.ts), [SwiftPM](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/ios/Package.swift), [CocoaPods](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/adyen-react-native.podspec), [Android pin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/dependencies.gradle).

## `@adyen/react-native@2.15.1` (2026-11-25)

`@adyen/react-native@2.15.0` to `@adyen/react-native@2.15.1` at `ec0e6d5ce2a11bd84de9f212a4ff451f1f4c3453`. Delta with focused reading, ingested 2026-12-27 (`github-0f14ad3debcc01e79d66`).

- Adds the release-task R8 guard and Expo pinning to the 2.15 branch. The exact-SHA guard matches the later 2.14.1 backport apart from the copyright header. Numeric R8 below `9.4.18` blocks by default; the missing-version fallback covers AGP 9 below `9.4.1`. Debug-only builds are not checked.
- Use the corrected toolchain or pin, inspect existing app settings and test native 3DS2 on a minified release. Disabling automatic pinning is independent of skipping the check.
- Two added and nine modified files, plus the guard supplement; 299 unchanged. The Swift guard and actor edits do not raise the native SDK pins or undo the 2.15.0 packaging change.

- 2.15.1: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.1/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.1/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/manifest.json).
- [2.15.0 to 2.15.1](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-ec0e6d5-c05f5e11/manifest.json): [android/r8-guard.gradle](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-ec0e6d5-c05f5e11/files/android/r8-guard.gradle) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-0f14ad3debcc01e79d66/attachment.json)).
- [Gradle hook](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/android/build.gradle), [release guidance](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/docs/Compatibility.md), [pin editor](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/setR8Pin.ts), [Expo plugin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/withAdyenAndroid.ts), [Gradle property writer](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/setGradleProperty.ts), [iOS presenter](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/ios/Helpers/UIViewControllerHelper.swift), [embedded actions](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/ios/Components/Embedded/EmbeddedComponentBusModule.swift).

## `@adyen/react-native@2.15.0` (2026-11-13)

`@adyen/react-native@2.14.0` to `@adyen/react-native@2.15.0` at `b92561218715af098b845392f07c7147cca4bad0`. Full additive with focused reading, ingested 2026-12-27 (`github-2ce5984a5158a7d33118`).

- Full migration of the iOS dependency path, not the native version. Adyen iOS stays at `5.27.0` under both SwiftPM and CocoaPods. Add `import adyen_react_native`, remove the component prefix and check host/test linkage. The autolinking supplement pins the product name for RN 0.87.
- Direct SwiftPM is optional for bare RN 0.87.1+. Expo requires a Swift AppDelegate and a clean prebuild; retire `useFrameworks`. The package now declares RN 0.79+ and Expo 54+.
- Android keeps `5.22.0` and inherits app AGP. The 3DS2 warning applies but the separate 2.14.1 guard is absent. Return URL guidance now distinguishes Android Sessions Drop-in from Components and the Advanced callback.
- Relative to 2.14.0: seven added, 55 modified, five removed and 246 unchanged retained paths, plus the exact-SHA autolinking supplement.

- 2.15.0: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.0/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/manifest.json).
- [2.14.0 to 2.15.0](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-b925612-42eec38f/manifest.json): [react-native.config.js](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-b925612-42eec38f/files/react-native.config.js) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-2ce5984a5158a7d33118/attachment.json)).
- [iOS package](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/Package.swift), [podspec](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/adyen-react-native.podspec), [embedding](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/adyen_spm_embed.rb), [module exports](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/Helpers/AdyenModules.swift), [Expo iOS](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/src/plugin/withAdyenIos.ts), [package](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/package.json), [compatibility](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/docs/Compatibility.md), [returns](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/README.md), [app AGP](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/android/build.gradle), [SDK defaults](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/android/gradle.properties).

## `@adyen/react-native@2.14.1` (2026-11-30)

`@adyen/react-native@2.14.0` to `@adyen/react-native@2.14.1` at `5a2f918c4994f3e9167561b44ee11daae91e7988`. Delta with focused reading, ingested 2026-12-27 (`github-278e9bfab0c0a847a518`).

Backported the Android R8 release-task guard and Expo options to the CocoaPods-based 2.14 line. This is a sibling of the 2.15 migration, not its successor. Test minified 3DS2; distinguish automatic pinning from suppressing detection. No native dependency change. Seven retained files added or modified, 301 unchanged; read the separate guard supplement. See [[source-github-adyen-react-native]] for fallback behavior and build options.

- 2.14.1: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.1/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.1/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/manifest.json).
- [2.14.0 to 2.14.1](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-5a2f918-00aabfa3/manifest.json): [android/r8-guard.gradle](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-5a2f918-00aabfa3/files/android/r8-guard.gradle) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-278e9bfab0c0a847a518/attachment.json)).
- [Guard application](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/android/build.gradle), [Expo hook](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/withAdyenAndroid.ts), [R8 settings patch](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/setR8Pin.ts), [Gradle property helper](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/setGradleProperty.ts), [Compatibility](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/docs/Compatibility.md).

## `@adyen/react-native@2.14.0` notes revision (2026-12-27)

Original release 2026-11-02, unchanged SHA `08e15ac5e38d925780895093844edc7ca4cdb811`. Delta with focused reading, ingested 2026-12-27 (`github-9b7e88868b789e15b531`).

Added a release-only Android 3DS2 warning to the November 7 capture. For release testing check AGP `9.4.1+` or an explicit R8 `9.4.18+` pin. The older AGP `8.9.1` compatibility requirement addresses a different problem. No new build check, version bump or code change (306 unchanged). See [[source-github-adyen-react-native]] for the toolchain distinction.

- 2.14.0 notes revision: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-12-27/release-notes.md) and [unchanged snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/manifest.json).
- [Previous 2.14.0 notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/release-notes.md). No code comparison: same tag and SHA.
- [Library buildscript](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/android/build.gradle).

## `@adyen/react-native@2.13.0` notes revision (2026-12-27)

Original release 2026-10-16, unchanged SHA `68acfa3ab6976482fd4f9e3a0c075eb649b75d70`. Delta with focused reading, ingested 2026-12-27 (`github-2243e8b13f096197dee1`).

The only new bullet documents iOS `5.26.0` passing the partial-payment order to Apple Pay in Drop-in. After gift-card use, verify that the remaining payment carries the same order. No wrapper code or pin changed (305 retained files unchanged). The native CocoaPods sunset wording is historical; see the correction and separate partial-payment section in [[source-github-adyen-react-native]].

- 2.13.0 notes revision: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-12-27/release-notes.md) and [unchanged snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/manifest.json).
- [Previous 2.13.0 notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/release-notes.md). No code comparison: same tag and SHA.
- [iOS dependency](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/adyen-react-native.podspec).

## `@adyen/react-native@2.14.0` (2026-11-02)

| Package | From | To | Exact SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/react-native` | `@adyen/react-native@2.13.0` | `@adyen/react-native@2.14.0` | `08e15ac5e38d925780895093844edc7ca4cdb811` | Full additive, approved focused reading |

**Ingested:** 2026-11-07. Explicit full override of the script's delta/high recommendation because supported Android baselines/toolchain requirements change. All earlier implementation and dated notes remain preserved.

**Dependencies:** Android `5.20.0` -> `5.22.0`; iOS `5.26.0` -> `5.27.0`. Independently ingested native histories remain separate from the wrapper pin and do not prove the consumer's resolved binary or payment outcome.

**Android migration:** Upstream support floors are RN 0.79 and Expo 54. Compile API 36 or newer, target API 36 and consuming-app AGP >=8.9.1 are documented. Bare RN uses Kotlin 2.3.0 and must reference the configured version in its plugin classpath; RN 0.79 additionally needs the explicit app AGP pin. Expo 54 uses Kotlin 2.2.20, Expo 55-57 uses 2.3.0, and Expo 58+ must retain compile SDK 37. Preserve already newer values. The library Kotlin fallback rises 2.0.21 -> 2.3.0; compile/target defaults were already 36.

**Build fixes:** AGP 9's built-in Kotlin extension is detected before applying `kotlin-android`. A new Groovy-only Expo project-build hook parameterizes matching unversioned Kotlin classpaths using `android.kotlinVersion`; already versioned/parameterized declarations remain unchanged. No Kotlin DSL or arbitrary-format coverage is established.

**iOS fix:** Embedded CardView now receives the existing native `AdyenAppearance.formComponent` style with a default-style fallback. This is not a new public React style prop. TypeScript CardView layout extraction preserves existing width/dynamic height; Apple Pay cleanup/type edits are formatting-only, not new capabilities. The podspec/README still use CocoaPods; no wrapper SPM migration is established.

**Qualifications/testing:** Retained tag peer ranges still allow RN >=0.76.0 and Expo >=52, while its library AGP literal remains 8.7.3. The cumulative source and concept flag these against the new Android support guidance; published npm rewriting and consumer Gradle resolution were not audited. Upstream AAR/compiler/tested-matrix claims remain attributed, and legacy unsupported RN notes do not override current floors. Regression-test app builds, Expo prebuild output, wallets/actions and iOS inline-card appearance/layout; no SDK build, upstream tests, device or payment execution was performed here.

**Read/evidence scope:** All 13 changed/new retained files and 12 available prior versions, affected dependencies, notes, comparison and cumulative wiki history read fully. Both snapshots' 611 sizes/SHA-256/Git blob identities pass; 293 unchanged files and generated inventories mechanically verified. All 36 upstream dispositions reconcile (13 retained, 23 exclusions); no packet gaps. Full effective assignment 315 paths / 958,275 bytes. Concept-first update; company/catalog/logs updated with no new source page or count change.

**Updated sections:** evidence boundary, package/platform table, native-dependency historical scope, 2.14.0 Android support/migration, bounded build-plugin fixes, iOS appearance, contradiction qualifications and raw evidence links. Prior 2.13.0/2.12.0 findings remain retrievable below.

### `2.14.0` evidence

- [Release identity](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/manifest.json) and [[raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/release-notes|release notes]]
- [Exact-SHA snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/manifest.json)
- [Comparison](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.13.0--2.14.0/comparison.json) and [retained patch](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.13.0--2.14.0/diff.patch)
- [[source-github-adyen-react-native]] - implementation, migration table, grounding excerpts and all historical knowledge

## `@adyen/react-native@2.13.0` (2026-10-16)

| Package | From | To | Exact SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/react-native` | `@adyen/react-native@2.12.0` | `@adyen/react-native@2.13.0` | `68acfa3ab6976482fd4f9e3a0c075eb649b75d70` | Delta, approved focused reading |

**Ingested:** 2026-10-21. All historical `2.12.0` knowledge and both dated release-note records remain preserved.

**Features/fixes:** Android-only optional Google Pay `merchantInfo` (`merchantName`, Google-issued `merchantId`); public export of the existing `ApplePayAuthorizationResult` type; iOS recursive view search and embedded CardView safe-area fixes. JavaScript package import now forwards its version to native analytics instead of native build-time placeholders; this is not a native dependency selector or a new merchant-facing configuration API.

**Dependencies/build:** Android native `5.19.0` -> `5.20.0`; iOS native `5.25.1` -> `5.26.0`. Android library defaults compile 35 -> 36, target 34 -> 36, with consuming-project overrides still authoritative. React Native peer requirement stays `>=0.76.0`, optional Expo `>=52`. The native CocoaPods sunset notice does not establish wrapper SPM support: its README/podspec still use CocoaPods. UPI Smart Intent already appeared in the older wrapper note and is not newly attributed to this release.

**Additional implementation:** Example API/configuration providers are injected, including a Netlify demo backend client and read-only external card settings. Stored-method removal moves into AdvancedCheckout. The Netlify client throws for stored-method removal, balance/order operations and Session-result lookup; Sessions demos bypass their extra lookup in direct-result mode. The direct client still places its API key on-device. These demo paths do not change the server-side credential/verification requirement or prove payment success. The example also stops forcing card address lookup when the setting is absent. Contributor docs/package metadata introduce public TypeScript API reporting, but the generated report/build script and CI are excluded from this capsule. Android 3DS2 version retrieval becomes lazy; ActionFragment property visibility changes are internal, not a new payment feature.

**Migration/testing:** Optional Google Pay settings do not replace registration or Adyen merchant-account selection. Import the Apple Pay result type from the package instead of an internal path. Review consuming Android API-level settings; regression-test both wallets, redirects/actions and iOS embedded cards near the bottom safe area. Do not copy demo credentials, hardcoded stored-card CVV or direct callback fulfillment into production. No SDK build, device or payment execution was performed.

**Evidence/read scope:** Current/prior capsules have 305/301 files: six added, 43 modified, two deleted, 256 unchanged. All 606 file sizes/SHA-256/Git blob IDs and packet/comparison hashes checked. User approved mechanical verification of generated inventories/duplicated diff while changed retained source, notes, affected prior code and cumulative wiki pages were read fully. No evidence gaps or unclassified changes in the packet; tests/CI/generated build output remain outside the reviewed capsule. Updated existing concept first, cumulative source/changelog, company, index and logs; source count unchanged.

### `2.13.0` evidence

- [Release identity](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/manifest.json) and [[raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/release-notes|release notes]]
- [Exact-SHA snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/manifest.json)
- [Comparison](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.12.0--2.13.0/comparison.json) and [retained patch](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.12.0--2.13.0/diff.patch)
- [[source-github-adyen-react-native]] - implementation links, code examples, grounding excerpts and historical knowledge

## `@adyen/react-native@2.12.0` note revision (collected 2026-10-04)

**Ingest mode:** Documentation-only delta. Release identity and SHA remain `@adyen/react-native@2.12.0` at `2912c913266b2d1df73882980303b563ea04ab63`; the original release date remains 2026-07-13.

**Difference from the 2026-08-01 note:** Added a dependency table with native release links for Android `5.19.0` and iOS `5.25.1`; bolded those versions in existing bullets. No feature or dependency-version changes. All 301 retained source files are unchanged; no new source snapshot is needed.

**Merchant/developer impact:** No integration or migration action follows from this note revision. Native dependency boundaries and all historical implementation findings remain unchanged in [[source-github-adyen-react-native]].

### Revision evidence

- `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-10-04/manifest.json`
- `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-10-04/release-notes.md`
- Prior note: `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/release-notes.md`
- Unchanged snapshot: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/manifest.json`

## `@adyen/react-native@2.12.0` (2026-07-13)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@adyen/react-native` | Initial baseline | `2.12.0` | `2912c913266b2d1df73882980303b563ea04ab63` | Full |

**Important changes:** Standalone PayByBank and Apple Pay `merchantCapabilities` were added. Sessions instant payments became more reliable. Android fixes cover Twint storage-field parity, Google Pay and instant payments across device rotation, and blocking dismissal of an active-payment screen. iOS fixes an embedded CardView dismissal crash.

**Dependency changes:** Adyen Android moved to `5.19.0`, Adyen iOS to `5.25.1`, and the repository development baseline to React Native `0.85`. The note attributes UPI Smart Intent on both platforms and Bizum instant payments on iOS to the native SDK updates.

**Developer or merchant impact:** Integrations can offer standalone PayByBank where backend and merchant eligibility permit, restrict Apple Pay sheet card capabilities to debit or credit, and receive lifecycle fixes on both native platforms. Every consumer should regression-test Sessions, device rotation, active-payment dismissal, and embedded CardView cleanup because the wrapper and both delegated native SDK baselines changed.

**Migration action:** No breaking API migration is documented. Review Apple Pay capability configuration, verify redirect and lifecycle setup, and test against Adyen Android `5.19.0` and Adyen iOS `5.25.1` rather than assuming behavior from newer native releases.

**Updated source sections:** package and platform status; integration modes and server boundary; architecture and lifecycle; Components and actions; wallets; native dependency boundary; exact release finding; integration guidance.

**Evidence boundary:** This is the first retained exact-SHA baseline, so there is no prior immutable snapshot for an automated source diff. Only the upstream release-note items are attributed specifically to `2.12.0`; broader SDK behavior is cumulative implementation evidence at the same SHA. The tagged tree's local package-version placeholder is not treated as the package release identity.

### Evidence

- `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/manifest.json`
- `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/release-notes.md`
- `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/manifest.json`
- `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/package.json`
- `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/adyen-react-native.podspec`
- `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/android/dependencies.gradle`
- `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/docs/Architecture.md`
