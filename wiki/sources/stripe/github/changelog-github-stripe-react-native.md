---
title: "GitHub changelog: stripe/stripe-react-native"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-28
original_format: github-repo
raw_files:
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-11-29-7d0ac62/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-11-29-7d0ac62-e11dc93d/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-11-29-33ef1ee-2570577d/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-29-33ef1ee/manifest.json"
  - "github/stripe/stripe-react-native/supplements/2026-10-29-33ef1ee-3282c040/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-ce9c1bf/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-cc20080/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/manifest.json"
  - "github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/manifest.json"
  - "github-stripe-react-native.md"
tags: [stripe, react-native, mobile, sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `stripe/stripe-react-native`. Cumulative implementation knowledge belongs in [[source-github-stripe-react-native]] and the linked immutable evidence.

## `@stripe/stripe-react-native@0.88.1` - Change Set `ed9d165`

- From `@stripe/stripe-react-native@0.88.0`. Tag `v0.88.1`, SHA `ed9d165c1d08b59d376d0ea921c72e24d9b0d863`, released 2026-12-22 22:08:33 UTC. Approved delta ingest with focused reading.
- **iOS:** retains valid partial default billing addresses in PaymentSheet, Embedded and CustomerSheet; accepts null address fields in Onramp verification. Scrolling an inline Connect component cancels pending touches.
- **Additional code evidence:** the shared iOS handler now forwards `applePay.request` for the existing iOS 16+ request types. Use `merchants[].amount` for MultiMerchant, not the automatic reload threshold. Not listed in the release notes; no new backend vaulting contract.
- **Android:** 3DS Next customization no longer targets Select. Native pins: Android 24.3.0 / iOS 27.2.0.
- Updated the cumulative source, related concepts, Stripe company/index and logs. Preserved earlier releases and supplements. Source inspection only.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-ed9d165/manifest.json` - 0.88.1 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.88.1/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.88.0--0.88.1/comparison.json` - 0.88.0 to 0.88.1 comparison and adjacent diff

## `@stripe/stripe-react-native@0.88.0` - Change Set `d46b115`

- From `@stripe/stripe-react-native@0.87.0`. Tag `v0.88.0`, SHA `d46b1151e030f6d1a45c8625a4fd030b53fdae7b`, released 2026-12-15 22:12:35 UTC. Approved delta ingest with focused reading.
- **New public export:** `ConnectNotificationBanner` for open connected-account tasks; distinguish the older internal banner from this root export. Native pins Android 24.2.0 / iOS 27.1.0.
- **Android migration:** remove app-owned `stripe-connect` registration. SDK return handling is scoped to the app ID. Payout onboarding accepts Financial Connections sessions without a token, while iOS retains its token flow.
- **Presentation:** inset-aware loading and iOS share-sheet fixes. Dashboard-only helpers are not merchant APIs.
- Updated the cumulative source, related concepts, Stripe company/index and logs. Preserved earlier releases and supplements. Source inspection only.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-d46b115/manifest.json` - 0.88.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.88.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.87.0--0.88.0/comparison.json` - 0.87.0 to 0.88.0 comparison and adjacent diff

## `@stripe/stripe-react-native@0.87.0` - Change Set `1d9cc66`

- From `@stripe/stripe-react-native@0.86.0`. Tag `v0.87.0`, SHA `1d9cc66ac024bb33c418bcb779adf499aa0c1f2d`, released 2026-12-09 01:32:20 UTC. Approved delta ingest with focused reading.
- **Onramp:** optional Link passthrough filtering on both platforms, separate Android Google Pay filtering confirmed by the Kotlin supplement. Keep wallet settings independent; use recognized nonempty brand lists. Android 24.1.0 / iOS 27.0.0.
- **Other changes:** example-only Link session exchange, Keychain sign-in and wallet/backend helper changes; iOS Connect inline safe-area sizing. No new PaymentSheet vaulting contract.
- Updated the cumulative source, related concepts, Stripe company/index and logs. Preserved earlier releases and supplements. Source inspection only.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-1d9cc66/manifest.json` - 0.87.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.87.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.86.0--0.87.0/comparison.json` - 0.86.0 to 0.87.0 comparison and adjacent diff
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-68faade022304b3b84ba/attachment.json` - work item attachment
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/manifest.json` - exact-SHA supplemental inventory
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-1d9cc66-6e5e3e2a/files/android/src/onramp/java/com/reactnativestripesdk/OnrampMappers.kt` - supplemental implementation

## `@stripe/stripe-react-native@0.86.0` - Change Set `5b0d41f`

- From `@stripe/stripe-react-native@0.85.1`. Tag `v0.86.0`, SHA `5b0d41f0f443e14f821d5970700fa0065066b93c`, released 2026-12-02 17:18:02 UTC. Approved additive full ingest with focused reading.
- **Build:** RN >=0.87, Expo SDK >=58, Android min 24 / compile >=37. Android 24.0.0 and iOS 27.0.0 move mobile API requests to `2026-09-30.endive`. The supplemental SPM helper enables Identity for Onramp (Xcode 26.4+).
- **Migration:** deferred payment/setup modes require explicit types; payment capture and payment-method filters must agree with the server. Remove AddressSheet's obsolete Google Places key.
- **Checkout:** private-preview Checkout Elements imports return, including express results on iOS and Android. Distinguish Payment Element wallet display from express eligibility and logout from detaching saved methods. Connect restricts external navigation, messages and responses.
- Updated the cumulative source, related concepts, Stripe company/index and logs. Preserved earlier releases and supplements. Source inspection only.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-12-28-5b0d41f/manifest.json` - 0.86.0 source inventory
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.86.0/2026-12-28/manifest.json` - release identity and adjacent `release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.85.1--0.86.0/comparison.json` - 0.85.1 to 0.86.0 comparison and adjacent diff
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-3025e8ca3f885c27dd9d/attachment.json` - work item attachment
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/manifest.json` - exact-SHA supplemental inventory
- `raw/github/stripe/stripe-react-native/supplements/2026-12-28-5b0d41f-bf6f8da0/files/stripe_spm.rb` - supplemental implementation

## `@stripe/stripe-react-native@0.85.1` - Change Set `6e14c2f`

- From `@stripe/stripe-react-native@0.85.0`; exact SHA `6e14c2f6294f4872f2ee9f2eb27bebc500f1ee06`. Published November 10 UTC / November 11 Asia/Shanghai. Approved additive full ingest with focused reading.
- **Migration:** wrapper README and podspec now require iOS 15.0 instead of 13.0. Pins: iOS `26.16.1`, Android `23.26.0`. Keep the new architecture and SPM/dynamic linkage. Expo web stand-ins fix imports, not web payments.
- **Bridge fixes:** deferred payment replies settle on both platforms. Android Embedded Payment Element and CustomerSheet error/reply paths improved; Android Platform Pay no-ops now resolve. Per-view Messaging errors preserve native details. Test lifecycle and concurrent UI behavior on the target devices rather than assuming every route is covered.
- **Internal Checkout:** Android can render a private-preview Express Checkout element, but per-wallet session flags remain placeholders and the retained source does not dispatch the declared JS result callback. iOS remains unsupported and package-root Checkout exports stay absent. Confirmation reply handling survives disposal after native launch; that does not prove payment cancellation.
- **Other findings:** iOS 3DS timeout, Android challenge text-field mapping, platform-scoped card metadata and form fixes. Native iOS card-entry wording and Android bank/CAPTCHA changes are upstream announcements, not wrapper runtime tests.
- Updated related concepts, cumulative source, company/index and logs. Verified 530 snapshot files; 202 current paths were unchanged. All earlier release entries and supplements remain intact. No SDK build, live payment test, commit or push.

Evidence:
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.85.1/2026-11-29/manifest.json` - release identity and adjacent notes
- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-6e14c2f/manifest.json` - current snapshot
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.85.0--0.85.1/comparison.json` - exact comparison and adjacent narrative/patch
- [[source-github-stripe-react-native]] - implementation findings and limits

## `@stripe/stripe-react-native@0.85.0` - Change Set `7d0ac62`

- From `@stripe/stripe-react-native@0.84.0`; exact SHA `7d0ac623544e4722b315e08c31ca50bae67e6b4d`. Published November 3 UTC / November 4 Asia/Shanghai. Approved delta with focused reading and both Android supplements.
- Announced: additional Onramp KYC, conditional transaction/partner terms, Celo, iOS Messaging stale-prop fix and iOS SDK `26.16.0`. Android remains `23.25.1`.
- Verified: Android requires a resumed Activity for the three new Onramp methods; both platforms distinguish KYC submission from verification and cancellation from failure. Celo is a wrapper enum addition, not end-to-end availability evidence.
- Additional retained changes: internal Checkout Elements rename, nonfunctional Express Checkout scaffolding, and deletion of the unexported Connect notification-banner wrapper. Root Checkout imports were not restored. Do not substitute these internal APIs for ordinary PaymentSheet.
- Updated React Native, Crypto Onramp, Checkout and Messaging concepts, cumulative source, Stripe company/index and logs. Earlier release blocks/raw changelog history preserved; no new source count, native build or live payment check.

Evidence:
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.85.0/2026-11-29/manifest.json` - adjacent release notes
- `raw/github/stripe/stripe-react-native/snapshots/2026-11-29-7d0ac62/manifest.json`
- `raw/github/stripe/stripe-react-native/supplements/2026-11-29-33ef1ee-2570577d/manifest.json` - prior Kotlin evidence
- `raw/github/stripe/stripe-react-native/supplements/2026-11-29-7d0ac62-e11dc93d/manifest.json` - current Kotlin evidence
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.84.0--0.85.0/comparison.json` - adjacent narrative and patch
- [[source-github-stripe-react-native]] - exact source references and implementation limits

## `@stripe/stripe-react-native@0.84.0` - Change Set `33ef1ee`

- From 0.83.0; exact SHA `33ef1ee27ad7b7dc6be86e80b9830ab7daa696ed`. Published October 27 UTC/October 28 Asia/Shanghai; notes heading October 27. Approved additive full override with focused reading; all earlier history preserved.
- Breaking: RN >=0.75 required; remove old SPM opt-outs and use dynamic frameworks for native iOS dependencies. The wrapper still requires pod install/react_native_post_install. Expo precompiled-module users need >=58.0.19. New architecture was already mandatory. Native pins: Android 23.25.1 / iOS 26.15.1.
- Additional incompatible preview change: package-root Checkout hook/creator/views and type-barrel exports removed. Internal files remain marked @internal/private preview; not a supported deep-import migration or removal of ordinary PaymentSheet.
- Internal Checkout adds shipping appearance mappings and iOS Apple Pay display=never, which bypasses merchant-ID validation only when hiding Apple Pay. Mandate default comment now says true; wrappers still defer omitted values to native defaults, so no first-runtime-change claim.
- Android PaymentSheet/custom FlowController rebuild when callback kind switches between direct secret, deferred PaymentMethod and ConfirmationToken modes. Connect Android external links respect configured browser presentation for all navigation types; CSV detection adds the S3 export host. Existing broad pathname heuristic remains.
- Exact-SHA SPM helper supplement records dynamic-linkage/package-reference/embed handling, not a claim those mechanisms were all newly added in this release. No changed future collection policy, native build/device/payment test, commit or push.
- Evidence: 252 current/252 prior files, 18 modified/234 unchanged plus one supplement; all 505 sizes/SHA-256/Git blob identities verified. Full assignment 264 paths. Upstream 45=18 retained+27 policy exclusions, helper separately attached; no gaps/unclassified changes. Raw changelog preserves 1,307 older lines plus 12 new lines. Concepts updated first; source_count unchanged.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-33ef1ee/manifest.json`
- `raw/github/stripe/stripe-react-native/supplements/2026-10-29-33ef1ee-3282c040/manifest.json` - adjacent files/stripe_spm.rb
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.84.0/2026-10-29/manifest.json` - adjacent release-notes.md
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.83.0--0.84.0/comparison.json` - adjacent comparison.md/diff.patch
- `tracking/github/repos/stripe/stripe-react-native/evidence-attachments/github-e889941d7b5280b9c509/attachment.json`
- [[source-github-stripe-react-native]] - implementation detail and five located grounding excerpts

## `@stripe/stripe-react-native@0.83.0` - Change Set `0f28895`

- From `@stripe/stripe-react-native@0.82.0`; SHA `0f2889564760efd8f0bff13f2666814053f06dfc`. Published October 21 UTC/October 22 Asia/Shanghai; notes heading October 20. Approved full additive override with focused reading; all older knowledge preserved.
- Native pins: iOS 26.15.0, Android 23.24.0. AddressSheet deprecates Android googlePlacesApiKey, not the prop's existence; native autocomplete implementation remains excluded. Connect safely string-encodes init data and installs a read-only accessor to address the announced quote/backslash/backtick hang, not every injection or WebView scenario.
- Additional preview implementation: opt-in Shipping Address Element with nullable controller/hook handle, native host/configuration guards and presentation-request-only promise. Observe session shipping changes, not promise resolution, for address state. Checkout configuration types move into element-specific namespaces; Checkout billing collection configuration and Apple Pay merchantCountryCode disappear. Ordinary PaymentSheet/Platform Pay settings remain separate.
- Both serializers add sublabel; Android emits updating before icon serialization and selector colors honor explicit root style. Omitted preferredNetworks no longer invokes setters on three Android surfaces. PlatformPayButton's explicit-height guidance and host-localization guidance are documentation changes. iOS credential-conflict messages receive punctuation correction, not new confirmation-token behavior.
- Both capsules verified: 252 current/251 prior files; one added, 26 modified, 225 unchanged; 503 size/SHA-256/Git identities match. Full list 261 paths. All 41 upstream changes classified (27 retained/14 excluded). Changed retained files/affected prior code read; unchanged files/history/generated inventories and duplicated diff mechanically verified under approval. Raw changelog preserves 1295 old lines with 12 new lines. No SDK/device/payment tests.
- Existing React Native/Checkout concepts updated first, then cumulative source/changelog, company, provider index and logs; source_count unchanged. No cross-company comparison, extra collection, commit or push.

Evidence:
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-29-0f28895/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.83.0/2026-10-29/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.83.0/2026-10-29/release-notes.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.82.0--0.83.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-react-native]] - exact implementation paths and five located grounding excerpts

## `@stripe/stripe-react-native@0.82.0` - Change Set `6c2020d` (2026-10-14)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `@stripe/stripe-react-native@0.81.0` | `@stripe/stripe-react-native@0.82.0` | 2026-10-14 (GitHub publication; raw heading 2026-10-13) | `6c2020d4b4c9c2f75c01690df5b084a6c046c585` | Additive full override, approved focused reading |

**Announced:** iOS native `26.14.0`, Android `23.23.0`; Android font-underscore validation, immediate PaymentSheet closure after JavaScript reload/Activity recreation and optional-provisioning R8 fixes.

**Additional implementation:** Checkout private preview adds the controller/hook's nullable Currency Selector and exported measured view, enabled by configuration when Adaptive Pricing is available. SDK ownership, native availability, one-mount iOS and Activity-scoped Android lifecycle apply. The Payment Element view stops accepting/forwarding generic ViewProps/style; Checkout-only Google Pay testEnv and save-opt-in field/type are removed. iOS email updates and Android null shipping clearing now forward natively; Android gains default-phone/font/shapes/embedded-row mapping and theme-aware payment-option icon loading. Application lifecycle callbacks are unregistered on invalidation and before re-registration. Gradle's TapAndPay exclusion is distinct from the excluded proguard file's R8 warning-suppression hunk.

Onramp adds optional countryHint and wallet contact-prefill fields with Samsung contact collection configuration. E.164 phone is registration input; rawPhone is display/correction only, and contacts are not submitted as KYC by the retained iOS input mapper. Android Onramp mapper and the registration demo are hunk-level evidence, not complete retained implementations. The full retained demo prefills reviewable name/address forms.

> [!warning] Contradiction
> The later raw changelog adds the contact-prefill/Samsung note under 0.81.0 retrospectively, while the retained 0.81.0 types/bridges lacked it. This exact comparison observes the addition at 0.81.0 -> 0.82.0. Preserve both records; do not silently rewrite the earlier release. See [[source-github-stripe-react-native]] and [[stripe-crypto-onramp]].

**Migration/boundary:** move view layout/accessibility props to a parent, remove obsolete Checkout-only options and null-check the selector. Older mutation limitations remain valid for their original versions. Preview access and backend authority are unchanged; completion/prefill are not payment/KYC proof. No native build/device/payment execution. Native pins do not include iOS 26.15.0/Android 23.24.0 or prove bindings for their later features.

**Scope/updated:** 251/244 current/prior files; seven added, 30 modified, 214 unchanged; all 495 hashes/sizes/Git blob IDs and exact inventories verified, all retained patch hunks checked. Eighty-one upstream changes classified, no gaps. Full list 260 paths/2,273,704 bytes; approved exception fully reads changed retained source/affected prior code, release notes and cumulative wiki history, mechanically checking unchanged files/history/generated evidence. All 1,281 prior raw changelog lines retained with 14 insertions, including the retrospective note. Four existing concepts updated first; cumulative source/changelog/company/index/logs preserve every earlier release and source count. No supplements, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.82.0/2026-10-21/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.82.0/2026-10-21/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-21-6c2020d/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.81.0--0.82.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-react-native]] - exact source links, five grounding excerpts and version-qualified limits

## `@stripe/stripe-react-native@0.81.0` - Change Set `1b792fb` (2026-10-06)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `@stripe/stripe-react-native@0.80.0` | `@stripe/stripe-react-native@0.81.0` | 2026-10-06 | `1b792fbddad9fe758cdc1c5504133bd7e4ddb656` | Additive full override, approved focused reading |

**Announced:** Financial Connections session IDs; Android PaymentSheet Activity-change fix; CustomerSession crash/loading fix; ConfirmationToken.setupFutureUsage casing/null correction. Native pins advance Android 23.21.0 -> 23.22.0 and iOS 26.12.1 -> 26.13.0. Android 23.23.0 is not included.

**Additional implementation:** Checkout presentation/confirmation stubs are replaced by TypeScript/native bridge calls on both platforms, with host visibility/resume gates and per-controller confirmation guards. Presentation resolves immediately after request, not dismissal/selection. Confirmation returns completed/canceled/failed and paid/unpaid/noPaymentRequired; invocation/lifecycle errors can reject. Android requires a complete native session for completed serialization. Destruction cancels bridge work; no wrapper confirmation timeout or server-payment cancellation guarantee is established. Inline Android view adds layout/event/prop wiring.

CustomerSession requests use internal UUID correlation and error responses; per-sheet registries remove completed entries and cancel retired requests. Public provider return shape remains customerId/clientSecret; SetupIntent-secret callbacks retain old single-slot handling. PaymentSheet cached objects reset on host change during configuration; callbacks use a host-owned single-Promise ViewModel, not proven per-instance isolation/exactly-once delivery. Required Financial Connections string IDs affect typed consumers; Android FutureUsage uses PascalCase and Blank/absent null. Generic Pix next-action mapping remains null/not a direct JS integration recipe.

**Migration/boundary:** confirm private-preview access, observe session selection separately from present(), handle returned and rejected confirmation errors, and fulfill from server state/events rather than completed alone. Reconfigure/test host changes, provider rejection/replacement and overlapping calls. iOS email mutation and Android null shipping clearing remain unsupported. Old stub history remains version-qualified. Native internals, changed unretained examples and tests are not full-file evidence; no SDK build/device/payment tests.

**Scope/updated:** current/prior 244/240 files; four added, 33 modified, 207 unchanged; all 484 hashes/sizes verified, 72 upstream dispositions, no packet gaps/unclassified changes. Effective full reading expands to 253 paths; focused exception covers changed implementation/affected prior code and mechanically verifies unchanged inventories/history. All 1,264 prior upstream changelog lines retained with 17 insertions. React Native/Checkout concepts first; cumulative source/changelog/company/index/logs preserve older knowledge/count. No new collection, commit or push.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.81.0/2026-10-14/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.81.0/2026-10-14/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-14-1b792fb/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.80.0--0.81.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-stripe-react-native]] - exact source paths, five grounding excerpts and remaining implementation limits

## `@stripe/stripe-react-native@0.80.0` - Change Set `ce9c1bf` (2026-09-30)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.79.0` | `0.80.0` | 2026-09-30 | `ce9c1bf03fff8c022b244c2ac62a89c35ae6fab3` | Delta (focused reading) |

**Announced:** Financial Connections pre-collected consent, private preview. Server-issued consent ID plus Unix-second affirmative-acceptance timestamp are forwarded on both platforms. Keep the timestamp on retries; Stripe may still display consent UI. Basic native shape checks and integer conversion are not authorization or freshness guarantees.

**Additional implementation:** Inline Checkout Payment Element replaces the throwing view stub. WeakMap enforces SDK element ownership; React follows measured native height. UIKit permits one mount; Compose uses Activity-scoped presenter, and both detach on controller destruction. Modal presentation/confirmation still throw. Native versions unchanged: Android `23.21.0`, iOS `26.12.1`.

**Migration/boundary:** Confirm preview access, render complete issued text, record real acceptance time and keep secret keys server-side. Demo consent/account/session routes and custom-key handling are patch-only sample evidence, not public server API guidance. No native build, consent authorization or device payment proof. Existing hook/handshake/platform-mutation history remains.

**Updated:** SDK concept, cumulative source/changelog, company/index/logs; older knowledge/count preserved.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.80.0/2026-10-04/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.80.0/2026-10-04/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ce9c1bf/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.79.0--0.80.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.79.0--0.80.0/diff.patch`

## `@stripe/stripe-react-native@0.79.0` - Change Set `6bbf9d5` (2026-09-29)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.78.0` | `0.79.0` | 2026-09-29 | `6bbf9d530b2ca97993ed4d9a4b10cfd3d387730d` | Delta (focused reading) |

**Announced:** Android native SDK `23.21.0`, iOS `26.12.1`; Connect loading indicator respects appearance background/text colors (white/black defaults).

**Implementation additions:** Reactive useCheckout owns creation/reload/disable/unmount and ignores stale generations. Changing getConfiguration does not automatically reload. Server-update handshake filters controller+operation IDs, calls merchant backend callback once upon native request and reports completion/error to native. iOS cancels pending continuations on destruction; Android owning scope is canceled. Wrapper-level backend retry/idempotency/timeout guarantees are not established.

**Limits/migration:** Payment presentation/confirmation and embedded view remain unimplemented. iOS email updates/Android null shipping clearing retain prior limits. Keep new architecture and SPM setup from 0.77/0.78; explicitly reload for configuration changes. Test loading appearance and lifecycle on both platforms. Patch-only SPM guard skips embedding when TARGET_BUILD_DIR is missing. No device/native build/payment proof.

**Updated:** SDK concept, cumulative source/changelog, company/index/logs; older history/count retained.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.79.0/2026-10-04/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.79.0/2026-10-04/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-6bbf9d5/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.78.0--0.79.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.78.0--0.79.0/diff.patch`

## `@stripe/stripe-react-native@0.78.0` - Change Set `fa56337` (2026-09-24)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.77.0` | `0.78.0` | 2026-09-24 | `fa56337f1b9f935c4d80de4a17c312c780a423e1` | Full (focused reading) |

**Changes/impact:** Native iOS dependency resolution defaults to SPM on RN >=0.75, requiring dynamic frameworks. The React Native wrapper remains a pod; `pod install` still applies. RN below 0.75 and CocoaPods fallback are deprecated, not immediately removed. Native pins: Android `23.20.0`, iOS `26.12.0`.

**Migration:** Podfile `use_frameworks! :linkage => :dynamic`; Expo `expo-build-properties` with `ios.useFrameworks: 'dynamic'`. Restore `react_native_post_install` when customized; verify the app embed phase. Temporary opt-out: `$StripeDisableSPM = true` or SDK plugin `disableSPM: true`; README recommends it for Identity SDK coexistence until SPM support. The complete helper is patch-only evidence and includes dynamic-linkage/integrity checks plus embedding/signing.

**Additional code findings:** Imperative Checkout creation/session/mutations are partially bridged. iOS email mutation rejects; Android rejects null shipping-address clearing. Presentation, server-update handshake and confirmation still throw; hook/view remain stubs. Controller-ID event filtering replaces sequence buffering. Session amount details move to items; adjustable quantity adds enabled. Financial Connections adds no-eligible-account/browser-unavailable codes and native enum-value serialization.

**Boundary/updated:** Additive full, older history preserved; React Native concept, source/changelog, company/index/logs updated. No native build, device test, payment or preview-eligibility proof.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.78.0/2026-10-04/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.78.0/2026-10-04/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-fa56337/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.77.0--0.78.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.77.0--0.78.0/diff.patch`

## `@stripe/stripe-react-native@0.77.0` - Change Set `cc20080` (2026-09-17)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.76.0` | `0.77.0` | 2026-09-17 | `cc200808f0aefc9e7c6d328f2b9d428fdeb3a3d1` | Full (focused reading) |

**Changes/impact:** Old architecture is removed; enable TurboModules/Fabric on Android/iOS/Expo before upgrading. Google Pay method/token creation uses Activity Result registration, concurrent-request rejection, and explicit missing-data/cancellation errors. PaymentSheet defers result delivery until an Activity exists. KYC idType gains US/Canada/Colombia/Philippines variants. Native pins become Android `23.19.0`/iOS `26.11.0`.

**Additional implementation findings:** Native Checkout configuration mappers are scaffold-only while public Checkout stubs remain unchanged. Android Session controls billing collection; iOS mapper supports address configuration, not every declared field. Internal Connect auth-challenge props are nonpublic; Financial Connections cancellation, missing-session failure and idempotent cleanup are distinguished.

**Migration/boundary:** Test lifecycle recreation and wallet outcomes on device; configure explicit ID type when needed rather than relying on SSN fallback. Regional access and KYC success are unproven. Android Onramp recreation is backed by notes/hunks, with full implementation still excluded. Existing history/count preserved; no native build/payment test.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.77.0/2026-10-04/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.77.0/2026-10-04/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-cc20080/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.76.0--0.77.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.76.0--0.77.0/diff.patch`

**Updated:** React Native/Onramp concepts, cumulative source/changelog, company/index/logs. Additive full ingest under the approved focused-reading exception.

## `@stripe/stripe-react-native@0.76.0` - Change Set `ee6e868` (2026-09-01)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.75.0` | `0.76.0` | 2026-09-01 | `ee6e868130f9a61f197fa5005157d1e7f82d3052` | Full (user override, focused reading) |

**Important changes:** Authenticated Crypto Onramp wallet deletion by ID. The comparison additionally replaces the internal Checkout/session API with controller-owned private-preview contracts, removes CurrencySelectorElement and Checkout setup/embedded overloads, and adds registry/event-ordering scaffolding. Native pins become Android `23.17.1` and iOS `26.9.0`.

**Impact and migration:** Handle `deleteWalletAddress`'s optional error before clearing local state. Do not integrate the new Checkout exports as functioning APIs: hook operations reject and creation/view rendering throw. Use the separate ordinary Intent-based payment paths. Older 0.75.0 native Checkout bridges already rejected calls; the old currency view was a zero-height placeholder, so this is not loss of a previously proven working flow.

**Evidence boundary:** Notes announce only wallet deletion. The broader Checkout replacement comes from source, not release notes. Android Onramp full implementation is outside the capsule; changed hunks support bounded delegation findings only. No native runtime or payment test. Full ingest is additive and uses the specifically approved focused-reading exception.

**Updated sections:** React Native/Onramp concepts first; source architecture/status/history and corrected Checkout warning; company/index/logs. Older history and source count retained.

**Evidence:**
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.76.0/2026-10-04/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.76.0/2026-10-04/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.75.0--0.76.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.75.0--0.76.0/diff.patch`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/types/Checkout.ts`
- `raw/github/stripe/stripe-react-native/snapshots/2026-10-04-ee6e868/files/src/hooks/useCheckout.ts`

## `@stripe/stripe-react-native@0.75.0` - Change Set `e0a845f` (2026-08-19)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.74.0` | `0.75.0` | 2026-08-19 | `e0a845f40749703480146c9d70721b9007d0516d` | Delta |

**Important changes:** Android Crypto Onramp gains Samsung Pay configuration, availability checking, payment collection, and example wiring. Five error discriminants are added: `InvalidWalletOwnershipSignatureError`, `WalletOwnershipChallengeExpiredError`, `InvalidWalletOwnershipChallengeError`, `WalletNotFoundError`, and `UnsupportedNetworkError`. Native pins advance Android `23.15.0--23.16.0` and iOS `26.6.0--26.7.0`.

**Developer or merchant impact:** Configure `samsungPay.serviceId`, check `isSamsungPaySupported()`, and collect with `collectPaymentMethod('SamsungPay', { samsungPay: { currencyCode, amount, orderNumber } })`. Amount uses minor units; order number must be unique. The app supplies Samsung Pay SDK `2.22.00` because Stripe does not bundle it. Enable the Android Onramp module. The iOS availability bridge returns false. This is Onramp-specific and does not establish ordinary PaymentSheet Samsung Pay support.

**Migration action:** Review exhaustive error and payment-display switches, retain generic error fallbacks, and test readiness, cancellation, token creation, and server/session checkout. The sample's fixed collection and session amounts differ; align real transaction amounts with server pricing. Wallet challenge APIs existed in `0.70.0`; this release adds narrower failure classification.

**Evidence boundary:** The release notes document the two feature groups; native version bumps come from build configuration. Complete Android Onramp implementation/setup files fall outside the retained capsule, although changed hunks are in the comparison. Deep Android runtime questions need full-file evidence. No native device checkout was executed. The GitHub release timestamp is August 19; the upstream changelog heading is August 18.

**Updated sections:** cumulative source/package status/native pins/Onramp/version history; React Native and Crypto Onramp concepts; company; provider index; logs. Existing historical sections remain.

**Evidence:**

- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/manifest.json`
- `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.75.0/2026-09-01/release-notes.md`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/manifest.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.74.0--0.75.0/comparison.json`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.74.0--0.75.0/comparison.md`
- `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.74.0--0.75.0/diff.patch`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/src/types/Onramp.ts`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/src/hooks/useOnramp.tsx`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/ios/OnrampErrors.swift`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/ios/StripeOnrampSdk.mm`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/example/src/screens/Onramp/CryptoOnrampFlow.tsx`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/android/gradle.properties`
- `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-e0a845f/files/stripe-react-native.podspec`

## `@stripe/stripe-react-native@0.74.0` — Change Set `a628bc0` (2026-08-12)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.73.0` | `0.74.0` | 2026-08-12 | `a628bc062f7018946d306e9e41b6ed5d75560cbc` | Delta |

**Important changes:** iOS Apple Pay parameters gain `supportedNetworks`, which restricts the networks offered for one request and overrides defaults plus `additionalEnabledNetworks`. Stripe iOS advances `26.5.0--26.6.0`, and Stripe Android advances `23.14.0--23.15.0`. The retained SHA also adds experimental Connect notification-banner and native external-link handling.

**Developer or merchant impact:** React Native applications can narrow the iOS Apple Pay sheet to selected networks. Invalid raw network strings are dropped by the native mapper. The Connect banner is not exported from the retained package root or `connect/Components` barrel, so it is not a supported public integration surface in this evidence.

**Migration action:** Use Apple-documented `PKPaymentNetwork` raw values, regression-test the rendered Apple Pay sheet, and verify the native wrapper upgrades on both platforms. Do not depend on the experimental Connect banner until Stripe publishes and exports it as a supported API.

**Evidence boundary:** The release note establishes only Apple Pay `supportedNetworks`. Override semantics, invalid-string handling, native dependency pins, and experimental Connect implementation come from the exact retained source comparison. They do not independently establish merchant eligibility, hosted rollout, or every delegated native SDK behavior.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.74.0/2026-09-01/manifest.json`
- Release notes: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.74.0/2026-09-01/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/comparison.json`
- Comparison narrative: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.73.0--0.74.0/diff.patch`
- Apple Pay type contract: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/src/types/PlatformPay.ts`
- Apple Pay native mapping: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/ios/ApplePayUtils.swift`
- Connect banner implementation: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-a628bc0/files/src/connect/NotificationBanner.tsx`

## `@stripe/stripe-react-native@0.73.0` — Change Set `8b1bc13` (2026-08-04)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | `0.72.0` | `0.73.0` | 2026-08-04 | `8b1bc1370bd493baee8e692dbff54c973e311db2` | Delta |

**Important changes:** Stripe iOS advances `26.4.1--26.5.0`, Stripe Android advances `23.13.1--23.14.0`, private-preview Link Controller configuration gains billing-field collection and appearance controls, and Crypto Onramp gains Tempo network typing. The implementation comparison also shows the iOS PaymentSheet and Embedded Payment Element bridges reading deferred-intent `captureMethod` from the nested `mode` object.

**Developer or merchant impact:** Link Controller preview integrations can configure billing collection and UI styling on both platforms. Deferred-intent iOS integrations should keep `captureMethod` inside `intentConfiguration.mode`; the corrected bridge now consumes that nested value. Tempo exposure is an SDK contract, not proof of merchant or regional availability.

**Migration action:** Keep the explicit Link SetupIntent confirmation introduced in `0.72.0`; optionally add billing collection or appearance configuration after confirming preview access. Regression-test Android `23.14.0`, iOS `26.5.0`, and manual/automatic-async deferred capture flows.

**Evidence boundary:** The release note establishes the native SDK upgrades, Link configuration additions, and Tempo support. The nested `captureMethod` correction comes from the exact retained implementation diff and is not stated in the release note. Native dependency bumps do not independently establish every behavior change inside `stripe-ios` or `stripe-android`.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/manifest.json`
- Release notes: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.73.0/2026-09-01/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/manifest.json`
- Comparison manifest: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.72.0--0.73.0/comparison.json`
- Comparison narrative: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.72.0--0.73.0/comparison.md`
- Exact patch: `tracking/github/repos/stripe/stripe-react-native/comparisons/stripe-react-native/0.72.0--0.73.0/diff.patch`
- Link configuration: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/LinkController.ts`
- Link appearance: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/LinkAppearance.ts`
- Onramp network types: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/src/types/Onramp.ts`
- iOS PaymentSheet bridge: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/ios/StripeSdkImpl+PaymentSheet.swift`
- iOS Embedded bridge: `raw/github/stripe/stripe-react-native/snapshots/2026-09-01-8b1bc13/files/ios/StripeSdkImpl+Embedded.swift`

## `@stripe/stripe-react-native@0.72.0` — Change Set `e752a71` (2026-07-27)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@stripe/stripe-react-native` | Legacy retained `0.65.1` context | `0.72.0` | 2026-07-27 | `e752a71aec30a0ed88e605345cff3ad74053b623` | Full |

**Important change:** The exact release updates Stripe iOS SDK `26.3.0--26.4.1`, Stripe Android SDK `23.12.0--23.13.1`, and changes private-preview Link Controller SetupIntent handling. `presentLinkController` now selects the payment method without confirming the SetupIntent; the application explicitly calls `confirmLinkControllerSetupIntent` afterward.

**Developer or merchant impact:** Integrations using the private-preview Link controller must add the explicit confirmation step or their SetupIntent flow will stop after selection. All consumers should regression-test both platforms because the release updates both delegated native SDKs.

**Migration action:** After successful `presentLinkController`, call `confirmLinkControllerSetupIntent(clientSecret)`. Verify preview access, handle errors from selection and confirmation separately, and test against Android SDK `23.13.1` and iOS SDK `26.4.1`.

**Updated source sections:** evidence boundary; architecture; payment surfaces; Link Controller; Connect; onramp; components and hooks; platform requirements; version history; integration guidance; Stripe company; React Native concept; provider index.

**Evidence boundary:** The Link behavior and native SDK upgrades are the only changes attributable specifically to the exact `0.72.0` release note. The broader API and architecture findings describe the complete retained `0.72.0` baseline. No immutable automated comparison exists from the legacy `0.65.1` manual capsule.

**Evidence:**

- Release manifest: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.72.0/2026-07-30/manifest.json`
- Release notes: `raw/github/stripe/stripe-react-native/releases/stripe-react-native/0.72.0/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/manifest.json`
- Package manifest: `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/package.json`
- Public exports: `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/index.tsx`
- Link hook: `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/src/hooks/useLinkController.tsx`
- Cumulative upstream history: `raw/github/stripe/stripe-react-native/snapshots/2026-07-30-e752a71/files/CHANGELOG.md`

## Accumulated `0.66.0--0.71.0` Context

The retained upstream changelog records the main milestones between the legacy and current capsules:

| Release range | Retained milestone |
| --- | --- |
| `0.66.0--0.70.0` | Crypto onramp compliance identifiers, typed errors, wallet-ownership APIs, Arbitrum, and payment-collection changes |
| `0.68.0` | Push-provisioning contract changes and wearable support |
| `0.69.0` | Connect Account Onboarding, Payments, and Payouts embedded components recorded as GA; standalone Link Controller private preview |
| `0.71.0` | Pay by Bank added to direct PaymentIntent and SetupIntent confirmation |

These entries provide release-history context, not a complete automated diff against `0.65.1`.

## Legacy `@stripe/stripe-react-native@0.65.1` Context (2026-05-13 review)

The pre-collector 14-file capsule established PaymentSheet, direct Intent functions, Platform Pay, Financial Connections, Radar, Connect, crypto onramp, card and address components, the app-store purchase boundary, and the Android SDK 36 requirement.

This context remains historically queryable. The `0.72.0` baseline extends the cumulative source page and does not erase the old findings.

**Evidence:**

- Legacy capsule pointer: `raw/github-stripe-react-native.md`
- Legacy retained files: `raw/github-stripe-react-native/`
