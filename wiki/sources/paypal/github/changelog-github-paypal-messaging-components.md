---
title: "GitHub changelog: paypal/paypal-messaging-components"
type: source
date_ingested: 2026-08-29
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/manifest.json"
  - "github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/manifest.json"
  - "github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/manifest.json"
tags: [paypal, pay-later, paypal-credit, messaging, changelog, github-repository]
---

## Overview

Package-qualified release history for `paypal/paypal-messaging-components`. Durable implementation behavior belongs in [[source-github-paypal-messaging-components]]; this page records version transitions and their evidence.

## Unreleased `default-branch@95a481d` (ingested 2026-12-27)

- **Transition:** `develop` from `0fc759aae00e69952f6815d53ce47cc3f17495b8` to `95a481d9f5e99eca726867c6b9d0adac18d4c74e`; focused delta `github-778e7166ff88660a4341`. Four retained files modified, 723 unchanged.
- **Changes:** `af819f0` renames the German long-term offer amount to `Nettokreditbetrag` / `Net Credit Amount`. `95a481d` moves a collapsed caret from a currency suffix to the end of the number on Backspace, leaving selections and in-number edits alone.
- **Impact:** Presentation and editing only. No merchant migration or change to APR, qualification or payment execution. `@paypal/messaging-components@1.101.0` remains the accepted release. See the German offer and calculator section in [[source-github-paypal-messaging-components]] and [[paypal-pay-later]].
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/0fc759a--95a481d/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/0fc759a--95a481d/diff.patch), [German offer](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/content/offers/DE/long_term.json), [English offer for Germany](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/content/offers/DE/long_term_en.json), [locale.js](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/src/components/modal/v2/lib/locale.js), [Calculator.jsx](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-27-95a481d/files/src/components/modal/v2/parts/Calculator.jsx).

## Unreleased `default-branch@0fc759a` (ingested 2026-12-13)

- **Transition:** `develop` from `8ebcac2c65950900a2a4db6984d6bf94bcd1447d` to `0fc759aae00e69952f6815d53ce47cc3f17495b8`; approved focused delta `github-bb4141d93c0a45a40c0c`. One retained addition, 22 modifications and 704 unchanged; two exact-SHA supplemental files.
- **Changes:** Mixed qualifying APR offers fall back to their individual zero- or nonzero-APR text when the offer lacks mixed copy. A shared inline Spending Power card replaces the short-/long-term fixed prequalification CTA and adds the product-list entry outside checkout. Eight message templates update or add prequalification copy; eight Pay Monthly templates remove Oregon from both versions of the exclusion wording.
- **Impact:** All 18 changed content files were fully read. Package metadata and upstream changelog are unchanged; `1.101.0` remains the accepted release. No new merchant API, runtime test result, rollout or current eligibility is inferred.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-12-13-0fc759a/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/8ebcac2--0fc759a/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/8ebcac2--0fc759a/diff.patch), [supplement](../../../../raw/github/paypal/paypal-messaging-components/supplements/2026-12-13-0fc759a-e5f0d820/manifest.json), [attachment](../../../../tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-bb4141d93c0a45a40c0c/attachment.json). See [[source-github-paypal-messaging-components]].

## Unreleased `default-branch@8ebcac2` (ingested 2026-11-29)

- **Transition:** `develop` from `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9` to `8ebcac2c65950900a2a4db6984d6bf94bcd1447d`; approved focused delta `github-108f7a1c9071b4244e74`. Six retained files modified and 720 unchanged. The separate upstream comparison identifies 26 policy-excluded test paths outside the retained-path packet.
- **Changes:** message refresh forwards existing `integrationType` when a tracked prop triggers re-render; four UK text layouts adjust compact fallback and headline wrapping; the v2 modal PayPal logo becomes a data-URL image with alt text. Header, close icon and Escape behavior remain unchanged in source.
- **Impact:** no identified new public merchant prop, dependency, checkout or React API change. The package manifest and upstream changelog are unchanged; stable `1.101.0` is unaffected. No claim of hosted rollout, screen-reader results, changed eligibility or financing terms.
- **Updated:** Pay Later concept, cumulative source and changelog, PayPal company/index and logs. Earlier release and unreleased history preserved.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-29-8ebcac2/manifest.json), [exact-ref comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/b0a201e--8ebcac2/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/b0a201e--8ebcac2/diff.patch). See [[source-github-paypal-messaging-components]].

## Unreleased `default-branch@b0a201e` (ingested 2026-11-03)

