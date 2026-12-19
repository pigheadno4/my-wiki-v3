---
title: "GitHub changelog: paypal/paypal-checkout-components"
type: source
date_ingested: 2026-09-01
date_updated: 2026-12-19
original_format: github-repo
raw_files:
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-12-0a3828b/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-12-12-1d854fc/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-19-19a756d/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-19-e477310/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/manifest.json"
  - "github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/manifest.json"
tags: [paypal, checkout, javascript-sdk, changelog, github-repository, venmo]
---

## Overview

Chronological release synthesis for `paypal/paypal-checkout-components`. Cumulative implementation knowledge belongs in [[source-github-paypal-checkout-components]] and the linked immutable snapshots.

## Unreleased `default-branch@4d94f89` (2026-12-11 UTC)

Approved focused delta `github-fdcd441407a41906f0c2`, from tagged `5.0.442` (`0a3828bfd09969d3ab526fe855659f61f29b1027`) to main `4d94f894d08b45e66d3a6a7b2ac35c0857b6bf63`, ingested December 19. One authored CSS addition sets saved-payment-methods child iframes to `height: 100%`, with existing resize/render behavior unchanged. Six paths absent from the new snapshot were verified unchanged upstream. This is not a new payment or vault API, callback migration, generated release or proven deployment. See [[source-github-paypal-checkout-components]].

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-19-4d94f89/manifest.json) | [Comparison manifest](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/0a3828b--4d94f89/comparison.json) | [Patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/0a3828b--4d94f89/diff.patch).

## `@paypal/checkout-components@5.0.442` (2026-12-04)

Approved focused delta from `5.0.441`, exact SHA `0a3828bfd09969d3ab526fe855659f61f29b1027`, ingested 2026-12-12. Stable and alpha npm publishing now use separate workflows and isolated trusted-publishing jobs. The stable path separates versioning and tag push from npm publication; alpha uses a prerelease tarball and branch-specific distribution tag. No authored checkout runtime change or executed release workflow was verified. See [[source-github-paypal-checkout-components]].

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-12-0a3828b/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.442/2026-12-12/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.441--5.0.442/comparison.json)

## `@paypal/checkout-components@5.0.441` (2026-11-30)

Approved focused delta from `5.0.440`, exact SHA `1d854fc3e9263de78f7fd8acd96dd8061c7ac08e`, ingested 2026-12-12. The Card Fields component passes the internal `disableSetCookie` setting from the SDK client to child frames. No buyer-cookie behavior or hosted deployment was verified. Earlier release and branch history is preserved. See [[source-github-paypal-checkout-components]] and [[paypal-checkout]].

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-12-12-1d854fc/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.441/2026-12-12/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.440--5.0.441/comparison.json)

## `@paypal/checkout-components@5.0.440` (2026-11-12)

Comparison manifest: [5.0.439 to 5.0.440](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.439--5.0.440/comparison.json).

Full SHA: `19a756da76bf476cbb4e54d55021e75fa4b9c1d1`. Boundary: `5.0.439` to `5.0.440`; Delta ingest on 2026-11-19 using focused reading.

This tag reverts the buyer-IP masking metadata and interaction relay from `5.0.439`. The masking module is removed; the shared library barrel and 13 component files match the tagged `5.0.438` source byte for byte. The protected Hosted Buttons `allowIframe` export is byte-identical to `5.0.439` and `f2c422a`. Its security helper is unchanged, so this is not a new merchant iframe permission.

The retained net change from `5.0.438` consists of the Hosted Buttons interface, package version, changelog and generated button bundle. Upstream also retains the Vitest fork-pool change: `vite.config.js` is omitted from the ending capsule, not deleted upstream. The rollback is recorded in the repository changelog; no separate GitHub release notes were available. Retained comparison against `5.0.439`: 17 modified, two absent and 197 unchanged; only one of the absent paths is the deleted masking helper. Focused review compared the authored rollback and affected prior code, and checked generated and unchanged evidence mechanically. No hosted rollout, external logger behavior, payment API or merchant migration was verified.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-19-19a756d/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.440/2026-11-19/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.439--5.0.440/comparison.md)

## `@paypal/checkout-components@5.0.439` (2026-11-09)

Comparison manifest: [5.0.438 to 5.0.439](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.438--5.0.439/comparison.json).

