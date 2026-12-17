---
title: "GitHub changelog: paypal/paypal-js"
type: source
date_ingested: 2026-07-30
date_updated: 2026-12-17
original_format: github-repo
raw_files:
  - "github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-12-12-7ffa7e5/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-24-21435c2/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-11-f58396a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/manifest.json"
  - "github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/manifest.json"
  - "github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-09-13-b304434/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-08-30-1246244/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-3caece5/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json"
  - "github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json"
tags: [paypal, javascript-sdk, react, npm, changelog, github-repository]
---

## Overview

Chronological release synthesis for the independently versioned packages in `paypal/paypal-js`. Detailed implementation knowledge belongs in [[source-github-paypal-js]] and the linked immutable snapshots.

## Repository change set: `9ff5746` (2026-12-16 UTC)

| Package release | From | SHA | Ingest mode |
| --- | --- | --- | --- |
| `@paypal/paypal-js@12.0.0` | `11.3.1` | `9ff574656b84fb5714c7da7b34f1eb2d6814307d` | Full additive |
| `@paypal/react-paypal-js@11.0.0` | `10.6.2` | `9ff574656b84fb5714c7da7b34f1eb2d6814307d` | Full additive |

Ingested December 17 as one approved focused-reading work item, `github-9cdbc1428b0c14c7ba10`. Both ESM-only roots now expose the Web SDK v6 surface. Core moves v5 loaders and types to `/sdk-v5`, keeps the CDN v5 path, and tightens pending DOM script reuse by origin, path and namespace. React moves v6 helpers to `/server`, v5 components to `/sdk-v5`, and raises its core dependency to `^12.0.0`. Deprecated `/sdk-v6` aliases still share the replacement targets. Existing Venmo stories update their imports; no new vault capability, merchant enablement, or payment runtime was verified. See [[source-github-paypal-js]] and [[paypal-checkout]] for the migration and the namespace cache boundary.

Evidence: [shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-17-9ff5746/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/12.0.0/2026-12-17/manifest.json), [core notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/12.0.0/2026-12-17/release-notes.md), [core comparison manifest](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.3.1--12.0.0/comparison.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/11.0.0/2026-12-17/manifest.json), [React notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/11.0.0/2026-12-17/release-notes.md), and [React comparison manifest](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.2--11.0.0/comparison.json).

## Repository change set: `7ffa7e5` (2026-12-11 UTC)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.3.0` | `11.3.1` | `7ffa7e56246a9736bcd829c03df06b253fb8f25c` | Delta |
| `@paypal/react-paypal-js` | `10.6.1` | `10.6.2` | `7ffa7e56246a9736bcd829c03df06b253fb8f25c` | Delta |

`@paypal/paypal-js@11.3.1` and `@paypal/react-paypal-js@10.6.2` were ingested December 12 as one approved focused delta, `github-9d06c2ccbc41c20b3e5e`. Core fixes v6 declaration checks without changing the optional argument contract. React switches the existing Credit save-payment hook to the dedicated Credit factory and fixes React 19 JSX return types; its core dependency is now `^11.3.1`. See [[source-github-paypal-js]] and [[paypal-checkout]] for the integration boundary. No new saved-payment editing wrapper, eligibility claim, or payment execution was verified. Both package histories remain intact.

Evidence: [shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-12-12-7ffa7e5/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.1/2026-12-12/manifest.json), [core notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.1/2026-12-12/release-notes.md), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.3.0--11.3.1/comparison.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.2/2026-12-12/manifest.json), [React notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.2/2026-12-12/release-notes.md), and [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.1--10.6.2/comparison.json).

## Repository change set: `03cb21a` (2026-10-23 UTC)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/react-paypal-js` | `10.6.0` | `10.6.1` | `03cb21a40d22c7685690a1fdc28015c505700a1b` | Delta |

Package-qualified release `@paypal/react-paypal-js@10.6.1` was collected and ingested November 2 as approved serial item `github-e7a6adbcbec9036c4367`. Core remains independently `11.3.0`, already ingested October 24; no new core release is part of this item.

**Impact:** React raises its core dependency from `^11.2.1` to `^11.3.0`; its own version/changelog change, while all 117 retained React implementation files, package exports and peer ranges remain unchanged. The old range already allowed `11.3.0`, so this raises a minimum rather than pinning a particular installed version or guaranteeing new behavior for every existing installation.

**Inherited behavior and migration:** the retained core files match the ingested `11.3.0` checkpoint: missing-load-event recovery, 60-second per-attempt loader wait, v6 namespace filtering and token-replacement typing remain core findings. Verify dependency resolution/lockfiles and retain loading-error handling; no new React JSX/callback migration, automatic token renewal or saved-payment editing wrapper is introduced. Hosted SDK behavior, merchant eligibility and permanent vault storage remain separate evidence boundaries.

**Updated knowledge:** [[paypal-checkout]] first; additive React `10.6.1` source section and grounding, latest package status, company/provider catalog and logs. All older source/changelog sections, warning callouts and raw references retained; source_count unchanged, no new concept or cross-company comparison.

**Reading boundary:** complete cumulative wiki history, changed retained source/metadata, release notes, comparison patch, affected prior code and the prior assigned HTML harness read. Generated manifests/inventories and unchanged raw changelog history verified mechanically under the approved focused scope. All 485 prior/current/core-checkpoint file sizes/SHA-256/Git blob IDs pass. Eight modified retained paths, 153 unchanged; old core changelog and harness not selected now, not proof of deletion. No recorded gaps/unclassified changes or upstream build/browser/payment execution.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.1/2026-11-02/manifest.json), [notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.1/2026-11-02/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.0--10.6.1/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.6.0--10.6.1/diff.patch), [package metadata](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/react-paypal-js/package.json) and [core declaration](../../../../raw/github/paypal/paypal-js/snapshots/2026-11-02-03cb21a/files/packages/paypal-js/types/v6/index.d.ts).

## Repository change set: `21435c2` (2026-10-20 UTC)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.2.2` | `11.3.0` | `21435c291d38bf375abbc60b5207b8fff13fb69d` | Delta |

Package-qualified release `@paypal/paypal-js@11.3.0` was collected and ingested October 24 as approved serial work item `github-0e72035e00894050ad04`. React remains independently `10.6.0` and is not a new release in this work item.

**Impact:** adds the v6 `BaseInstance.updateClientToken(clientToken): void` declaration, documenting replacement for the same client ID/merchant without recreating the instance or sessions. Client-ID-created instances and invalid JWTs are documented throw cases; PayPal JWTs and Braintree-wrapped tokens are accepted by the declared contract. This is typed/hosted-runtime contract evidence, not local implementation or automatic token renewal. The loader doubles its per-attempt timeout from 30 to 60 seconds and only accepts a namespace with a string version starting with `6`, preventing an existing v5 SDK from satisfying v6 success checks.

