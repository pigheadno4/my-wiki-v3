---
title: "GitHub changelog: paypal-examples/v6-web-sdk-sample-integration"
type: source
date_ingested: 2026-08-04
date_updated: 2026-12-30
original_format: github-repo
raw_files:
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-13-b724ff9/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-10-04-a318bcf/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-09-19-bb23e7c/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/manifest.json"
  - "github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/manifest.json"
  - "github-paypal-v6-samples.md"
tags: [paypal, web-sdk-v6, samples, changelog, github-repository]
---

## Overview

Commit-qualified history for `paypal-examples/v6-web-sdk-sample-integration`. Durable integration guidance belongs in [[source-github-v6-web-sdk-sample-integration]].

## `default-branch@54e132e` - Checkout and vaulting go-live guidance (2026-12-29 UTC)

- **Transition:** `a8cdccf27843fb7202479be63dc4f153f24c2cfb` to `54e132ef8d48cb7124e953e2a216b150e5fb0b04` on `main` (committed 2026-12-28 22:55:41 -06:00). Collected and ingested December 30, 2026 as focused delta `github-461d3f52e4a4e97b6c5d`.
- **Scope:** Added prerequisites and a go-live checklist; revised all twelve existing guides. Read all fourteen guides, twelve prior versions and affected demo code. Verified both snapshots (328 and 330 files), 316 unchanged files and the generated comparison. No runnable code, package or returning-buyer change. No browser or payment test.
- **Impact:** Pay Now and Continue are distinct from API intent. Check actual capture status and reconcile pending captures. After setup-token approval, exchange and persist on the server and return status only. The unchanged demo does not enforce these production checks. Credit remains in one-time checkout but disappears from the save-session table; the redirect row also disappears despite callback exceptions. Neither is evidence of SDK removal.
- **Migration:** No dependency upgrade. Review server-side capture checks, token storage, error propagation and live configuration before adapting the demo. See the checkout, save-payment, returning-buyer and initialization sections in [[source-github-v6-web-sdk-sample-integration]], [[paypal-checkout]] and [[paypal-vault]].
- **Evidence:** [Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/comparison.md) | [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a8cdccf--54e132e/diff.patch) | [Guide index](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/README.md) | [Go live](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-30-54e132e/files/docs/paypal-payments/08-go-live.md).

## `default-branch@a8cdccf` - Callback Integration and Guide Series (2026-12-18 UTC)

- **Transition:** `b724ff9b6d50de95c60ef94f1178ea585298fa68` to `a8cdccf27843fb7202479be63dc4f153f24c2cfb`; full additive focused ingest on December 19, work item `github-9501544462f2ba134f6e`. Includes twelve guide files and preserves all prior histories.
- **Change:** TypeScript and React adopt the v6-default core `^12.0.0` and React `^11.0.0` imports. Recommended sessions now create orders or setup tokens via session options and start directly on click. Pre-created IDs and explicit promises remain valid alternatives; fallback attempts reuse a single promise. Save-payment requires token exchange server-side, not merely approval. Existing Venmo one-time sample follows the callback pattern; no new Venmo vault sample. Node schema refactors, 70 local-method examples and Apple Pay capability check are covered in [[source-github-v6-web-sdk-sample-integration]]. No test payment or new merchant eligibility is established.
- **Evidence:** [Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/manifest.json) | [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b724ff9--a8cdccf/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b724ff9--a8cdccf/diff.patch) | [Guide index](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-19-a8cdccf/files/docs/paypal-payments/README.md).

## `default-branch@b724ff9` - Dependency Refresh (2026-12-11 UTC)

- **Transition:** `8c60d0d0ba7f26f1cb509e7dc66d82da43cf894a` to `b724ff9b6d50de95c60ef94f1178ea585298fa68`; approved delta ingested December 13, 2026, work item `github-ea8bf46512e444dd845d`.
- **Change:** TypeScript one-time checkout moves to loader `^11.3.1`, React prebuilt pages move to wrapper `^10.6.2`, and the Node server moves to Zod `^4.6.6`. No authored integration changed; no new Credit example or tested payment behavior. See [[source-github-v6-web-sdk-sample-integration]] and [[source-github-paypal-js]].
- **Evidence:** [Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-12-13-b724ff9/manifest.json) · [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/8c60d0d--b724ff9/comparison.json) · [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/8c60d0d--b724ff9/diff.patch).

## `default-branch@8c60d0d` - Nequi and PSE Address Validation (2026-11-11)

