---
title: "GitHub: Adyen/adyen-react-native"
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
tags: [adyen, react-native, mobile-sdk, drop-in, components, sessions, apple-pay, google-pay, github-repository]
---

## Overview

`Adyen/adyen-react-native` publishes `@adyen/react-native`, a React Native wrapper over the native Adyen iOS and Android checkout SDKs. It exposes prebuilt Drop-in, individual Components, Session and advanced flows, follow-up actions, embedded card UI, native wallets, client-side encryption, and React Native-to-native event routing. This cumulative page begins with `@adyen/react-native@2.12.0` at exact SHA `2912c913266b2d1df73882980303b563ea04ab63`.

Repository: <https://github.com/Adyen/adyen-react-native>

## Evidence boundary

Latest ingested delta: `@adyen/react-native@2.15.2` fixes the Android Advanced Drop-in spinner on RN 0.86+. See `2.15.1` for the distinct Android release-build check.

Latest ingested full additive update: `@adyen/react-native@2.15.0`, ingested 2026-12-27. The 2.15 line starts from `2.14.0`, independently of the `2.14.1` backport. Only tagged evidence is included here, not changes on `develop`.

Historical full additive update: `@adyen/react-native@2.14.0`, released 2026-11-02, exact SHA `08e15ac5e38d925780895093844edc7ca4cdb811`, ingested 2026-11-07 with approved focused reading. Its 306-file capsule has one added, 12 modified and 293 unchanged retained paths relative to `2.13.0`, with none removed. Supported Android baselines/toolchain requirements change even though the collector recommended delta. Read the version-qualified `2.14.0` section for its pins and support floors; baseline sections remain historical, not latest-only guidance.

Previous delta: `@adyen/react-native@2.13.0`, released 2026-10-16, exact SHA `68acfa3ab6976482fd4f9e3a0c075eb649b75d70`. Its 305-file capsule has six added, 43 modified, two deleted and 256 unchanged paths relative to the 301-file `2.12.0` capsule. The following baseline bullets and original implementation sections describe `2.12.0`; newer behavior is qualified in the versioned sections below. Historical evidence is preserved, not replaced.

- The complete retained capsule contains 301 public, production, configuration, documentation, example, and story files. Tests, generated output, binaries, and lockfiles are excluded by policy.
- The immutable GitHub release, tag, and package record establish `@adyen/react-native@2.12.0`. The tagged tree's `package.json` still contains the release-build placeholder `2.0.0-local.1`, so that local field is not used as the release identity.
- The wrapper delegates runtime payment behavior to Adyen iOS `5.25.1` and Adyen Android `5.19.0`. This page proves the wrapper and adapter boundary, not every behavior of the native SDKs or their delegated dependencies.
- Exported Components and payment-method models do not prove merchant enablement, regional eligibility, shopper availability, or final payment status. Backend responses and server-side verification remain authoritative.

## Grounding excerpts

> "Adyen React Native provides you with the building blocks to create a checkout experience for your shoppers"
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/README.md:22-24`

> "Drop-in" is an all-in-one native iOS and Android wrapper, while "Components" provide one Component per payment method for a merchant-owned flow.
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/README.md:26-29`

> "Call your server to make the `/payments` request" and "Call your server to make the `/payments/details` request."
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/README.md:328-337`

> "Each embedded view instance uses its reactTag (view ID) as the bus registration key, enabling multiple views of the same type to coexist."
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/docs/Architecture.md:389-397`

> "PayByBank is now available as a standalone payment component" and Apple Pay configuration supports `merchantCapabilities`.
>
> `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/release-notes.md:5-9`

## Package and platform status

| Package | Latest ingested release | Exact SHA | Native baselines |
| --- | --- | --- | --- |
| `@adyen/react-native` | `2.15.2` (latest ingested) | `97a0ca4781ae8073bb62e8b4d694d4ee866dc590` | iOS `5.27.0`; Android `5.22.0` |
| `@adyen/react-native` | `2.15.1` | `ec0e6d5ce2a11bd84de9f212a4ff451f1f4c3453` | iOS `5.27.0`; Android `5.22.0` |
| `@adyen/react-native` | `2.15.0` | `b92561218715af098b845392f07c7147cca4bad0` | iOS `5.27.0`; Android `5.22.0` |
| `@adyen/react-native` | `2.14.1` | `5a2f918c4994f3e9167561b44ee11daae91e7988` | iOS `5.27.0`; Android `5.22.0` |
| `@adyen/react-native` | `2.14.0` | `08e15ac5e38d925780895093844edc7ca4cdb811` | iOS `5.27.0`; Android `5.22.0` |
| `@adyen/react-native` | `2.13.0` | `68acfa3ab6976482fd4f9e3a0c075eb649b75d70` | iOS `5.26.0`; Android `5.20.0` |
| `@adyen/react-native` | `2.12.0` | `2912c913266b2d1df73882980303b563ea04ab63` | iOS `5.25.1`; Android `5.19.0` |

This table reports wiki ingest progress, not the latest version currently published upstream.

The package exports React Native source from `src/index.ts`, built CommonJS and module artifacts from `lib/`, and generated TypeScript declarations. Through 2.14.x its retained tags declare React Native `>=0.76.0`, optional Expo `>=52`, and New Architecture code generation for embedded card and platform-pay views. For `2.14.0`, those peer ranges do not describe supported Android floors; see the contradiction and migration section below. From `2.15.0`, peer floors are React Native `>=0.79.0` and optional Expo `>=54`.