**Migration:** use server-issued browser-safe replacement tokens with the same identity and handle synchronous errors. Verify the hosted method independently; do not treat client-token replacement as vault-token exchange or View/Edit Saved Payment. Adjust loading UX for the longer wait; explicit-error retries remain capped at two and genuine timeouts still do not auto-retry. Keep namespace/environment options consistent. React's unchanged `^11.2.1` dependency permits `11.3.0`, but does not establish installed resolution or add a React refresh wrapper.

**Updated knowledge:** [[paypal-checkout]] first; additive core 11.3.0 source section, grounding, latest-status table, company/provider catalog and logs. All older source/changelog sections, warning callouts and raw evidence preserved. No new source page, count change or cross-company comparison warranted. The automated API scan misses the new declared method; the source diff is authoritative for that addition.

**Reading boundary:** complete cumulative wiki history, changed retained files, cumulative raw changelog, release notes/comparison and affected prior code read. Generated manifests and packet inventories mechanically checked under the explicit item-specific exception; both snapshots' 322 file sizes, SHA-256 hashes and Git blob IDs pass, with six modified retained paths and 155 unchanged. Release/packet/comparison hashes pass; no unclassified upstream changes or recorded gaps. Tests in the patch are regression intent, not executed results. No build, browser or payment execution.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/manifest.json), [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.2--11.3.0/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.2--11.3.0/diff.patch), [token declaration](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/types/v6/index.d.ts), [namespace helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/dom.ts), and [timeout constants](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/files/packages/paypal-js/src/v6/constants.ts).

## Repository change set: `f58396a` (2026-10-09 UTC)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.2.1` | `11.2.2` | `f58396a4cc57552e475fb198234d8e822c25e6b4` | Delta |

Package-qualified release `@paypal/paypal-js@11.2.2` was collected October 11 and ingested October 12 as approved serial item `github-294704633f9b426cbd53`, after completing the `11.2.1`/React `10.6.0` item.

**Impact:** at the 30-second timeout, a truthy requested namespace now routes through the existing load handler, resolves the loader and marks the script resolved even without an observed load event. If absent, the `11.2.1` rejection/pending-element behavior remains. This existence check does not independently check namespace version/authenticity. Explicit-error retry limits, environment handling, deduplication and payment APIs are unchanged.

**Migration:** upgrade core for this false-timeout case and keep normal failure handling. React remains `10.6.0`; its `^11.2.1` core range permits this patch but does not establish a merchant's installed dependency. No new payment method, Venmo wrapper or saved-method editing contract is introduced here.

**Updated knowledge:** [[paypal-checkout]] first; additive core `11.2.2` source section, package status, company/catalog and logs. Previous sections and contradictions retained; source count unchanged, no cross-company comparison needed.

**Reading boundary:** user-approved focused reading covers complete changed loader, metadata/comparison patch and affected prior code/dependencies. Both inventories verified (324 file hashes/sizes), unchanged cumulative history exact-equal. Three modified retained files, 158 unchanged; two prior paths no longer selected are not upstream deletions. Tests appear in the comparison as intended regression coverage, not executed results. No build/browser/payment test.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/manifest.json), [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.1--11.2.2/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.1--11.2.2/diff.patch), and [loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/files/packages/paypal-js/src/v6/load-script-with-retry.ts).

## Repository change set: `cbec2ba` (2026-10-05)

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.2.0` | `11.2.1` | 2026-10-05 | `cbec2ba41ce51129c28608e772f8112de0772f86` | Delta |
| `@paypal/react-paypal-js` | `10.5.2` | `10.6.0` | 2026-10-05 | `cbec2ba41ce51129c28608e772f8112de0772f86` | Delta |

Package-qualified releases `@paypal/paypal-js@11.2.1` and `@paypal/react-paypal-js@10.6.0` were collected October 11 and ingested October 12 as one approved shared-SHA work item `github-9a59802f1b9e9778125b`.

**Core impact:** 30-second per-attempt timeout replaces the old 15-second timeout/retry behavior. Timeout rejects without inserting another script, retaining the pending element and one shared late-result observer. Manual follow-up calls can reuse it; late success does not resurrect an already rejected promise. Explicit errors still allow two retries with existing backoff/cache busting. Namespace/options consistency remains necessary. Venmo one-time options add `savePayment`; save-only options omit it. The older save-session API and `11.2.0` documentation contradiction remain historical evidence.

**React impact:** dependency becomes core `^11.2.1`. One-time Venmo forwards `savePayment` and recreates the session when it changes. New `VenmoSavePaymentButton`/`useVenmoSavePaymentSession` exports support save-without-purchase using either click-time `createVaultToken()` or an eager `vaultSetupToken`. Approval returns a setup token, not permanent storage. The automated export scan misses these additions; the barrel/type/source diff establishes them.

**Migration:** import from `/sdk-v6`, load `venmo-payments`, check eligibility, keep explicit environment and server-owned order/token orchestration. Complete and verify permanent-token exchange/customer association separately. `isPending` means SDK loading, not a transaction lock; the new hook does not catch token/start rejection into error state. Preserve application-level operation/error handling. See [[source-github-paypal-js]] for code fragments.

> [!warning] Contradiction - historical Venmo availability guidance
> The older docs exclude save-for-purchase-later. This release strengthens wrapper evidence but does not establish deployed runtime, account/product eligibility or native-app support. Preserve the warnings in [[paypal-vault]] and the cumulative source; do not claim PayPal saved-method editing or v5 returning-buyer parity from these Venmo additions.

**Updated knowledge:** concepts [[paypal-checkout]] and [[paypal-vault]] first, additive core/React source sections, company/catalog and logs. No new source page or source-count change; all older releases retained. No cross-company comparison needed.

**Reading boundary:** user-approved focused reading of changed implementation, comparison patches, affected prior source/dependencies and complete wiki history; mechanical inventory and unchanged raw changelog checks. Both snapshots verified (328 file hashes/sizes); 12 added/modified retained paths, 151 unchanged, four prior harness paths no longer selected, not upstream deletions. Two package views do not double the distinct changes. New Storybook Venmo examples remain outside the capsule; older supplements preserved. No upstream test/build, browser, payment or eligibility execution.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.1/2026-10-11/manifest.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.0/2026-10-11/manifest.json), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.2.0--11.2.1/comparison.json), [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.2--10.6.0/comparison.json), [loader](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/paypal-js/src/v6/load-script-with-retry.ts), [Venmo save hook](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/hooks/useVenmoSavePaymentSession.ts), and [save button](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/files/packages/react-paypal-js/src/v6/components/VenmoSavePaymentButton.tsx).

## Repository change set: `d9966e6` (2026-09-28)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.1.1` | `11.2.0` | 2026-09-28 | `d9966e6dd9a5bb880341a7df1809329e82906a41` | Delta |
| `@paypal/react-paypal-js` | `10.5.1` | `10.5.2` | 2026-09-28 | `d9966e6dd9a5bb880341a7df1809329e82906a41` | Delta |