- **Transition:** `c4333b444368a67ad54fa4786fccb57021c5abdd` -> `8c60d0d0ba7f26f1cb509e7dc66d82da43cf894a` on `main`; approved focused delta on November 30, 2026, work item `github-46ae892976299d9f4d10`.
- **Change and impact:** Both HTML examples now reject an empty trimmed `addressLine2` before SDK validation, order creation, and session start. Both already forwarded that field in session data. No change to markup, server, React, SDK dependencies, payment completion, or production requirements was established.
- **Evidence and scope:** Two changed files and their prior versions read fully, 314 unchanged retained files verified, all history preserved. No browser or payment execution. Updated the APM concept, cumulative source/changelog, company, index and logs; no new source page.
- **Evidence:** [Snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-30-8c60d0d/manifest.json) · [Exact comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/c4333b4--8c60d0d/comparison.md) · [Comparison manifest](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/c4333b4--8c60d0d/comparison.json) · [Patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/c4333b4--8c60d0d/diff.patch).

## `default-branch@c4333b4` - Fastlane 3DS And Expanded Local Methods (2026-10-30)

- **Transition:** `a318bcf7cb8a458b180df553ab459db3a5a79586` -> `c4333b444368a67ad54fa4786fccb57021c5abdd` on `main`, collected/ingested November 3, 2026. Approved full additive mode with focused reading; work item `github-4108c3990b081a22a6e2`.
- **Reading/evidence:** 59 changed current files, affected prior files and supporting dependencies read fully; generated inventories, unchanged files and duplicated patch verified mechanically. Current 316-file / 1,150,559-byte snapshot and prior 264 files verified by size/SHA-256/Git blob identity. Git-aware changes: 52 additions, four renames, three modifications; 257 unchanged. No whole-repository or complete 591-path semantic-read claim.
- **Fastlane:** original four files move unchanged into `recommended/`; advanced 3DS checks token eligibility before `show()`, gates enriched nonce on succeeded authentication and possible/yes liability shift, then uses the existing order route. Ineligible cards continue with the original token. Demo amount USD 205 matches the unchanged default cart. README requires production server-side outcome confirmation; no new server enforcement, React wrapper or tested liability shift.
- **Local methods:** 24 new HTML/JS examples expand implementation count 46 -> 70, with sandbox country/currency eligibility, name/email fields, `auto` presentation, auto-completion order instruction and method-specific extra session data. PSE adds BIC plus identification/phone/address; Nequi omits BIC; other extra phone/tax/ID contracts are in the cumulative source. Three methods enlarge demo carts; comments are not verified production thresholds.
- **Limits/contradictions:** popup/name-only README guidance remains incomplete; all new approval handlers display success after retrieval without checking payment status. No transaction-level duplicate-submit lock or runtime/browser/payment proof. Six historical explicit-capture paths remain unchanged, along with prior saved-payment, ACH, vault and documentation warnings.
- **Unchanged:** React/server implementations, saved-payment examples and package manifests; no new `paypal-js` release, React flow, dependency or proven availability inferred.
- **Updated:** concept-first Fastlane/APM/Checkout additions, cumulative source and this ledger, company/catalog/logs. Historical raw references and all older commit sections preserved; source_count unchanged.
- **Evidence:** [snapshot](../../../../raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-11-03-c4333b4/manifest.json), [comparison](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a318bcf--c4333b4/comparison.json), [patch](../../../../tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/a318bcf--c4333b4/diff.patch). See [[source-github-v6-web-sdk-sample-integration]].

## `default-branch@a318bcf` - Direct PayPal Saved Payment Methods (2026-09-29)

| Ref | Prior SHA | Current SHA | Ingest mode |
| --- | --- | --- | --- |
| `main` | `bb23e7c63305a872326f43c3d52c5edd53e20b43` | `a318bcf7cb8a458b180df553ab459db3a5a79586` | Full additive; approved option-1 focused reading |

Collected/ingested October 4, 2026. Two added and twelve modified retained files, 250 unchanged, no deletion. All changed files and twelve prior versions plus affected dependencies read fully; 262 prior and 264 current file hashes verified. The full 537-path assignment was not semantically reread; immutable inventories, packet and earlier wiki history are preserved.

### New and changed behavior

- Adds a static direct-PayPal returning-buyer preview/edit page using `paypal-saved-payment-methods`, its custom element and `createPayPalEditSavedPaymentSession({ commit: false, ... })`.
- Client-token route accepts `target_customer_id` or a `vault_id` claim; a `B-`-prefixed ID selects `billing_agreement_id`. This is distinct from Braintree's preferred-token/nonce path.
- Editing creates an order without a vault ID, stores the approved ID and captures it on Submit Order. Direct submission includes the vault ID and avoids recapture if Create Order returned `COMPLETED`; customer-ID-only configuration requires approval first.
- Save-payment response exposes payment-token/customer IDs for local testing, with an explicit production server-side-storage warning; actual database persistence remains empty.
- Core dependency range `^10.0.1` -> `^11.2.0`; React wrapper `^10.5.0` -> `^10.5.2`. TypeScript button guards become early returns, lint/tool ranges advance, and two iframe examples move Node 20 -> 22. No new React saved-method page or wrapper is established.