Full SHA: `e4773108247739bb4fb69b89bc4c76e5a374c729`. Boundary: `5.0.438` to `5.0.439`; Full additive ingest on 2026-11-19 using focused reading.

The tagged release retains the PayPal-domain-protected Hosted Buttons `allowIframe` export first observed at `f2c422a`. The interface implementation is unchanged from that checkpoint. This fixes the missing helper with Hosted Buttons-only loading, not a merchant-facing iframe permission. The Vitest fork pool (1-4) is retained as test configuration, not runtime behavior.

The authored `src/lib/fpti-ip-masking.js` registers `{ maskIP: true }` before buyer interaction. The first notification flushes before flipping module-local state and relays `hasInteracted: true` to live instances across 13 Zoid factories. Buttons, Card Fields and Saved Payment Methods provide notification callbacks; Card Fields children inherit the parent flag. There is no local rejection/reset handler on the initial flush. This is metadata and internal component wiring, not verified IP anonymization, a consent API or new merchant payment capability.

The repository changelog entry mentions the Hosted Buttons fix but omits the telemetry change. No separate GitHub release notes were available. Package metadata changes only version. The collector recommended full mode because the capsule policy changed; the focused review used authored changes and affected context, with generated artifacts and unchanged retained evidence checked mechanically. Retained comparison: 18 modified, two added and 196 unchanged. The two prior main checkpoints and all earlier published history remain separate.

[Snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-19-e477310/manifest.json) | [Release record](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.439/2026-11-19/manifest.json) | [Comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.438--5.0.439/comparison.md)

## Unreleased `default-branch@f2c422a` (2026-11-06)

| Boundary | From SHA | To SHA | Ingest mode |
| --- | --- | --- | --- |
| Main checkpoint to main | `dcd6abfc340371666a0428d7292a2cab32c2bbca` | `f2c422afd638eb3f7e4c8a46b3a998ddbad0fc75` | Delta, approved focused reading |

**Finding:** Hosted Buttons adds the existing `allowIframe` lazy protected export, matching the Buttons entry. Its comment identifies checkout's missing `paypal.allowIframe()` when only `components=hosted-buttons` is loaded. The unchanged helper and wrapper keep PayPal-domain-only exposure; the supported-context decision still depends on popup support or a same-domain parent component window.

**Impact and limits:** internal interface repair, not a new merchant iframe API, origin bypass, React/v6 payment feature or merchant migration. Package metadata is unchanged; latest accepted stable identity remains `@paypal/checkout-components@5.0.438`. No hosted rollout, assembly inclusion, browser or payment behavior was independently verified. Two new tests are policy-excluded and were not executed.

**Selection caveat:** packet lists `vite.config.js` removed from the retained capsule, but exact ending-tree metadata retains the identical blob `da7523b49c4835c2b3f79933a7e22ae6e05317f3`. This is not an upstream deletion. The prior Vitest fork-pool knowledge and all release/ref history remain intact.

**Evidence and reading:** collected/ingested November 9, 2026 as `github-9a387d85474ea0fe16cd`. Changed source, affected prior code, helper/context, assigned prior Vite configuration, packets/comparison and cumulative wiki source/changelog fully read; manifests mechanically checked and shared wiki files read by relevant section under the explicit approval. All 427 file sizes/SHA-256/Git blob IDs and packet/comparison hashes pass. There are 212 unchanged common files, one changed implementation and one selection-only omission. All three upstream changes disposed: one retained and two excluded tests. No raw, registry or code changes during ingest.

**Updated areas:** existing Checkout concept first, additive source/changelog, company/provider catalog and logs. No new source/concept/cross-company comparison; source_count remains 177.

**Evidence:** [current snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/manifest.json), [prior snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/manifest.json), [complete Hosted Buttons interface](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/interface/hosted-buttons.js), [unchanged helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-09-f2c422a/files/src/lib/security.js), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/dcd6abf--f2c422a/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/dcd6abf--f2c422a/diff.patch) and [ingest review](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-review-9a387d85-2026-11-09.md).

## Unreleased `default-branch@dcd6abf` (2026-10-28)

