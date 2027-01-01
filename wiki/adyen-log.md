---
title: "Adyen Collection and Ingest Log"
type: log
tags: [adyen, github-repository, operations]
---

> Adyen-specific collection and ingest history. The root [[log]] keeps a concise cross-provider chronology.

## [2026-12-30] ingest | Adyen Node `@adyen/api-library@32.3.0`

- Full additive, focused reading. [Work item github-ab44847a0602f80384d4](tracking/github/repos/adyen/adyen-node-api-library/ingest-packets/github-ab44847a0602f80384d4/packet.md) covers `134f500` to the published `71f66e1` tag only. The notes' `HEAD` link was not used. No unreleased branch ingestion.
- Reviewed the 21 additions and 28 modifications with affected prior code. Verified 538 unchanged files, both snapshot inventories and all 49 patch paths. Retained `32.0.0` through `32.2.0`. No SDK or live payment execution.
- [[source-github-adyen-node-api-library]] and [[changelog-github-adyen-node-api-library]] distinguish session creation from the existing update call, payment-method mappings, OPI/forwarding results, Indian tax utilities and compatibility checks. Compared the SDK types and serializer against December 27 TEST references for Sessions, payments, tax verification/calculation and forwarding. Kept the amount, enum, token handoff and shopper-reference differences visible without inferring live acceptance.
- Updated [[adyen-node-api-library]], [[adyen-online-payments]], [[adyen-tokenization]], [[adyen-webhooks]], [[adyen-terminal-api]], [[adyen]] and [[adyen-index]]. Recounted distinct repository/package releases from work items: 42 before, 43 now (not 33 in the stale aggregate). No new repository source: 16 GitHub, 3,244 website, 3,260 total.

## [2026-12-29] lint | C71–C77 corrections and repeat audit

Rechecked 631 selections and their 1,208 dated files. The [review ledger](../tracking/ingest/adyen/audits/2026-12-29-c71-c77-recheck/report.md) separates the original controls from the revised text. Review covered 23 selected sources and four companion guides on capture splits and CashOut. Thirty more sources received navigation edits only. All 35 historical secondary links now appear in the applicable current sections. The historical raw links and approvals remain on their original versions.

The benchmark repeats 48 questions and scores six new cases separately. The Platforms CashOut comparison surfaced during this pass. Its two changes were held until the timed reads ended. No collection or new campaign was opened.

## [2026-12-28] ingest | Adyen C77 website refresh

Added 54 guides and refreshed 36 existing API Explorer summaries from positions 542–631 of the December 27 shortlist. The 631 selected items comprise 577 revisions and 54 additions. Items 1054 and 1059 remain outside this selection.

- [[adyen-meal-vouchers]], [[adyen-online-authentication]], [[adyen-fsa-hsa]] and [[adyen-managed-risk]] collect the new topic guides.
- [[adyen-terminal-management]], [[adyen-terminal-api]], [[adyen-webhooks]] and [[adyen-3d-secure]] distinguish settings, payment operations, events and authentication stages.
- Each revised source keeps both dated captures. Each new source cites its own current capture. The two Adyen catalogs now cover 3,244 website sources and 16 repository sources.
- [C77 scope](../tracking/ingest/adyen/adyen-campaign-77/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-77/queries.csv) · [Validation](../tracking/ingest/adyen/adyen-campaign-77/validation.json)

## [2026-12-28] correct | Adyen Management API reader instructions

In [[source-adyen-api-explorer-management-latest-get-merchants-merchantid-paymentmethodsettings]], Afterpay uses a real customer support email address that you monitor. In [[source-adyen-api-explorer-management-latest-patch-merchants-merchantid-terminalsettings]], skipping tip confirmation requires your own tipping app on that terminal. The merchant ID identifies the settings scope.

[Independently reviewed answers](../tracking/ingest/adyen/adyen-campaign-77/prior-corrections/queries.csv) supersede the C76 pairs for 2821 and 2857. The dated comparison on 2821 was corrected. The chapter on 2857 was already accurate.

## [2026-12-28] ingest | C76 website refresh

- Updated 29 guides and 71 API Explorer references in positions 442–541 of the December 27 shortlist. The 3,190 website and 16 repository sources keep their original identities. Each refreshed guide preserves its earlier chapter and links both snapshots.
- See [[adyen-payment-terminals]], [[adyen-reporting]] and [[adyen-risk-management]] for operating instructions, settlement reports and dispute evidence. See [[adyen-unified-commerce]] for Pay by Link.
- Follow [[adyen-issuing]], [[adyen-webhooks]] and [[adyen-online-payments]] for transaction rules, execution events and Checkout operations. Check the exact version, method, environment and response in each reference.
- Retained the separate guide 2115 correction in both catalogs.
- Independent reviewers checked all 100 sources and 200 fixed answers. The three preselected topics were the E280 user manual, dispute reason codes and the Checkout payments request. The shortlist has 90 entries left.
- [C76 results](../tracking/ingest/adyen/adyen-campaign-76/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-76/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-76/queries.csv)

## [2026-12-28] correct | Adyen Salesforce Commerce Cloud payment methods

Merchants request payment methods for their whole merchant account or for selected stores when the account has stores. Updated the caption in [[adyen-salesforce-commerce-cloud]]. The guide and its two answers already stated this distinction. [Independent review](../tracking/ingest/adyen/adyen-campaign-76/prior-corrections/installed.json)

## [2026-12-28] ingest | C75 website refresh

- Updated 100 existing guides in positions 342–441 of the December 27 shortlist. The 3,190 website and 16 repository sources keep their original identities. Each refreshed guide preserves its earlier chapter and links both snapshots.
- See [[adyen-platforms]], [[adyen-currencies-and-fx]] and [[adyen-reporting]] for verification, payment setup, refunds and reporting. See [[adyen-partners]] for integration routes.
- Follow [[adyen-terminal-api]], [[adyen-terminal-management]] and [[adyen-mobile-pos]] for in-person payments, terminal releases and mobile integration guidance.
- Independent reviewers checked 100 guides and 200 fixed answers. The three preselected audit topics are onboarding components, firmware releases and transaction status checks. The shortlist has 190 entries left.
- [C75 results](../tracking/ingest/adyen/adyen-campaign-75/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-75/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-75/queries.csv)

## [2026-12-28] correct | Adyen C74 follow-ups

Clarified the gift card cancellation trigger, Google Pay one-click cryptograms and the PAD disclaimer with a merchant button in both Web integrations. Flagged the conflicting Czech CZK payout tables and specified how on-demand payouts try the ordered priorities.

The C74 archive is unchanged. Eight answer texts have superseding versions. [Independent decisions and reviewed corrections](../tracking/ingest/adyen/adyen-campaign-75/prior-corrections/installed.json)

## [2026-12-28] ingest | C74 website refresh

- Updated 100 existing guides in positions 242–341 of the December 27 shortlist. The 3,190 website and 16 repository sources keep their original identities. Each refreshed guide preserves its earlier chapter and links both snapshots.
- See [[adyen-platforms]], [[adyen-automatic-split-configuration]], [[adyen-multi-pay-in]] and [[adyen-payouts]] for account structure, automatic splits, payment allocation and payouts.
- Follow [[adyen-online-payments]], [[adyen-tokenization]] and [[adyen-surcharging]] for payment method variants, recurring charges and in-person surcharge settings.
- Independent reviewers checked 100 guides and 200 fixed answers. The three preselected audit topics are platform structure, API management of split configurations and the transfer statement. The shortlist has 290 entries left.
- [C74 results](../tracking/ingest/adyen/adyen-campaign-74/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-74/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-74/queries.csv)

## [2026-12-28] correct | Adyen C73 follow-ups

Clarified cancellation and refund conditions in the Cash App Afterpay guide and dated correction. Identified the API credential that needs the Alipay+ setup role. Updated the Afterpay answer to cite the manual capture prerequisite directly.

The C73 archive is unchanged. Two answer texts have superseding versions. [Independent decisions and reviewed corrections](../tracking/ingest/adyen/adyen-campaign-74/prior-corrections/installed.json)

## [2026-12-28] ingest | C73 website refresh

- Updated 100 existing guides in positions 142–241 of the December 27 shortlist. The 3,190 website and 16 repository sources keep their original identities. Each refreshed guide preserves its earlier chapter and links both snapshots.
- See [[adyen-platforms]], [[adyen-issuing]] and [[adyen-capital]] for account structure, marketplace payouts, verification and offer requirements.
- Follow [[adyen-online-payments]], [[adyen-3d-secure]], [[adyen-authorization-adjustment]] and [[adyen-tokenization]] for checkout flows, authentication, payment methods and authorization changes.
- Independent reviewers checked 100 guides and 200 fixed answers. The three preselected audits cover the marketplace account structure, Advanced flow and ACH Direct Debit Web Component. The shortlist has 390 entries left after C73.
- [C73 results](../tracking/ingest/adyen/adyen-campaign-73/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-73/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-73/queries.csv)

## [2026-12-28] correct | Adyen C72 follow-ups

The web SDK availability check throws `SCA_UNAVAILABLE` when the browser lacks SCA support. Corrected this attribution in three Business Accounts guides. Distinguished mandatory disclosure presentation from recommended point sizes in the Capital guide.

The September chapters also clarify how the client forwards SDK output, which collateral changes require resubmission and when Irish disclosure wording applies. The archived C72 results remain unchanged. [Reviewed corrections and updated answers](../tracking/ingest/adyen/adyen-campaign-73/prior-corrections/installed.json)

## [2026-12-28] ingest | C72 website refresh

- Updated 100 existing guides in positions 42–141 of the December 27 shortlist. The 3,190 website and 16 repository sources keep their original identities. Each refreshed guide preserves its earlier chapter and links both snapshots.
- Follow [[adyen-account-structure]], [[adyen-customer-area-iam]], [[adyen-sales-day-payout]], [[adyen-business-accounts]], [[adyen-capital]] and [[adyen-issuing]] for the related product and operational guidance.
- Use [[adyen-payment-method-variants]], [[adyen-tokenization]], [[adyen-webhooks]] and [[adyen-online-payments]] to distinguish setup from transaction data, recurring imports, event semantics and provider responses.
- The 100 independent approvals include 200 fixed answers. The preselected audits cover Customer Area payment management, raw acquirer responses and configuring a Capital grant. After C71 and C72, 490 of the 631 first-pass recommendations remain.
- [C72 results](../tracking/ingest/adyen/adyen-campaign-72/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-72/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-72/queries.csv)

## [2026-12-27] ingest | C71 website refresh

- Refreshed 39 guides and two API Explorer references on 41 existing source pages, each with the December 27 capture and the preceding version. Retained 3,190 website sources and 16 repository sources.
- Checked payment timing, wallet testing, account scope and setup details in [[adyen-online-payments]], [[adyen-payment-capture]], [[adyen-tokenization]], [[adyen-ios-sdk]], [[adyen-3d-secure]] and [[adyen-cegid-retail-y2]]. Follow [[adyen-platforms]], [[adyen-pos-shopper-engagement]] and [[adyen-risk-management]] for response fields, terminal input and dispute timing.
- All 41 independent reviews covered two evidence questions each. The three fixed audits covered MB WAY, the Android SEPA Direct Debit Component and the Boost Wallet API-only integration. The other 590 first-pass recommendations remain outside C71.
- [C71 results](../tracking/ingest/adyen/adyen-campaign-71/results.md) · [Exact selection](../tracking/ingest/adyen/adyen-campaign-71/manifest.json) · [Reviewed answers](../tracking/ingest/adyen/adyen-campaign-71/queries.csv)