### Findings and limits

- HTML's either-ID/not-both instruction is not enforced; blank/both inputs can reach the token endpoint.
- Failed/ineligible reinitialization can leave the earlier visible element/session; overlapping initialization has no generation guard. No browser reproduction was performed.
- Server has no inspected customer-authentication/ownership binding; identifier display, empty persistence, unchecked "captured" labels and fresh per-request UUIDs are not production security, settlement or duplicate-payment guarantees.
- The September 27 direct-v6 frontend-gap analysis now has a dated sample-code update; historical findings remain, while typed/React parity, eligibility and live behavior remain unproven.
- Changed test and lockfile are excluded under existing policy. No runtime, payment, build or browser test; no registry or collection-policy change.

Updated source sections: latest identity, evidence boundary, new saved-method flows, token handoff, limitations and exact evidence. Concepts: [[paypal-checkout]], [[paypal-vault]]. Company/index/logs and the dated [[analysis-paypal-v5-v6-returning-buyer-frontend-gap]] updated; company source count unchanged.

**Evidence:**

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-10-04-a318bcf/manifest.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/bb23e7c--a318bcf/comparison.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/bb23e7c--a318bcf/diff.patch`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9765a512.md`

## `default-branch@bb23e7c` - ACH Wallet and Card Name (2026-09-17)

| Ref | Prior SHA | Current SHA | Ingest mode |
| --- | --- | --- | --- |
| `main` | `de90a89c90b06421ca34241e7162236e2b04fd79` | `bb23e7c63305a872326f43c3d52c5edd53e20b43` | Full additive; approved focused-reading exception |

Collected and ingested September 19, 2026. Three added files and 62 modified files; 197 unchanged retained files verified by hash. Full reads covered all changed files, prior versions, and affected dependencies, not all 532 default assigned paths. Prior baselines remain in the cumulative source.

### New and changed behavior

- Adds HTML ACH Wallet using a browser-safe client token, `bank-ach-payments`, `ach` eligibility, `standardEntryClassCode: "WEB"`, and `connect()` with a lazy create-order callback.
- Adds `POST /paypal-api/checkout/orders/:orderId/capture-ach-wallet`: get order, construct/log a consent record, then capture. Environment guidance now includes ACH Wallet for domain configuration.
- Adds optional name fields to HTML recommended/3DS/save-card and React one-time/save-card examples. One-time React validation accepts an empty name but rejects a populated invalid name.
- Changes all 46 local-method HTML examples from popup to auto presentation, retaining their separate explicit-capture and auto-completion strategies.
- Raises declared React wrapper range `^10.4.0` to `^10.5.0` and Server SDK range `^2.4.0` to `^2.5.0`. These are dependency declarations, not exact package release ingests.

### Findings and limits

- ACH consent storage is console logging only; the capture handler does not locally enforce the documented APPROVED status. Optional bank fields are asserted, not validated. No compliance or settlement proof.
- ACH eligibility uses USD 100 while the empty order request creates the USD 205 default cart; reconcile before use.
- React save-card success does not include the final payment-token exchange. This gap predates the update; HTML performs the exchange but database persistence is still a placeholder.
- Shared LPM guidance still says popup while HTML code requests auto. React LPM wrapper typing remains a separate package boundary.
- No React ACH Wallet example or changed Apple Pay/Google Pay/subscription implementation is established.

Updated source sections: evidence boundary; card/vault scope corrections; new ACH, name-field, presentation, dependency and limitation sections. Concepts: new [[paypal-ach]], plus [[paypal-checkout]], [[paypal-apm]], [[paypal-expanded-checkout]], and [[paypal-vault]]. Company, index and logs updated; source count unchanged.

**Evidence:**

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-09-19-bb23e7c/manifest.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/de90a89--bb23e7c/comparison.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/de90a89--bb23e7c/diff.patch`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/ingest-review-9b81f89d.md`

## `default-branch@de90a89` - Basic Apple Pay Delta (2026-08-29)

| Ref | Prior SHA | Current SHA | Ingest mode |
| --- | --- | --- | --- |
| `main` | `b5f2df209b0bfd10b1a3cde600088ddf21e43523` | `de90a89c90b06421ca34241e7162236e2b04fd79` | Delta |