| Boundary | From SHA | To SHA | Ingest mode |
| --- | --- | --- | --- |
| Released `5.0.438` to main | `294b50a11d61ccb458877776e5ba8d481781014b` | `dcd6abfc340371666a0428d7292a2cab32c2bbca` | Full additive, approved focused reading |

**Findings:** adds a module-level logger metadata builder returning `{ maskIP: true }` before interaction. The first notification sets a flushing guard and calls `immediateFlush()`; only fulfillment marks interaction and relays `hasInteracted: true` through live instances of 13 component factories. Each factory adds an optional Boolean query prop; Card Fields children inherit parent state. Buttons, Card Fields and Saved Payment Methods supply `onUserInteraction`. Vitest switches to a one-to-four-worker fork pool to address upstream-described CI memory pressure.

**Impact and limits:** internal logging/interaction propagation, not a new React/payment API, saved-payment editing flow or merchant integration recipe. Flags are module-local with no per-order reset. Failed instance updates are swallowed without retry; the flush has no local rejection catch/reset. External logger rejection behavior, child-side DOM event sources and server masking enforcement remain outside the capsule; no reproduced failure, privacy-compliance, delivery or deployment guarantee. See the reciprocal limits in [[source-github-paypal-checkout-components]] and [[paypal-checkout]]. No net fallback-transport addition is present in this boundary.

**Release distinction:** unchanged package metadata still declares `5.0.438`; dependencies and retained public interfaces are unchanged. The unreleased code must not be attributed to the published `@paypal/checkout-components@5.0.438` release or to independent `paypal-js`/assembly versions. No merchant API migration is established.

**Evidence and reading:** collected November 2; ingested November 3, 2026 as `github-7eb03c30a9c79e1870cd`. All 16 changed retained files fully read, plus affected prior code, complete cumulative wiki history and comparison. Under the approved focused-reading exception, unchanged files, generated inventories and old generated/changelog content checked mechanically. All 428 prior/current file hashes/sizes/Git blob IDs pass; 198 common files are identical. Current 214-file capsule has 14 modifications and two newly retained paths. Prior changelog/generated bundle omissions are capsule-selection differences, not upstream deletions; all older evidence and release sections remain. All 26 upstream changes accounted for (16 retained, 10 excluded tests). Packet has 439 paths within the reviewed 450-file / 4.5 MB budget, with no gaps/unclassified changes. No upstream build/test, browser, privacy/network or payment execution.

**Updated areas:** existing Checkout concept first; additive source/changelog, company, provider index and logs. No new source/concept/comparison; source_count unchanged at 177. Latest accepted package release remains `5.0.438`.

**Evidence:** [current snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/manifest.json), [prior snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/manifest.json), [helper](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-11-02-dcd6abf/files/src/lib/fpti-ip-masking.js), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/294b50a--dcd6abf/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/default-branch/294b50a--dcd6abf/diff.patch) and [review receipt](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-review-7eb03c30-2026-11-03.md).

## `@paypal/checkout-components@5.0.438` (2026-10-19)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.437` | `5.0.438` | `294b50a11d61ccb458877776e5ba8d481781014b` | Delta, approved focused reading |

**Finding:** authored Buttons iframe configuration appends `; tools *` to its existing origin-qualified payment permission only for truthy `experiment.isWebMCPEnabled`. Adds an optional internal experiment member and Webpack `^4.47.0` development dependency. Absent/false preserves the previous iframe attributes; Checkout component and runtime dependency ranges remain unchanged. No new React/payment/saved-method API or documented merchant migration.

**Impact and limits:** conditional permission plumbing, not proof of WebMCP tool registration, browser support, merchant eligibility, experiment rollout or hosted deployment. The existing prop obtains merged experiment data via `getButtonExperiments()`; external SDK-client assignment remains outside this capsule. Added tests inspect mocked component configuration and were not run.

> [!warning] Documentation and generated evidence
> The changelog names only "fix: pin webpack version", omitting this authored behavior change. The caret range is not an exact pin. The retained generated bundle has neither the flag name nor literal `tools *` in either snapshot, and the bundles differ beyond scoped-style normalization; neither deployed inclusion nor absence is proved. Authored source establishes the conditional branch, with limits mirrored in [[source-github-paypal-checkout-components]] and [[paypal-checkout]].