## [2026-12-27] ingest | Adyen React Native `2.15.2`

- Delta, focused reading: `github-b5607a25afd0e40e475b`, `@adyen/react-native@2.15.1` to `@adyen/react-native@2.15.2` at `97a0ca4781ae8073bb62e8b4d694d4ee866dc590`. Read all four changes and affected prior code, including Advanced and Sessions result routing. Verified 306 unchanged paths. Native versions remain iOS 5.27.0 and Android 5.22.0; develop stays separate.
- Adyen React Native 2.15.2 fixes the Android Advanced Drop-in spinner on RN 0.86+; late completion after hide remains possible. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.15.1`

- Delta, focused reading: `github-0f14ad3debcc01e79d66`, `@adyen/react-native@2.15.0` to `@adyen/react-native@2.15.1` at `ec0e6d5ce2a11bd84de9f212a4ff451f1f4c3453`. Read the 11 added or changed paths and affected prior code with the exact-tag `android/r8-guard.gradle` supplement. Verified 299 unchanged files and retained the native pins. Build validation does not replace a release-mode authentication test.
- Adyen React Native 2.15.1 adds Android R8 validation and Expo pinning to the SwiftPM line, with the same guard logic as the 2.14.1 backport. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.15.0`

- Full additive, focused reading: `github-2ce5984a5158a7d33118`, `@adyen/react-native@2.14.0` to `@adyen/react-native@2.15.0` at `b92561218715af098b845392f07c7147cca4bad0`. Read 62 added or modified files, five removals and affected prior code against 2.14.0, plus the exact-SHA `react-native.config.js` supplement. Verified 246 unchanged paths mechanically. Preserved earlier history and the independent 2.14.1 backport.
- Adyen React Native 2.15.0 moves iOS dependencies to SwiftPM, updates peer floors and clarifies return URLs without advancing native versions. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.14.1`

- Delta, focused reading: `github-278e9bfab0c0a847a518`, `@adyen/react-native@2.14.0` to `@adyen/react-native@2.14.1` at `5a2f918c4994f3e9167561b44ee11daae91e7988`. Seven retained changes, 301 unchanged. Included `android/r8-guard.gradle` from the exact backport SHA.
- Recorded the 2.14 branch R8 guard and the difference between Expo pinning and disabling checks. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.14.0` notes revision

- Delta, focused reading: `github-9b7e88868b789e15b531`, same tag `@adyen/react-native@2.14.0` at `08e15ac5e38d925780895093844edc7ca4cdb811`. Compared both notes and verified the 306 unchanged files. No new guard in this tag.
- Separated the AndroidX minimum from the R8 requirement for native 3DS2 in release builds. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen React Native `2.13.0` notes revision

- Delta, focused reading: `github-2243e8b13f096197dee1`, same tag `@adyen/react-native@2.13.0` at `68acfa3ab6976482fd4f9e3a0c075eb649b75d70`. Compared both notes and verified all 305 unchanged files; the existing iOS pin is `5.26.0`.
- Documented Apple Pay order forwarding after a gift card and corrected the native CocoaPods cutoff. See [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-12-27] ingest | Adyen iOS `5.28.0`

- Full additive ingest `github-ed61bb97a99ff1ccf52a`, `adyen-ios@5.27.0` to `adyen-ios@5.28.0` (`5517b249180d356b0974e09c7a173d7892982ac3`). Focused reading covered 74 new or changed retained files, the removed podspec, affected prior code, release notes, comparison and cumulative history. Verified 620 unchanged files and inventories by hash.
- Added Drop-in and custom-list disclaimers, the China UnionPay Apple Pay fix and SPM/Carthage migration to [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]]. Documented [[adyen-ios-sdk#iOS 5.28.0 vs Android 5.23.0|iOS 5.28.0 vs Android 5.23.0]], including accessibility and the unchanged 3DS2 versions. Updated [[adyen-android-sdk]], [[adyen-3ds2-ios-sdk]], [[adyen-react-native-sdk]], [[adyen-online-payments]], [[adyen]] and [[adyen-index]]. All earlier history and the source count are unchanged.

## [2026-12-27] ingest | Adyen Android `5.23.0`

- Full additive ingest `github-7913ec81d6b2fc506262`, SHA `1e0cd139a868962fa74c2ea6997b8b3461cb3395`. The public JVM signature change warranted full mode. Focused reading covered nine changed Kotlin files, affected prior code and paired API/XML supplements (five per SHA); verified 1,193 unchanged files and inventories mechanically.
- Documented regular Drop-in row and custom-list disclaimers, accessibility, compatibility and the unchanged 3DS2 pin. Updated [[source-github-adyen-android]], [[changelog-github-adyen-android]], [[adyen-android-sdk]], [[adyen-3ds2-android-sdk]], [[adyen-online-payments]], [[adyen]] and [[adyen-index]]. Earlier releases, both notes revisions and source count preserved.

## [2026-12-27] ingest | Adyen Android `5.22.0` notes revision

- Focused delta `github-9019b5c45f3d0d1b0899`, SHA `73df6558fa5868a2c14449ac2e0c6379fc349798`. Compared both notes captures and verified 1,199 unchanged files. Five supplemental files establish the prior public API, method row, styles and accessibility settings.
- Recorded the native 3DS2 release-build warning separately from the original security release and the wrapper build minimum. Updated [[source-github-adyen-android]], [[changelog-github-adyen-android]], [[adyen-android-sdk]], [[adyen-3ds2-android-sdk]], [[adyen-react-native-sdk]], [[adyen]] and [[adyen-index]]. Source count unchanged.

## [2026-12-27] ingest | Adyen Android `5.21.0` notes revision

- Focused delta `github-94daded33f2c7ef78833`, unchanged SHA `405b582a7b2060aceac756eae7b6bd3757e0c084`. Compared both notes captures and verified all 1,199 retained files by hash. No new binary or standalone SDK ingest.
- Added the release-build AGP/R8 warning to [[source-github-adyen-android]], [[changelog-github-adyen-android]], [[adyen-android-sdk]], [[adyen-3ds2-android-sdk]], [[adyen]] and [[adyen-index]]. Preserved the November evidence and source count.

## [2026-12-27] ingest | Adyen Web `6.51.0`

- Delta after completing `6.50.0`, work item `github-afb9d3a0e05c1d628625`, SHA `1bff093b2b61639be8d3a276839d16cae0a79d01`. Approved focused reading: three changed files, 16 supplements and prior context; verified 220 unchanged files and generated inventories mechanically.
- Updated [[adyen-web-disclaimers]], [[adyen-becs-direct-debit]], [[adyen-online-payments]], [[source-github-adyen-web]] and [[changelog-github-adyen-web]]. Recorded fallback rules, Click to Pay, mandate links, wrapping and the release-note/manifest Stylelint discrepancy. Prior releases and source count preserved.

## [2026-12-27] ingest | Adyen Web `6.50.0`

- Full additive from `6.49.0`, work item `github-d0fb0fe98867ea06ed23`, SHA `b564e6a0ad2af9cef92bff70f069467db779e05b`. Approved focused reading: five changed files, 32 supplements and prior context; verified 218 unchanged files and generated inventories mechanically.
- Added [[adyen-becs-direct-debit]], updated [[adyen-online-payments]] and [[adyen-giving]], and recorded payment data, Secured Fields timeout handling, validation and theme changes in [[source-github-adyen-web]] and [[changelog-github-adyen-web]]. Preserved earlier entries including the 6.45.1 warning. Source count unchanged.

## [2026-12-05] ingest | Adyen Web `6.49.0`

- Full additive ingest with approved focused reading, `github-8de73c4b19aad005bc70`, from `6.48.1` to exact SHA `75f5e714266df596f14eb7246954ccca88497d3a`. Included all eight same-SHA supplemental files. Verified the prior/current capsules and retained the 6.45.1 warning.
- Updated [[adyen-online-payments]], [[source-github-adyen-web]], [[changelog-github-adyen-web]], the company page and catalog. Recorded wallet cancellation, Sessions Donation decline, redirect details typing, and Drop-in changes. No new source page, SDK execution, commit, or push.

## [2026-11-30] ingest | Adyen SDK Automation `default-branch@ae7e576`

Approved full additive ingest with focused reading, `github-c2270bda8f0963f2ba96`: shared 32-service catalog, PHP Generator 7.11.0 and webhook generation, reviewer assignment, and PR/release-note tooling. Included six same-SHA supplemental files, verified 28 unchanged retained files by hash, and preserved the August baseline and source count. No CI or generator run. See [[source-github-adyen-sdk-automation]] and [[changelog-github-adyen-sdk-automation]].

## [2026-11-30] ingest | Adyen Release Automation Action `default-branch@3a1c5cb`

Approved focused delta `github-12bc161e51ac9a94ecac`: only dependency ranges and overrides in `package.json` changed; six other retained files verified unchanged. Preserved the `9675ced` baseline and source count. See [[source-github-release-automation-action]] and [[changelog-github-release-automation-action]].

## [2026-11-08] ingest | Adyen Web `6.48.1`

- Approved additive delta with focused reading, `github-63a67800194fcf63cd6f`, SHA `6ccc03f83b064c2171bc836edd9b35444e582823`, only after validated/completed 6.48.0. One-file exact-SHA supplement confirms SF_VERSION 6.4.1; PayPal JS pin 11.2.1. IRIS mobile/UPI/beta-host validation remain release-note-qualified, not full implementation, compliance or hosted-runtime proof.
- Concept-first online-payments update; cumulative source/changelog/company/catalog/logs preserve all prior history and warnings. Both 222-file snapshot identities verified; two changed manifests/220 unchanged files, supplement and prior context covered, generated/duplicated material mechanically checked. Source_count remains 3206; repository-qualified package release count 33. No extra collection, SDK build/upstream/browser/compliance/payment test, commit or push.
- Receipt: `tracking/github/repos/adyen/adyen-web/ingest-review-2026-11-08.md`; details [[source-github-adyen-web]] and [[changelog-github-adyen-web]].

## [2026-11-08] ingest | Adyen Web `6.48.0`

- Approved additive delta with focused reading, `github-7af6b1df429e8b0d75bf`, SHA `a05c1184195fa73ce7dc9e956fa080cb40638209`, including five exact-SHA supplemental files. Optional Session continuation with distinct UIElement/review paths, detached-3DS2 callback protection, bounded Apple Pay completion/abort handling and hosting-error analytics; SF_VERSION 6.4.0 / PayPal JS 11.2.0 pins remain independent runtime boundaries.
- Concept-first updates to online payments, review-page checkout and 3D Secure; source/changelog/company/catalog/logs preserve every earlier release and 6.45.1 warning. All 444 snapshot file identities and five supplements verified; 10 modified/212 unchanged, inventories/duplicated diff mechanically checked. Source_count remains 3206; repository-qualified package release count 32. No SDK install/build, upstream/browser/issuer/payment test, further collection, commit or push. Complete this cycle before claiming 6.48.1.
- Receipt: `tracking/github/repos/adyen/adyen-web/ingest-review-2026-11-08.md`; details [[source-github-adyen-web]] and [[changelog-github-adyen-web]].

## [2026-11-07] ingest | Adyen React Native `2.14.0`

- Approved full additive ingest with focused reading, `github-01b194e7c644e7ff1f60`, SHA `08e15ac5e38d925780895093844edc7ca4cdb811`; explicit full override for new supported Android/toolchain baselines. Native pins Android 5.22.0 / iOS 5.27.0; bounded AGP9/Expo classpath fixes and native iOS embedded CardView appearance propagation.
- Preserved all 2.12.0/2.13.0 history. Android peer-range/AGP-literal mismatch, Expo 54 Kotlin exception, Expo 58 compile-37 preservation and wrapper-vs-native distribution/runtime boundaries recorded. All 13 changed/new retained files and available prior versions read; all 611 file identities verified, 293 unchanged checked mechanically. Concept first, then cumulative source/changelog/company/catalog/logs; source_count unchanged at 3206.
- No SDK install/build, upstream/device/payment tests, additional collection, commit or push. Receipt: `tracking/github/repos/adyen/adyen-react-native/ingest-review-2.14.0-2026-11-07.md`. Details [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]] and [[adyen-react-native-sdk]].

## [2026-11-07] ingest | Adyen iOS `5.27.0`

- Approved full additive ingest with focused reading, `github-2e39da6002199c52091d`, exact SHA `15167f660094853d204dc6cd25a068eddf1bc2b2`, serially after the completed `5.26.0` notes delta. VoiceOver controls/format/headers, guarded submit activation, scanner constraints and version-qualified CocoaPods announcement; SPI/payment/device/compliance boundaries retained.
- All 13 modified retained files read; 676 unchanged verified mechanically, all prior history preserved. Concept-first source/changelog/company/catalog/log update, no source-count change. Receipt: `tracking/github/repos/adyen/adyen-ios/ingest-review-2026-11-07.md`. No Xcode/install/device/payment execution, commit or push.

## [2026-11-07] ingest | Adyen iOS `5.26.0` notes revision

- Approved notes-only delta `github-03f5682f5c6d30579f8c` at unchanged SHA `da347498d07b843e5af3f9eb871376514ffdf38c`: removes the original CocoaPods cutoff notice, preserves all implementation highlights and 689 retained files. Both dated captures and earlier wiki history retained; contradiction qualified in source/concept and company.
- Concept-first source/changelog/company/catalog/log update; no source-count change. Receipt: `tracking/github/repos/adyen/adyen-ios/ingest-review-2026-11-07.md`. No runtime/install/device/payment execution, commit or push. Complete this delta before claiming `5.27.0`.

## [2026-11-07] ingest | Adyen Android `5.22.0`

- Approved full additive ingest with focused reading, exact SHA `73df6558fa5868a2c14449ac2e0c6379fc349798`, serially after completed `5.21.0`; all prior history preserved. Upstream eMudhra security claim attributed to release notes, OkHttp/logging `4.12.1` confirmed; URL image saving uses shared cached loader and recycling is scoped to the view-created bitmap path.
- Concept updated first, followed by source/changelog/company/catalog/logs; no source-count change. Dependency blocklist internals, universal TLS/cancellation safety and device rejection not claimed. Receipt: `tracking/github/repos/adyen/adyen-android/ingest-review-2026-11-07.md`. No upstream execution, commit or push.

## [2026-11-07] ingest | Adyen Android `5.21.0`

- Approved full additive ingest with focused reading, exact SHA `405b582a7b2060aceac756eae7b6bd3757e0c084`, preserving all `5.20.0` history. Card storage-switch restoration, native-redirect error handling, 3DS2/dependency updates and convention-build migration; five exact-SHA supplemental files distinguish Android Java target 11 from tooling target 17.
- Concept updated before source/changelog; company/catalog/logs updated without adding source pages or modifying source_count. Snapshot/attachment identities checked; no upstream Gradle/Android/device/security/payment execution. Receipt: `tracking/github/repos/adyen/adyen-android/ingest-review-2026-11-07.md`. No commit/push.

## [2026-11-07] ingest | Adyen API Explorer C69

- All 47 exact-manifest complete-body API Explorer sources independently approved and promoted: 47 pages across ten API families references. First full-review approvals 43/47; 4 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 10 concepts touched (0 new). Captured family/version/environment and family-specific merchant/device/terminal/app-installation/theme/transfer/transaction/dispute/grant/report identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 3206 = 2547 General Docs + 643 API Explorer + 16 GitHub. All 47 raw hashes unchanged; 94 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, no captured-catalog URL lacks raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-69/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-07] ingest | Adyen API Explorer C68