Package-qualified releases `@paypal/paypal-js@11.2.0` and `@paypal/react-paypal-js@10.5.2` were collected October 2 and ingested as work item `github-5b2a7f87f06b9859f5c8`. This is one shared-SHA delta, not two separately processed source units.

**Core impact:** automatic v6 script error/timeout retries, exponential backoff plus jitter, `paypal-sdk-retry` cache busting, failed-script cleanup, and one in-flight chain per namespace. Pure-error sequences allow three attempts; pure-timeout sequences allow two, with 15 seconds per attempt. Mixed failure paths share the attempt counter. A load event without the namespace rejects immediately. Namespace-based deduplication does not isolate differing environment/options, and removed timed-out scripts may still evaluate a late network response. Legacy loading and public payment declarations are unchanged.

**React impact:** dependency becomes `@paypal/paypal-js ^11.2.0`. Selected own-property checks protect v6 provider option forwarding, server eligibility environment/headers/payload, and legacy component namespace resolution. They do not guard every property; the remote-code-execution wording is release-note attribution, not an independently verified security outcome. No new payment method, session API, or returning-buyer saved-payment editing wrapper is added.

**Migration:** keep explicit environment and ordinary own props, use consistent configuration for each namespace, and retain final loading-error handling. SDK retries do not replace server order/capture idempotency or retry policy. Prototype-inherited values cease to work at the selected reads. Existing React providers benefit without a new retry prop. [[source-github-paypal-js]] contains direct-loader and React examples.

> [!warning] Contradiction - retry documentation
> Release notes and the raw core changelog describe five retries and a 10-second timeout; retained constants specify two error retries, one timeout retry, and 15 seconds per attempt. The source page and [[paypal-checkout]] preserve this version-qualified mismatch rather than treating the notes as implementation truth.

**Updated knowledge:** additive core `11.2.0` and React `10.5.2` sections, package status, [[paypal-checkout]], company and catalog. Older releases and supplements remain intact.

### Evidence boundary

All 37 assigned paths were read in full, including both complete manifests, both cumulative raw changelogs, complete wiki source/changelog history, release records, changed retained files, and comparison patches. No focused-reading exception. The capsule contains 165 files: 23 changed/new retained paths and 142 unchanged paths, repeated in both package views, not 46 distinct changes. A newly retained mock file existed upstream previously; retained additions are not all new upstream files. Test harnesses remain evidence of intended scenarios, not executed test results. No browser/payment test or build was performed.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.0/2026-10-02/manifest.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.2/2026-10-02/manifest.json), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.1.1--11.2.0/comparison.json), [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.1--10.5.2/comparison.json), [retry constants](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/constants.ts), [retry implementation](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/paypal-js/src/v6/load-script-with-retry.ts), [React own-property helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/files/packages/react-paypal-js/src/v6/getOwnProperty.ts).

## Repository change set: `dfd184b` (2026-09-23)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.1.0` | `11.1.1` | 2026-09-23 | `dfd184b6abc9384d07a95f92db4be517d8c22c86` | Delta |
| `@paypal/react-paypal-js` | `10.5.0` | `10.5.1` | 2026-09-23 | `dfd184b6abc9384d07a95f92db4be517d8c22c86` | Delta |

Package-qualified releases `@paypal/paypal-js@11.1.1` and `@paypal/react-paypal-js@10.5.1` were collected September 26 and ingested together as approved work item `github-16ddfb4cd25d5895e633`, with the separately approved 54-file Storybook supplement.

**Core impact:** centralized own-property helper, existing environment/base-URL guards retained, and selected custom/legacy/v6 loader reads hardened against inherited values. Use own configuration properties; v6 still requires a valid explicit environment. This is bounded hardening, not an exhaustive security guarantee.

**React impact:** core dependency becomes `^11.1.1`; 11 LPM session-field lists change. Klarna adds phone/address forwarding, Afterpay address, OXXO expiry, Boleto address/expiry alongside tax information, and four methods add phone forwarding. Pix drops phone/address from this selection step; Kredivo and Bancomat Pay drop tax information. The unchanged hook merges defined selected values after the order result before `session.start()`. Full table and a React fragment are in [[source-github-paypal-js]].

**Examples:** 50 generated/reworked wrappers for existing LPMs, shared eligibility-gated popup factory and currency/funding-source mappings, plus generation/check scripts. This is example coverage, not evidence of 50 newly available methods.

**Migration:** review the field props supplied by integrations with affected methods. The registry neither enforces required-field presence nor establishes merchant eligibility; finalization and error handling remain merchant responsibilities.

> [!warning] Contradiction - Pix example
> The unchanged retained README still passes phone/address/tax information for Pix; React 10.5.1 selects only tax information from props for the start-payment data promise. Preserve the older example as history, but use the version-specific registry/hook for this forwarding claim. See [[source-github-paypal-js]] and [[paypal-apm]].

**Updated knowledge:** core 11.1.1 and React 10.5.1 source sections, package status, [[paypal-checkout]], [[paypal-apm]], company and catalog. All earlier release sections remain.

### Evidence boundary

Complete assigned delta evidence and all 54 supplemental files were read. The current snapshot has 155 files; eight retained files changed, 147 are unchanged, and the prior README/rollup configuration are no longer selected, not upstream-deleted. No upstream test suite, generator, browser story, or payment flow was executed.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/manifest.json), [Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.1/2026-09-26/manifest.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.1/2026-09-26/manifest.json), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.1.0--11.1.1/comparison.json), [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.5.0--10.5.1/comparison.json).

## Repository change set: `abc4c83` (2026-09-15)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.0.1` | `11.1.0` | 2026-09-15 | `abc4c8331a64e91d90a6eec911b635f36c0f273f` | Full, additive |
| `@paypal/react-paypal-js` | `10.4.1` | `10.5.0` | 2026-09-15 | `abc4c8331a64e91d90a6eec911b635f36c0f273f` | Full, additive |

Package-qualified releases `@paypal/paypal-js@11.1.0` and `@paypal/react-paypal-js@10.5.0` were collected September 19 and ingested together as work item `github-961c3611b36c6341ad56`. The user approved full mode because required approval-data fields introduce a compatibility impact missed by the automated API scan. The collection-time delta recommendation remains unchanged.