**Reading boundary:** collected/ingested October 24 as `github-11e76802c5be6fb12f4d`. Fully read complete changed authored component, types/package, new changelog entry, authored patch/test sections, affected prior code and cumulative wiki source/changelog. User-approved mechanical checks for generated code/diff, manifests/inventories and unchanged history: 428 file hashes/sizes/Git blob IDs pass, five modified and 209 unchanged retained files, seven upstream changes all classified. Old raw changelog preserved as identical suffix. Separate notes unavailable. No build/browser/payment test, whole-repository review or generated semantic-equivalence claim.

**Updated areas:** checkout concept first, additive cumulative source/changelog, company/provider catalog and logs. All earlier versions, warnings and raw references preserved; source_count unchanged, no new concept or cross-company comparison required.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/manifest.json), [release](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.438/2026-10-24/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.437--5.0.438/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.437--5.0.438/diff.patch), [Buttons component](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/zoid/buttons/component.jsx), [types](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/src/types.js) and [package](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-24-294b50a/files/package.json).

## `@paypal/checkout-components@5.0.437` (2026-10-09)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.436` | `5.0.437` | `7e1f97d5f50f6cc81a86932fa00c9258f8f7e3f9` | Delta, approved focused reading |

**Finding:** Buttons and Checkout iframe attributes add an explicit payment permission using `getPayPalDomain()`. Comments identify PaymentRequest in iframe fallback as the intent and explain why bare `allow="payment"` would not match frames navigated without `src`. Buttons retains its legacy `allowpaymentrequest`; existing title/role, popup preference, funding and callback behavior remain. Other changes in these two retained runtime files are formatting, not a new window-name monitoring change; test changes remain excluded.

**Impact and limits:** Internal origin-qualified permission configuration, not a new payment method, merchant-facing React/JS API, eligibility grant, saved-payment feature, or proof of browser-policy bypass. Package changes only its version; dependency ranges and all other fields are unchanged. Zoid navigation and the domain helper remain external dependency boundaries. No merchant API migration is documented, and no build/browser/accessibility/payment test or hosted rollout verification was performed.

**Evidence boundary:** Collected/ingested 2026-10-15. Complete changed authored components, current package, affected prior code and cumulative wiki source/changelog read under the item-specific focused-reading approval. Inventories, generated bundle and unchanged raw changelog history checked mechanically. All 428 current/prior file hashes/sizes verified; five retained changes, 209 unchanged, all eight upstream paths classified (three test exclusions). The old raw changelog is an identical suffix. The 408,914-byte generated bundle differs beyond scoped-style normalization and does not independently prove this frame change; no full generated-code equivalence claim. Separate upstream release notes unavailable.

**Updated areas:** Checkout concept first; additive cumulative source, company, provider index and logs. All prior release findings retained, source count unchanged. Work item `github-54919ba63e5200390b6d`.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/manifest.json), [release](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.437/2026-10-15/manifest.json), complete [Buttons](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/src/zoid/buttons/component.jsx) and [Checkout](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-15-7e1f97d/files/src/zoid/checkout/component.jsx), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.436--5.0.437/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.436--5.0.437/diff.patch), [review receipt](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-review-54919ba6.md).

## `@paypal/checkout-components@5.0.436` (2026-09-29)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.435` | `5.0.436` | `5b2afe08b007bd026083492b8242d65047b7d3b8` | Delta, approved focused reading |

**Finding:** The only authored implementation edit changes an eligible Canadian Pay Later product's French label from `Payer en 4` to `Payer plus tard`. Later independent Pay in 4/France conditions can overwrite it; this is not a universal French label change. Legacy and rebranded button text and the configuration's `labelText` use the helper.

**Impact:** Conditional presentation, not a new financing offer, eligibility rule, payment API or merchant migration. Package JSON changes only version; dependency ranges and public exports remain unchanged. Prior iframe accessibility and window-name history remain preserved. No browser/payment or hosted-deployment proof.

**Evidence boundary:** Full changed/prior authored configuration and package reads; full cumulative wiki history; new raw changelog entry and authored comparison sections read. Under the approved focused-reading exception, manifest inventories, all 214 prior and 214 current files, unchanged history and generated evidence were checked mechanically. Four retained changes, 210 unchanged files, no retained additions/removals. The prior raw changelog is an identical suffix. The new label appears in the generated bundle, but a label substitution plus scoped-style normalization does not account for all bundle differences; no full generated-code semantic equivalence is claimed. Separate release notes unavailable; generated tests remain raw-policy-excluded.