- All 50 exact-manifest complete-body API Explorer sources independently approved and promoted: Management50 references. First full-review approvals 45/50; 5 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 5 concepts touched (0 new). Captured family/version/environment and company/merchant/store/terminal/app/certificate/split-configuration/rule/logic/campaign/theme identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 3159 = 2547 General Docs + 596 API Explorer + 16 GitHub. All 50 raw hashes unchanged; 100 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, while47 captured-catalog URLs still lack raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-68/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-06] ingest | Adyen API Explorer C67

- All 50 exact-manifest complete-body API Explorer sources independently approved and promoted: Management50 references. First full-review approvals 45/50; 5 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 6 concepts touched (0 new). Captured family/version/environment and company/merchant/credential/webhook/payment-method/terminal/order/settings identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 3109 = 2547 General Docs + 546 API Explorer + 16 GitHub. All 50 raw hashes unchanged; 100 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, while97 captured-catalog URLs still lack raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-67/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-03] ingest | Adyen API Explorer C66

- All 50 exact-manifest complete-body API Explorer sources independently approved and promoted: Legal Entity8 and Management42 references. First full-review approvals 45/50; 5 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 5 concepts touched (0 new). Captured family/version/environment and platform/account-holder/balance-account/payment-instrument/transaction-rule identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 3059 = 2547 General Docs + 496 API Explorer + 16 GitHub. All 50 raw hashes unchanged; 100 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, while147 captured-catalog URLs still lack raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-66/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-03] ingest | Adyen API Explorer C65

- All 50 exact-manifest complete-body API Explorer sources independently approved and promoted: Balance Platform29 and Legal Entity21 references. First full-review approvals 43/50; 7 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 4 concepts touched (0 new). Captured family/version/environment and platform/account-holder/balance-account/payment-instrument/transaction-rule identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 3009 = 2547 General Docs + 446 API Explorer + 16 GitHub. All 50 raw hashes unchanged; 100 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, while197 captured-catalog URLs still lack raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-65/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-02] ingest | Adyen API Explorer C64

- All 50 exact-manifest complete-body API Explorer sources independently approved and promoted: Checkout tax verification/calculation2 and Balance Platform48 resource operations. First full-review approvals 33/50; 17 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 4 concepts touched (0 new). Captured family/version/environment and platform/account-holder/balance-account/payment-instrument/transaction-rule identities retained; creation, verification, activation, request acceptance and financial finality remain distinct. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 2959 = 2547 General Docs + 396 API Explorer + 16 GitHub. All 50 raw hashes unchanged; 100 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining27 local raw pages are excluded title-only stubs, while247 captured-catalog URLs still lack raw. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-64/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-02] ingest | Adyen API Explorer C63

- All 10 exact-manifest complete-body API Explorer sources independently approved and promoted: GET/PATCH payment links, amount update/cancel/capture/refund/reversal, GET/PATCH payment sessions and stored-payment-method deletion. First full-review approvals 8/10; 2 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 6 concepts touched (0 new). Captured Checkout v72 TEST version/environment and link/payment/session/token/modification identities retained; request acceptance, asynchronous outcome, authorization and settlement remain separate. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 2909 = 2547 General Docs + 346 API Explorer + 16 GitHub. All 10 raw hashes unchanged; 20 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining 27 raw pages are excluded title-only stubs. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-63/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-11-02] ingest | Adyen API Explorer C62

- All 36 exact-manifest complete-body API Explorer sources independently approved and promoted: Terminal API 19, Hop 3, BalanceControl 2, BalanceControlv1 2, Document-Collector 2, cloud-device-api 1, payments-app 1, possdk 2, sessionauthentication 2 and softpos-configuration-api 2. First full-review approvals 28/36; 8 targeted correction reviews. Full raw reads, 3–5 located quotes and coordinator-only approved concept-before-source promotion.
- 7 concepts touched (0 new). Captured API/protocol/version/environment and terminal/device/session/transaction identities retained; HTTP acceptance, command result, authorization and settlement remain separate. Snapshot/schema conflicts retain scoped warnings. No provider/account/security/device/payment operations or collection.
- Source_count 2899 = 2547 General Docs + 336 API Explorer + 16 GitHub. All 36 raw hashes unchanged; 72 actual fixed query answers independently checked and three coordinator full-read exemplars pass. All complete-body pages in the local API Explorer corpus now referenced; remaining 27 raw pages are excluded title-only stubs. No upstream completeness claim.
- Close evidence: `tracking/ingest/adyen/adyen-campaign-62/close-validation.md`. No commit/push; unrelated work preserved.

## [2026-10-31] ingest | Adyen API Explorer C61

- All 50 exact-manifest API Explorer sources independently approved and promoted: Classic Notification 9, Tokenization webhooks 5, managed-risk webhooks 9, payment webhooks 7, ACS webhooks 3, Capital 5, A2A issuer 7, transfers-api 3 and open-banking 2. First full-review approvals 46/50; 3 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 7 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, separate resource and credential identities, required versus conditional fields, creation versus verification, and acknowledgement versus final financial outcome. Page-level contradictions remain scoped. The 27 title-only stubs remain excluded; no collection or inferred schemas. Source conflicts and linked-guide qualifications remain explicit; incoming event contracts are distinct from merchant API operations. No delivery/finality guarantees are inferred.
- Source_count 2863 = 2547 General Docs + 300 API Explorer + 16 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-61/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-31] ingest | Adyen API Explorer C60

- All 50 exact-manifest API Explorer sources independently approved and promoted: Standard Webhooks 35, Management Notifications 9, Forward API 2, relayed authorisation 2 and onboarding-on-invite 2. First full-review approvals 40/50; 10 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 14 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, separate resource and credential identities, required versus conditional fields, creation versus verification, and acknowledgement versus final financial outcome. Page-level contradictions remain scoped. The 27 title-only stubs remain excluded; no collection or inferred schemas. Source conflicts and linked-guide qualifications remain explicit; incoming event contracts are distinct from merchant API operations. No delivery/finality guarantees are inferred.
- Source_count 2813 = 2547 General Docs + 250 API Explorer + 16 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-60/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-31] ingest | Adyen API Explorer C59