Historical `2.12.0`/`2.13.0` guidance: New Architecture support requires React Native `0.76.0` or later. Older supported applications use the old architecture or disable bridgeless mode, with extra compatibility requirements below `0.74`. This is not support for older Android applications on `2.14.0`. Expo Go is unsupported; Expo integrations use Continuous Native Generation. Manual iOS and Android setup must register redirect return handling, and Android requires a Material Components theme.

## Integration modes and server boundary

`AdyenCheckout` supplies configuration, payment methods or a Session, lifecycle callbacks, and checkout context to child components. `useAdyenCheckout()` exposes `start(typeName)`, configuration, available methods, and readiness.

With Sessions, the merchant backend first creates a Session. The wrapper creates a native Session context and uses its payment-method response. `onComplete` receives a session result, but the README directs the merchant to query the Session result on its server before relying on the payment outcome.

In the advanced flow, the merchant provides `/paymentMethods`, sends `onSubmit` data to its server for `/payments`, sends `onAdditionalDetails` data for `/payments/details`, and passes a returned action to the Component. `PaymentMethodData` and `PaymentDetailsData` are request inputs, not proof of authorization or capture.

## Architecture and lifecycle

The TypeScript layer exports checkout components, core types and configuration, hooks, Drop-in, Apple Pay, Google Pay, instant-payment, action, and CSE modules. Native Android and iOS modules wrap their respective Adyen SDK Components and translate native callbacks into React Native events.

Modal Components follow an optional Session setup, open, event, and hide lifecycle. Shared native state tracks the Session and active module so Session completion and cleanup can reach the presented Component. Callbacks should be memoized to avoid unnecessary listener replacement.

Embedded `CardView` is a Fabric native component driven by React props rather than modal `open()` and `hide()` calls. Each view registers its React tag with an embedded-component bus; tagged events route actions, address updates, submission, and cleanup to the correct instance. Android disposes per-view state when React drops the view, while iOS tears down the contained view-controller hierarchy when the view is recycled.

## Components, actions, and payment data

Drop-in presents the available methods as one checkout surface. Individual wrappers select a matching payment method and open the corresponding native Component. The retained public modules also expose standalone Apple Pay, Google Pay, instant payment, follow-up action, and client-side-encryption paths.

Follow-up `PaymentAction` models cover redirects, vouchers, QR codes, 3DS2 tokens, and external SDK data. Components can handle an action returned by `/payments`; API-only integrations can use `AdyenAction.handle` and then submit the resulting details to the merchant server.

Card configuration covers holder name, billing address, address lookup, storage field, CVC, installments, and BIN callbacks. Event contracts also cover stored-method removal, balance checks, partial-payment order creation or cancellation, Session completion, and Apple Pay shipping or coupon changes. These callbacks establish client orchestration points; the merchant or Session service owns durable payment and order state.

## Wallets and configuration

The root configuration includes environment, client key, return URL, locale, amount, country, analytics, Drop-in, card, Apple Pay, Google Pay, 3DS2, and partial-payment settings. Apple Pay supports merchant identity, summary items, contacts, shipping, coupon updates, recurring-payment request metadata, and debit or credit `merchantCapabilities`; 3DS remains included.

Apple Pay recurring request configuration is presentation and token-request metadata for the native sheet. It does not establish a subscription scheduler, stored-credential lifecycle, or later merchant-initiated charging capability in this repository.

Payment-method constants distinguish native Components from explicitly unsupported methods. The presence of PayByBank, Google Pay, Apple Pay, UPI, Twint, Bizum, or another adapter does not establish account or transaction eligibility.

## Native dependency boundary

For historical `2.12.0`, the iOS podspec pins `Adyen` `5.25.1`; Android build metadata pins `com.adyen.checkout:drop-in` `5.19.0`. At that baseline's ingest, independently retained [[source-github-adyen-ios]] matched `5.25.1` and [[source-github-adyen-android]] was newer at `5.20.0`, so its API 36 release change was not inherited by this older wrapper. Later wrapper pins are recorded separately in the table and version sections; native and wrapper evidence histories remain independent.

UPI Smart Intent on both platforms and iOS Bizum are recorded in the `2.12.0` note as consequences of native dependency upgrades. Those claims establish the wrapper release boundary but require native SDK evidence for implementation-level detail.

## `2.12.0` release finding

The exact release adds standalone PayByBank and Apple Pay `merchantCapabilities`. It improves instant payments in Sessions and fixes Android Twint storage-field parity, Google Pay and instant-payment behavior during rotation, dismissal of an active-payment screen, and an iOS embedded CardView dismissal crash.

It also updates Adyen Android to `5.19.0`, Adyen iOS to `5.25.1`, and the development React Native baseline to `0.85`. These are the changes attributable to the retained release note. Broader Drop-in, Component, Session, action, card, and configuration findings describe accumulated implementation present at the exact SHA.

## `2.12.0` release-note revision collected 2026-10-04

The revised upstream note adds a dependency table linking Adyen Android `5.19.0` and Adyen iOS `5.25.1`, and bolds the same versions in the existing bullets. These versions and feature statements were already present in the earlier note. This is a documentation revision, not a new package release or dependency upgrade: SHA `2912c913266b2d1df73882980303b563ea04ab63` is unchanged, with all 301 retained files unchanged in the packet. Existing integration guidance and historical baseline remain valid within their original evidence boundaries.