**Updated areas:** Pay Later and Checkout concepts first, then cumulative source, company, provider index and logs. All earlier version knowledge retained; no new source or cross-company comparison. Work item: `github-05de85883ddb6e597928`.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/manifest.json), [release](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.436/2026-10-04/manifest.json), [complete authored configuration](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-10-04-5b2afe0/files/src/funding/paylater/config.jsx), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.435--5.0.436/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.435--5.0.436/diff.patch), [review](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-review-05de8588.md).

## `@paypal/checkout-components@5.0.435` (2026-09-21)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.434` | `5.0.435` | `1f668d5ebfba91a6e636f2453aeaba36d65cb5c7` | Delta, approved focused reading |

**Finding:** Adds tests for the existing plain PayPal iframe title and funding-qualified `PayPal-venmo` title. No authored runtime changes; package changes only its version. Both generated bundles differ only in seven scoped-style identifiers under mechanical normalization.

**Impact:** Regression coverage, not a new screen-reader fix, merchant API migration, eligibility change, or hosted deployment proof. The tests inspect captured component configuration and were not run here. Preserve the `5.0.433` aria-label revert and `5.0.434` monitoring behavior.

**Evidence boundary:** 213 prior and 214 current files hash-verified; 211 unchanged. Prior changelog is an identical suffix. Bundle "addition" is a capsule-selection difference, not an upstream new file. Focused-reading approval covers mechanical generated/history checks; no full semantic-read claim for the bundles. Separate release notes unavailable. Test text is retained in the comparison patch, not the raw capsule.

**Updated areas:** cumulative source, Checkout concept, company, provider index and logs. Earlier history preserved; source count unchanged. Work item: `github-b87716491900a0da3802`.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-checkout-components/snapshots/2026-09-27-1f668d5/manifest.json), [release](../../../../raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.435/2026-09-27/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.434--5.0.435/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.434--5.0.435/diff.patch), [review](../../../../tracking/github/repos/paypal/paypal-checkout-components/ingest-review-b8771649.md).

## `@paypal/checkout-components@5.0.434` (2026-09-09)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.433` | `5.0.434` | `79fa938be54dd364bb251e5b5caa49c7c809030a` | Delta, approved focused reading |

**Finding:** Adds checkout-child `window.name` observation. Zoid-shaped names pass silently; other assignments log `checkout_window_name_overwritten` and then update the stored value. Old/new logged values are each truncated to 50 characters, not redacted. Installation errors log `checkout_window_name_spy_error`.

**Impact and limits:** Monitoring, not name blocking or writer authentication. The installation catch does not cover later setter execution; logging failure could interrupt that assignment. No browser/lifecycle or hosted deployment proof. No merchant API migration or dependency-range change documented; the Buttons aria-label revert from `5.0.433` remains.

**Evidence boundary:** Three upstream changed files: checkout component, version-only package manifest and new changelog prefix. The capsule additionally omits the prior generated bundle; this is not an upstream deletion. All 210 unchanged retained files byte-verified. Complete authored component/package read with item-specific focused-reading approval; historical/generated evidence checked mechanically. Separate release notes unavailable.

**Updated areas:** cumulative source, Checkout concept, company, provider index and logs. All earlier versions preserved; no new source or cross-company comparison.

**Evidence:**

- `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.434/2026-09-20/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/src/zoid/checkout/component.jsx`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-79fa938/files/CHANGELOG.md`
- `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.433--5.0.434/comparison.json`
- `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-c58f0a0c.md`

## `@paypal/checkout-components@5.0.433` (2026-09-04)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.432` | `5.0.433` | `e5f517b7311d4e358b546bf796b67560195e4995` | Delta, approved focused reading |

**Finding:** Removes the `aria-label="Payment Button"` added in `5.0.432`. The complete Buttons component returns to its `5.0.431` bytes; funding-qualified title and presentation role remain unchanged.

**Impact:** The changelog explicitly identifies a revert but gives no reason or replacement mitigation. Preserve the label as `5.0.432`-only history. No merchant callback, dependency-range or public-export change; no browser/screen-reader verification or documented merchant API migration.