**Core changes:** required `fundingSource: FundingSource` on one-time, save-payment, legacy billing-agreement, and subscription approval data; exported funding-source union; name Card Field and optional name-field event state. Existing core LPM contracts predate this release. The loader implementation is unchanged from `11.0.1`.

**React changes:** 50 LPM wrapper/hook/standalone-button sets in the existing `/sdk-v6` entry, generic LPM selection, rendered-field prefills, session-field forwarding, and bundler tree-shaking annotations; optional `PayPalCardNameField`; temporary locally typed Venmo sandbox flag; core dependency `^11.1.0`.

**Migration and cautions:** update manually constructed approval objects/mocks for `fundingSource`; callbacks may ignore it. LPM integrations must load their matching component and check eligibility; presentation is popup-only. Session data belongs to the second `start()` argument. `isPending` is SDK loading, not a transaction lock. Card `submit()` resolution alone is not successful payment or capture. Retained sample helpers do not establish final capture status, and registry presence does not prove merchant enablement.

> [!warning] Contradiction - eligibility examples
> README/hook-comment examples sometimes use REST-style `purchase_units` for the client eligibility hook despite its `amount`, `currencyCode`, and `paymentFlow` type. Use the exact client contract; the warning is mirrored in [[source-github-paypal-js]] and [[paypal-checkout]]. The previous callback documentation/type mismatch remains unresolved.

**Updated sections:** added both package release sections, grounding excerpts, and React examples to [[source-github-paypal-js]]; extended [[paypal-checkout]], [[paypal-apm]], and [[paypal-expanded-checkout]]. All older release knowledge remains.

### Evidence boundary

The user explicitly approved complete reads of all 24 changed retained files plus relevant dependencies, all release/comparison records and prior wiki history, and all six same-SHA Storybook supplement files. The 133 unchanged retained files remain available; unrelated unchanged source and generated schemas were not all reread. This is an item-specific reading exception, not a permanent registry change. The missing core Rollup file is a capsule-selection difference, not a demonstrated upstream deletion. No runtime payment, published-package build/compiler, merchant eligibility, or bundle-size test was performed.

Evidence: [snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/manifest.json), [core release](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.0/2026-09-19/manifest.json), [React release](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.0/2026-09-19/manifest.json), [core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.0.1--11.1.0/comparison.json), [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.4.1--10.5.0/comparison.json), and [Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/manifest.json). Exact implementation links are in the cumulative source.

## Repository change set: `b304434` (2026-09-10)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `11.0.0` | `11.0.1` | 2026-09-10 | `b304434a881b58d057558043c8d4d2914d1b1a8f` | Delta |
| `@paypal/react-paypal-js` | `10.4.0` | `10.4.1` | 2026-09-10 | `b304434a881b58d057558043c8d4d2914d1b1a8f` | Delta |

The package-qualified releases are `@paypal/paypal-js@11.0.1` and `@paypal/react-paypal-js@10.4.1`, collected 2026-09-13 and serially ingested as shared work item `github-d21f4ea0c14aed999bce`.

**Important changes:** core extends own-property environment handling to legacy/v6 validation, fixes optional one-time `onApprove` typing with `Omit`, and emits a scoped v6 ESM package marker. React updates core to `^11.0.1`, adds the corresponding ESM marker with server side-effect declarations, and improves the README's async capture example and callback contract.

**Impact and migration:** retain an explicit own environment for v6; return/await payment-finalization work when supplying `onApprove`. Optional typing supports integrations such as redirect flows; it does not mean the SDK automatically captures. No retained React component/hook implementation changes or new payment-method features were established.

> [!warning] Contradiction
> React release notes call `onApprove` required, but the unchanged button/hook props inherit the now-optional core member. Older README examples also retain void-returning callbacks despite the updated Promise contract. Follow the exact type chain and the integration's finalization requirements; see [[source-github-paypal-js]] and [[paypal-checkout]] for the mirrored warning and raw code links.

**Updated source sections:** appended core 11.0.1 and React 10.4.1 findings to [[source-github-paypal-js]], preserving all previous versions; updated [[paypal-checkout]].

### Evidence boundary

Each generated comparison reports 3 added retained paths, 7 modified, and 141 unchanged. The added core changelog and two Rollup files were newly retained by collection, not newly created upstream. Build configuration was inspected; no published npm artifact, compiler, runtime checkout, or eligibility test was run. The full upstream repository was not ingested.

## Repository change set: `1246244` (2026-08-26)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `10.1.0` | `11.0.0` | 2026-08-26 | `1246244faf376b5abe3ab35335d95b82426d74f5` | Full |
| `@paypal/react-paypal-js` | `10.3.0` | `10.4.0` | 2026-08-26 | `1246244faf376b5abe3ab35335d95b82426d74f5` | Delta |

The package-qualified releases are `@paypal/paypal-js@11.0.0` and `@paypal/react-paypal-js@10.4.0`.

**Important change:** Core removes its bundled `ApplePaySession` browser-global declaration, replaces the Google Pay 3DS placeholder with a typed `{ orderId }` promise contract and liability-shift result, and adds component-narrowed TypeScript sessions for 50 v6 Local Payment Methods. React coordinates that core contract by closing Google's sheet before payer action, delaying `onApprove` until authentication completes, routing cancellation or failure to `onError`, and suppressing callbacks after unmount.

**Developer or merchant impact:** Apple Pay TypeScript consumers may need `@types/applepayjs`. Google Pay React integrations no longer approve before required 3DS completes, and `onApprove` can include `liabilityShift`; complete authentication status still belongs to the server-side order. LPM integrations gain precise compile-time session methods and field shapes, but the type catalog is not proof of merchant, regional, buyer, or runtime availability.

**Migration action:** Upgrade React with core `^11.0.0`, install community Apple Pay typings when application code references the native global, capture only after the React approval callback or an equivalent verified server decision, handle 3DS errors, and inspect the complete order authentication result server-side when needed. Request only the required LPM components and retain separate product-eligibility checks.

**Updated source sections:** core version 11 and React version 10; [[paypal-apple-pay]], [[paypal-google-pay]], and [[paypal-apm]]; PayPal company summary; provider index and logs.

**Evidence:**

- [Core release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/manifest.json)
- [Core release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/release-notes.md)
- [Snapshot manifest](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/manifest.json)
- [Core comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.1.0--11.0.0/comparison.json)
- [React release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/manifest.json)
- [React release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/release-notes.md)
- [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.3.0--10.4.0/comparison.json)
- [Apple Pay types](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/components/applepay-payments.d.ts)
- [Google Pay types](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/components/googlepay-payments.d.ts)
- [LPM types](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/components/lpm-payments.d.ts)
- [Core v6 barrel](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/files/packages/paypal-js/types/v6/index.d.ts)