Both dated release-note records remain available below; [[changelog-github-adyen-react-native]] records the revision separately from the original release.

## Integration guidance

### 2.15.2 Android Advanced Drop-in spinner fix (2026-12-23)

**Symptom and scope.** On Android with RN `0.86+`, the shopper could press Pay and see a spinner even if the backend had already processed the request. Drop-in's activity pauses the React Native activity. A paused JS timer can prevent the `fetch` result for `onSubmit`'s `/payments` request from returning to Drop-in. This patch targets that Advanced-flow interruption. It does not change payment APIs, iOS, or the Android native 3DS2 optimizer requirements.

**What changed from 2.15.1.**

1. Android already attempted to start a headless task, but RN 0.86+ finishes an unregistered task immediately. The Android-only registration in `AdyenDropIn.ts:17` now uses the same `ADYEN_DROPIN_TASK` name and returns an intentionally pending promise. This keeps JS timers active while Drop-in covers the app. The wrapper registers the task, not the merchant.
2. `DropInModule.open()` starts the task before selecting Advanced or Sessions. The module now schedules task operations on the UI thread and tracks a weak context plus task ID in the companion, independent of `currentModule`. Starting another task first finishes the previous one.
3. `hide()` and both result callbacks stop the task. `DropInCallbackHandler` does this before looking up the message bus, including cancellation, error and null results. Cleanup can still run after the active module was cleared. Sharing cleanup with Sessions does not broaden the release note's diagnosis to all integrations.

**Known limitation.** The release notes (line 9) still warn about a late `onComplete` carrying `PresentToShopper` after `hide()`. In Advanced flow a native `Finished` result calls `onFinished()`, which emits a voucher completion translated to `onComplete`. Sessions uses a separate result channel. Scope the application workaround to the closed attempt: mark it closed before hiding, ignore subsequent completions for that attempt and do not discard valid voucher results in an active one. A spinner or late UI event is not proof of failure or authorization. Reconcile with the server before retrying or fulfilling.