- All 50 exact-manifest API Explorer sources independently approved and promoted: Configuration 30, Transfer 3, Balance 3, Transaction 2, Report 2, Dispute 3, Capital 5 and Negative Balance Compensation Warning 2. First full-review approvals 39/50; 11 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 7 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, separate resource and credential identities, required versus conditional fields, creation versus verification, and acknowledgement versus final financial outcome. Page-level contradictions remain scoped. The 27 title-only stubs remain excluded; no collection or inferred schemas. Source conflicts and linked-guide qualifications remain explicit; incoming event contracts are distinct from merchant API operations. No delivery/finality guarantees are inferred.
- Source_count 2763 = 2547 General Docs + 200 API Explorer + 16 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-59/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-31] ingest | Adyen API Explorer C58

- All 50 exact-manifest API Explorer sources independently approved and promoted: Account 21, Fund 9, Payout 7, Notification Configuration 7 and deprecated POS Terminal Management 6. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 4 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, separate resource and credential identities, required versus conditional fields, creation versus verification, and acknowledgement versus final financial outcome. Page-level contradictions remain scoped. The 27 title-only stubs remain excluded; no collection or inferred schemas. Source conflicts and linked-guide qualifications remain explicit; a reviewed reciprocal HMAC key-length warning is retained. Classic versus newer integration and deprecated POS versus Management API contracts are distinct.
- Source_count 2713 = 2547 General Docs + 150 API Explorer + 16 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-58/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-31] ingest | Adyen API Explorer C57

- All 50 exact-manifest API Explorer sources independently approved and promoted: Balance Platform 21, Transfers 9, Legal Entity 6, Management 12 and Foreign Exchange 2. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 9 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, separate resource and credential identities, required versus conditional fields, creation versus verification, and acknowledgement versus final financial outcome. Page-level contradictions remain scoped. The 27 title-only stubs remain excluded; no collection or inferred schemas. Reciprocal counterpart warnings preserve card-reveal and transfer-approval role-label conflicts, plus terminal-action requiredness/timing scopes.
- Source_count 2663 = 2547 General Docs + 100 API Explorer + 16 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-57/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | AdyenPOS TEST repository `3.22.0`

- Approved initial full ingest of `github-94b1577d10e409c59120`, repository `adyen/adyen-pos-mobile-ios-test`, SHA `5e2234351d6164f11911d09efed4630fe82e0050`. All 30 assigned paths and both packet files read completely: 27 retained files, seven sample Swift files, 51,055 bytes; no reading exception or prior collected baseline.
- Existing Mobile POS concept updated first with reciprocal setupToken-comment/implementation warning. Added independent cumulative source/changelog, company counts and provider catalog. TEST-only binary identity, shared transaction/presentation flow, warm-up/result limits, differing SwiftUI permissions/deployment settings, dependency resolution, stale documentation links and release-specific NYC1 PIN expiry recorded. No new concept or cross-company comparison.
- Source_count 2613 = 2597 website + 16 GitHub summaries. Repository-qualified ingested releases 27; main and TEST AdyenPOS releases counted independently rather than collapsed by package/version. C56 and main-distribution history preserved, unrelated work untouched.
- Validation: five typed pages and 74 targeted tests pass; all 27 raw size/SHA-256/Git-blob checks, raw links, unique catalog rows and unchanged main source/changelog verified. Full registry suite retains three unrelated failures; collection validator retains the same 13 unrelated errors, none for this repository. Work item ingested; zero pending work items, 68 repositories ingested.
- No binary/dependency download, build, credentials, provisioning, provider/device/payment execution, commit or push. [[source-github-adyen-pos-mobile-ios-test]] [[changelog-github-adyen-pos-mobile-ios-test]] [[adyen-mobile-pos]]

## [2026-10-30] ingest | Adyen API Explorer C56

- All 50 exact-manifest API Explorer sources independently approved and promoted: Checkout 20, Payment 14, Recurring 7, Disputes 6 and BinLookup 3. First full-review approvals 46/50; 4 targeted correction reviews. Full pinned raw reads, 3–5 located quotes, independent first reviews and coordinator-only concept-before-source promotion.
- 11 concepts touched (0 new). September 2026 snapshots retain captured API version/environment, Classic versus Checkout, separate object identities, required versus conditional fields, and acknowledgement versus final outcome. Page-level contradictions remain scoped. The 27 title-only stubs and ten Checkout navigation paths without page-level raw remain excluded; no collection or inferred schemas.
- Source_count 2612 = 2547 General Docs + 50 API Explorer + 15 GitHub. All 50 hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Validation: `tracking/ingest/adyen/adyen-campaign-56/close-validation.md`.
- Historical-snapshot ingestion only. No provider/account/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | AdyenPOS `3.22.0`

- Approved initial full ingest of `github-acde5488bc61b0847b55`, exact SHA `689bdbdd7197545fbf15160ea64461a53b02b432`. All 30 assigned paths read in full, plus both packet files: 27 retained files, seven Swift files, 50,860 bytes; no reading exception. Raw hashes and identity verified; no prior release comparison exists.
- Existing Mobile POS concept updated first, with reciprocal setupToken-comment/implementation warning. Added independent cumulative source/changelog, company and provider catalog; no new concept or cross-company comparison. Records TEST/LIVE distribution, shared UI flows, dependency pin, warm-up/result limitations, target-versus-project deployment settings, entitlement-file limit, documentation-version mismatch and release-specific expiry.
- Source_count 2562 = 2547 website + 15 GitHub summaries; changelog is the same repository's history, not an extra company source. Unique ingested package count reconciled to 26 (25 prior + AdyenPOS). Existing C55 and all older histories retained; unrelated staged/worktree changes untouched.
- No Xcode/SDK build, binary or dependency download, credentials, provider/device/payment execution, commit or push. [[source-github-adyen-pos-mobile-ios]] [[changelog-github-adyen-pos-mobile-ios]] [[adyen-mobile-pos]]

## [2026-10-30] ingest | Adyen website C55

- All 4 exact-manifest firmware, Sessions, online release and Advanced flow General Docs sources independently approved and promoted. First full-review approvals 2/4; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Platform/product/version and historical chronology, server/client/action identity and authorization versus capture remain distinct. Material source conflicts, LTS/expiry scopes and mobile/Web snippet qualifications remain explicit. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2561 = 2547 website + 14 GitHub summaries. All 4 raw hashes unchanged; 8 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-55/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | Adyen website C54

- All 3 exact-manifest plugin release notes, native 3DS2 and dispute reason codes General Docs sources independently approved and promoted. First full-review approvals 1/3; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 0 new concept(s). Plugin/product/version and historical chronology, channel/API/SDK and authentication versus payment outcomes, and scheme/event/region/date-specific dispute deadlines and evidence conditions remain distinct. Material source conflicts and Klarna phase qualifications remain explicit. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2557 = 2543 website + 14 GitHub summaries. All 3 raw hashes unchanged; 6 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-54/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | Adyen website C53

- All 3 exact-manifest NFC tags, Issuing KYC and raw acquirer responses General Docs sources independently approved and promoted. First full-review approvals 2/3; 1 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Terminal/tag/operation and software eligibility, country/entity KYC cells, and raw versus normalized/HTTP/journal/payment outcomes remain distinct. Source conflicts and provider-specific retry conditions remain qualified. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2554 = 2540 website + 14 GitHub summaries. All 3 raw hashes unchanged; 6 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-53/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | Adyen website C52

- All 3 exact-manifest Pay by Link API, split-management API and Checkout migration General Docs sources independently approved and promoted. First full-review approvals 3/3; 0 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2551 = 2537 website + 14 GitHub summaries. All 3 raw hashes unchanged; 6 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-52/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | Adyen website C51

- All 34 exact-manifest Pix, gift cards and PayTo chooser General Docs sources independently approved and promoted. First full-review approvals 26/34; 8 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2548 = 2534 website + 14 GitHub summaries. All 34 raw hashes unchanged; 68 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-51/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-30] ingest | Adyen website C50

- All 50 exact-manifest Online banking Poland, Finland Online banking, Online banking Czech Republic and selected PayTo General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2514 = 2500 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-50/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | Adyen website C49

- All 50 exact-manifest Online banking Slovakia, Boleto Bancario, Cash App Pay, OXXO and econtext Konbini General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2464 = 2450 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-49/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | Adyen website C48

- All 50 exact-manifest Paysafecard, Multibanco, MB WAY and Pay by Bank Europe General Docs sources independently approved and promoted. First full-review approvals 47/50; 3 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2414 = 2400 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-48/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | PHP API Library `30.1.0`

- Approved additive full `github-72873498ac9c3065c6c5`, SHA `7eda6b3956a61d41a1fb87ab6d4ef30c7d6712cb`, from 30.0.2; focused reading fully covers six changed retained files (including both generated models), affected prior comparison context, Config/Region dependencies and cumulative source/changelog. Unchanged source/generated inventories mechanically verified. Both 447-file capsules pass all 894 size/SHA-256/Git blob checks; six modified/441 unchanged, 45 upstream dispositions (six retained/39 exclusions), no gaps. Effective full assignment456 paths/7,513,409 bytes.
- Records classic Payments transactionLinkId and conditional Mastercard MIT documentation without validation/Checkout-parity claims; region setter/deprecated helper with excluded PosPayment routing and inherited comment/throw discrepancy. FX/Payments App/webhook changes remain announcement-level, CodeSniffer security update development-only. PHP floor/runtime, Checkout models/services and stale support table unchanged. PHP concept first, then source/changelog/company/catalog/logs; all 30.0.2 history/raw links/source_count preserved, no new source/concept/comparison. No extra collection, PHP/Composer/Terminal/payment execution, commit or push. Details [[source-github-adyen-php-api-library]] and [[changelog-github-adyen-php-api-library]].

## [2026-10-29] ingest | Adyen website C47

- All 50 exact-manifest PayPo, Walley, Titres-Restaurant, ANCV, IRIS and Online banking India General Docs sources independently approved and promoted. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2364 = 2350 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-47/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | Adyen website C46

- All 50 exact-manifest Cash App Afterpay, Zip, Atome, Riverty and Ratepay General Docs sources independently approved and promoted. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2314 = 2300 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-46/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | Adyen website C45

- All 50 exact-manifest Afterpay, Clearpay, Alma and Oney General Docs sources independently approved and promoted. First full-review approvals 38/50; 12 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2264 = 2250 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-45/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-29] ingest | Adyen website C44

- All 50 exact-manifest Klarna, Klarna Debit Risk, PayBright and Scalapay General Docs sources independently approved and promoted. First full-review approvals 33/50; 18 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2214 = 2200 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-44/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-27] ingest | Adyen website C43

- All 50 exact-manifest Bancontact, EPS and Affirm General Docs sources independently approved and promoted. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2164 = 2150 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-43/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-27] ingest | Adyen website C42

- All 50 exact-manifest ACH Direct Debit, BACS, SEPA Direct Debit, PAD, bank transfer and Revolut Pay General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 7 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2114 = 2100 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-42/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-27] ingest | Adyen website C41