### Evidence boundary

The core release proves package declarations and package-version metadata; the loader implementation is unchanged. The React release proves wrapper callback ordering and error routing, not the deployed PayPal runtime, merchant enablement, regional availability, or a universal capture policy.

## Repository change set: `1ce6b30` (2026-07-31)

### Package timeline

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/react-paypal-js` | `10.2.1` | `10.3.0` | 2026-07-31 | `1ce6b30db4b7bcec8177a0c25aaf6408c6d523f2` | Delta |

The package-qualified release is `@paypal/react-paypal-js@10.3.0`. No `@paypal/paypal-js` package release is part of this change set.

**Important change:** The TypeScript payload for server-side `fetchEligibleMethods()` now declares optional `merchant_info.merchant_origin`. The release note says merchants can pass that origin to the Eligibility API and that previous overwriting caused a bug particularly in the Google Pay payments flow. Separately, retained code shows Eligibility API errors now include the upstream response body.

**Developer or merchant impact:** Typed server-rendered React integrations can supply an explicit merchant origin and receive more detailed failure diagnostics. Existing payloads remain valid because the new field is optional. Origin preservation is a release-note claim; retained implementation proves the request type and payload serialization.

**Migration action:** No mandatory migration is stated. Pass `payload.merchant_info.merchant_origin` when the eligibility request must preserve an explicit merchant origin, and ensure server logging does not expose upstream error details to clients.

**Updated source sections:** React version 10; [[paypal-google-pay]]; PayPal company summary; provider index and logs.

**Evidence:**

- [React release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/manifest.json)
- [React release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/release-notes.md)
- [Snapshot manifest](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/manifest.json)
- [React comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.2.1--10.3.0/comparison.json)
- [Server eligibility helper](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts)

### Evidence boundary

This patch proves the React wrapper's server request type, existing whole-payload serialization, and error construction. The origin-overwrite fix is attributed to the release note. The patch does not prove a change to PayPal's eligibility decision, Google Pay payment-session runtime, product availability, or the independently versioned `@paypal/paypal-js` package.

## Repository change set: `7ff3eee` (2026-07-29)

### Package timeline

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/react-paypal-js` | `10.2.0` | `10.2.1` | 2026-07-29 | `7ff3eeec13e734f24f6e8fbf9aded68437c1398e` | Delta |

The package-qualified release is `@paypal/react-paypal-js@10.2.1`. No `@paypal/paypal-js` package release is part of this change set.

**Important change:** React coordinates `PayPalProvider` eligibility hydration with child `useEligibleMethods()` effects so a no-payload client hook cannot race a server-hydrated response.

**Developer or merchant impact:** Server-rendered integrations avoid a redundant or competing client eligibility request while provider hydration is pending. Explicit client payloads remain independent and continue fetching immediately.

**Migration action:** Await `fetchEligibleMethods()` before passing its resolved value as `eligibleMethodsResponse`. Call `useEligibleMethods()` without a payload when consuming that hydrated response; supply a payload only when a distinct client-side eligibility request is intended.

**Updated source sections:** React version 10; [[paypal-checkout]]; PayPal company summary; provider index and logs.

**Evidence:**

- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.1/2026-07-30/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.1/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/manifest.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.2.0--10.2.1/comparison.json`
- Provider hydration state: `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx`
- Eligibility hook: `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/src/v6/hooks/useEligibleMethods.ts`
- Server-rendering guidance: `raw/github/paypal/paypal-js/snapshots/2026-07-30-7ff3eee/files/packages/react-paypal-js/README.md`

### Evidence boundary

This patch proves React provider and hook coordination. It does not change PayPal's eligibility decision, payment-session behavior, product availability, or Braintree integration.

## Repository change set: `b496f3a` (2026-07-27)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `10.0.3` | `10.1.0` | 2026-07-27 | `b496f3a7ea2a547b99ea5fb9895dfaf8cd01f6a3` | Delta |
| `@paypal/react-paypal-js` | `10.1.2` | `10.2.0` | 2026-07-27 | `b496f3a7ea2a547b99ea5fb9895dfaf8cd01f6a3` | Delta |

The package-qualified releases are `@paypal/paypal-js@10.1.0` and `@paypal/react-paypal-js@10.2.0`.

**Important change:** Core rejects inherited `environment` and `sdkBaseUrl` option values and makes PayPal Messages content non-null through an empty failure sentinel. React adds Braintree PayPal Messages, renames the server eligibility helper, and fixes reuse of server-hydrated eligibility when the consumer omits a payload.

**Developer or merchant impact:** Prototype-polluted inherited options can no longer redirect the legacy loader to sandbox. Messages integrations receive content on API failure so their element can collapse instead of processing `null`. Braintree React merchants can fetch promotional or BNPL message content through the shared checkout instance. Server-rendered React integrations avoid an unnecessary eligibility request when the hydrated and omitted payloads are equivalent.

**Migration action:** Stop treating `fetchContent() === null` as the PayPal Messages failure contract. Import `fetchEligibleMethods()` for server eligibility and migrate away from the deprecated `useFetchEligibleMethods()` alias before the next major. For Braintree Messages, wait for `isReady`, handle provider and fetch errors separately, and pass even empty returned content to `<paypal-message>`.

**Updated source sections:** core version 10; React version 10; [[paypal-checkout]]; [[paypal-pay-later]]; [[paypal-braintree-integration]]; PayPal company summary; provider index and logs.

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/10.1.0/2026-07-30/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/10.1.0/2026-07-30/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.0/2026-07-30/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.2.0/2026-07-30/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.0.3--10.1.0/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.1.2--10.2.0/comparison.json`
- Core option processing: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/paypal-js/src/utils.ts`
- PayPal Messages types: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/paypal-js/types/v6/components/paypal-messages.d.ts`
- Braintree Messages hook: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/hooks/Braintree/useBraintreePayPalMessages.ts`
- Server eligibility helper: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/server/fetchEligibleMethods.ts`
- Eligibility hydration: `raw/github/paypal/paypal-js/snapshots/2026-07-30-b496f3a/files/packages/react-paypal-js/src/v6/hooks/useEligibleMethods.ts`

### Evidence boundary

This repository proves package declarations, loader option handling, and React wrapper behavior. Braintree server processing, PayPal Messages service behavior, product rollout, and merchant eligibility remain outside this source boundary.