**Release boundary.** The podspec and SwiftPM manifest still resolve iOS `5.27.0`; Gradle still sets Android `5.22.0`. The six December ingests do not establish adoption of iOS `5.28.0` or Android `5.23.0` payment-method disclaimers or accessibility changes. See [[adyen-ios-sdk#iOS 5.28.0 vs Android 5.23.0|the native comparison]]. No `develop` changes are attributed to this tag.

### 2.15.1 Android R8 validation and Expo pinning (2026-11-25)

The 2.15 line now checks for an Android optimizer associated with silent crashes during native 3DS2 authentication in minified release builds. This is a build check, not a native SDK upgrade. The iOS SwiftPM and Android pins remain `5.27.0` and `5.22.0` respectively. The four iOS edits consolidate guards in the embedded component and card code and move `@MainActor` onto the presenter helper extension. They do not introduce a new checkout callback.

**Which builds are blocked?** `android/build.gradle:26` applies the supplemental `android/r8-guard.gradle` at `ec0e6d5`. Its executable logic matches the separate 2.14.1 backport. The script recognizes release-related task names as well as aggregate build, bundle and assemble tasks. It does not query whether minification is on. Debug-only tasks and IDE sync without tasks skip detection. A numeric R8 version below `9.4.18` fails the build by default. Only a missing R8 result invokes the AGP fallback, which flags `9.0.0` through versions below `9.4.1`. A nonnumeric result such as `main` does not trigger that fallback.

**What to do.** Prefer AGP `9.4.1+` with Gradle `9.6.0+`, or pin R8 `9.4.18+` in the app's settings. Expo's plugin defaults to that pin in Groovy `settings.gradle`, updates a marked plugin entry and leaves an unmarked app pin alone. A custom version must be three numeric parts; syntactic validity does not check the minimum. Non-Groovy settings and unpatchable layouts may require manual configuration. Inspect the resolved version after prebuild.

- `r8Version: false` omits the automatic pinning step; it does not remove an existing pin or turn off the guard.
- `adyen.failOnAffectedR8=false` warns instead of failing. Expo `skipR8Check: true` writes `adyen.skipR8Check=true` to Gradle properties and bypasses the check. Neither is a fix.
- The notes list `-dontoptimize` and forcing `adyen-3ds2` `2.2.27` as alternatives that the guard cannot detect. They explicitly lack runtime confirmation. A successful CI build is not an authentication test. Exercise a minified release through challenge and return.

### 2.15.0 Swift Package Manager migration (2026-11-13)

This full additive ingest compares `2.15.0` with `2.14.0`. The separately released `2.14.1` backport is not the parent of this comparison. The tagged package still carries the local version placeholder. Use the release record and SHA for identity.

**iOS build and imports.** The wrapper no longer pulls the Adyen pod. Both `spm_dependency` in the podspec (line 28) and `ios/Package.swift` (line 53) resolve the same Adyen iOS `5.27.0` as a Swift package. The disappearance of Adyen, AdyenNetworking and Adyen3DS2 from `Podfile.lock` does not mean those capabilities disappeared. Check the resolved Swift dependencies. The native version has not advanced to `5.28.0`.

| Integration | What to change or verify |
| --- | --- |
| All iOS apps | Add `import adyen_react_native` for the re-exported products. Use `RedirectComponent` and `DropInComponent.Style` without the old `Adyen.` qualifier. The appearance provider and embedded card styling still apply. |
| CocoaPods, including Expo | Allow GitHub access for installation and the first build. Run `pod install` for bare apps. Change a test target's `inherit! :complete` to `inherit! :search_paths` to avoid linking Adyen twice. No need to enable `use_frameworks!` just for the static-linking warning. |
| Bare RN 0.87.1+ opting into SwiftPM | Run `npx react-native spm` on a clean clone and in CI. The Swift package declares iOS 15, while the wrapper podspec declares 12; neither alone guarantees the app's effective deployment floor. |
| Expo SDK 54+ | The prebuild plugin rejects a non-Swift AppDelegate. Remove the ignored `useFrameworks` option, then run `npx expo prebuild --clean`. It upgrades imports, avoids duplicating existing redirect hooks and still supports Apple Pay entitlements via `merchantIdentifier`. |

**Why the supplement matters.** Without an explicit name, RN would derive its reserved `ReactNative` from the scoped npm name. The exact-tag `react-native.config.js:14` sets `spm.name` to `AdyenReactNative` for RN 0.87, matching `package.json`'s `swiftpmConfig.name` for 0.88. This is the SwiftPM product, not the Swift import. Separate Swift and Objective-C(++) targets use an Objective-C bridge for the Fabric card view. The CocoaPods helper adds the dynamic Adyen3DS2 framework to embedding, handles signing and module-map paths and warns on duplicate test-target linkage. Check archive and launch as well as compilation. The Swift-only restriction applies to Expo's plugin, not removal of the native Objective-C redirect bridge.

**Checkout returns.** The README clarifies existing routing. For Sessions Drop-in on Android, including a method launched via Drop-in such as `start('card')`, supply `await AdyenDropIn.getReturnURL()`. Use the app URL for iOS Drop-in and for embedded or standalone Components on either OS. In Advanced flow send `data.returnUrl` from `onSubmit` through the backend to `/payments`; continue to handle actions and submit details there. On iOS try `RedirectComponent.applicationDidOpen(from:)` before other deep-link handlers. With UIScene route both open-URL and Universal Link events through the scene delegate, including cold-start connection options. The demo adds test IDs and renames local secrets without changing payment callbacks. Keep live API keys on the server.

**Android and wrapper support.** RN `>=0.79.0` and optional Expo `>=54` now match the documented support floors. The library drops its AGP `8.7.3` literal and follows the app. Its fallback min/compile/target SDK values are now 24/37/36; these are not the same as the documented consuming-app compile minimum of 36. Android remains `5.22.0`. Apply the native 3DS2 release warning separately from the AGP `8.9.1` compatibility floor. This tag does not apply the R8 guard. Neither the sample test IDs nor the packaging migration establish adoption of the newer native disclaimer or accessibility changes.

### 2.14.1 Android release guard backport (2026-11-30)

This is a patch to `2.14.0`, not an upgrade from the 2.15 branch. Android still uses Drop-in `5.22.0`, and the iOS podspec still directly depends on Adyen `5.27.0`. The release adds a build-time check and Expo configuration. It does not repair the native 3DS2 runtime itself.

**What can stop a build.** The exact-SHA supplement is applied from `android/build.gradle:27`. The guard looks for task names such as `assembleRelease`, `bundleRelease`, or the aggregate `build`, `assemble` and `bundle` tasks. It does not inspect whether the app actually enabled minification. IDE sync with no task and debug-only tasks do not trigger it.

| Detection | Result by default |
| --- | --- |
| Numeric R8 from the loaded class or buildscript classpath | Fail below `9.4.18`. An explicit pin can change the result. |
| No R8 version reported | Fail for AGP from `9.0.0` up to but excluding `9.4.1`. Other or unknown AGP versions are not proof of safety. |
| Nonnumeric R8 string such as `main` | No numeric comparison and no AGP fallback. |

Adyen recommends AGP `9.4.1+` with Gradle `9.6.0+` or an R8 `9.4.18+` pin in the app's `android/settings.gradle`. `adyen.failOnAffectedR8=false` changes a failure to a warning. `adyen.skipR8Check=true` disables detection. Neither flag fixes authentication. The release notes say the alternative `-dontoptimize` and forced 3DS2 `2.2.27` workarounds are not detected by the guard and were not confirmed in runtime testing. Exercise a minified release, including the challenge and app return.

**Expo prebuild.** The plugin defaults to `9.4.18` in Groovy settings. It accepts a numeric three-part override or `false` to omit the pin. It updates a plugin-marked pin, preserves an existing app pin, and warns for non-Groovy settings or failure to find the dependency after patching. It can leave unsupported layouts untouched. `skipR8Check` independently sets a Gradle property. Verify the generated file after prebuild, particularly with a pre-existing older pin.

### 2.14.0 release-note revision (2026-12-27)

The new warning in the December 27 capture (line 4) concerns native Android 3DS2, not a change to the checkout callbacks. A debug run can pass while authentication crashes in a release build with an affected R8 optimizer. The consuming app should verify its resolved version and exercise 3DS2 in the release artifact. Adyen recommends Android Gradle Plugin (AGP) `9.4.1+` or, when staying on AGP 8, explicitly pinning R8 `9.4.18+` in `android/settings.gradle`.

The original AndroidX compatibility floor of AGP `8.9.1` still appears on line 7. It does not guarantee an unaffected optimizer. The `2.14.0` library buildscript's Kotlin-extension check does not detect R8. Both note captures refer to the same 306 files and native versions. See [[source-github-adyen-android]] for the separate native warning.

### 2.13.0 release-note revision (2026-12-27)

The October 21 and December 27 captures refer to `@adyen/react-native@2.13.0` at `68acfa3ab6976482fd4f9e3a0c075eb649b75d70`. The sole addition (revised notes, line 35) describes the Apple Pay fix in the already pinned iOS `5.26.0`. Previously, after a partial payment such as a gift card, Drop-in could submit the remaining amount without the order and fail. The native pre-Apple Pay component now forwards that order to the inner component. Check that the balance payment carries the original order, not just the amount. See [[source-github-adyen-ios#Apple Pay remaining-amount order propagation]].

This revision changes none of the 305 retained files. It is not a new JavaScript callback or a change to merchant-side order creation. The wrapper demo's Netlify client still does not implement partial-payment orders.

> [!warning] Contradiction
> Line 36 still marks native iOS `5.26.0` as the last CocoaPods release. The later native records correct that to `5.27.0`. Both dated wrapper notes are preserved; use [[changelog-github-adyen-ios]] for the native distribution boundary.

### `2.14.0` full additive update (2026-11-02)

**Scope:** User-approved full override of the collector's delta/high recommendation because supported Android platforms and consuming-app build requirements change. Focused reading covers all 13 added/modified retained files, all 12 available prior versions, affected dependencies, release/comparison evidence and complete cumulative wiki source/changelog. The 293 unchanged current files and generated inventories were verified mechanically; full mode is unchanged. All `2.12.0` and `2.13.0` history remains available, and no SDK build, install, device or payment test was performed.

#### Native pins and Android migration

The wrapper advances Android `5.20.0` -> `5.22.0` and iOS `5.26.0` -> `5.27.0`. Those versions already have independent histories in [[source-github-adyen-android]] and [[source-github-adyen-ios]]. A wrapper pin establishes its declared dependency, not a merchant's resolved binary or independent proof of all delegated behavior.

The release note and exact-SHA compatibility guide announce Android support from React Native `0.79` and Expo SDK `54`. They require compile API 36 or newer, target API 36 and consuming-app AGP `8.9.1` or newer. The wrapper's fallback Kotlin version rises from `2.0.21` to `2.3.0`; its compile/target defaults were already 36 in `2.13.0` and do not newly change here.

| Consuming application | Kotlin configuration from retained guide | Android configuration |
| --- | --- | --- |
| Bare RN 0.79 | `2.3.0`; classpath must reference `${kotlinVersion}` | API/build tools 36; explicit app AGP `8.9.1` pin |
| Bare RN 0.80 | `2.3.0`; explicit classpath version reference | API/build tools 36; guide says template AGP is sufficient |
| Bare RN 0.81+ | `2.3.0`; explicit classpath version reference | Preserve existing API/build tools 36 or newer |
| Expo 54 | `2.2.20` due to its KSP-version constraint | `expo-build-properties`, compile/target 36 |
| Expo 55-57 | `2.3.0` | `expo-build-properties`, compile/target 36 |
| Expo 58+ | `2.3.0` | Preserve compile 37 and target 36; do not downgrade compile SDK to 36 |

For bare RN 0.79, the retained guide's relevant dependency lines are:

```groovy
classpath("com.android.tools.build:gradle:8.9.1")
classpath("org.jetbrains.kotlin:kotlin-gradle-plugin:${kotlinVersion}")
```

Set the root buildscript `kotlinVersion` and SDK/build-tools values as documented; merely changing a property unused by the Kotlin plugin classpath is insufficient. Keep versions already newer than the guide's snippet. The guide describes native Kotlin metadata, AndroidX/AAR constraints and a tested RN/Expo matrix; these remain upstream claims, not our compiler/artifact/build verification. Its Google Play policy statement is not independently verified current policy guidance.

> [!warning] Contradiction
> At this tag, `package.json` still permits React Native `>=0.76.0` and optional Expo `>=52`, below the newly documented Android floors of 0.79/54. `android/build.gradle` still declares library buildscript AGP `8.7.3`, below the documented consuming-app minimum `8.9.1`. Peer-range satisfaction or that library literal does not establish supported Android builds or automatic app migration. The tag still uses `2.0.0-local.1`; the published npm manifest/generation script and resolved consumer Gradle graph were not independently audited. The retained RN 0.73/0.72 notes are unsupported historical guidance, not valid exceptions. [[adyen-react-native-sdk]] preserves the same qualifications. This Android-specific support change does not establish an equivalent new iOS RN/Expo minimum.

#### AGP 9 and bounded Expo configuration fix

`android/build.gradle` now applies `kotlin-android` only if `project.extensions.findByName('kotlin') == null`, avoiding the duplicate extension when AGP 9 provides built-in Kotlin. This guard does not by itself select AGP 9 or prove every RN/toolchain combination builds.

New `setKotlinGradlePlugin.ts` rewrites a matching unversioned Kotlin plugin classpath into a conditional declaration using `findProperty('android.kotlinVersion')`; if absent, it falls back to the unversioned classpath. `withAdyenAndroid.ts` invokes it through `withProjectBuildGradle` only for Groovy files. The intended Expo 54-57 prebuild path makes the property written by `expo-build-properties` affect the plugin, matching the guide's Expo 58+ pattern. Already versioned or parameterized declarations remain unchanged; Kotlin DSL, arbitrary formatting and unsupported Expo versions are not demonstrated coverage. Excluded upstream test text in the comparison was not executed here.

#### iOS embedded CardView appearance and non-feature changes

Before `2.14.0`, the card configuration parser initializes the default form style and the embedded proxy did not apply the merchant appearance. The proxy now defaults its internal appearance provider to `AdyenAppearanceLoader.findStyle` and assigns:

```swift
cardConfig.style = Self.appearanceProvider()?.formComponent ?? FormComponentStyle()
```

The existing native loader looks for an `AdyenAppearance` class conforming to `AdyenAppearanceProvider`, obtains its `DropInComponent.Style`, and uses its `formComponent` style for embedded CardView. If the provider cannot be found, default form styling remains. This fixes native appearance propagation, not a new public React style/configuration prop. Verify linked native appearance setup and inline-card layout on the actual device.

`CardView.tsx` extracts the existing `width: '100%'` into `StyleSheet.create` and keeps native-reported dynamic height. `ApplePayModule.swift` cleanup and the Apple Pay type-union edits are formatting-only; no new wallet callback, saved-payment/return-buyer flow or payment capability follows. The iOS pin still uses a CocoaPods podspec and README `pod install`; the native distribution notice does not establish wrapper SPM integration.

#### Grounding excerpts for `2.14.0`

All locations below are relative to `raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/`.

> "Supported versions are React Native 0.79 and newer, and Expo SDK 54 and newer."
>
> `docs/Compatibility.md:9`

> "Keep any version that is already newer than the snippet."
>
> `docs/Compatibility.md:42`

> `if (project.extensions.findByName('kotlin') == null) {`
>
> `android/build.gradle:23`

> `cardConfig.style = Self.appearanceProvider()?.formComponent ?? FormComponentStyle()`
>
> `ios/Views/CardView/CardComponentViewProxy.swift:148`

> "The `formComponent` style of the returned `Adyen.DropInComponent.Style` also styles the embedded `CardView`."
>
> `docs/Customization.md:19`

### `2.13.0` additive delta (2026-10-16)

**Scope:** Approved delta from `@adyen/react-native@2.12.0` to `@adyen/react-native@2.13.0`, ingested 2026-10-21 with the explicitly approved focused-reading exception. Changed retained source, release notes, affected prior code and cumulative wiki history were read fully; generated inventories and duplicated diff were verified mechanically. This is not a whole-upstream-repository read or a native build/device/payment test. See [[changelog-github-adyen-react-native]] for the release ledger.

#### Google Pay merchant information and Android build settings

`GooglePayConfiguration` adds optional Android-only `merchantInfo`, whose `merchantName` and `merchantId` are optional strings. The Kotlin parser deserializes that object and sets the native builder only when the key exists; omission preserves the existing configuration. `merchantId` is Google-issued and distinct from Adyen's `merchantAccount`. Supplying this object does not replace Google Pay production registration or merchant verification.

```tsx
import type { Configuration } from '@adyen/react-native';

const config: Configuration = {
  environment: 'test',
  clientKey: 'YOUR_CLIENT_KEY',
  countryCode: 'NL',
  amount: { currency: 'EUR', value: 1000 },
  returnUrl: 'myapp://payment',
  googlepay: {
    merchantInfo: { merchantName: 'Example Store' },
  },
};
// Supply config to AdyenCheckout; the merchantInfo addition is Android-only.
```

Android library defaults change compile SDK 35 -> 36 and target SDK 34 -> 36. The Gradle resolver prefers the consuming root project's overrides, so installing this library does not force an application's own target level. Check app build settings and regression-test wallet/action flows. The upstream Compatibility document's Google Play policy statement is source documentation, not independently verified current policy advice.

#### Apple Pay type export and iOS embedded CardView

The previously internal `ApplePayAuthorizationResult` moves into the publicly exported core configuration types. Its shape is unchanged: `status: 'success' | 'failure'` and optional `ApplePayError[]`. Existing event listeners and Apple Pay bridge methods now reference the public type. This is an export correction, not first-time support for `onAuthorize`, shipping/coupon callbacks or the underlying native method.

```ts
import type { ApplePayAuthorizationResult } from '@adyen/react-native';

const accepted: ApplePayAuthorizationResult = { status: 'success' };
// This is a bridge payload, not proof that Adyen authorized/captured a payment.
```

iOS `findSubview<T>` now preserves the requested generic type through recursion instead of recursively inferring a broader view and casting afterwards. Embedded CardView replaces scroll-view safe-area constraints with container constraints and recursively disables safe-area-expanded layout margins. The implementation comment describes clipped bottom content and a non-settling layout/main-thread hang near the bottom edge. The surrounding application now owns safe-area handling; test inline cards near the home indicator and during mounting/layout changes.

#### Version reporting and dependency ownership

At package import, `src/index.ts` reads `package.json.version` and calls the internal version helper, which forwards it through `SessionHelper.setSdkVersion`. Android stores the value in a volatile field; iOS protects it with a lock. Their analytics parsers use it to identify the React Native platform/version. This replaces native build-time version placeholders; it is not a public merchant API to select an Android/iOS SDK release. The tagged source still has `2.0.0-local.1`; release identity remains the immutable `2.13.0` tag/record, not the local placeholder. The new package-generation script is outside this retained capsule, so published-artifact rewriting is not independently verified here.

The podspec advances iOS `5.25.1` -> `5.26.0`; Gradle advances Android `5.19.0` -> `5.20.0`. These pins now match independently retained [[source-github-adyen-ios]] and [[source-github-adyen-android]] versions, but those histories remain separate. Do not label all native rollup bullets as newly introduced in this wrapper: UPI Smart Intent was already mentioned in the `2.12.0` notes.

The `2.13.0` note repeats the native iOS `5.26.0` CocoaPods sunset notice. This is not evidence that the wrapper has already moved to SPM: the same snapshot README still instructs `pod install` and the wrapper podspec still depends on `Adyen` `5.26.0`. Future native distribution compatibility needs separate evidence.

#### Example changes and production boundaries

- `App` receives an `ApiService` and `ConfigProvider`; checkout flows and payment utilities use the injected client. Configuration can use AsyncStorage with parse-error fallback or an external read-only configuration provider.
- Stored-method removal moves from shared configuration to `AdvancedCheckout`, where the selected client performs the request and the callback resolves/rejects. The direct API client treats HTTP 204 from `DELETE storedPaymentMethods/{id}` as success.
- The new Netlify client sends requests to demo backend functions without embedding the direct client's API key in those requests. It explicitly throws for Session-result lookup, stored-method removal, balance checks, order creation and cancellation. The direct client still uses `X-API-Key` on-device: retain it as test/demo evidence, not a production security pattern.
- Both Sessions examples short-circuit their extra result lookup when `usesDirectSessionResult` is true (as on the Netlify client), or for the existing `PresentToShopper` branch. They display the callback result; that is not independent server-side payment verification or fulfillment proof.
- Shared example card configuration no longer forces `addressVisibility` to `'lookup'` when absent. This is an example-default change, not a new SDK-wide default.

#### Grounding excerpts for `2.13.0`

> "Merchant information for Google Pay on Android. Does not replace Google Pay registration."
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/core/configurations/GooglePayConfiguration.ts:52`

> `const sdkVersion = require('../package.json').version as string;`
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/index.ts:3`

> `export interface ApplePayAuthorizationResult {`
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/core/configurations/ApplePayConfiguration.ts:239`

> `readonly usesDirectSessionResult = true;`
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/example/src/api/NetlifyApiClient.ts:20`

> `throw new Error('tryRemoveStoredCard not supported via Netlify');`
>
> `raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/example/src/api/NetlifyApiClient.ts:95`

### Historical baseline guidance

- Choose Drop-in for the prebuilt payment-method flow and Components when the application owns selection or layout.
- Keep Session creation, `/paymentMethods`, `/payments`, `/payments/details`, and final result verification on the merchant server according to the selected flow.
- Register redirect return handling on both platforms and use Continuous Native Generation rather than Expo Go.
- Re-test both native platforms on wrapper updates because a React Native release can change delegated iOS or Android SDK versions without changing the TypeScript API shape.
- Treat recurring Apple Pay request fields as buyer-facing wallet metadata until separate server-side recurring-payment evidence establishes later-charge behavior.

## Related

- [[changelog-github-adyen-react-native]] - package-qualified release ledger
- [[adyen-react-native-sdk]] - durable wrapper concept
- [[source-github-adyen-ios]] - independently versioned native iOS evidence
- [[source-github-adyen-android]] - independently versioned native Android evidence
- [[adyen]] - company and knowledge-status page

## Raw sources

- 2.15.2: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.2/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.2/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/manifest.json).
- [2.15.1 to 2.15.2](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.1--2.15.2/diff.patch).
- [JS task](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/src/modules/dropin/AdyenDropIn.ts), [native task](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/component/dropin/DropInModule.kt), [result callbacks](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/component/dropin/DropInCallbackHandler.kt), [lifecycle](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/docs/Architecture.md), [Advanced completion](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/util/messaging/base/AdvancedMessengerImpl.kt), [Sessions completion](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/src/main/java/com/adyenreactnativesdk/util/messaging/base/SessionMessengerImpl.kt), [event listeners](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/src/components/utils/startEventListeners.ts), [SwiftPM](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/ios/Package.swift), [CocoaPods](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/adyen-react-native.podspec), [Android pin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-97a0ca4/files/android/dependencies.gradle).

- 2.15.1: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.1/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.1/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/manifest.json).
- [2.15.0 to 2.15.1](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.15.0--2.15.1/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-ec0e6d5-c05f5e11/manifest.json): [android/r8-guard.gradle](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-ec0e6d5-c05f5e11/files/android/r8-guard.gradle) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-0f14ad3debcc01e79d66/attachment.json)).
- [Gradle hook](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/android/build.gradle), [release guidance](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/docs/Compatibility.md), [pin editor](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/setR8Pin.ts), [Expo plugin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/withAdyenAndroid.ts), [Gradle property writer](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/src/plugin/setGradleProperty.ts), [iOS presenter](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/ios/Helpers/UIViewControllerHelper.swift), [embedded actions](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-ec0e6d5/files/ios/Components/Embedded/EmbeddedComponentBusModule.swift).