- All 50 exact-manifest Trustly, TWINT, BLIK and Pay by Bank US General Docs sources independently approved and promoted. First full-review approvals 46/50; 4 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2064 = 2050 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-41/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-27] ingest | Adyen website C40

- All 50 exact-manifest iDEAL, GoPay, DuitNow and PromptPay General Docs sources independently approved and promoted. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 4 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 2014 = 2000 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-40/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-26] ingest | Adyen website C39

- All 50 exact-manifest MobilePay, Vipps, Swish and Bizum General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1964 = 1950 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-39/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-25] ingest | Adyen website C38

- All 50 exact-manifest FPX Malaysia, online banking Thailand, Alipay+ and PayMe General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 4 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1914 = 1900 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-38/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-25] ingest | Adyen website C37

- All 50 exact-manifest Rakuten Pay, PAYCO, South Korea bank transfer/KCP and Napas Card General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1864 = 1850 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-37/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-25] ingest | Adyen website C36

- All 50 exact-manifest GrabPay, Touch n Go, Boost and PayNow General Docs sources independently approved and promoted. First full-review approvals 47/50; 3 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1814 = 1800 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-36/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-25] ingest | Adyen website C35

- All 50 exact-manifest DANA, MoMo, GCash and DOKU General Docs sources independently approved and promoted. First full-review approvals 49/50; 1 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1764 = 1750 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-35/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-24] ingest | Adyen website C34

- All 50 exact-manifest WeChat Pay, UPI including AutoPay and KakaoPay General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1714 = 1700 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-34/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-24] ingest | Adyen website C33

- All 50 exact-manifest Alipay, AlipayHK, PayPay and NaverPay General Docs sources independently approved and promoted. First full-review approvals 49/50; 1 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 0 new concept(s). Client/server and integration architecture, country/currency/entity and API/environment/version scope, redirect and app-switch handling, TEST versus LIVE prerequisites and request versus final payment/refund state remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1664 = 1650 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-33/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-24] ingest | Adyen website C32

- All 50 exact-manifest Apple Pay, Google Pay, PayPal, Samsung Pay, India-wallet and express-checkout General Docs sources independently approved and promoted. First full-review approvals 44/50; 6 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 0 new concept(s). Client/server and integration architecture, PCI assessment and encryption, consent/token lifecycles, API/environment/version and region scope, certificate roles/renewal, and authentication versus authorization/capture/settlement remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1614 = 1600 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-32/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-24] ingest | Adyen website C31

- All 50 exact-manifest VX820 non-Duet, payment-method catalog/setup, cards and Apple Pay foundation General Docs sources independently approved and promoted. First full-review approvals 42/50; 8 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 0 new concept(s). Client/server and integration architecture, PCI assessment and encryption, consent/token lifecycles, API/environment/version and region scope, certificate roles/renewal, and authentication versus authorization/capture/settlement remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1564 = 1550 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-31/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-24] ingest | Adyen website C30

- All 50 exact-manifest historical VX675/VX680/VX690/VX820 Duet manuals and plugin/release directory General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1514 = 1500 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-30/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-23] ingest | Adyen website C29

- All 50 exact-manifest general/setup and historical deprecated-terminal General Docs sources independently approved and promoted. First full-review approvals 47/50; 4 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 8 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Website guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1464 = 1450 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-29/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-21] ingest | Adyen website C28

- All 50 exact-manifest Payout Service third-party disbursement/funding/reporting, Standard integration and legacy Classic 3DS1 references General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 8 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1414 = 1400 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-28/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-21] ingest | Adyen React Native `2.13.0`

- Approved additive delta from `@adyen/react-native@2.12.0` to `2.13.0`, exact SHA `68acfa3ab6976482fd4f9e3a0c075eb649b75d70`; approved focused reading, generated manifests/diff checked mechanically. All 606 current/prior file hashes/sizes/Git blob IDs verified; six added, 43 modified, two deleted, 256 unchanged.
- Android Google Pay merchant info, Apple Pay result-type public export, iOS CardView safe-area/recursive lookup fixes, API 36 library defaults and native Android/iOS `5.20.0`/`5.26.0` pins. JavaScript version bridge is analytics metadata, not a dependency selector. Demo Netlify missing operations/direct Session-result path and on-device direct API credentials remain explicitly non-production evidence; native CocoaPods notice does not prove wrapper SPM migration.
- Concept updated before cumulative source/changelog; complete `2.12.0` history retained. Company/index updated, source count unchanged. No new comparison, SDK build, device/payment execution, commit or push. Details [[source-github-adyen-react-native]] and [[changelog-github-adyen-react-native]].
- Validation: five typed pages pass; evidence links resolve, catalog entries are unique and every historical source/changelog body line is preserved in order. GitHub validator retains only the same 12 unrelated errors; zero pending work items. Review record: `tracking/github/repos/adyen/adyen-react-native/ingest-review-2.13.0-2026-10-21.md`.

## [2026-10-21] ingest | Adyen website C27

- All 50 exact-manifest Marketplace compliance/risk/tax/onboarding and Payout Service foundation/funds references General Docs sources independently approved and promoted. First full-review approvals 41/50; 9 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 8 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1364 = 1350 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-27/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-21] ingest | Adyen website C26

- All 50 exact-manifest Marketplace balance/top-up/reporting/reconciliation/component and financial-product overview references General Docs sources independently approved and promoted. First full-review approvals 46/50; 4 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1314 = 1300 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-26/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-21] ingest | Adyen website C25

- All 50 exact-manifest Marketplace payment/split/fee/FX/settlement/payout/cash-out/internal-transfer references General Docs sources independently approved and promoted. First full-review approvals 42/50; 8 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1264 = 1250 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-25/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-20] ingest | Adyen website C24

- All 50 exact-manifest Classic reports/reconciliation/release/partner/POS and Marketplace foundation/onboarding/verification references General Docs sources independently approved and promoted. First full-review approvals 47/50; 3 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 0 new concept(s). Classic versus Marketplace versus modern Platforms scope, resource ownership, money direction, verification cohorts/deadlines, roles/capabilities/consent, API/environment/version scope, asynchronous lifecycle results, report grains and submission versus verification/payment/settlement/payout/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1214 = 1200 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-24/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-20] ingest | Adyen website C23

- All 50 exact-manifest Issuing card-data/PIN and Classic Platforms foundations, verification, payments/funds/payouts and risk references General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 1 new concept(s). Classic versus modern Platforms resources, ownership and money direction, verification cohorts and deadlines, roles and consent, environment/version scope, sensitive PIN/card-data handling, asynchronous results, report grains and authentication versus authorization/capture/booking/settlement/bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1164 = 1150 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-23/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-20] ingest | Adyen website C22

- All 50 exact-manifest Issuing funding/balance/report/dispute/token/component/OOB references General Docs sources independently approved and promoted. First full-review approvals 40/50; 11 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 0 new concept(s). Issuing ownership and financial/token/device/dispute resource identities, roles/capabilities/consent, environment/version scope, destructive lifecycle effects, report grains, component states and authentication versus authorization/capture/booking/settlement/bank receipt, and dispute submission versus final outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1114 = 1100 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-22/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-19] ingest | Adyen website C21

- All 50 exact-manifest Issuing account/onboarding/KYC/card/payment/authorization/3DS foundations General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 1 concepts, including 0 new concept(s). Issuing embedded/enterprise ownership and resource identities, roles/capabilities/verification/consent, dated country/entity/document requirements, destructive lifecycle effects, authentication versus authorization/capture/settlement, and configuration or examples versus live card/payment outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1064 = 1050 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-21/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-19] ingest | adyen/adyen-web `@adyen/adyen-web@6.47.0`

- Approved additive full ingest at SHA `6068f43579dfbf50bad7505113b369e4e0d4df54`, overriding generated delta/high. Focused-reading authorization: all 34 changed retained files fully read, affected prior code/dependencies reviewed; 188 unchanged current files and generated/duplicated inventories checked mechanically. Both 222-file snapshots verified by hash and size; effective full reading list 231 paths.
- Recorded cumulative construction warning/suppression limits, optional numeric installment values, Drop-in scroll/overflow/reduced-motion and stored-button changes, defensive 3DS2 guards, PayPal JS 11.1.0 and Google Pay types 0.7.13. Gift-card/locale/wider wallet and form announcements remain release-note-qualified. No supplement, runtime tests or whole-upstream-tree read claimed.
- Concept audit/updates first, then cumulative source/changelog, company, provider index and logs. Preserved all previous releases, the 6.45.1 warning and source count. Adyen accepted package-release count becomes 23. Details: [[source-github-adyen-web]], [[changelog-github-adyen-web]]. No commit/push.
- Validation: six schema-bearing pages pass `validate_wiki.py`; all eight touched pages pass wikilink/Markdown-target checks, and historical source/changelog headings plus raw references are retained. All 62 packet tests pass. Global GitHub validation retains 12 pre-existing errors for six unrelated historical packet budgets/invalid-packet counterparts, with no Adyen Web errors. The existing frontmatter-free provider index/root log were link-checked separately.

## [2026-10-18] ingest | Adyen website C20

- All 50 exact-manifest Business Accounts funds/SCA/open-banking/transactions/compliance and Issuing foundations General Docs sources independently approved and promoted. First full-review approvals 42/50; 9 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 3 concepts, including 1 new concept(s). Business Accounts resources, roles/capabilities/verification/consent, SCA and open-banking roles, transfer/transaction states and limits, dated country/product compliance qualifications, Issuing setup versus live card operation, and configuration or sample events versus actual account/funding/bank outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 1014 = 1000 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-20/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-18] ingest | Adyen website C19

- All 50 exact-manifest Capital detailed grants/offers/components/compliance and Business Accounts foundations General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 1 new concept(s). Capital offer/grant/disbursement/repayment identities and stages, Business Accounts resources/roles/capabilities/verification/consent, dated country/entity/document requirements, and configuration or sample events versus actual account/funding/bank outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 964 = 950 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-19/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-18] ingest | Adyen website C18

- All 50 exact-manifest Platforms reconciliation/components/tax/compliance and Capital foundations General Docs sources independently approved and promoted. First full-review approvals 40/50; 11 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 2 new concept(s). Account/report/reference/date/sign grains, component roles/sessions versus financial execution, country/product-specific dated compliance and tax duties, and grant/repayment states versus actual financing/debt/bank outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 914 = 900 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-18/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-18] ingest | Adyen website C17

- All 50 exact-manifest Platforms payouts/transfers/top-ups/settlement/reporting General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 4 concepts, including 1 new concept(s). Platform/user/liable/reserve/bank account identities, payout schedules versus transfers, approval/cancellation, balance and report grains, cutoff/currency/role conditions and request/webhook/booking versus bank receipt remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 864 = 850 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-17/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-18] ingest | Adyen website C16

