---
title: "GitHub changelog: braintree/braintree_ios"
type: source
date_ingested: 2026-10-04
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-12-27-ce6eb66/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-10-30-9cfa623/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-10-04-020dfb7/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-10-04-09bc25a/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-10-04-2a9aa1e/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-10-04-eb7f88e/manifest.json"
  - "github/braintree/braintree_ios/snapshots/2026-08-01-4e987ca/manifest.json"
tags: [braintree, ios, mobile-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `braintree/braintree_ios`. Cumulative implementation knowledge belongs in [[source-github-braintree-ios]] and the linked immutable snapshot.

## `braintree-ios@7.14.0` (2026-11-10)

Full additive ingest from `braintree-ios@7.13.1` to `braintree-ios@7.14.0`; SHA `5833ee87e01a383b41f919da3f2c96b04f682b89`; ingested 2026-12-27. The collection policy now retains both Pay Later source files. Earlier snapshots retain their original policies.

**Changes and impact:** `BraintreeUIComponents` adds a branded SwiftUI Pay Later button and color enum. The button sets `offerPayLater` on the supplied checkout request during initialization and uses the existing PayPal tokenization flow. Create separate requests for standard PayPal and Pay Later. The new button does not enable vaulting or prove financing eligibility.

**Migration:** CocoaPods support ends after 7.13.1. Prefer Swift Package Manager. PayPalMessages stays at 2.0.0 but moves from a direct binary target to a package dependency. The release reports a static archive fix for missing UIComponents; no binary or payment was tested.

> [!warning] Contradiction
> The README still shows pod commands despite the explicit cutoff and deleted podspec. Its ordinary PayPal example omits the Universal Link required by the tagged initializer. Use the migration notice and demo, not the stale examples.

**Updated source sections:** Pay Later checkout, request reuse, nonce handling and distribution in [[source-github-braintree-ios]] and [[braintree-ios-sdk]].

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.14.0/2026-12-27/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.14.0/2026-12-27/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.13.1--7.14.0/comparison.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.13.1--7.14.0/diff.patch`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/README.md`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/Package.swift`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/Sources/BraintreeUIComponents/PayPalPayLaterButton.swift`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/Sources/BraintreeUIComponents/PayPalPayLaterButtonColor.swift`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-5833ee8/files/Demo/Application/Features/UIComponentsViewController.swift`.

## `braintree-ios@7.13.1` (2026-10-29)

Delta from `braintree-ios@7.13.0` to `braintree-ios@7.13.1`; SHA `ce6eb663d73baab33ade510cb166937fd35e7c26`; ingested 2026-12-27.

**Changes and impact:** The tag ships the GraphQL header correction seen at `9cfa623`. The release notes report uppercase BIN flags and two-letter countries for card issuance and Venmo addresses. The REST version and wallet implementations did not change.

**Migration:** Review case-sensitive comparisons and country mappings. Missing countries may still be empty or nil. The podspec remains present.

> [!warning] Contradiction
> The notes say `UNKNOWN`, but the unchanged parser uses `"Unknown"` for absent flags. Handle both; no live response was tested.

**Updated source sections:** released GraphQL format changes, parser caveat and migration in [[source-github-braintree-ios]] and [[braintree-ios-sdk]]. The untagged comparison below remains a separate historical record.

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.13.1/2026-12-27/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.13.1/2026-12-27/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-ce6eb66/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.13.0--7.13.1/comparison.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.13.0--7.13.1/diff.patch`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-ce6eb66/files/Sources/BraintreeCore/BTCoreConstants.swift`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-ce6eb66/files/Sources/BraintreeCore/BTBinData.swift`; `raw/github/braintree/braintree_ios/snapshots/2026-12-27-ce6eb66/files/Sources/BraintreeCore/BTJSON.swift`.

## `default-branch@9cfa623` (unreleased; commit 2026-10-29)

Full ingest from released `braintree-ios@7.13.0` at `020dfb7a7803ec3ce8b2df2a0f71e386a4bf84e3` to exact ref `9cfa6232f165285ee7cfbdb644329c7e7a97c180`; ingested 2026-10-30. User overrides the collector's contained-change delta recommendation because the shared GraphQL header affects public response formats. Approved focused reading mechanically verifies inventories, unchanged source and older raw history. All 7.13.0 and earlier wiki history remains intact; no package release record is created.

**Changes and impact:** GraphQL `Braintree-Version` changes `2018-03-06` -> `2024-08-23`. Unreleased upstream notes announce uppercase `YES`/`NO`/`UNKNOWN` for six BIN flags and two-letter country codes for card issuance and Venmo addresses. Model parsers and types do not change. REST version and SDK version string remain unchanged. The 292-file capsule has two selected modifications and 290 unchanged files; this is not a full upstream-repository diff claim.

**Migration:** Audit case-sensitive BIN comparisons and alpha-2/alpha-3 mapping assumptions. Missing flags still produce `"Unknown"`, missing issuance country still produces an empty string, and address strings pass through without conversion. The notes-versus-comments/fallback contradiction is recorded in [[source-github-braintree-ios]] and [[braintree-ios-sdk]]. Gateway results were not executed; do not attribute this unreleased behavior retroactively to released 7.13.0 or every REST route.

**Updated source sections:** additive unreleased full-ingest baseline, header wiring, response-format impact, parser caveat and migration; related concept/company/catalog/logs. No new cross-company comparison or source-count increase.

**Evidence:** `raw/github/braintree/braintree_ios/snapshots/2026-10-30-9cfa623/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/default-branch/020dfb7--9cfa623/comparison.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/default-branch/020dfb7--9cfa623/diff.patch`. Exact raw implementation links in [[source-github-braintree-ios]]. No build or payment test.

## `braintree-ios@7.13.0` (2026-09-23)

Delta from `braintree-ios@7.12.0` to `braintree-ios@7.13.0`; SHA `020dfb7a7803ec3ce8b2df2a0f71e386a4bf84e3`; ingested 2026-10-04.

**Changes, impact and migration:** Declared iOS minimum 16 -> 15; PayPal return-tokenization background task and cancellation/error handling; iOS 15-compatible locale, card validation and CVV-delay APIs. Apple Pay recurring metadata remains iOS 16+ in the demo. Review deployment targets and error handling, but do not treat code 15 as definitive OS-expiry proof. No local build/payment test.

**Updated source sections:** 7.13.0 delta and raw evidence; [[braintree-ios-sdk]]. Prior baseline/history preserved. No substantive cross-company comparison or unresolved contradiction: changes are version-qualified.

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.13.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.13.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-10-04-020dfb7/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.12.0--7.13.0/comparison.json`. Implementation paths in [[source-github-braintree-ios]]. User-approved focused reading; binary/build/payment behavior not tested.


## `braintree-ios@7.12.0` (2026-09-16)

Delta from `braintree-ios@7.11.0` to `braintree-ios@7.12.0`; SHA `09bc25a1564b0eb8c802d2ef396ec27ceaf9cd2f`; ingested 2026-10-04.

**Changes, impact and migration:** Upstream Xcode 27/iOS 27 support statement; PayPalMessages dependency 1.0.0 -> 2.0.0. Minimum iOS remains 16 in this release. Source-only model relocations preserve payload behavior, and the recursive Card pod glob includes moved files. Amex SwiftUI demo adds nonce completion after its non-error rewards lookup path. Review dependency resolution/builds separately; binaries not tested.

**Updated source sections:** 7.12.0 delta and raw evidence; [[braintree-ios-sdk]]. Prior baseline/history preserved. No substantive cross-company comparison or unresolved contradiction: changes are version-qualified.

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.12.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.12.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-10-04-09bc25a/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.11.0--7.12.0/comparison.json`. Implementation paths in [[source-github-braintree-ios]]. User-approved focused reading; binary/build/payment behavior not tested.


## `braintree-ios@7.11.0` (2026-08-28)

Delta from `braintree-ios@7.10.0` to `braintree-ios@7.11.0`; SHA `2a9aa1e20b1d066cb97c66af3e2ccd7f17e90fc0`; ingested 2026-10-04.

**Changes, impact and migration:** Risk packaging/signing repair, not a new payment API. PayPalRisk 5.6.0 replaces the local framework declaration. Carthage consumers must update XCFrameworks and embed the now-dynamic PPRiskMagnes framework. Source import remains unchanged. Signing and dynamic-linkage claims are upstream release statements, not local binary validation.

**Updated source sections:** 7.11.0 delta and raw evidence; [[braintree-ios-sdk]]. Prior baseline/history preserved. No substantive cross-company comparison or unresolved contradiction: changes are version-qualified.

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.11.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.11.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-10-04-2a9aa1e/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.10.0--7.11.0/comparison.json`. Implementation paths in [[source-github-braintree-ios]]. User-approved focused reading; binary/build/payment behavior not tested.


## `braintree-ios@7.10.0` (2026-08-27)

Delta from `braintree-ios@7.9.0` to `braintree-ios@7.10.0`, SHA `eb7f88e8e4ad03fcf79ce5e2926755f7934201d0`, ingested 2026-10-04.

**Changes:** optional campaign IDs on PayPal Checkout and beta Shopper Insights inputs; optional ISO-8601 recommendation expiry string; vaulted Venmo externalID now parsed from details.commonId. SwiftUI demo migration covers Apple Pay, card and iDEAL, with scrollable/intrinsic-height PayPal and Shopper Insights controls.

**Impact and migration:** campaign inputs are opt-in and do not establish eligibility. Applications must handle optional expiry themselves. Venmo vault identity consumers can receive externalID when supplied by the response; it remains optional. No new server transaction or automatic recurring-charge flow. Existing baseline preserved.

**Updated source sections:** 7.10.0 delta, evidence boundaries and raw links; [[braintree-ios-sdk]] campaign/identity section. No substantive cross-provider comparison or contradiction; version-specific additive change.

**Evidence:** `raw/github/braintree/braintree_ios/releases/braintree-ios/7.10.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_ios/releases/braintree-ios/7.10.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_ios/snapshots/2026-10-04-eb7f88e/manifest.json`; `tracking/github/repos/braintree/braintree_ios/comparisons/braintree-ios/7.9.0--7.10.0/comparison.json`. Exact implementation paths in [[source-github-braintree-ios]]. Focused reading approved; no build/runtime test.

## `braintree-ios@7.9.0` (2026-07-21)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-ios` | Initial baseline | `7.9.0` | `4e987ca19f03b65a0d303b4c3ec95e0c723be971` | Full |

**Exact release change:** BraintreeUIComponents now declares iOS 16 as its minimum deployment target, matching the other modules.

**Developer or merchant impact:** Applications using BraintreeUIComponents must meet the same iOS 16 floor as the rest of the v7 SDK. The release does not introduce a new payment method or transaction flow.

**Migration action:** Treat this as the first exact-SHA baseline. Applications moving from v6 must separately follow the retained v7 guide: adopt iOS 16/Xcode 16.2/Swift 5.10, construct requests through initializers, initialize feature clients with authorization, configure Venmo universal links, update PayPal app-query configuration, and remove PayPal Native Checkout.

**Updated source sections:** Baseline and package structure; authorization and nonce boundary; PayPal; Venmo; Apple Pay; cards and 3DS; additional modules; v7 migration and exact release finding.

**Evidence boundary:** No prior exact-SHA Braintree iOS snapshot exists in the wiki, so this baseline has no comparison manifest. Historical `CHANGELOG.md` entries and `V7_MIGRATION.md` provide cumulative context but are not equivalent to separately retained prior versions.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree_ios/releases/braintree-ios/7.9.0/2026-08-01/manifest.json`
- Release notes: `raw/github/braintree/braintree_ios/releases/braintree-ios/7.9.0/2026-08-01/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree_ios/snapshots/2026-08-01-4e987ca/manifest.json`
- Repository changelog: `raw/github/braintree/braintree_ios/snapshots/2026-08-01-4e987ca/files/CHANGELOG.md`
- v7 migration guide: `raw/github/braintree/braintree_ios/snapshots/2026-08-01-4e987ca/files/V7_MIGRATION.md`