- **Transition:** released `1.101.0` SHA `f1092bb9c89377399bed184a786fde81bfa8b901` -> `develop` SHA `b0a201e92d95a384c2af1ceb9ab25583a0fc4df9`; work item `github-35bb69190c7798090909`, approved focused-reading delta. Six retained files modified, 720 unchanged; 58 changed upstream tests explicitly excluded under existing policy.
- **Changes:** ShortTerm/LongTerm forward server-provided `payerId` into the existing prequalification redirect as `payer_id`, alongside offer and xprops amount. ShortTerm guards empty schedules and optional timestamps; both FR variants remove schedule arrays while keeping payment instructions. US Credit content updates its new-account date, terms-link host and punctuation, not numeric APR/fee wording.
- **Impact/migration:** internal context and modal presentation/content; no new public prop, checkout/React API or demonstrated eligibility/repayment-rule change. Package metadata and cumulative raw changelog are unchanged at `1.101.0`; no new release, hosted rollout or browser/accessibility/payment result is established.
- **Updated:** concept-first Pay Later facts, additive source and this separate ref ledger, company/catalog/logs; all release history and contradiction warnings preserved. The approved exclusion-inventory repair changes packet dispositions only, not raw evidence, reading selectors or collection policy.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-messaging-components/snapshots/2026-11-03-b0a201e/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/f1092bb--b0a201e/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-messaging-components/comparisons/default-branch/f1092bb--b0a201e/diff.patch), [repair receipt](../../../../tracking/github/repos/paypal/paypal-messaging-components/packet-repairs/github-35bb69190c7798090909/2026-11-03-exclusion-inventory/repair-receipt.json). See [[source-github-paypal-messaging-components]].

## `@paypal/messaging-components@1.101.0` (2026-10-22)

- **Transition:** `1.100.0` -> `1.101.0`, SHA `f1092bb9c89377399bed184a786fde81bfa8b901`; approved serial focused-reading delta with exact-SHA three-file supplement, ingested 2026-10-25. Four retained files modified, 722 unchanged.
- **Changes:** TikTok spending-power/autopay information, conditional ShortTerm InfoSection calls and revised disclosure. Supplement proves H2/paragraph rendering, raw HTML insertion, responsive/dark-mode rules and style-entry wiring.
- **Impact/migration:** informational presentment, not a guaranteed credit line, new merchant editing API or payment integration. Local paragraph sanitization is absent; upstream trust/exploitability not established. Package version-only; no dependency migration. No compiled/hosted, browser, accessibility or payment test result.
- **Updated:** additive source/history, supplement/raw navigation, concept, company/catalog/logs. Older history and the older disclosure-style boundary preserved.
- **Evidence:** [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-f1092bb/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.101.0/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.101.0/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.100.0--1.101.0/comparison.json), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.100.0--1.101.0/diff.patch), [supplement](raw/github/paypal/paypal-messaging-components/supplements/2026-10-25-f1092bb-8f31dd39/manifest.json), [attachment](tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-68fe35a7162ca6bf6502/attachment.json). See [[source-github-paypal-messaging-components]].

## `@paypal/messaging-components@1.100.0` (2026-10-22)

- **Transition:** `1.99.1` -> `1.100.0`, SHA `ab6c48b676bfdc439cb128f0a36ba920a6cc10d2`; approved serial focused-reading delta, ingested 2026-10-25. Thirty-six retained files modified, 690 unchanged.
- **Changes:** nonempty inline click/apply/render strings enter optional message props and logger trackingDetails; UK cashback content/conditional rendering and responsive mutation/CSS changes; FR readable disclosure links and US Pay Monthly copy.
- **Impact/migration:** callback `new Function` behavior predates this delta. Source-level tracking metadata is not tested network/server behavior. No dependency or merchant API migration. UK GBP100+ versus over-GBP100 wording and US visible-MN versus absent Minnesota screen-reader expansion are unresolved source contradictions. Regional/campaign copy does not prove current terms or eligibility; excluded modal SCSS remains a limit.
- **Updated:** additive source/history/raw references, concept, company/catalog/logs. All older version knowledge retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-ab6c48b/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.100.0/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.100.0/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.1--1.100.0/comparison.json), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.1--1.100.0/diff.patch). See [[source-github-paypal-messaging-components]].

## `@paypal/messaging-components@1.99.1` (2026-10-15)