- All 50 exact-manifest Platforms payments/splits/fees/FX/Giving/multi-pay-in General Docs sources independently approved and promoted. First full-review approvals 41/50; 9 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 7 concepts, including 2 new concept(s). Platform/user balance and liable account identities, split precedence, authorization/capture/refund/chargeback, fee/FX allocation, Giving and third-party payment responsibilities, request/webhook/booking versus final outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 814 = 800 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-16/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-16] ingest | Adyen website C15

- All 50 exact-manifest Platforms foundation/onboarding/verification/account-management General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 2 concepts, including 1 new concept(s). Platform, legal-entity, account-holder, balance/liable/reserve-account and bank-instrument identities, user/API roles, verification/capability states and consequential updates remain distinct. Original reviews, attempts and bounded correction evidence retained. Platform guide snapshots and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 764 = 750 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-15/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-16] ingest | Adyen website C14

- All 50 exact-manifest connector/partner/industry/reporting General Docs sources independently approved and promoted. First full-review approvals 40/50; 10 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 19 concepts, including 11 new concept(s). Plugin and storefront identity, version compatibility and support, user/API roles, destructive setup/upgrade effects, order/payment states and financial outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Plugin documentation and exact-version repository evidence remain separately qualified. Historical regional/legal guidance remains separate from current advice or compliance proof.
- Source_count 714 = 700 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-14/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-16] ingest | Adyen website C13

- All 50 exact-manifest commerce/ERP/hospitality plugin General Docs sources independently approved and promoted. First full-review approvals 41/50; 9 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 7 concepts, including 6 new concept(s). Plugin and storefront identity, version compatibility and support, user/API roles, destructive setup/upgrade effects, order/payment states and financial outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained. Plugin documentation and exact-version repository evidence remain separately qualified. Independently reviewed reciprocal warning preserves the differing cancellation webhook labels.
- Source_count 664 = 650 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-13/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-16] ingest | Adyen website C12

- All 50 exact-manifest account balance/payment-management and reporting/reconciliation General Docs sources independently approved and promoted. First full-review approvals 45/50; 5 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 3 new concept(s). File/record/field identity, request/validation versus financial outcomes, account grouping versus legal ownership, and human users versus API credentials remain distinct. Original reviews, attempts and bounded correction evidence retained. Two independently reviewed counterpart warnings preserve donation-role and installment-field-name contradictions on both source pages.
- Source_count 614 = 600 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-12/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-15] ingest | Adyen website C11

- All 50 exact-manifest batch request/result formats and Customer Area structure/access/settings General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 5 concepts, including 2 new concept(s). File/record/field identity, request/validation versus financial outcomes, account grouping versus legal ownership, and human users versus API credentials remain distinct. Original reviews, attempts and bounded correction evidence retained. Two independently reviewed counterpart warnings preserve header-field and operation-label contradictions on both source pages.
- Source_count 564 = 550 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-11/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-15] ingest | Adyen website C10

- All 50 exact-manifest developer authentication, security/privacy/PCI, operations/testing, versioning, migration and batch-processing General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 17 concepts, including 5 new concept(s). Client/server credentials, transport/security configuration versus compliance, test versus live evidence, and batch acknowledgments versus financial outcomes remain distinct. Original reviews, attempts and bounded correction evidence retained.
- Source_count 514 = 500 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-10/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-15] ingest | Adyen website C09

- All 50 exact-manifest unified-commerce, Pay by Link, Classic API, authentication, tokenization, modification and PCI-DSS General Docs sources independently approved and promoted. First full-review approvals 46/50; 4 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 10 concepts, including 0 new concept(s). Classic versus modern Checkout, authentication versus authorization, modification acceptance versus final outcomes, and merchant order/fulfillment versus payment transitions remain distinct. Original reviews, attempts and bounded correction evidence retained. The unresolved Pay by Link BNPL contradiction is warned on both sources after an additional independent targeted amendment review.
- Source_count 464 = 450 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-09/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-15] ingest | Adyen iOS `5.26.0`

- Approved additive full ingest from `5.25.1`, exact SHA `da347498d07b843e5af3f9eb871376514ffdf38c`, item `github-5628d6852ea277446ed1`; user approved focused reading. All 23 changed retained files read completely with affected prior code/dependencies; 666 unchanged files and large manifest/comparison inventories verified mechanically. All 1,375 prior/current file hashes and sizes verified; no packet gaps/unclassified changes. Collection date remains 2026-10-14, not rewritten to ingest date.
- Concept audit/update first: [[adyen-ios-sdk]], then cumulative [[source-github-adyen-ios]] and [[changelog-github-adyen-ios]], preserving all older sections. Apple Pay partial-order forwarding, sanitized CVC limits versus display, source-derived currency table, safe-area/keyboard/layout changes, colors and SwiftUI demo return handling recorded with exact evidence.
- CocoaPods release-note/README discrepancy retained; announced device support is not device proof. Missing UIKit SceneDelegate/plists remain outside-scope evidence limits. Security heuristic is not a vulnerability finding; delegated runtimes remain separate.
- Updated company and provider index; 22 distinct ingested package versions, repository/source count unchanged. No SDK build/device/accessibility/wallet/payment testing, raw modification, policy/code changes, commit or push. Next: scoped review and commit/push approval after validation.
- Close checks: five typed pages pass `validate_wiki`; `git diff --check` passes; prior source/changelog body lines preserved in order, raw/tracking links resolve, and catalog entries are unique. GitHub validator reports zero pending items and only the same eight pre-existing packet errors in four unrelated repositories, not a globally clean validation result.

## [2026-10-14] ingest | Adyen website C08

- All 50 exact-manifest shopper-interaction, recognition, loyalty, autonomous-store and unified-commerce General Docs sources independently approved and promoted. First full-review approvals 43/50; 7 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 10 concepts, including 6 new concept(s). Terminal interactions versus financial outcomes, aliases versus chargeable tokens, merchant CRM/consent responsibility, cross-channel original payment references, and facilitated sub-merchant Merchant-of-Record scope remain distinct. Original reviews, attempts, approved profile-boundary replacement and bounded mechanical placement repairs retained.
- Source_count 414 = 400 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-08/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-14] ingest | Adyen website C07

- All 50 exact-manifest Mobile POS, alternative-payment, physical-manual and support General Docs sources independently approved and promoted. First full-review approvals 39/50; 11 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 8 concepts, including 3 new concept(s). Merchant-phone Mobile POS, Android payment-terminal apps, Terminal API payment messages, gift-card lifecycle operations, physical models and separately versioned online GitHub SDK evidence remain distinct. Original reviews, attempts, mechanical anchor placement and recovered handoff receipts retained.
- Source_count 364 = 350 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-07/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-14] ingest | Adyen website C06

- All 50 exact-manifest terminal-administration, app, standalone and manual General Docs sources independently approved and promoted. First full-review approvals 42/50; 8 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 6 concepts, including 5 new concept(s). Management API fleet administration, Terminal API payment messaging, on-terminal Android apps, standalone operations, physical models and separately versioned GitHub SDK evidence remain distinct. Original reviews, attempts and mechanical handoff repairs retained.
- Source_count 314 = 300 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-06/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-13] ingest | Adyen website C05

- All 50 exact-manifest in-person General Docs sources independently approved and promoted. First full-review approvals 47/50; 3 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 8 concepts, including 0 new concept(s). Terminal API/Checkout/Management identities, live versus test outcomes, payment versus refund/donation/tipping objects and separately versioned GitHub evidence remain distinct. Rejected optional shared claims were excluded. Original reviews, attempts, schema repairs and bounded placement repair retained.
- Source_count 264 = 250 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-05/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-13] ingest | Adyen website C04

- All 50 exact-manifest in-person General Docs sources independently approved and promoted. First full-review approvals 48/50; 2 targeted correction reviews. Full pinned raw reads and quotes, independent first reviews, coordinator-only writes and concept-before-source promotion.
- Touched 7 concepts, including 1 new concept(s). Store management remains a Management API administration route; Terminal API messaging, online and in-person authorization scopes and separately versioned GitHub evidence remain distinct. Rejected optional shared claims were excluded. Original reviews, attempts, schema repairs and bounded placement repair retained.
- Source_count 214 = 200 website + 14 GitHub summaries. All 50 raw hashes unchanged; 100 fixed query answers and three coordinator full-read exemplars retained. Structural and typed checks are recorded in `tracking/ingest/adyen/adyen-campaign-04/close-validation.md`.
- Historical-snapshot wiki ingestion only. No provider/terminal/payment execution, collection, code/rule/schema changes, commit or push. Unrelated shared-checkout work preserved.

## [2026-10-13] ingest | Adyen website C03

- All 50 exact-manifest sources independently approved and promoted after full initial raw reads and reviews. First full-review approvals: 46/50 (92%); four bounded targeted corrections independently approved. One BillDesk worker-format failure was repaired before its first full review; one reviewer decision-schema correction preserved its semantic verdict. No rejected jobs or repeated full reviews.
- Updated eight provider concepts and the generic Cartes Bancaires concept; no new concepts. The independently approved Cartes reconciliation attributes the contestation limit to Stripe and preserves Adyen's limited automatic-defense grounds and non-defendable reason code 45.
- Adyen source_count: 164 = 150 website + 14 GitHub summaries. All 50 pinned raws unchanged; 100 fixed retrieval answers and three coordinator full-read exemplars retained. Structural and typed validation are recorded in `tracking/ingest/adyen/adyen-campaign-03/close-validation.md`.
- Local historical-snapshot ingestion only; no live-provider verification, collection, rule/schema/runtime changes, commit or push. Unrelated shared-checkout edits preserved.

## [2026-10-13] ingest | Adyen website C02

- Exact approved 50-page General Docs manifest, with Sol medium workers and independent Sol high first reviewers in a shared pool of at most ten child slots. Full pinned raw reads and 3–5 located quotes per source; coordinator-only writes, concept-before-source promotion, and one aggregate catalog/count close.
- All 50 sources approved. First full review approved 47/50; three bounded targeted second attempts corrected a card-import error scope, a Visa dispute finality qualifier, and incomplete language samples. No rejected jobs or repeated full reviews. Original attempts and independent decisions retained.
- Added 50 website sources; touched 17 concepts, including 9 new provider concepts. Company source_count 114 = 100 website + 14 GitHub summaries. Preserved GitHub histories, raw snapshots, payment actor/flow/version scope, material warnings and unresolved snapshot inconsistencies.
- The 100 fixed retrieval answers and three coordinator full-read exemplars are retained in the campaign evidence. Two bounded shared reconciliations qualify Giving Web versions and Account Updater response data; canonical-route, hash, count, provenance and typed checks are recorded in close-validation.md. No live payments, collection, API Explorer/GitHub ingestion, commit or push.

## [2026-10-11] ingest | Adyen website C01