**Evidence boundary:** Four retained changes, 210 unchanged files byte-verified. Package change is version-only, and prior changelog history is identical. Generated bundle bytes differ but neither contains the label, so no deployed-bundle inference. Upstream release notes unavailable. Full authored component/package read with the separately approved focused-reading exception; generated/history evidence checked mechanically.

**Updated areas:** cumulative source; PayPal Checkout concept; company; provider index; logs. No new source page or cross-company comparison.

**Evidence:**

- `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.433/2026-09-20/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/src/zoid/buttons/component.jsx`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e5f517b/files/CHANGELOG.md`
- `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.432--5.0.433/comparison.json`
- `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-645ba7c9.md`

## `@paypal/checkout-components@5.0.432` (2026-09-01)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.431` | `5.0.432` | `e4c6f20d6bd1f6b1c7cc812a6b89e9a180146478` | Delta, approved focused reading |

**Finding:** Adds `aria-label="Payment Button"` to the Buttons iframe. Its existing funding-qualified title and `role="presentation"` remain. This is a different approach from the `5.0.428` title change reverted in `5.0.429`.

**Impact:** Upstream changelog describes a duplicate screen-reader-announcement fix. No merchant API migration, dependency change or public-export change is documented. Browser/screen-reader behavior was not independently tested. Do not extrapolate this release-specific attribute to later versions.

**Evidence boundary:** Four retained files change; 210 unchanged files are byte-equal. Package JSON changes only its version; the cumulative upstream changelog is a new entry plus identical history. The generated bundle changes but does not contain the new label, so authored source is the authority for this finding, not evidence of hosted deployment. Separate release notes are unavailable. The user approved focused reading of authored source/package and mechanical review of generated/history evidence; no full semantic-read claim for the large bundle or patch.

**Updated areas:** cumulative source, PayPal Checkout concept, company, provider index and logs. Earlier releases preserved; no new source page or cross-company comparison.

**Evidence:**

- `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.432/2026-09-20/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/manifest.json`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/src/zoid/buttons/component.jsx`
- `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-20-e4c6f20/files/CHANGELOG.md`
- `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.431--5.0.432/comparison.json`
- `tracking/github/repos/paypal/paypal-checkout-components/ingest-review-ac14a515.md`

## `@paypal/checkout-components@5.0.431` (2026-08-24)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.430` | `5.0.431` | `9bb1162373b4dd96d5a3196dbfab41990f606bb7` | Delta |

**Important findings:** The package version advances to `5.0.431`; the changelog records only `chore(release): 5.0.430`. Changed retained files are limited to the changelog, package manifest, and generated bundle. No authored source, public API export, or dependency range change is reported.

**Developer or merchant impact:** `5.0.431` carries forward the `5.0.429` restoration of the plain `PayPal` generic iframe title. No new merchant or runtime behavior is established.

**Migration action:** None documented.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.431` release-only boundary; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable. Generated-bundle churn is not used to infer a new capability when no authored source changed.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.431/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.430--5.0.431/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/CHANGELOG.md`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-9bb1162/files/package.json`

## `@paypal/checkout-components@5.0.430` (2026-08-24)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.429` | `5.0.430` | `1e6da3424d7bb5654bf4a2479702b521dc69aa01` | Delta |

**Important findings:** The package version advances to `5.0.430`; the changelog records only `chore(release): 5.0.429`. Changed retained files are limited to the changelog, package manifest, and generated bundle. No authored source, public API export, or dependency range change is reported.

**Developer or merchant impact:** `5.0.430` carries forward the `5.0.429` restoration of the plain `PayPal` generic iframe title. No new merchant or runtime behavior is established.

**Migration action:** None documented.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.430` release-only boundary; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable. Generated-bundle churn is not used to infer a new capability when no authored source changed.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.430/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.429--5.0.430/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/CHANGELOG.md`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-1e6da34/files/package.json`

## `@paypal/checkout-components@5.0.429` (2026-08-24)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.428` | `5.0.429` | `a7b2d958ce0510951a811e5c152181fd16d1512a` | Delta |

**Important findings:** This release completely reverts the `5.0.428` screen-reader title change. A no-funding-source Buttons iframe is again titled plain `PayPal`, while funding-specific titles remain `PayPal-<fundingSource>`. No public API export or dependency range changes are reported.