- **Transition:** `1.99.0` -> `1.99.1`, SHA `a85a51e837f8e4cccaacb5519a30b255285ea4ec`; serial delta with approved focused reading, ingested 2026-10-25.
- **Changes:** AT/DE attribution, credit warnings and disclosures; conditional PayIn1 warning; Tile explicit-label/hidden-column removal; US Apple-wallet single-purchase and virtual-card wording/links. Fifteen retained files modified, 711 unchanged.
- **Impact/migration:** presentation and content, not new eligibility, credit rules or merchant Apple Pay/checkout/React APIs. Package changes only version. Shared modal SCSS remains excluded; runtime/accessibility/hosted outcomes untested.
- **Updated:** additive source and raw links, Pay Later concept, company, catalogs/logs; older release knowledge retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-messaging-components/snapshots/2026-10-25-a85a51e/manifest.json), [release](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.1/2026-10-25/manifest.json), [notes](raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.1/2026-10-25/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.0--1.99.1/comparison.json), [patch](tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.99.0--1.99.1/diff.patch). See [[source-github-paypal-messaging-components]].

## `@paypal/messaging-components@1.99.0` (2026-10-08)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/messaging-components` | `1.98.0` | `1.99.0` | `6c5b6649b08abbfd47e9e35029823bc278b4bb74` | Delta, approved focused reading |

**Important findings:** Both short-/long-term prequalification CTAs forward their xprops amount through the existing hook and redirect helper; URL query encoding/filtering and token navigation remain. Calculator title becomes the associated input label, decorative label text becomes aria-hidden, and the previous empty-US-input aria-label branch is removed. Offer headings change h4 to h3. Header shortcut metadata is removed without changing close click handlers. Legacy disclaimer options are deduplicated by resolved entry index, preferring exact tag matches over fallback matches.

**Developer or merchant impact:** Additional context for an existing prequalification flow, not first support or a qualification decision. Amount is read from `useXProps()`, not a new calculator-local-value read. Deduplication is opt-in on the legacy disclaimer caller, not global equal-text deduplication or a v2-renderer change. Authored accessibility semantics do not establish tested VoiceOver results. Assembly `@paypal/sdk-release@5.0.582` pins this version; independent implementation reading now closes its earlier evidence gap, not the hosted-rollout boundary.

**Migration action:** No detected merchant API or dependency migration; package changes only version. Runtime QA should check prequalification amount context, calculator naming, heading navigation and disclaimer output. Those checks were not run. Removing `aria-keyshortcuts` is not evidence that Escape handling was removed elsewhere.

**Updated source sections:** additive `1.99.0` amount/accessibility behavior, scope and raw navigation; Pay Later concept first, then source/changelog, company/catalog/logs; dated resolution notes on prior assembly gap references. All older release knowledge preserved.

**Evidence boundary:** 11 modified retained files, zero added/removed and 715 unchanged; 726-file snapshot. Fully read nine changed implementation files, current package, affected prior code, two supporting helpers plus server export, release records, new changelog section and authored comparison. Mechanically verified manifest/packet inventories and unchanged changelog suffix under the approved focused-reading exception. All 120 upstream paths classified: 11 retained, 109 excluded, including generated distributions, tests/snapshots and two modal SCSS paths. No build/browser/visual/screen-reader/payment execution, raw/policy/code change, commit or push.

**Evidence:**

- Snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/manifest.json`
- Release and notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.0/2026-10-15/manifest.json`, `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.99.0/2026-10-15/release-notes.md`
- Comparison, detail and patch: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/comparison.json`, `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/comparison.md`, `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.98.0--1.99.0/diff.patch`
- Prequalification: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/lib/utils.js`
- Calculator: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/components/modal/v2/parts/Calculator.jsx`
- Disclaimer selector: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-15-6c5b664/files/src/server/message/parts/MutatedText.jsx`

See [[source-github-paypal-messaging-components]] for complete implementation context and additional exact raw links.

## `@paypal/messaging-components@1.98.0` (2026-09-28)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/messaging-components` | `1.97.0` | `1.98.0` | `a639ec71494d3278684f5896017a426ed1fbfcd1` | Full additive, approved focused reading |

**Important findings:** Canadian English/French long-term message dispatch, modal/product-list expansion and checkout offer content; explicit CAD/CA currency display; FR/AT/DE credit-warning copy and responsive layouts; conditional FR modal warnings; corrected forward-Tab wrap condition; lowercased country class on the modal body.

**Developer or merchant impact:** Presentment expands existing Canadian localization, not a first launch or qualification change. Removed French account-required wording and revised Canadian regional-rate copy are authored content, not proof of relaxed eligibility or current financing terms. Cross-border AT/DE account disclaimers remain. This repository does not add a PayPal JS/React checkout or saved-payment wrapper.

