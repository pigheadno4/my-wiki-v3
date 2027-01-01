---
title: "Adyen React Native SDK"
type: concept
category: framework
tags: [adyen, react-native, mobile, sdk, drop-in, components, sessions, apple-pay, google-pay, ios, android]
---

## Adyen React Native SDK

`@adyen/react-native` is Adyen's cross-platform wrapper for the native Adyen iOS and Android checkout SDKs. It offers two primary integration choices: Drop-in for a prebuilt payment-method flow and Components for payment-method-specific experiences inside a merchant-owned flow.

## 2.15.2 Android Drop-in after Pay

When Android Drop-in covers the React Native activity, a payment request can reach the backend but its JavaScript response may stall. On RN `0.86+` the `2.15.2` wrapper fixes this Advanced-flow spinner by registering `ADYEN_DROPIN_TASK` in JS and keeping it alive until native cleanup. No merchant task registration or new server endpoint is required. This is distinct from a native 3DS2 crash in a minified build.

Keep the normal `onSubmit` and action/details flow. Mark the current attempt closed before calling `hide()` and ignore late `onComplete` for that closed attempt. A late `PresentToShopper` should not overwrite the recorded result. Do not filter that code globally: a still-active voucher flow may legitimately need it. Check the backend outcome before retrying or fulfilling. See [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]].

The latest ingested release retains iOS `5.27.0` and Android `5.22.0`. For disclaimer and accessibility questions, keep native-only versions and unreleased branch work separate from these tagged wrapper results.

## 2.15.1 Android 3DS2 release checks