- 2.15.0: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.15.0/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/manifest.json).
- [2.14.0 to 2.15.0](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.15.0/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-b925612-42eec38f/manifest.json): [react-native.config.js](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-b925612-42eec38f/files/react-native.config.js) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-2ce5984a5158a7d33118/attachment.json)).
- [iOS package](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/Package.swift), [podspec](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/adyen-react-native.podspec), [embedding](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/adyen_spm_embed.rb), [module exports](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/ios/Helpers/AdyenModules.swift), [Expo iOS](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/src/plugin/withAdyenIos.ts), [package](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/package.json), [compatibility](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/docs/Compatibility.md), [returns](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/README.md), [app AGP](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/android/build.gradle), [SDK defaults](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-b925612/files/android/gradle.properties).

- 2.14.1: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.1/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.1/2026-12-27/release-notes.md) and [snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/manifest.json).
- [2.14.0 to 2.14.1](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/comparison.json), [comparison summary](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/comparison.md) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.14.0--2.14.1/diff.patch).
- [Exact-SHA supplement](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-5a2f918-00aabfa3/manifest.json): [android/r8-guard.gradle](../../../../raw/github/adyen/adyen-react-native/supplements/2026-12-27-5a2f918-00aabfa3/files/android/r8-guard.gradle) ([work item attachment](../../../../tracking/github/repos/adyen/adyen-react-native/evidence-attachments/github-278e9bfab0c0a847a518/attachment.json)).
- [Guard application](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/android/build.gradle), [Expo hook](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/withAdyenAndroid.ts), [R8 settings patch](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/setR8Pin.ts), [Gradle property helper](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/src/plugin/setGradleProperty.ts), [Compatibility](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-12-27-5a2f918/files/docs/Compatibility.md).

