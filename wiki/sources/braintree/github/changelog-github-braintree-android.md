---
title: "GitHub changelog: braintree/braintree_android"
type: source
date_ingested: 2026-12-26
original_format: github-repo
raw_files:
  - "github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/manifest.json"
  - "github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/manifest.json"
  - "github/braintree/braintree_android/snapshots/2026-10-04-04b82bb/manifest.json"
  - "github/braintree/braintree_android/snapshots/2026-10-04-2695a48/manifest.json"
  - "github/braintree/braintree_android/snapshots/2026-10-04-438d33a/manifest.json"
  - "github/braintree/braintree_android/snapshots/2026-08-01-51f183a/manifest.json"
tags: [braintree, android, mobile-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `braintree/braintree_android`. Cumulative implementation knowledge belongs in [[source-github-braintree-android]] and the linked immutable snapshots.

## `braintree-android@5.35.0` (2026-11-10)

Delta from `braintree-android@5.34.0` to `braintree-android@5.35.0`; SHA `66a1d74238a5ab4b565b441e513ef9ba16bf38c7`; ingested 2026-12-26.

**Changes:** PayPal and Venmo add keyed launchers. XML and Compose buttons restore pending requests on browser return after Activity recreation. Browser Switch is listed as 3.7.0. XML and Compose add Pay Later checkout buttons. The wallet clients, vaulting options and nonce implementations are unchanged.

**Impact and migration:** custom flows need both a stable result key and the saved pending request. Restore the latter before handling the return. Use a separate checkout request for Pay Later because the button sets `shouldOfferPayLater` on the supplied object. XML PayPal and Pay Later wait for the tokenization callback; Compose and Venmo can re-enable earlier. Gate submissions on the nonce callback, not on button state.

> [!warning] Contradiction
> The standard XML README examples use `setLaunchCallback` and `buttonColor`. The implementation exposes `payPalLaunchCallback` or `venmoLaunchCallback` and `paymentButtonColor`.

**Updated source sections:** wallet return recovery, Pay Later checkout and tokenization timing in [[source-github-braintree-android]] and [[braintree-android-sdk]]. Earlier launchers and vaulting history remain available.

**Evidence:** `raw/github/braintree/braintree_android/releases/braintree-android/5.35.0/2026-12-26/manifest.json`, `raw/github/braintree/braintree_android/releases/braintree-android/5.35.0/2026-12-26/release-notes.md`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/manifest.json`, `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.34.0--5.35.0/comparison.json`, `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.34.0--5.35.0/diff.patch`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/PayPal/src/main/java/com/braintreepayments/api/paypal/PayPalLauncher.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/Venmo/src/main/java/com/braintreepayments/api/venmo/VenmoLauncher.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/PayLaterButton.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/compose/PayLaterButton.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/PayPalButton.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/VenmoButton.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/compose/PayPalButtonFlow.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/java/com/braintreepayments/api/uicomponents/compose/VenmoButton.kt`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/README.md`, `raw/github/braintree/braintree_android/snapshots/2026-12-26-66a1d74/files/UIComponents/src/main/res/values/attrs.xml`.

## `braintree-android@5.34.0` (2026-10-29)

Delta from `braintree-android@5.33.0` to `braintree-android@5.34.0`; SHA `19dfe5726610a0366ae1a2ef1051f6700da61236`; ingested 2026-12-26.

**Changes:** Google Pay and 3DS add per-launcher result keys. Google Pay accepts an optional attempt ID. SEPA accepts an ActivityResultRegistry for Compose. No PayPal or Venmo source changes.

**Impact and migration:** keep default constructors for a single launcher or use distinct, restorable keys for multiple instances. Do not use the Google Pay attempt ID for server deduplication. SEPA still needs pending-request and return handling.

> [!warning] Contradiction
> For Activity registration, the v5 guide shows `onCreate` while the Google Pay and 3DS constructor comments say before Activity creation. Fragment KDoc now specifies after view creation and before `STARTED`.

**Updated source sections:** launcher registration, Google Pay transaction info, SEPA mandates and build boundaries in [[source-github-braintree-android]] and [[braintree-android-sdk]]. Earlier releases retained.

**Evidence:** `raw/github/braintree/braintree_android/releases/braintree-android/5.34.0/2026-12-26/manifest.json`; `raw/github/braintree/braintree_android/releases/braintree-android/5.34.0/2026-12-26/release-notes.md`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/manifest.json`; `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.33.0--5.34.0/comparison.json`; `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.33.0--5.34.0/diff.patch`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/files/GooglePay/src/main/java/com/braintreepayments/api/googlepay/GooglePayLauncher.kt`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/files/GooglePay/src/main/java/com/braintreepayments/api/googlepay/GooglePayRequest.kt`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/files/ThreeDSecure/src/main/java/com/braintreepayments/api/threedsecure/ThreeDSecureLauncher.kt`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/files/SEPADirectDebit/src/main/java/com/braintreepayments/api/sepadirectdebit/SEPADirectDebitLauncher.kt`; `raw/github/braintree/braintree_android/snapshots/2026-12-26-19dfe57/files/v5_MIGRATION_GUIDE.md`.

## `braintree-android@5.33.0` (2026-09-16)

Delta from `braintree-android@5.32.0` to `braintree-android@5.33.0`; SHA `04b82bbb1cb49e3a5ad44bac920704ba03c99317`; ingested 2026-10-04.

**Changes:** Compose CardFields plus remembered controller, shared validation state, formatting, focus advancement, accessibility/error presentation and CVV hint/momentary masking. The merchant's submit button invokes CardClient tokenization through the controller, which merges entered fields with optional Card data and returns a nonce or failure. README adds a sample; retained build changes add test dependencies and release metadata.

**Impact and migration:** install UIComponents, create a controller with actual authorization, render CardFields and gate submit with isFormValid. submit has no validation/in-flight guard and does not clear fields. Number/expiration/CVV use saveable TextFieldValue state; masking is not secure-storage proof. Default ViewModel ownership does not establish independent state for multiple forms. Send the nonce to the server; this is not transaction completion, 3DS, vault activation or Drop-in compatibility evidence. Platform targets unchanged; excluded catalog changes and the older Browser Switch mismatch remain unresolved. No Android build/UI/payment test.

**Updated source sections:** additive 5.33.0 Compose integration, validation/display, submit/saved-state caveats and evidence limits; Android concept/company/index. All previous release sections preserved; no cross-company comparison warranted.

**Evidence:** `raw/github/braintree/braintree_android/releases/braintree-android/5.33.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_android/releases/braintree-android/5.33.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_android/snapshots/2026-10-04-04b82bb/manifest.json`; `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.32.0--5.33.0/comparison.json` and `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.32.0--5.33.0/diff.patch`. Exact implementation paths in [[source-github-braintree-android]]. User-approved focused reading; all raw and older knowledge retained.

## `braintree-android@5.32.0` (2026-08-27)

Delta from `braintree-android@5.31.0` to `braintree-android@5.32.0`; SHA `2695a481d8cd56a3d6db379297e6682663d2c94e`; ingested 2026-10-04.

**Changes:** optional checkout campaigns and beta Shopper Insights session campaigns; explicit first-GraphQL-error handling for sessions and recommendations; nullable recommendation expiresAt; commonId fallback for vaulted Venmo nonce externalId; public registry/lifecycle/context GooglePayLauncher constructor. Deep-link fallback KDoc is clarified; build/docs examples and Dokka output change.

**Impact and migration:** campaign IDs associate requests, not campaign provisioning or eligibility. Handle public Failure results and recommendation staleness explicitly; expiry is a string, not enforced/refreshed by the SDK. Venmo payerInfo can still overwrite commonId, so a nonempty externalId is not guaranteed. Observe Google Pay constructor/launch lifecycle requirements. Scheme guidance is documentation, not a new runtime validator. Android API 23/Java 11 and compile/target API 37 remain; the prior Browser Switch discrepancy remains unresolved. No SDK build or payment test.

**Updated source sections:** additive 5.32.0 campaigns, error/expiry handling, Venmo identity, Google Pay constructor and documentation boundaries; concept/company/index. Preserved all earlier history; no cross-company comparison warranted.

**Evidence:** `raw/github/braintree/braintree_android/releases/braintree-android/5.32.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_android/releases/braintree-android/5.32.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_android/snapshots/2026-10-04-2695a48/manifest.json`; `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.31.0--5.32.0/comparison.json` and `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.31.0--5.32.0/diff.patch`. Exact implementation paths in [[source-github-braintree-android]]. User-approved focused reading; all raw and older knowledge retained.

## `braintree-android@5.31.0` (2026-08-03)

Delta from `braintree-android@5.30.0` to `braintree-android@5.31.0`; SHA `438d33ac42c92ca7489c3fec3b45d088a75a8361`; ingested 2026-10-04.

**Changes:** shared PayPal Checkout/Vault authorization request adds device model and available/total memory under app_switch_context.device_info when app switch passes installed-app/resolution checks and an app-link return URL exists. Missing ActivityManager preserves the base request. The memory values are integer byte counts divided by 1024 squared; device data is automatically populated, not a new merchant request input.

**Impact and migration:** retained source shows additional outgoing device context, not guaranteed app-switch eligibility or a new transaction flow. The new helper does not consult hasUserLocationConsent; separate DataCollector consent handling is unchanged. Android API 23/Java 11 requirements and API 37 compile/target remain. Inspect actual dependency resolution and app behavior separately; no build/payment test.

> [!warning] Contradiction
> Release notes report Browser Switch 3.6.0; retained DEPENDENCIES.md still lists 3.5.1. The build uses a version-catalog alias whose catalog is outside the capsule. Resolved version and dependency internals remain unverified; both authorities are retained in [[source-github-braintree-android]] and [[braintree-android-sdk]].

**Updated source sections:** 5.31.0 delta, capsule-scope correction and raw evidence; Android concept/company/index. Preserved 5.30.0 baseline; no cross-company comparison warranted.

**Evidence:** `raw/github/braintree/braintree_android/releases/braintree-android/5.31.0/2026-10-04/manifest.json`; `raw/github/braintree/braintree_android/releases/braintree-android/5.31.0/2026-10-04/release-notes.md`; `raw/github/braintree/braintree_android/snapshots/2026-10-04-438d33a/manifest.json`; `tracking/github/repos/braintree/braintree_android/comparisons/braintree-android/5.30.0--5.31.0/comparison.json`. Exact implementation/documentation paths in [[source-github-braintree-android]]. User-approved focused reading; full raw evidence preserved.

## `braintree-android@5.30.0` (2026-07-21)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree-android` | Initial baseline | `5.30.0` | `51f183a48557d0fd00eefa541712df0c4f21ee28` | Full |

**Important findings:** The release exposes public suspend functions across the principal payment modules, removes the unsupported Visa Checkout module, deprecates the remaining Visa Checkout configuration fields, updates Android build targets, and fixes explicit sizing for PayPal and Venmo buttons.

**Developer or merchant impact:** Kotlin integrations can call the newly public coroutine APIs directly. Integrations must not plan new Visa Checkout work and should remove remaining Visa configuration dependencies before the next major version. Existing PayPal and Venmo UI integrations receive more predictable sizing.

**Migration action:** Treat this as the first exact-SHA baseline. For older v4 or early-v5 applications, follow the retained v5 migration guide's request/result/launcher model and preserve pending redirect requests across app or browser returns. Confirm payment-method enablement separately from SDK availability.

**Updated source sections:** Initial Android architecture; modules and payment surfaces; PayPal; Venmo and vaulting; cards and 3DS; Shopper Insights; exact `5.30.0` findings.

**Evidence boundary:** No prior exact-SHA Braintree Android snapshot exists in the wiki, so this release has no repository comparison manifest. Historical entries in `CHANGELOG.md` and the migration guides provide context but are not equivalent to retained version snapshots.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree_android/releases/braintree-android/5.30.0/2026-08-01/manifest.json`
- Release notes: `raw/github/braintree/braintree_android/releases/braintree-android/5.30.0/2026-08-01/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree_android/snapshots/2026-08-01-51f183a/manifest.json`
- Repository changelog: `raw/github/braintree/braintree_android/snapshots/2026-08-01-51f183a/files/CHANGELOG.md`
- v5 migration guide: `raw/github/braintree/braintree_android/snapshots/2026-08-01-51f183a/files/v5_MIGRATION_GUIDE.md`
- PayPal/Venmo button sizing: `raw/github/braintree/braintree_android/snapshots/2026-08-01-51f183a/files/UIComponents/`