- Exact approved 50-page General Docs campaign; Sol medium workers and different Sol high first reviewers in ten shared rolling child slots. Full pinned raw reads; repository-read-only delegates; coordinator-only concept/source promotion and aggregate updates. No API Explorer or GitHub ingestion.
- Initial independent review 40/50 (80%); ten bounded targeted retries, zero repeated full reviews or rejected jobs. Query audit found three bounded source corrections: `/sessions` versus `/payments` token location, challenge-indicator field-name conflict, and EC-certificate/RSA JWE example conflict. Six concept category values mechanically normalized to the existing enum. Original receipts and correction evidence preserved; raw unchanged.
- Added 50 website retrieval sources and touched 17 concepts. Company/catalog 64 = 50 website + 14 existing GitHub sources; GitHub histories and package-release counts preserved. Detailed procedures remain behind exact immutable raw links.
- Fixed queries100/100PASS after corrections; raw hashes/provenance/reciprocal links/catalog counts PASS, typed validation69filesPASS plus bounded changed-scope checks. Campaign crossed an account-usage-limit interruption and later turn interruption, so wall elapsed time is not a continuous throughput benchmark. Evidence and timing qualifications: `tracking/ingest/adyen/adyen-campaign-01/results.md`. No live payment verification, commit or push.

## [2026-10-07] ingest | adyen/adyen-postman `default-branch@78874d7`

- Approved serial delta of `github-1b49bd6b9d94ec92f190`, overriding the collector's payment-path full signal. One-time focused reading covers complete affected stored-method/donation sections in old/new Checkout collections, full diff/records and cumulative history; all snapshot file hashes verified, ten unchanged files and unaffected request structures checked mechanically.
- Added credential-role documentation and qualified two removed donation examples (60 to 58 requests), while preserving historical payloads and the unchanged campaign donation request. Terminal API unchanged; no runtime/API withdrawal or newly introduced permission inferred. Updated recurring concept before source, company/catalog/logs; 14 repository sources and package-release counts unchanged.
- Packet limit repaired 30 to 40, old policy registered as historical, scope/byte limits and raw evidence preserved. No live API test, commit or push. Details [[source-github-adyen-postman]] and [[changelog-github-adyen-postman]].

## [2026-10-04] ingest | `@adyen/api-library@32.2.0`

- Serial delta of `github-a2a0fe409a7c3a95ab90`, SHA `134f50078ca8889ff21e6c76f71c6377ddcb2120`, only after 32.1.0 completed. Approved focused reading: three changed retained files and prior HTTP/dependency context, full patch/records and cumulative source/changelog read; 563 unchanged files and manifests checked mechanically. All 1,132 prior/current retained file hashes and packet/release/comparison hashes verified.
- Concept-first update records non-proxy HTTPS agent reuse, optional keep-alive, redirect agent preservation and certificate-path cache boundaries. Payments App data remains notes-only. Older history retained, 14 repository sources/21 package releases. No SDK build, network/payment test, commit or push. Next: scoped commit review of both releases and the collector correction.

## [2026-10-04] ingest | `@adyen/api-library@32.1.0`

- Serial additive full ingest of `github-dfdbb9a8bd1c5274ddb3`, SHA `afd3bb485d84d861324a183b99839431bafa4e68`, using approved focused reading: all 103 added/modified retained files, four removed retained paths, prior/dependency context, records and comparison read. Verified 1,111 baseline/current file hashes and all packet/release/comparison hashes; 463 unchanged files checked mechanically.
- Concept updated first; cumulative source/changelog, company, provider index and logs updated. Session amount/payable lifecycle, discriminator and model migration, PayPal order data and multipart contract recorded. Broader APIs/security announcements remain qualified. `32.0.0` preserved; 14 repository sources, 20 package releases. No SDK build, merchant API/payment test, commit or push. Next: `32.2.0` delta.

## [2026-10-04] ingest | `@adyen/react-native@2.12.0` note revision

- Approved documentation-only delta for `github-318cfc2eff0d537cfc99`: revised release notes add a linked Android 5.19.0/iOS 5.25.1 dependency table and bold version formatting. Same exact SHA and 301 unchanged retained files; no new release, dependency upgrade or feature claim.
- Preserved baseline and original notes; updated cumulative source/changelog, company provenance, index and logs. Concept audit found no new durable facts; source count unchanged. Snapshot/file/note hashes verified. No build, SDK/payment test, commit or push. Details: [[source-github-adyen-react-native]], [[changelog-github-adyen-react-native]].

## [2026-10-02] ingest | adyen/adyen-web `@adyen/adyen-web@6.46.0`

- Approved additive full ingest of `github-745e3ef633e593f66922`, exact SHA `d77a5f76b7e37edcd785aa8f98a837ff081954b1`, with one-item focused reading: 30 changed retained files and seven approved supplements fully read; affected prior context reviewed; 192 unchanged files and inventories checked mechanically. All 443 prior/current retained hashes and seven supplemental hashes match.
- Recorded shared disclaimers and wallet/custom-button boundaries, Card/UIElement status migration versus explicit Drop-in forwarding, risk/type changes and PayPal JS 11.0.0 dependency. Japan address and gift-card loading remain announcement-qualified; no whole-repository or whole-patch semantic reading claim.
- Concepts updated first, then cumulative source/changelog, company, index and logs; old history and source count preserved. No SDK build, upstream tests, browser or payment execution. Commit/push remain separate.

## [2026-09-22] ingest | adyen/adyen-web `@adyen/adyen-web@6.45.2`

- Serial delta ingest of `github-929e37b8057fae0c095e` after 6.45.1 completed: ten changed retained files, four complete supplements, complete comparison/records and cumulative wiki history read; 211 unchanged files and inventories checked mechanically.
- Recorded upstream payment-action rollback fix, restored status props and type/form behavior, preserved review lifecycle, and six retained-file differences versus 6.45.0. The 6.45.1 warning and all earlier knowledge remain.
- Updated concept, source, changelog, company, index and logs. No new source or cross-company comparison; no SDK tests, browser or live payment verification. Commit/push remain a separate step.

## [2026-09-22] ingest | adyen/adyen-web `@adyen/adyen-web@6.45.1`

- Additive full ingest of `github-e27c0e62a2e8e19ebd7c`, SHA `0d1e03308389f42fdd880ca476aa463f7e4c7c62`, with user-approved focused reading: 14 changed retained files, four supplements, complete diff and wiki history; 207 unchanged files and inventories hash-checked.
- Recorded the upstream do-not-use warning, status-signature/ref-wiring changes, address-lookup story and style/maintenance changes. Exact runtime cause remains unproven; no SDK tests or payments executed.
- Updated concept first, cumulative source/changelog, company, index and logs; preserved prior releases and source count. 6.45.2 remains the next separate ingest. Details: [[source-github-adyen-web]], [[changelog-github-adyen-web]].

## [2026-09-15] ingest | adyen/adyen-web `@adyen/adyen-web@6.45.0`

- Full-ingested `github-b1ef47fd1c229bf1ffb7` at exact SHA `b29934f6cf5de6e1912039f669b48ae45b75d3fd`, after user approval and serial reading of the assigned packet, comparison and 26-file supplement. Standard snapshot: 221 files, 13 modified, 208 unchanged.
- Added review-page lifecycle, payment-method exceptions, action and donation ownership, Google Pay nonce, address/rendering changes, and dependency updates. Recorded three ADR/code discrepancies without modifying raw evidence.
- Created the review-page concept first, then additively updated cumulative source/changelog, company and index. All older releases remain; source count unchanged. Full mode reflects the new checkout lifecycle, not a vulnerability claim from the CSP keyword.
- No runtime tests or live merchant eligibility verification. Stories are retained examples with explicit production-safety limitations. Details: [[source-github-adyen-web]], [[changelog-github-adyen-web]], [[adyen-review-page-checkout]].

## [2026-09-14] ingest | adyen/adyen-web `@adyen/adyen-web@6.44.0`

- Delta-ingested `github-92b6b54198b4cd5b55a6`, 6.43.0 to exact SHA `f10995d33491d8107c01a27dec2bc1fc4d6e28b0`, after serial review of the assigned current evidence and approved 40-file supplement.
- Preserved older knowledge; added keyboard dispatch, Amex CVC mapping, null defaults, country normalization, screen-reader lifecycle, Preact and Secured Fields version changes. PayPal JS remains 10.0.3; 3DS2 changes are formatting-only.
- User-approved delta overrides the recorded full recommendation after review: the security keyword matched CVC "security code", not vulnerability evidence. No classifier change.
- Updated source, changelog, co-badged-cards concept, company, index, and logs. No new source or comparison. No runtime tests; translation and external Secured Fields runtime limits remain explicit. 6.45.0 stays awaiting approval.

## [2026-09-14] ingest | adyen/adyen-web `@adyen/adyen-web@6.43.0`

- Delta-ingested `github-9ddbf78a69c5ce3ccc94`, 6.42.0 to exact SHA `b98917359c0b5b701ef99b583aef44f447e73bf6`, with its linked 14-file Select/Tag supplement including three stories.
- Preserved older knowledge; recorded tags, supporting-text visibility, filterable click handling, source/CSS accessibility boundaries, and PayPal JS 10.0.2 to 10.0.3 dependency.
- Updated source, changelog, company, and index. No new source count, concept, or comparison page; no contradiction found. No runtime tests. 6.44.0 and 6.45.0 remain awaiting approval.

## [2026-08-29] ingest | adyen/adyen-3ds2-ios-swift `adyen-3ds2-ios-swift@3.0.1`

- Approved and full-ingested work item `github-a200548203865cde87a4` at exact SHA `1596f558f39d9e706030ab77ebcf8c01492d1ecd` after serial full reading of all 12 required evidence paths.
- Established [[source-github-adyen-3ds2-ios-swift]] and its package-qualified changelog, and extended [[adyen-3ds2-ios-sdk]] without merging the independent `adyen/adyen-3ds2-ios` history.
- Recorded Swift-native transaction initialization, authentication parameters, callback and async challenge execution, lifecycle controls, security warnings, appearance, privacy declarations, and deprecated `LegacyInterface` compatibility.
- Preserved the binary implementation boundary and recorded the Apache-versus-MIT license conflict, incorrect Carthage repository reference, classic API-version caveat, and exact Swift 6 warning/iOS 26 logo release claims.

## [2026-08-28] ingest | adyen/release-automation-action `default-branch@9675ced`

- Approved and full-ingested work item `github-631f3be17d0207a5120c` at exact SHA `9675cedc9efe9d0b5563bd7dd0f8ef88f26ad03b` from the complete seven-file retained capsule plus required context.
- Established [[source-github-release-automation-action]] and its commit-qualified changelog for merged-PR discovery, label-based semantic version selection, prerelease transitions, version-file updates, release pull requests, optional auto-merge, and GitHub releases.
- Extended [[adyen-sdk-automation]] while preserving repository ownership: generic release orchestration remains independent from OpenAPI generation and every downstream SDK release history.
- Preserved the engineering-tooling boundary and recorded the bounded GraphQL query, label-normalization limitation, unvalidated version input, token and branch-setting prerequisites, and stale README example version.

## [2026-08-26] ingest | adyen/adyen-wechatpay-ios `AdyenWeChatPayInternal@2.2.0`