This patch brings the Android R8 check to the 2.15 line. It shares the guard logic detailed under [[source-github-adyen-react-native#2.14.1 Android release guard backport (2026-11-30)|the 2.14.1 backport]], while retaining the 2.15.0 iOS migration. Verify AGP `9.4.1+` with Gradle `9.6.0+` or an explicit R8 `9.4.18+` pin. Test native 3DS2 in a minified release; the check uses Gradle task names and cannot prove the runtime outcome.

On Expo, inspect the generated Groovy `settings.gradle` and resolved R8 after prebuild. An existing app pin can override the intended default. Turning off pinning (`r8Version: false`) and skipping validation (`skipR8Check: true`) are separate choices. Neither changes the underlying checkout SDK.

## 2.15.0 iOS migration and checkout returns

The wrapper now declares React Native `>=0.79.0` and optional Expo `>=54`, aligning the package with the earlier Android support guidance. **Changing the dependency manager does not upgrade the native SDKs.** The release still uses iOS `5.27.0` and Android `5.22.0`. Do not assume the newer native disclaimer or accessibility behavior in [[adyen-ios-sdk#iOS 5.28.0 vs Android 5.23.0|iOS 5.28.0 vs Android 5.23.0]] is present.

- Both CocoaPods and direct SwiftPM resolve Adyen iOS as a Swift package. Add `import adyen_react_native`, use `RedirectComponent` and `DropInComponent.Style` without the `Adyen.` prefix and check URL handling on cold as well as warm returns.
- CocoaPods remains supported. Use `inherit! :search_paths` instead of `:complete` for test targets linked to the host. Direct SwiftPM linking is optional for bare RN `0.87.1+`; allow GitHub access for package resolution in CI.
- Expo stays on CocoaPods. Its plugin now requires a Swift AppDelegate; remove the ignored `useFrameworks` option, keep the Apple Pay merchant identifier where needed and regenerate with `npx expo prebuild --clean`.
- Sessions: use `AdyenDropIn.getReturnURL()` on Android for Drop-in, including methods launched through Drop-in. Use the app URL for iOS and for standalone or embedded Components. Advanced: forward `data.returnUrl` from `onSubmit` to the server for `/payments`. This is a routing clarification, not a new endpoint.

The app supplies Android Gradle Plugin (AGP). The 3DS2 release warning applies, but `2.15.0` does not include the separate `2.14.1` backport's R8 check. See [[source-github-adyen-react-native]] for the autolinking configuration and [[changelog-github-adyen-react-native]] for the separate release lines.

## 2.14.1 Android backport

For a project staying on the 2.14 branch, `2.14.1` adds an Android release-task check for the native 3DS2 crash risk. It checks R8 first (minimum `9.4.18`) and uses a limited AGP 9 fallback. A successful debug build is not evidence about a minified release. Test the actual release variant through authentication. Native pins stay iOS `5.27.0` and Android `5.22.0`.

Expo's `r8Version: false` disables automatic pinning, not the check. `skipR8Check: true` suppresses the check, not the underlying issue. An existing manual pin may still be too old. Check the generated Groovy settings and resolved R8. See [[source-github-adyen-react-native]] for the guard's detection limits and [[changelog-github-adyen-react-native]] for branch history.

## `2.14.0` full additive update

`@adyen/react-native@2.14.0`, exact SHA `08e15ac5e38d925780895093844edc7ca4cdb811`, advances the wrapper's native pins to Android `5.22.0` and iOS `5.27.0`. Both native repositories retain independent evidence histories. This 2026-11-07 full additive ingest uses approved focused reading and preserves the `2.13.0` and `2.12.0` sections below. See [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]] for exact files and release evidence.

**Native feature boundary:** the pins above predate both native Drop-in disclaimer updates. The retained wrapper's podspec depends on the final CocoaPods checkout version, `5.27.0`. Do not assume upgrading a standalone iOS app to SPM also upgrades this wrapper. Verify the resolved dependencies and wrapper support before relying on [[adyen-ios-sdk#iOS 5.28.0 vs Android 5.23.0|iOS 5.28.0 vs Android 5.23.0]]. See [[source-github-adyen-react-native]] and [[source-github-adyen-ios]].

For Android, upstream now supports React Native `>=0.79` and Expo SDK `>=54`. Its compatibility guide calls for compile API 36 or newer, target API 36 and consuming-app AGP `>=8.9.1`; use Kotlin `2.3.0` for bare React Native and Expo 55-57, but `2.2.20` for Expo 54's KSP constraint. Preserve newer SDK/build-tool versions: Expo 58+ already compiles against API 37 and must not be lowered to 36. Bare RN 0.79 needs the documented app-level AGP pin. Kotlin plugin classpath configuration must actually reference the configured Kotlin version.

**Native 3DS2 release builds:** the `8.9.1` floor above addresses AndroidX compatibility. For apps using the pinned `adyen-android@5.22.0`, the native notes collected 2026-12-27 separately advise AGP `9.4.1+` or an explicit R8 `9.4.18+` pin in `android/settings.gradle`. Check the app's resolved R8 version and test release builds. This does not change the wrapper's declared pins or establish compatibility for every React Native/Expo combination. See [[source-github-adyen-android]] and [[adyen-android-sdk]]. The revised `2.14.0` wrapper notes now give the same warning. The tag still has no R8 build guard; its Kotlin-extension check solves a different problem. See [[source-github-adyen-react-native]].

> [!warning] Contradiction
> The retained tag's peer ranges remain React Native `>=0.76.0` and optional Expo `>=52`, below the newly documented Android support floors. Its library buildscript also still declares AGP `8.7.3`, below the consuming-app minimum. Do not infer supported Android operation or automatic app migration from those metadata/defaults. Published npm manifest generation, Gradle resolution, AAR metadata and the upstream tested matrix were not independently executed or inspected here. The legacy RN 0.73/0.72 notes remain historical unsupported guidance, not exceptions to the new floors. The cumulative source records the same conflict.

The AGP 9 fix applies `kotlin-android` only when no Kotlin extension exists. The Expo config plugin rewrites a matching unversioned Kotlin classpath in Groovy project Gradle files to use `android.kotlinVersion`; already versioned/parameterized declarations remain unchanged. It is not demonstrated Kotlin DSL coverage or automatic toolchain selection.

On iOS, embedded CardView now consumes the existing native `AdyenAppearance` provider's `formComponent` style, falling back to `FormComponentStyle()`. This is not a new React `style` prop for card-field appearance. CardView's TypeScript layout refactor preserves width and native-reported height, and the Apple Pay edits are formatting-only, not new wallet callbacks or payment capabilities. The wrapper still uses a CocoaPods podspec; the native CocoaPods announcement does not establish wrapper SPM support. No native build, device or payment test was performed.

## Historical delta: `2.13.0`

**Apple Pay after a gift card.** The 2026-12-27 revision of the wrapper notes identifies a fix in the pinned iOS `5.26.0`: Drop-in forwards the partial-payment order when the shopper pays the rest with Apple Pay. Test that the remaining payment references the existing order. This is separate from exporting `ApplePayAuthorizationResult` and does not add order operations to the Netlify example. See [[source-github-adyen-react-native]] and [[source-github-adyen-ios]].

> [!warning] Contradiction
> The wrapper notes still call iOS `5.26.0` the final CocoaPods release. The revised native history places that boundary at `5.27.0` instead. See [[changelog-github-adyen-ios]].

`@adyen/react-native@2.13.0` at `68acfa3ab6976482fd4f9e3a0c075eb649b75d70` advances the native dependencies to Android `5.20.0` and iOS `5.26.0`. It adds Android-only `googlepay.merchantInfo` with optional `merchantName` and Google-issued `merchantId`; neither replaces Adyen's `merchantAccount` or Google Pay registration. Android library defaults move compile/target SDK levels to 36, but the consuming application controls its own build settings.

The package publicly exports `ApplePayAuthorizationResult` (an existing bridge payload, not a new authorization flow), fixes iOS embedded CardView safe-area constraints/layout margins and recursive subview lookup, and automatically sends its JavaScript package version to native analytics. The version bridge does not select native dependency versions.

The example now injects API/configuration providers. Its Netlify client does not implement stored-method removal, balance checks or partial-payment orders, and its direct Session-result mode skips the example's extra lookup; neither demonstrates production payment verification. The direct example still uses an API key on-device and is not a production credential-handling template. The native iOS CocoaPods sunset note does not mean this wrapper has migrated to SPM: its retained README still uses `pod install`, and its podspec still pins Adyen `5.26.0`.

These are additive findings from [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]]. The following `2.12.0` baseline and native-version limitations remain historical evidence; the `2.14.0` section above owns the newer dependency pins and Android support requirements.

## Historical `2.12.0` baseline

| Field | Value |
| --- | --- |
| Package | `@adyen/react-native@2.12.0` |
| Release tag | `2.12.0` |
| Exact commit | `2912c913266b2d1df73882980303b563ea04ab63` |
| React Native peer range | `>=0.76.0` |
| Native iOS dependency | `Adyen@5.25.1` |
| Native Android dependency | `com.adyen.checkout:drop-in:5.19.0` |

The tagged repository's `package.json` contains the release-build placeholder `2.0.0-local.1`; the immutable release record, Git tag, and published package identity establish `2.12.0`. Version claims on this page use the package-qualified release identity.

This is retained repository evidence, not current merchant eligibility guidance. Account configuration, backend responses, shopper context, region, currency, device support, and separately versioned native dependencies determine what can actually be offered.

## Integration and server boundary

The Sessions flow starts from a Session created by the merchant backend. The wrapper creates a native Session context, supplies the returned payment methods to Drop-in or Components, and reports completion through `onComplete`. The merchant server should query the Session result before treating the payment as final.

The advanced flow starts from a merchant-provided `/paymentMethods` response. `onSubmit` sends payment data to the merchant server for `/payments`; `onAdditionalDetails` sends follow-up data for `/payments/details`; returned actions are passed back to the native Component. A client key configures client-side authentication but does not replace server credentials or final server-side result verification.

## Architecture and surfaces

The TypeScript layer exports `AdyenCheckout`, checkout and Component hooks, Drop-in, Apple Pay, Google Pay, instant-payment, action, and client-side-encryption modules. Native iOS and Android bridges translate Component callbacks into React Native events and route actions back to the active native module.

Modal flows follow an optional Session setup, open, native-event, and hide lifecycle. Embedded `CardView` is a Fabric component rendered inline in the React tree. Each embedded view uses its React tag as an event-bus key, which permits multiple card views while keeping callbacks and cleanup scoped to the correct instance.

Configuration covers environment, client key, locale, return URL, amount, country, analytics, Drop-in, cards, Apple Pay, Google Pay, 3DS2, and partial payments. Card options include holder name, address collection and lookup, storage choice, CVC policy, installments, and BIN callbacks. Stored-method removal, balance checks, and partial-payment orders cross merchant or Session callbacks rather than proving that backend state changed.

## Platform requirements

Historical `2.12.0`/`2.13.0` guidance: React Native New Architecture support requires React Native `0.76.0` or later. Older supported setups use the old architecture or disable bridgeless mode; versions below `0.74` have additional compatibility requirements. This does not override the `2.14.0` Android support floors above. Expo Go is not supported. Expo integrations use Continuous Native Generation. Through 2.14.x the plugin can configure both the Apple Pay merchant identifier and iOS framework imports; from 2.15.0 only the former option remains effective on iOS.

iOS integrations register custom URL or universal-link return handling and separately enable Apple Pay. Android integrations register the launcher Activity, a redirect intent filter and return handler, and use a Material Components theme.

## Wallet and delegated-runtime boundary

The wrapper exposes Apple Pay and Google Pay configuration and native buttons. Apple Pay configuration includes contacts, shipping, coupon callbacks, recurring-payment request metadata, and `merchantCapabilities`; `threeDSecure` remains included even when debit or credit capabilities are restricted.

An Apple Pay recurring request describes what the native sheet presents. It is not evidence that this wrapper creates a recurring billing schedule, stores a reusable credential, or performs later merchant-initiated charges. Those server-side capabilities require separate product and API evidence.

The historical `2.12.0` runtime delegates to Adyen iOS `5.25.1` and Adyen Android `5.19.0`. At that baseline's ingest, the independently ingested Android page was `5.20.0`; behavior introduced only in that newer native release must not be attributed to the older wrapper baseline. The `2.13.0` and `2.14.0` pins are recorded separately above. Delegated wallet, 3DS2, and payment-method SDK behavior also needs its own version-qualified evidence.

## `2.12.0` release boundary

Release `2.12.0` adds standalone PayByBank and Apple Pay `merchantCapabilities`. It improves Sessions instant-payment reliability; fixes Android rotation behavior for Google Pay and instant payments, active-payment screen dismissal, and Twint storage-field parity; and fixes an iOS embedded CardView dismissal crash.

The release updates Adyen Android to `5.19.0`, Adyen iOS to `5.25.1`, and the development baseline to React Native `0.85`. UPI Smart Intent and iOS Bizum are described as capabilities arriving through those native SDK updates, so they remain delegated native-release findings rather than independent JavaScript implementations.

## December 27, 2026 guide revisions

> [!warning] Contradiction
> **Cards in React Native Components.** Both the September 15 and December 27 guides say `true` displays the card storage switch, but the example sets `false` and hides it. Adyen strongly recommends explicit permission for future recurring payments. December adds installment guidance. In Sessions, send `installmentOptions` in `/sessions` because the client options are ignored. In Advanced, configure installments on the card component. The guide does not identify a specific wrapper release. [[source-adyen-docs-payment-methods-cards-react-native-component]]

## Related

- [[source-adyen-docs-payment-methods-eps-react-native-component]] — 2026-09-15 EPS-specific React Native Components guide: Sessions unavailable on this page; Advanced redirect/recurring route, with Drop-in prerequisite-link caveat.


- [[source-adyen-docs-payment-methods-bacs-react-native-component]] — 2026-09-16 BACS React Native Component Advanced-only add-on for request fields, mandate-action response and recurring tokens; source qualifies Drop-in link, Direct/voucher conflict and delayed outcome.


- [[source-adyen-docs-payment-methods-sepa-direct-debit-react-native-component]] — 2026-09-15 SEPA React Native Component guide: method-specific Advanced-only route, account fields, capture and shopper-absent recurring tokens; its Sessions limit is scoped to this page.


- [[source-adyen-docs-payment-methods-mobilepay-react-native-component]] — 2026-09-15 method-specific React Native Components guide: MobilePay Sessions unsupported; Advanced redirect flow and payout-token exceptions are in the source. This does not change the wrapper's general Sessions capability.


- [[source-adyen-docs-payment-methods-fpx-online-banking-malaysia-react-native-component]] — FPX Malaysia React Native Components Advanced-only method guide with redirect prerequisite and separate test/live gates (2026-09-15 snapshot); its base-guide label/URL conflict remains in the source.


- [[source-adyen-docs-payment-methods-google-pay-react-native-drop-in]] — 2026-09-15 Google Pay React Native Drop-in add-on for existing setup, optional wallet fields, tokenization routes and TEST/LIVE gates; no SDK version or payment outcome is established, and its environment row repeats the TEST constant for live.


- [[source-adyen-docs-payment-methods-apple-pay-react-native-drop-in]] — 2026-09-15 Apple Pay React Native Drop-in add-on for own-certificate setup, merchant ID/name, amount alignment and recurring sheet metadata; the recurring sample misnames a required field and cannot prove token or payment outcomes.


- [[source-adyen-docs-payment-methods-cards-react-native-drop-in]] — 2026-09-15 React Native Drop-in card guide for existing integration prerequisites, optional card fields, Checkout API v53+ debit/credit split, tokenized recurring examples and test/live card setup; storage-switch prose requires `true` while adjacent sample sets `false`, and the page does not pin native SDK versions or prove payment outcome.


- [[source-adyen-docs-payment-methods-cards-react-native-component]] — 2026-12-27 · Adyen’s React Native Card Component guide covers card setup, stored-card payments and credit card installments in Sessions and Advanced flows.


- [[source-github-adyen-react-native]] - cumulative exact-SHA wrapper evidence
- [[changelog-github-adyen-react-native]] - package-qualified release ledger
- [[adyen-ios-sdk]] - independently versioned native iOS runtime
- [[adyen-android-sdk]] - independently versioned native Android runtime
- [[adyen]] - company and knowledge-status page