### Payment behavior

- Adds a Basic Apple Pay one-time-payment example using a browser-safe client token, `basic_apple_pay` eligibility, and `createBasicApplePayOneTimePaymentSession()`.
- PayPal's session drives merchant validation, payment-method selection, and authorization through `start()`; the Basic page does not load Apple's separate JavaScript SDK.
- The merchant server still creates the PayPal order and captures the approved `orderId`.
- Existing recommended and purchase-with-vault Apple Pay examples remain merchant-driven and unchanged.

### React and dependency changes

- Upgrades `@paypal/react-paypal-js` from `^10.1.0` to `^10.4.0` and adds `@types/applepayjs ^14.0.9`.
- Changes the React capability guard from optional `window.ApplePaySession` access to a guarded native `ApplePaySession` global.
- Updates React, router, Vite, lint, formatting, Dotenv, and Node development dependencies.
- Keeps `@paypal/paypal-server-sdk ^2.4.0`; no server route implementation changed.

### Evidence and impact

The generated comparison contains eight retained path changes with no evidence gaps or unclassified changes. The update adds one alternative Apple Pay orchestration contract and does not establish merchant enablement, regional availability, or production eligibility.

**Updated wiki areas:** cumulative repository source; PayPal Apple Pay concept; PayPal company and provider index.

**Evidence:**

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/manifest.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b5f2df2--de90a89/comparison.json`
- `tracking/github/repos/paypal/v6-web-sdk-sample-integration/comparisons/default-branch/b5f2df2--de90a89/diff.patch`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/components/applepayPayments/basicOneTimePayment/html/src/app.js`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-30-de90a89/files/client/prebuiltPages/react/package.json`

## `default-branch@b5f2df2` - Full Baseline (2026-07-15)

| Ref | Prior reviewed SHA | Current SHA | Ingest mode |
| --- | --- | --- | --- |
| `main` | `dd9ef8a53c71d9d2107ad94c23b73b62f9811258` | `b5f2df209b0bfd10b1a3cde600088ddf21e43523` | Full |

The accepted capsule contains 257 selected files and 11 policy exclusions. It is the first collector-managed baseline, so no generated commit comparison exists for the prior manually reviewed SHA.

### Major additions since the legacy review

- React/TypeScript multi-flow application using `@paypal/react-paypal-js@10.1.0` with explicit sandbox environment.
- Fastlane member and guest checkout using browser-safe client tokens and single-use card tokens.
- Google Pay 3DS flow that closes the Google sheet before starting payer action.
- Apple Pay purchase-with-vault example.
- Expanded Node routes for products, order retrieval, eligibility, subscriptions, and multiple order shapes.
- Local-payment-method catalog expanded from six retained European examples to 46 method implementations.
- Complete HTML, configuration, and sandboxed-iframe sources around the previously selected JavaScript files.

### Existing-flow changes

- Common request helpers add response-status checks and clearer failures.
- Server order creation accepts validated `intent` and optional `processingInstruction` values.
- Apple Pay, Card Fields, Google Pay, Guest Payments, PayPal, Venmo, Messages, and subscription samples receive supporting documentation or implementation refinements.
- The current local-method README introduces a shared auto-completion claim that conflicts with six explicit-capture implementations; the cumulative source records the discrepancy.

### Evidence and impact

This is a broad architecture and payment-behavior expansion, justifying full ingest. The sample proves code patterns at this SHA but does not prove merchant eligibility or current production availability.

**Updated wiki areas:** cumulative repository source; PayPal Checkout; APMs; Fastlane; Apple Pay; Google Pay; Vault; Subscriptions; PayPal company and provider index.

**Evidence:**

- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/manifest.json`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/README.md`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/prebuiltPages/react/README.md`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/client/components/localPaymentMethods/README.md`
- `raw/github/paypal/v6-web-sdk-sample-integration/snapshots/2026-08-04-b5f2df2/files/server/node/src/routes/index.ts`

## Historical Reviewed Baseline - `dd9ef8a` (reviewed 2026-04-17)

The initial manual review retained 36 files covering PayPal one-time payment and advanced presentation modes, PayPal and card vaulting, Card Fields and 3DS, Venmo, Apple Pay, Google Pay, Guest Payments, Messages, subscriptions, ACH, SEPA, and six European local methods.

This evidence remains valid only as commit-qualified historical context. It was not collected through the current immutable snapshot system.

**Evidence:**

- `raw/github-paypal-v6-samples.md`
- `raw/github-paypal-v6-samples/`