## Repository change set: `3caece5` (2026-07-07)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `10.0.2` | `10.0.3` | 2026-07-07 | `3caece5256428b6b5c713decbaec10ff7d785e9f` | Full |
| `@paypal/react-paypal-js` | `10.1.1` | `10.1.2` | 2026-07-07 | `3caece5256428b6b5c713decbaec10ff7d785e9f` | Full |

The package-qualified releases are `@paypal/paypal-js@10.0.3` and `@paypal/react-paypal-js@10.1.2`.

**Important change:** Core adds a v6 Venmo save-payment session typed around a vault setup token. React removes the ineffective Apple Pay button `disabled` prop, stops writing that ignored attribute during pending state, and adds `TEXT` to the PayPal Messages `logo-type` union.

**Developer or merchant impact:** TypeScript integrations can model a Venmo vault-without-payment flow, but the package contract conflicts with older product documentation that excludes Venmo from purchase-later vaulting. Apple Pay merchants must control presentation themselves rather than relying on a disabled prop. React Messages JSX accepts the additional text logo type.

**Migration action:** Treat Venmo save-payment availability as unconfirmed until the matching runtime and merchant account are verified. Remove `disabled` from `ApplePayOneTimePaymentButton`, gate presentation through merchant UI and Apple capability checks, and use `logo-type="TEXT"` only with a compatible v6 Messages runtime.

**Updated source sections:** core version 10; React version 10; [[paypal-vault]], [[paypal-apple-pay]], and [[paypal-pay-later]]; PayPal company summary; provider index and logs.

> [!warning] Contradiction
> Older Save Payment Methods and Pay with Venmo documentation says no Venmo save-for-purchase-later path exists. The core `10.0.3` declaration adds exactly such a save-payment contract. The type surface does not prove production runtime availability, so the conflict remains explicit.

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.3/2026-07-22/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.3/2026-07-22/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.2/2026-07-22/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.2/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.0.2--10.0.3/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.1.1--10.1.2/comparison.json`
- Venmo save-payment types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/files/packages/paypal-js/types/v6/components/venmo-payments.d.ts`
- Apple Pay button: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/files/packages/react-paypal-js/src/v6/components/ApplePayOneTimePaymentButton.tsx`
- Messages web-component types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3caece5/files/packages/react-paypal-js/src/v6/types/sdkWebComponents.ts`

### Evidence boundary

This repository proves wrapper declarations and React component behavior. It does not prove runtime code owned by `paypal/paypal-checkout-components`, product rollout, merchant eligibility, or whether older product documentation has been superseded.

## Repository change set: `3d72ac9` (2026-06-29)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `10.0.1` | `10.0.2` | 2026-06-29 | `3d72ac928b059cffab3c004d83656bd964ff4a1b` | Full |
| `@paypal/react-paypal-js` | `10.1.0` | `10.1.1` | 2026-06-29 | `3d72ac928b059cffab3c004d83656bd964ff4a1b` | Full |

**Important change:** Core adds a `default` export condition to `./sdk-v6`, pointing to the existing v6 ESM build so bundlers and dependency tracers do not fall back to the v5 entry. React moves its v5 Storybook from the package workspace into a separate Storybook 10 workspace and updates its core dependency to `^10.0.2`.

The package-qualified releases are `@paypal/paypal-js@10.0.2` and `@paypal/react-paypal-js@10.1.1`.

**Developer or merchant impact:** Deployments using condition-sensitive bundlers or tracers can now resolve the intended v6 entry. React's published package output and payment integration surface are unchanged; the removed in-package stories are a tooling relocation, not removal of Venmo, subscriptions, Card Fields, Hosted Fields, or Braintree support.

**Migration action:** Upgrade core when `/sdk-v6` is misresolved and verify the emitted deployment bundle. React application consumers need no API migration. Repository maintainers should use the root v5 Storybook workspace commands.

**Updated source sections:** core version 10; React responsibility and version 10; PayPal company summary; provider index and logs. No payment concept page changed because this release contains packaging and development-tooling changes only.

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.2/2026-07-22/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.2/2026-07-22/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.1/2026-07-22/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.1/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.0.1--10.0.2/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.1.0--10.1.1/comparison.json`
- Core package exports: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/files/packages/paypal-js/package.json`
- React package manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/files/packages/react-paypal-js/package.json`
- Root Storybook workspace manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-3d72ac9/files/package.json`

### Evidence boundary

The core patch proves package-entry resolution, not a runtime payment-flow change. The React release says published output is unchanged. The current capsule does not retain the files inside the newly separate Storybook workspace, so current-story implementation questions require separately collected workspace evidence; earlier story contents remain available in older immutable snapshots.

## Repository change set: `59cb2ce` (2026-06-25)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `10.0.0` | `10.0.1` | 2026-06-25 | `59cb2ce64d158ac4f4cabecdd82f7b4191a8dff3` | Full |
| `@paypal/react-paypal-js` | `10.0.0` | `10.1.0` | 2026-06-25 | `59cb2ce64d158ac4f4cabecdd82f7b4191a8dff3` | Full |

**Important change:** Core adds typed v6 DOM custom elements, Canada to the v6 Pay Later country type, and legacy Buttons setup-token approval data/JSDoc for Venmo vault-without-purchase. React adds Braintree Pay Later, provider-cached eligibility, stronger Braintree shipping types, explicit server-eligibility environment selection, and integration error fixes.

**Developer or merchant impact:** Non-React TypeScript integrations gain typed custom elements. Braintree merchants can add Pay Later but must fetch eligibility first and still tokenize approval into a Braintree nonce. Server-rendered eligibility can no longer silently use sandbox. Missing Google `pay.js` and provider initialization failures become visible errors.

**Migration action:** Pass `environment` to `useFetchEligibleMethods()`; call `useBraintreeEligibleMethods()` before rendering Braintree Pay Later; use `buyer-country` for manually supplied basic-card JSX; ensure Google `pay.js` loads before Google Pay mounts; and handle provider, eligibility, and session errors separately.

**Updated source sections:** core version 10; React version 10; [[paypal-checkout]], [[paypal-vault]], [[paypal-braintree-integration]], and [[paypal-google-pay]].