**Developer or merchant impact:** The distinct `PayPal Payment Buttons` generic title exists only in `5.0.428`; it must not be assumed for `5.0.429`. The source does not explain why the accessibility fix was reverted or identify a replacement mitigation.

**Migration action:** No merchant API action is documented. Accessibility validation should be version-specific, especially for deployments moving from `5.0.428` to `5.0.429`.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.429` accessibility fix revert; PayPal Checkout concept; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable. The changelog proves the explicit revert and the source diff proves exact restoration of the prior title expression; affected screen readers, browsers, and rollback rationale remain undocumented.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.429/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.428--5.0.429/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/CHANGELOG.md`
- Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/src/zoid/buttons/component.jsx`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-a7b2d95/files/package.json`

## `@paypal/checkout-components@5.0.428` (2026-08-18)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.427` | `5.0.428` | `861ab38f819840054eaed903bfc1ce32eb9b535f` | Delta |

**Important findings:** The no-funding-source Buttons iframe title changes from plain `PayPal` to `PayPal Payment Buttons`; funding-specific titles remain `PayPal-<fundingSource>`. The changelog identifies this as a fix for a duplicate PayPal screen-reader announcement. No public API export or dependency range changes are reported.

**Developer or merchant impact:** Assistive-technology users receive a distinct generic button-container title instead of one that collides with the PayPal funding title. The merchant callback and payment contracts are unchanged.

**Migration action:** No merchant action is documented. Consumers pinned to older component bundles need a version containing this fix to receive it.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.428` screen-reader title fix; PayPal Checkout concept; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable. The changelog describes the accessibility outcome, while the retained source proves the exact iframe-title branch. It does not identify affected screen readers or browser versions.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.428/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.427--5.0.428/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/CHANGELOG.md`
- Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/src/zoid/buttons/component.jsx`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-861ab38/files/package.json`

## `@paypal/checkout-components@5.0.427` (2026-08-14)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.426` | `5.0.427` | `6afd3b4e8a9c176ef3d59217cab257af286d1c03` | Delta |

**Important findings:** Austria joins Germany in the Pay Later runtime branch that renders `Später Bezahlen`, and both responsive label-sizing paths now include the `AT` product variant. Rebranded button and overlay styles replace the `PayPal Plain` family with `PayPalOpen-Regular`. The packet reports no public API export change.

**Developer or merchant impact:** Eligible Austrian Pay Later presentation receives the localized label and matching compact sizing. This exact source does not prove that a merchant or buyer is eligible for Pay Later in Austria. The font change is visual presentation, while the `@percy/playwright` pin affects repository testing only.

**Migration action:** No merchant JavaScript API migration is documented. Teams that fork or visually test the component should account for the font-family change and pinned Percy Playwright version.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.427` Austria Pay Later presentation; Pay Later and Checkout concepts; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable. Findings come from the retained changelog, package manifest, complete assigned delta, exact comparison, and source implementation. Backend-provided `AT` variant handling is presentation evidence, not product-availability evidence.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.427/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.426--5.0.427/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/CHANGELOG.md`
- Pay Later label logic: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/funding/paylater/config.jsx`
- Responsive sizing logic: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/ui/buttons/styles/styleUtils.js`
- Rebranded page font: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/src/ui/buttons/styles/page.js`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-6afd3b4/files/package.json`

## `@paypal/checkout-components@5.0.426` (2026-08-04)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `5.0.425` | `5.0.426` | `48d428cb79a6d13162cc223cac044043afacdfe5` | Delta |

**Important findings:** The release upgrades Prettier from `^2.5.1` to `^3.9.6`, changes the declared development engines from Node `^18`/npm `8` to Node `^22`/npm `10`, pins `.nvmrc` to `22.22.3`, and moves `@krakenjs/zoid` from `^10.5.3` to `^10.6.0`. The packet reports no public API export change.

**Developer or merchant impact:** Repository contributors and source builders must use the newer Node/npm toolchain. The broad retained diff is primarily formatting and legacy tooling cleanup; it is not evidence of a new checkout capability or merchant eligibility change.

**Migration action:** Consumers rebuilding or contributing to this repository should align with Node 22, npm 10, and Prettier 3. Hosted JavaScript SDK integrators have no documented merchant API migration in this release.