- Approved and full-ingested work item `github-3da269c833aa3c1fde17` at exact SHA `1127f793854d8624dbe6741d5c42be39dadd4f93` after serial full reading of all 14 required evidence paths.
- Established [[source-github-adyen-wechatpay-ios]], its package-qualified changelog, and [[adyen-wechatpay-ios-wrapper]] for Tencent SDK packaging, iOS requirements, public native handoff, and the payment request/response surface.
- Preserved the independently versioned `adyen-ios` Component boundary, binary implementation limit, and the distinction between native callbacks and authoritative merchant-server payment status.
- Recorded the simulator contradiction between the XCFramework inventory, README warning, and umbrella-header imports; physical-device testing remains the dependable boundary.

## [2026-08-25] ingest | adyen/adyen-magento2 `adyen/module-payment@11.0.0`

- Approved and full-ingested work item `github-f9bb5a2b85a6fd26d4e8` at exact SHA `4206983499d829ef695185ac78af06b9bdfe96c6` after serial full reading of all 206 required evidence and context paths.
- Established [[source-github-adyen-magento2]], its package-qualified changelog, and [[adyen-magento2]] for storefront and headless checkout, modifications, vault, asynchronous webhooks, gift-card partial payments, POS Cloud, and Giving.
- Preserved Magento 2.4.8 and PHP 8.2-8.5 compatibility, Checkout API v71 and Components 6.35.0 boundaries, independently versioned dependencies, and merchant eligibility limits.
- Recorded the callback-argument mismatch and residual `supports_auto_capture` setting as source-code caveats requiring focused verification rather than confirmed runtime failures.

## [2026-08-25] ingest | adyen/adyen-sdk-automation `default-branch@2f180b9`

- Approved and full-ingested work item `github-8048e778dfc5ff78b746` at exact SHA `2f180b958babc6bbd6f0b6b73d7e4c6feefe256e` after serial full reading of all 49 required evidence and context paths.
- Established [[source-github-adyen-sdk-automation]], its commit-qualified changelog, and [[adyen-sdk-automation]] for seven-language OpenAPI generation, service inventory, CI execution, provenance logs, and release-note validation.
- Attached an exact-SHA four-file supplement for production generation scripts and workflows that the baseline's generic CI exclusion omitted; test scripts remain excluded.
- Preserved downstream SDK version ownership, generated-code-versus-runtime boundaries, and merchant-eligibility limits while updating the Adyen company page and provider index.

## [2026-08-20] ingest | Adyen/adyen-php-api-library `30.0.2`

- Approved and full-ingested work item `github-1ef004e332164a8359d6` at exact SHA `6ef96571834bc460201df8aea8c89882b2043cd8` after serial full reading of all 450 required evidence paths.
- Established [[source-github-adyen-php-api-library]], its package-qualified changelog, and [[adyen-php-api-library]] for Checkout API v71, Payments and Recurring APIs v68, tokenization webhooks, transport, and HMAC helpers.
- Preserved the checkout-focused boundary, merchant-specific live Checkout prefix requirement, generated-model-versus-eligibility distinction, and the stale `SECURITY.md` support-table contradiction.
- Updated [[recurring-payments]], the Adyen company page, provider index, and calculated cumulative source and release counts.

## [2026-08-19] ingest | Adyen/adyen-3ds2-ios `2.4.4`

- Approved and full-ingested work item `github-b8f0d09e7fd89635c59f` at exact SHA `00862adbc079d0be943666a4ad2523deb31f9546` after serial full reading of all 32 required evidence paths.
- Established [[source-github-adyen-3ds2-ios]], its package-qualified changelog, and [[adyen-3ds2-ios-sdk]] for service setup, server handoff, universal-link challenges, lifecycle, errors, security warnings, privacy, and UI customization.
- Preserved the binary/public-header evidence boundary, classic Payment API v64 references, selected-framework-slice limitation, and erroneous warning-class specification link.
- Updated the parent iOS evidence, cross-platform 3DS2 concepts, Adyen company page, provider index, and calculated cumulative source count.

## [2026-08-19] ingest | Adyen/adyen-3ds2-android `2.2.27`

- Approved and full-ingested work item `github-ddb53c093685674310ef` at exact SHA `de845e67488b6aecb1ff57ea7908b662f5ee2d40` after serial full reading of all 69 required evidence paths.
- Established [[source-github-adyen-3ds2-android]], its package-qualified changelog, and [[adyen-3ds2-android-sdk]] for transaction setup, `/authorise3ds2` handoffs, challenge outcomes, lifecycle, security warnings, and UI customization.
- Preserved the public-documentation-only boundary and recorded the missing `DATA_SAFETY_GUIDE.md`, absent `2.2.27` compatibility row, and contradictory generated cleanup wording as explicit evidence gaps.
- Updated the parent Android concept, Adyen company page, provider index, and calculated cumulative source count.

## [2026-08-12] ingest | adyen/adyen-postman `default-branch@ecb2907`

- Approved and processed work item `github-ab2d0a488d97d9590b4c` in full mode at exact SHA `ecb2907c79a0aef2208aa2796a2bd0fc8ffd0cd7`.
- Read the complete 11-file, 851,723-byte snapshot plus packet, manifest, provider context, and collection scripts; parsed all 60 Checkout and 82 Terminal request examples.
- Established [[source-github-adyen-postman]] and its commit-qualified changelog for Checkout v72, Recurring v68, BIN Lookup v54, Test Card v1, and Terminal API.
- Created [[adyen-terminal-api]], corrected [[recurring-payments]] to distinguish preferred Checkout recurring endpoints from the legacy Recurring API, and updated the Adyen company and provider index.
- Preserved API-example evidence as exact-commit request guidance rather than merchant eligibility, enablement, or current-production proof.

## [2026-08-09] ingest | Adyen/adyen-web `6.42.0`

- Approved and processed work item `github-b307f27febbff4df8e80` in delta mode at exact SHA `1e157f8bc62b9519d68becedd9c1267180810e77`.
- Compared `@adyen/adyen-web@6.41.1` with `6.42.0` and retained an approved five-file supplement for changed Address and shared IFrame implementation.
- Added Drop-in payment-list analytics, country-aware partial US postal validation, and internal 3DS2 iframe permissions for WebAuthn and SPC while preserving both 6.41.x history layers.
- Updated [[source-github-adyen-web]], its package-qualified changelog, the Adyen company page, and provider index; no concept or cross-provider comparison page required a semantic update.

## [2026-08-09] ingest | Adyen/adyen-web `6.41.1`

- Approved and processed work item `github-60b7545cc0ad3999d886` in delta mode at exact SHA `c98ea8a7fe3c504075509755a0eda2264042d076`.
- Compared `@adyen/adyen-web@6.41.0` with `6.41.1` and retained an approved nine-file source supplement for changed implementation outside the standard checkout capsule.
- Preserved the cumulative `6.41.0` knowledge and added version-qualified OpenInvoice focus isolation, Enter-key submission protection, IME address-input handling, internal BIN lookup typing, and dependency updates.
- Updated [[source-github-adyen-web]], its package-qualified changelog, the Adyen company page, and provider index; no concept or comparison page required a semantic update.

## [2026-08-02] ingest | Adyen/adyen-node-api-library `32.0.0`

- Approved and processed work item `github-2957d7d341f9f6cb5ecc` in full mode.
- Read and hash-verified all 548 packet paths plus the approved six-path notification supplement at exact SHA `99d1a0cf69c8660952baffd1437b00aae2fa4f23`.
- Established the cumulative Node.js server-library source and package-qualified release ledger for `@adyen/api-library@32.0.0`.
- Recorded Checkout API v72, request transport and idempotency, notifications and HMAC, recurring operations, Cloud Device API v1, encrypted Nexo handling, and explicit inventory-only boundaries for other API domains.
- Isolated exact `32.0.0` Checkout breaking changes, Cloud Device introduction, and security fixes from broader cumulative library behavior; created [[adyen-node-api-library]] and updated the Adyen company and provider index.

## [2026-08-02] ingest | Adyen/adyen-react-native `2.12.0`

- Approved and processed work item `github-43baf5daaf3a92e79a79` in full mode.
- Read and hash-verified all 304 required evidence files, including the complete 301-file, 651,593-byte exact-SHA capsule at `raw/github/adyen/adyen-react-native/snapshots/2026-08-01-2912c91/manifest.json`.
- Established the cumulative React Native source and package-qualified release ledger at exact SHA `2912c913266b2d1df73882980303b563ea04ab63`.
- Recorded Drop-in, Components, Session and advanced flows, embedded Fabric CardView, actions, cards, wallets, platform setup, and merchant-server boundaries.
- Isolated exact `2.12.0` features, fixes, and native dependency updates from broader cumulative wrapper behavior; created [[adyen-react-native-sdk]] and linked the independently versioned iOS and Android evidence.

## [2026-08-01] ingest | Adyen/adyen-android `5.20.0`

- Approved and processed work item `github-b241eb5a8bcbadf2be62` in full mode.
- Read the complete 1,199-file, 3,670,837-byte exact-SHA capsule plus release and snapshot records at `raw/github/adyen/adyen-android/snapshots/2026-08-01-5314fad/manifest.json`.
- Established the cumulative native source and package-qualified release ledger at exact SHA `5314fad1389a8def9d8e3377f27f7405e303faba`.
- Recorded Drop-in, Sessions, View and Compose Components, cards and encryption, stored and partial payments, actions, local payment methods, analytics, and delegated dependency boundaries.
- Isolated the exact `5.20.0` compile and target SDK 36 change from broader cumulative SDK behavior; created [[adyen-android-sdk]] and updated [[co-badged-cards]], the Adyen company page, and provider index.

## [2026-08-01] ingest | Adyen/adyen-ios `5.25.1`

- Approved and processed work item `github-0f505b736a8fbe7628ca` in full mode.
- Read the complete 686-file, 2,126,088-byte exact-SHA capsule plus three release and snapshot records at `raw/github/adyen/adyen-ios/snapshots/2026-08-01-5f6779b/manifest.json`.
- Established the cumulative native source and package-qualified release ledger at exact SHA `5f6779b31299e3067de3a5279a816f3b8d2fbdf3`.
- Recorded Drop-in and Components, Session and advanced flows, cards and encryption, stored and partial payments, Apple Pay, actions, native app handoffs, analytics, privacy, and delegated dependency boundaries.
- Isolated the exact `5.25.1` cross-platform form-layout fix from broader cumulative SDK behavior; created [[adyen-ios-sdk]] and updated the Adyen company and provider index.

## [2026-07-26] ingest | Adyen/adyen-web `6.41.0`

- Approved and processed work item `github-9f56dfbe62e4e84b03c7` in full mode.
- Read the complete 219-file, 638,517-byte exact-SHA capsule at `raw/github/adyen/adyen-web/snapshots/2026-07-26-b19eec7/manifest.json`; 48 tests were excluded by policy and 17 stories were retained.
- Established the cumulative source and package-qualified release ledger at exact SHA `b19eec7054340a1526c87d450fd7dfff75794ed9`.
- Recorded Drop-in and Components architecture, Sessions and advanced flows, card funding-source behavior, 3DS2 safeguards, accessibility, analytics exclusions, and the delegated PayPal Fastlane boundary.
- Created the Adyen company and provider index; added version-qualified dual-brand evidence to [[co-badged-cards]].