> [!warning] Contradiction
> The React release note attributes `shippingAddressOverride` and `contactPreference` to checkout-with-vault, but the exact public type and hook expose only `shippingCallbackUrl` for that flow. The other two fields are evidenced for one-time and Pay Later.

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.1/2026-07-22/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.1/2026-07-22/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.0/2026-07-22/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.0/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.0.0--10.0.1/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.0.0--10.1.0/comparison.json`
- Core web-component types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/paypal-js/types/v6/components/web-components.d.ts`
- Legacy Buttons setup-token types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/paypal-js/types/components/buttons.d.ts`
- V6 Pay Later country type: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/paypal-js/types/v6/components/paypal-payments.d.ts`
- Braintree Pay Later component: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/components/Braintree/BraintreePayPalPayLaterButton.tsx`
- Braintree Pay Later hook: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/hooks/Braintree/useBraintreePayPalPayLaterSession.ts`
- Braintree eligibility hook: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/hooks/Braintree/useBraintreeEligibleMethods.ts`
- Braintree types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/types/braintree.ts`
- Server eligibility helper: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/hooks/useFetchEligibleMethods.ts`
- Google Pay hook: `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/files/packages/react-paypal-js/src/v6/hooks/useGooglePayOneTimePaymentSession.ts`

### Evidence boundary

The package source establishes React integration behavior and public types, not Braintree server processing internals or PayPal runtime behavior owned by `paypal-checkout-components`. The DOM declarations type custom elements but do not prove that `@paypal/paypal-js` registers every element.

## Repository change set: `4bd05ab` (2026-06-04)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `9.8.0` | `10.0.0` | 2026-06-04 | `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429` | Full |
| `@paypal/react-paypal-js` | `9.3.0` | `10.0.0` | 2026-06-04 | `4bd05aba2f3263f0ea4694140dc71dfe1dd5b429` | Full |

**Important change:** Both v6 integration surfaces now require an explicit `production` or `sandbox` environment. The core loader validates the value and maps it to the corresponding PayPal host; the React provider forwards its required prop to that loader.

**Developer or merchant impact:** Omitting the value no longer silently loads sandbox. TypeScript integrations fail compilation and untyped runtime callers receive a thrown `Error`. A client ID does not select the environment, so production configuration must be audited independently.

**Migration action:** Add `environment: "production" | "sandbox"` to every v6 `loadCoreSdkScript()` call and `environment="production" | "sandbox"` to every v6 `PayPalProvider`. Use production explicitly for live traffic and verify untyped runtime configuration before deployment.

**Updated source sections:** core version 10; React version 10; [[paypal-checkout]]; PayPal company summary.

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.0.0/2026-07-22/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/10.0.0/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/9.8.0--10.0.0/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/9.3.0--10.0.0/comparison.json`
- Core loader implementation: `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/files/packages/paypal-js/src/v6/index.ts`
- Core required option type: `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/files/packages/paypal-js/types/v6/index.d.ts`
- React provider: `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx`

### Evidence boundary

The release notes and changed public files establish an environment-selection safety break, not a new payment method, session, or server API. The unchanged historical sections remain available for v8 and v9 questions. `BraintreePayPalProvider` is a separate integration path and is not included in the changed React files.

## Repository change set: `31eb658` (2026-06-03)

### Package timelines

| Package | From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- | --- |
| `@paypal/paypal-js` | `8.4.2` | `9.8.0` | 2026-06-03 | `31eb658ac885a490d38ef34e471c069b0c6e49cb` | Full |
| `@paypal/react-paypal-js` | `8.9.2` | `9.3.0` | 2026-06-03 | `31eb658ac885a490d38ef34e471c069b0c6e49cb` | Full |

**Important change:** The core v6 type surface expands to nine conditional components, accepts client ID or client token, supports eligibility hydration, adds optional Card Fields name/billing-address submit data, and types Google Pay. The React v9 surface introduces `PayPalProvider`, explicit `/sdk-v6` and `/sdk-v6/server` exports, v6 buttons/hooks, native Google Pay UI, and Braintree one-time, billing-agreement, and checkout-with-vault flows.

**Developer or merchant impact:** React v8 legacy integrations remain available from the root export, but v6 integrations use a new provider, import path, callback shape, and explicit eligibility flow. Card Fields can pass richer 3DS data. Braintree merchants receive nonce-based React flows that must be completed with Braintree server tooling rather than PayPal Orders APIs.

**Migration action:** Choose the v6 subpath deliberately; replace `PayPalScriptProvider` with `PayPalProvider`; move credentials out of the legacy `options` object; return `{ orderId }` from v6 order callbacks; add explicit eligibility fetching or hydration; and test the relevant component-qualified SDK instance. Braintree integrations must provision a server-generated Braintree client token, load the Braintree Web scripts, tokenize approval data, and process the nonce server-side.

**Updated source sections:** core version 9; React version 9 and migration; Braintree PayPal surface; [[paypal-checkout]], [[paypal-expanded-checkout]], [[paypal-google-pay]], [[paypal-vault]], and [[paypal-braintree-integration]].

**Evidence:**

- Core release record: `raw/github/paypal/paypal-js/releases/paypal-js/9.8.0/2026-07-22/manifest.json`
- Core release notes: `raw/github/paypal/paypal-js/releases/paypal-js/9.8.0/2026-07-22/release-notes.md`
- React release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/9.3.0/2026-07-22/manifest.json`
- React release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/9.3.0/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json`
- Core comparison: `tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/8.4.2--9.8.0/comparison.json`
- React comparison: `tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/8.9.2--9.3.0/comparison.json`
- Core v6 public surface: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/types/v6/index.d.ts`
- Card Fields submit types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/types/v6/components/card-fields.d.ts`
- Google Pay session types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/paypal-js/types/v6/components/googlepay-payments.d.ts`
- React v6 exports: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/src/v6/index.ts`
- React provider: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/src/v6/components/PayPalProvider.tsx`
- Braintree provider: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/src/v6/components/Braintree/BraintreePayPalProvider.tsx`
- Braintree integration guide: `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/files/packages/react-paypal-js/README.md`

### Evidence boundary

The release notes and snapshot identify the selected latest stable v9 releases, not every v9 tag as a separately ingested release. Intermediate v9 changelog entries are cumulative implementation context within this full major-version ingest.

## Repository change set: `77487d6` (2025-10-02)

### `@paypal/react-paypal-js` timeline

| From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| Initial retained baseline | `@paypal/react-paypal-js@8.9.2` | 2025-10-02 | `77487d6cea80c2df694166e5d8f5c420cca41e7e` | Full |

**Important change:** Added proxy props to Card Fields to prevent stale React closures. Also upgraded the package-lock format, corrected a Rollup dependency, and moved the package dependency to `@paypal/paypal-js@9.0.0`.

**Developer or merchant impact:** Card Fields provider callbacks and individual-field input events can observe current React state without recreating the underlying SDK components. The dependency range now requires `@paypal/paypal-js ^9.0.0`.

**Migration action:** No application API migration is stated. Upgrade the paired core dependency and rerun package installation and type checking. Applications whose Card Fields callbacks close over changing state should upgrade for the callback-freshness fix.

**Updated source sections:** `@paypal/react-paypal-js` responsibility and version 8; [[paypal-expanded-checkout]] React callback freshness.

**Evidence:**