**Updated source sections:** overview; evidence boundary; grounding excerpts; `5.0.426` maintenance boundary; PayPal company and provider index version references.

**Evidence boundary:** Upstream release notes were unavailable, so the release finding comes from the retained changelog, package manifest, complete assigned delta, and exact comparison. The Zoid range change does not by itself prove a user-visible runtime change.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.426/2026-09-01/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/5.0.425--5.0.426/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/CHANGELOG.md`
- Package manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/package.json`
- Node pin: `raw/github/paypal/paypal-checkout-components/snapshots/2026-09-01-48d428c/files/.nvmrc`

## `@paypal/checkout-components@5.0.425` (2026-07-22)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | `4.1.47` | `5.0.425` | `e03bffc45b7a3c7f36346a514f34ebbd168dd403` | Full |

**Important findings:** The exact patch forwards bfcache events through post-robot. Across the accumulated v5 history, the runtime expands beyond v4 Buttons and Checkout with public Card Fields, Marks, Payment Fields, Hosted Buttons, Wallet, and Saved Payment Methods interfaces; Venmo gains desktop/QR handling and vault-without-purchase implementation.

**Developer or merchant impact:** Treat each capability as version-qualified runtime evidence. Venmo vault-without-purchase remains experiment-gated in this source, and shipping callbacks are excluded for its vaultable app-switch/QR presentation. Merchant availability still requires current product documentation and account eligibility.

**Migration action:** Major upgrades from v4 must review component loading, callback contracts, funding eligibility, popup/app-switch behavior, and the matching `paypal/paypal-js` integration. The `5.0.425` patch itself requires no documented merchant API migration.

**Updated source sections:** evidence boundary; v5 accumulated architecture; PayPal Checkout, Vault, and Expanded Checkout concepts; PayPal company summary.

**Evidence boundary:** Upstream release notes were unavailable. The exact patch finding comes from the retained changelog; broader findings come from the complete retained source capsule and the `4.1.47` to `5.0.425` comparison. They do not prove current merchant availability.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/5.0.425/2026-07-23/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/manifest.json`
- Comparison: `tracking/github/repos/paypal/paypal-checkout-components/comparisons/checkout-components/4.1.47--5.0.425/comparison.json`
- Changelog: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/CHANGELOG.md`
- Public interfaces: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/interface/`
- Venmo funding config: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/funding/venmo/config.jsx`
- Saved Payment Methods component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-e03bffc/files/src/zoid/saved-payment-methods/component.jsx`

## `@paypal/checkout-components@4.1.47` (2019-02-07)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/checkout-components` | Initial baseline | `4.1.47` | `289055a52c55911417d25082681ac626c4c9d160` | Full |

**Important findings:** The historical runtime implements Zoid-based PayPal Buttons and Checkout components, validates merchant order and billing-agreement callbacks, filters funding by server eligibility plus layout/platform constraints, and limits horizontal layouts to two funding sources. Its Venmo configuration is mobile-only and secondary.

**Developer or merchant impact:** A merchant-supplied `createOrder` callback must return a string order ID. Billing agreements cannot be configured together with order creation and require `vault=true`. Button visibility depends on eligibility and presentation context, not configuration alone.

**Migration action:** None for this historical baseline. Use it to answer version-specific v4 questions, not as the implementation guide for a current PayPal integration.

**Updated source sections:** repository responsibility; merchant callback contract; funding eligibility; historical Venmo behavior; public and security boundary; PayPal Checkout concept and company summary.

**Evidence boundary:** No upstream release notes were available for this tag. Findings come from the complete retained 90-file source capsule. The snapshot does not prove current product availability or later desktop Venmo QR behavior.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/4.1.47/2026-07-23/manifest.json`
- Snapshot manifest: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/manifest.json`
- Release notes record: `raw/github/paypal/paypal-checkout-components/releases/checkout-components/4.1.47/2026-07-23/release-notes.md`
- README: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/README.md`
- Buttons component: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/buttons/component.jsx`
- Funding eligibility: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/funding/funding.js`
- Venmo funding config: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/funding/venmo/config.jsx`
- Public button interface: `raw/github/paypal/paypal-checkout-components/snapshots/2026-07-23-289055a/files/src/interface/button.js`