**Migration action:** No detected merchant public-API or dependency migration; package manifest changes only its version. Check narrow warning banners, localized currency output and reverse-Tab navigation in runtime QA. Country-class insertion alone does not establish the final modal color. These checks were not run.

**Updated source sections:** additive `1.98.0` Canadian presentment, warnings and navigation; latest-version and raw navigation; Pay Later concept first, then cumulative source/changelog, company, index and logs. All `1.95.1`, `1.96.0` and `1.97.0` history remains preserved.

**Evidence boundary:** 16 added, 133 modified, no removed and 577 unchanged retained files; 726-file current snapshot. Full mode follows the approved capsule count budget 720 to 760, not a breaking API finding. Fully read all changed current implementation/content, affected prior files, new changelog section and complete comparison. Manifests, 2,957 upstream dispositions and unchanged cumulative history checked mechanically under the specific exception. Excluded modal stylesheet aggregation and source-only accessibility/layout evidence remain limitations; no build, browser, visual, screen-reader or payment test, commit or push.

**Evidence:**

- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.98.0/2026-10-04/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.98.0/2026-10-04/release-notes.md`
- Snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.97.0--1.98.0/comparison.json`
- Comparison detail: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.97.0--1.98.0/comparison.md`
- Tab guard: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/components/modal/v2/lib/utils.js`
- Canadian dispatch: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/locale/CA/mutations/index.js`
- FR warning/disclosure: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/content/modals/FR/short_term_en.json`
- Shared warning wrapping: `raw/github/paypal/paypal-messaging-components/snapshots/2026-10-04-a639ec7/files/src/server/message/mediaQueries.js`
- Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-93c29d33.md`

## `@paypal/messaging-components@1.97.0` (2026-09-17)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/messaging-components` | `1.96.0` | `1.97.0` | `39769bc09150879c1e85d3f5ae27a516279f652a` | Full additive, approved focused reading |

**Important findings:** Replaces the `view-edit-fi` page-type enum with `view-edit-funding-instrument`; introduces inline disclosure state and iframe presentation for flagged modal content; forwards link URLs to native-webview click callbacks; adds ES/IT borrowing-cost warning copy and layout adjustments; changes v2 default text size from 14px to 12px.

**Developer or merchant impact:** The removed page-type value now warns and resolves to undefined, without aliasing or throwing in that branch. Apple Wallet-named modal JSONs opt into inline disclosures through string `"true"`; any supplied view with the flag activates array-link interception. The supplemental component supplies a Back button and iframe, not merchant Apple Pay checkout or native-host implementation. ES/IT changes are presentation evidence, not legal-compliance or eligibility proof.

**Migration action:** Replace the old page-type string where used. Explicit v2 text size 14 remains accepted. Check narrow banners, inline-link accessibility wording and host disclosure behavior in runtime QA; source inspection is not evidence that those checks passed. The URL formatter rewrites selected HTTPS PayPal origins but returns other URLs unchanged, so do not treat it as a rejection allowlist. Package dependencies are unchanged.

**Updated source sections:** added `1.97.0` page type, disclosures and layout; updated latest/version-qualified navigation, Pay Later concept, company, provider index and logs. Preserved the `1.95.1` baseline and `1.96.0` section.

**Evidence boundary:** 2 added, 55 modified, zero removed and 653 unchanged retained files. User approved full mode after manual review found an incompatible enum change missed by the packet's public-API classifier. The focused-reading exception remains specific to this item: changed implementation/content and affected prior versions fully read; unchanged inventories/history hash-verified. Two separately approved exact-SHA supplemental files close the disclosure-component gap without modifying the snapshot or future policy. The stylesheet aggregation file, upstream tests and distributions remain excluded; no build, runtime, screen-reader, visual or deployed-behavior proof is claimed.

**Evidence:**

- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.97.0/2026-09-20/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.97.0/2026-09-20/release-notes.md`
- Snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.96.0--1.97.0/comparison.json`
- Comparison detail: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.96.0--1.97.0/comparison.md`
- Page-type validation: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/library/zoid/message/validation.js`
- Inline links: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-39769bc/files/src/components/modal/v2/parts/InlineLinks.jsx`
- Supplement: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/manifest.json`
- Disclosure component: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/files/src/components/modal/v2/parts/Disclosure.jsx`
- Disclosure stylesheet: `raw/github/paypal/paypal-messaging-components/supplements/2026-09-20-39769bc-70608700/files/src/components/modal/v2/styles/components/_disclosure.scss`
- Attachment: `tracking/github/repos/paypal/paypal-messaging-components/evidence-attachments/github-d20af06106d6d3e9a2b7/attachment.json`
- Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-d20af061.md`