- 2.14.0 notes revision: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-12-27/release-notes.md) and [unchanged snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/manifest.json).
- [Previous 2.14.0 notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/release-notes.md). No code comparison: same tag and SHA.
- [Library buildscript](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/android/build.gradle).

- 2.13.0 notes revision: [release record](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-12-27/manifest.json), [notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-12-27/release-notes.md) and [unchanged snapshot](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/manifest.json).
- [Previous 2.13.0 notes](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/release-notes.md). No code comparison: same tag and SHA.
- [iOS dependency](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/adyen-react-native.podspec).

- [2.14.0 release manifest](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/manifest.json) and [[raw/github/adyen/adyen-react-native/releases/react-native/2.14.0/2026-11-07/release-notes|release notes]]
- [2.14.0 snapshot manifest](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/manifest.json)
- [2.13.0 to 2.14.0 comparison](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.13.0--2.14.0/comparison.json) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.13.0--2.14.0/diff.patch)
- [Android compatibility guide](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/docs/Compatibility.md), [library buildscript](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/android/build.gradle), [Kotlin/SDK defaults](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/android/gradle.properties) and [tag package metadata](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/package.json)
- [Expo Kotlin classpath helper](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/src/plugin/setKotlinGradlePlugin.ts) and [Groovy-only plugin hook](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/src/plugin/withAdyenAndroid.ts)
- [iOS CardView proxy](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/ios/Views/CardView/CardComponentViewProxy.swift), [native appearance loader](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/ios/Components/AdyenApperance.swift) and [customization guide](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/docs/Customization.md)
- [Native iOS pin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/adyen-react-native.podspec) and [native Android pin](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-11-07-08e15ac/files/android/dependencies.gradle)
- [2.13.0 release manifest](../../../../raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/manifest.json) and [[raw/github/adyen/adyen-react-native/releases/react-native/2.13.0/2026-10-21/release-notes|release notes]]
- [2.13.0 snapshot manifest](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/manifest.json)
- [2.12.0 to 2.13.0 comparison](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.12.0--2.13.0/comparison.json) and [retained diff](../../../../tracking/github/repos/adyen/adyen-react-native/comparisons/react-native/2.12.0--2.13.0/diff.patch)
- [Google Pay public configuration](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/core/configurations/GooglePayConfiguration.ts) and [Android mapping](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/android/src/main/java/com/adyenreactnativesdk/configuration/GooglePayConfigurationParser.kt)
- [Apple Pay public types](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/core/configurations/ApplePayConfiguration.ts) and [wallet event routing](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/components/utils/startEventListeners.ts)
- [CardView layout fix](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/ios/Views/CardView/CardComponentViewProxy.swift) and [view-tree lookup](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/ios/Helpers/UIViewHelper.swift)
- [Version bridge](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/modules/base/configureSDKVersion.ts) and [import-time version setup](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/src/index.ts)
- [Demo backend adapter](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/example/src/api/NetlifyApiClient.ts) and [Session example result handling](../../../../raw/github/adyen/adyen-react-native/snapshots/2026-10-21-68acfa3/files/example/src/components/Checkout/SessionsDropInCheckout.tsx)
- Revised release manifest: `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-10-04/manifest.json`
- Revised release notes: `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-10-04/release-notes.md`
- Snapshot manifest: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/manifest.json`
- Release manifest: `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/manifest.json`
- Release notes: `raw/github/adyen/adyen-react-native/releases/react-native/2.12.0/2026-08-01/release-notes.md`
- README: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/README.md`
- Architecture: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/docs/Architecture.md`
- Compatibility: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/docs/Compatibility.md`
- Configuration: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/docs/Configuration.md`
- Package metadata: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/package.json`
- Public exports and checkout context: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/src/index.ts` and `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/src/components/AdyenCheckout.tsx`
- Native bridges: `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/ios/` and `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/files/android/src/main/`