- Release record: `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/manifest.json`
- Release notes: `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json`
- Proxy implementation: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/hooks/useProxyProps.ts`
- Provider integration: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/components/cardFields/PayPalCardFieldsProvider.tsx`
- Individual field integration: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/components/cardFields/PayPalCardField.tsx`
- Dynamic provider story: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/stories/payPalCardFields/payPalCardFieldsProvider.stories.tsx`
- Dynamic individual-fields story: `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/files/packages/react-paypal-js/src/stories/payPalCardFields/payPalCardFieldsIndividual.stories.tsx`
- Comparison: not applicable for the initial retained package baseline

### Collateral package context

The same SHA contains `@paypal/paypal-js@9.0.0`, matching React 8.9.2's declared dependency. That core package is not part of this approved work item and is not independently ingested by this entry.

## Repository change set: `702863f` (2025-09-04)

### `@paypal/paypal-js` timeline

| From | To | Release date | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| Initial retained baseline | `@paypal/paypal-js@8.4.2` | 2025-09-04 | `702863f91b79d405c571cf75c3d742a82174b46e` | Full |

**Important change:** Corrected the v6 script-load option type name and the conditional `SdkInstance` TypeScript definitions.

**Developer or merchant impact:** TypeScript consumers receive more accurate compile-time v6 options and component-dependent instance methods. The release notes identify no runtime payment-flow change.

**Migration action:** No migration action is stated. Consumers affected by the incorrect v6 typings should upgrade and rerun type checking.

**Updated source sections:** `@paypal/paypal-js` responsibility, legacy loader behavior, and version 8.

**Evidence:**

- Release record: `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/manifest.json`
- Release notes: `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json`
- Corrected v6 types: `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/packages/paypal-js/types/v6/index.d.ts`
- V6 loader: `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/files/packages/paypal-js/src/v6/index.ts`
- Comparison: not applicable for the initial retained package baseline

### Collateral package context

The same SHA contains `@paypal/react-paypal-js@8.9.1`, but no React release is recorded in this change set because the approved work item contains only `@paypal/paypal-js@8.4.2`. A future React release ingest will add its own package-qualified timeline entry.

## Raw Sources

- [Core 11.3.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-24-21435c2/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/manifest.json), and [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.3.0/2026-10-24/release-notes.md)

- [Core 11.2.2 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-f58396a/manifest.json), [release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/manifest.json), and [notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.2/2026-10-11/release-notes.md)

- [October 5 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-11-cbec2ba/manifest.json), [core 11.2.1 notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.1/2026-10-11/release-notes.md), and [React 10.6.0 notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.6.0/2026-10-11/release-notes.md)

- [September 28 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-10-02-d9966e6/manifest.json), [core 11.2.0 notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.2.0/2026-10-02/release-notes.md), and [React 10.5.2 notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.2/2026-10-02/release-notes.md)

- [September 23 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-26-dfd184b/manifest.json) and [Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-26-dfd184b-9ec86477/manifest.json)
- [Core 11.1.1 notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.1/2026-09-26/release-notes.md) and [React 10.5.1 notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.1/2026-09-26/release-notes.md)

- [September 15 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-19-abc4c83/manifest.json)
- [Same-SHA Storybook supplement](../../../../raw/github/paypal/paypal-js/supplements/2026-09-19-abc4c83-f8243778/manifest.json)
- [Core 11.1.0 notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.1.0/2026-09-19/release-notes.md) and [React 10.5.0 notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.5.0/2026-09-19/release-notes.md)

- [September 10 shared snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-09-13-b304434/manifest.json)
- [Core 11.0.1 release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.1/2026-09-13/manifest.json)
- [Core 11.0.1 release notes](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.1/2026-09-13/release-notes.md)
- [Core 11.0.0 to 11.0.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/11.0.0--11.0.1/comparison.json)
- [React 10.4.1 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.1/2026-09-13/manifest.json)
- [React 10.4.1 release notes](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.1/2026-09-13/release-notes.md)
- [React 10.4.0 to 10.4.1 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.4.0--10.4.1/comparison.json)

- [Core 11.0.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-30-1246244/manifest.json) — exact-SHA source capsule
- [Core 11.0.0 release record](../../../../raw/github/paypal/paypal-js/releases/paypal-js/11.0.0/2026-08-30/manifest.json) — package-qualified release identity
- [Core 10.1.0 to 11.0.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/paypal-js/10.1.0--11.0.0/comparison.json)
- [React 10.4.0 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.4.0/2026-08-30/manifest.json) — package-qualified release identity
- [React 10.3.0 to 10.4.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.3.0--10.4.0/comparison.json)
- [React 10.3.0 snapshot](../../../../raw/github/paypal/paypal-js/snapshots/2026-08-08-1ce6b30/manifest.json) — exact-SHA source capsule
- [React 10.3.0 release record](../../../../raw/github/paypal/paypal-js/releases/react-paypal-js/10.3.0/2026-08-08/manifest.json) — package-qualified release identity
- [React 10.2.1 to 10.3.0 comparison](../../../../tracking/github/repos/paypal/paypal-js/comparisons/react-paypal-js/10.2.1--10.3.0/comparison.json)
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-59cb2ce/manifest.json` — shared exact-SHA source capsule
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.1/2026-07-22/manifest.json` — `@paypal/paypal-js@10.0.1` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.1.0/2026-07-22/manifest.json` — `@paypal/react-paypal-js@10.1.0` release record
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-4bd05ab/manifest.json` — shared exact-SHA source capsule
- `raw/github/paypal/paypal-js/releases/paypal-js/10.0.0/2026-07-22/manifest.json` — `@paypal/paypal-js@10.0.0` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/10.0.0/2026-07-22/manifest.json` — `@paypal/react-paypal-js@10.0.0` release record
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-31eb658/manifest.json` — shared exact-SHA source capsule
- `raw/github/paypal/paypal-js/releases/paypal-js/9.8.0/2026-07-22/manifest.json` — `@paypal/paypal-js@9.8.0` release record
- `raw/github/paypal/paypal-js/releases/react-paypal-js/9.3.0/2026-07-22/manifest.json` — `@paypal/react-paypal-js@9.3.0` release record
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-77487d6/manifest.json` — exact-SHA source capsule
- `raw/github/paypal/paypal-js/releases/react-paypal-js/8.9.2/2026-07-22/manifest.json` — `@paypal/react-paypal-js@8.9.2` release record
- `raw/github/paypal/paypal-js/snapshots/2026-07-22-702863f/manifest.json` — exact-SHA source capsule
- `raw/github/paypal/paypal-js/releases/paypal-js/8.4.2/2026-07-22/manifest.json` — `@paypal/paypal-js@8.4.2` release record