## `@paypal/messaging-components@1.96.0` (2026-09-03)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/messaging-components` | `1.95.1` | `1.96.0` | `a682a8d6689f308155da4cca9521265d9e156b03` | Delta, approved focused reading |

**Important findings:** Calculator input-error relationships and empty-US-input labeling; localized loading announcements and busy state; decorative shimmers hidden from assistive technology; financing-plan headings; a PayPal/PayPal Credit logo text alternative in the legacy renderer. Adds US Apple Wallet-named Pay Monthly/Pay in 4 modal JSONs and v2 demonstration fixtures. Changes v2 flex height from `100%` to `100vh`.

**Developer or merchant impact:** More explicit accessibility semantics in authored source, not independently verified screen-reader behavior. Apple modal copy describes single-use virtual-card financing, not a merchant Apple Pay API or eligibility change. V2 fixture content is development evidence, not live product/market availability.

**Migration action:** No merchant API migration identified. Runtime dependencies remain unchanged; `jest-image-snapshot` changes from `^6.5.2` to an exact development pin `6.5.2`. Standalone demo guidance adds `features=useRenderV2Message`; supporting demo/test scripts are policy-excluded and were not run.

**Updated source sections:** added `1.96.0` accessibility/content delta and version-qualified use; updated Pay Later concept, PayPal company, provider index and logs. Prior `1.95.1` knowledge preserved.

**Evidence boundary:** 41 added, 25 modified, zero removed and 642 unchanged retained files. User-approved exception for this item: changed implementation/content and prior affected versions read fully; manifests and unchanged changelog history checked mechanically. No claim of complete upstream-repository reading, CSS visual parity, runtime testing or deployed behavior. At the time of this ingest, `1.97.0` remained queued; its subsequent ingest is recorded separately above.

**Evidence:**

- Release record: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.96.0/2026-09-20/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.96.0/2026-09-20/release-notes.md`
- Snapshot: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.95.1--1.96.0/comparison.md`
- Comparison manifest: `tracking/github/repos/paypal/paypal-messaging-components/comparisons/messaging-components/1.95.1--1.96.0/comparison.json`
- Calculator: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/components/modal/v2/parts/Calculator.jsx`
- Logo text alternative: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/src/server/message/index.jsx`
- Apple modal: `raw/github/paypal/paypal-messaging-components/snapshots/2026-09-20-a682a8d/files/content/modals/US/PL2GO/apple_wallet_short_term.json`
- Review: `tracking/github/repos/paypal/paypal-messaging-components/ingest-review-c9338f57.md`

## `@paypal/messaging-components@1.95.1` (2026-08-25)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/messaging-components` | Initial baseline | `1.95.1` | `2bdaf940cdb0dcd29a8a3bc992eea975798d6d00` | Full |

**Important findings:** Established the first policy-controlled full baseline for the web Messaging Components runtime. The release filters qualifying offers before term sorting, validates numeric payment counts, makes country-specific sort direction explicit, preserves default APR disclaimer fallback, and guards modal event delivery when the target window is absent.

**Developer or merchant impact:** The changes make long-term offer ordering and disclaimer selection deterministic for already-returned offers and reduce a modal event failure. They do not alter or prove upstream buyer qualification, merchant enablement, or country availability.

**Migration action:** No API migration is identified. Consumers should keep package and combined-SDK versions separate: `@paypal/sdk-release@5.0.569` records Messaging Components `1.94.0`, while this independently released package baseline is `1.95.1`.

**Updated source sections:** merchant integration surface; message and modal lifecycle; rendering and style contracts; `1.95.1` offer processing; Pay Later concept and PayPal company summary.

**Evidence boundary:** This is an initial baseline with no prior managed snapshot comparison. The retained capsule excludes tests, and source-level Venmo logo rendering is not Venmo checkout or Pay Later eligibility evidence.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.95.1/2026-08-28/manifest.json`
- Release notes: `raw/github/paypal/paypal-messaging-components/releases/messaging-components/1.95.1/2026-08-28/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/manifest.json`
- Package manifest: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/package.json`
- Upstream changelog: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/CHANGELOG.md`
- Offer terms table: `raw/github/paypal/paypal-messaging-components/snapshots/2026-08-28-2bdaf94/files/src/components/modal/v2/parts/TermsTable.jsx`
