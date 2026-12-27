---
title: "GitHub: paypal/paypal-sdk-release"
type: source
date_ingested: 2026-08-21
date_updated: 2026-12-27
original_format: github-repo
raw_files:
  - "github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-11-19-831ecb3/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-11-19-71b3985/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-11-19-d34cc9c/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-15-9e81e2b/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-15-d37489b/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-27aa46b/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-da10cb8/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-2e5394c/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-627d37c/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-7f58511/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-8924d8f/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-5f04b0c/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-7597acd/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-f0dd88b/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-3a1548a/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/manifest.json"
  - "github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/manifest.json"
tags: [paypal, javascript-sdk, release-automation, dependency-manifest, github-repository]
---

## Overview

`paypal/paypal-sdk-release` is the assembly and release repository for a combined PayPal and Braintree browser SDK bundle. This cumulative page starts with package-qualified baseline `@paypal/sdk-release@5.0.569` at exact SHA `71e5116c56355a60bc8af337720116047d4d6ab8`.

Repository: <https://github.com/paypal/paypal-sdk-release>

Current locally ingested **tagged** assembly: `@paypal/sdk-release@5.0.588`, accepted November 19, 2026 after serial deltas for `5.0.586` and `5.0.587`. Its exact Checkout Components pin is `5.0.440`; this does not establish hosted rollout. The later `5.0.442` pin is separate unreleased branch evidence.

## Unreleased `default-branch@811d1b3`

The only direct dependency change since `546918e` is `@paypal/sdk-client` **4.0.205 -> 4.0.206**. All three manifests below declare `"version": "5.0.588"` (line 3), so use the tag or commit to identify the actual pins.

| Assembly evidence | Checkout Components (line 70) | Messaging Components (line 76) | SDK Client (line 78) |
| --- | --- | --- | --- |
| [Tagged 5.0.588](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-831ecb3/files/package.json) | `5.0.440` | `1.101.0` | `4.0.205` |
| [Unreleased 546918e](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/files/package.json) | `5.0.442` | `1.101.0` | `4.0.205` |
| [Unreleased 811d1b3](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/files/package.json) | `5.0.442` | `1.101.0` | `4.0.206` |

The [wrapper](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/files/index.js) still delegates to `setupSDK(components)`. All ten retained files other than `package.json` are byte-identical to `546918e`. The [upstream comparison](https://github.com/paypal/paypal-sdk-release/compare/546918ea21081ca3d6db4e4f68afd37bc71ad5ac...811d1b3038e98dd647200f3d61f4937db125c1fa) also lists `package-lock.json`, which is outside the retained scope. The pin identifies the SDK Client version to investigate separately; it does not prove a change to hosted checkout, vaulting or merchant integration requirements.

Focused delta ingested 2026-12-27, item `github-97399660d47e3ebdc664`: `main` at `546918ea21081ca3d6db4e4f68afd37bc71ad5ac` to `811d1b3038e98dd647200f3d61f4937db125c1fa` (2026-12-21T20:14:53Z). See the [scoped comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/546918e--811d1b3/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/546918e--811d1b3/diff.patch). No new assembly release is recorded.

## Unreleased `default-branch@546918e`

Delta ingested 2026-12-13 in `github-eab22f8700f44b9ad883`. Exact transition: tagged `831ecb39961da23b3cfd6a74855af0920ba6712a` to `main` at `546918ea21081ca3d6db4e4f68afd37bc71ad5ac` (2026-12-07T20:15:23Z).

Only `package.json` changed in the retained capsule. The Checkout Components pin moves from `5.0.440` to `5.0.442`; the other eleven direct pins and all other manifest fields are unchanged. The ten other retained files are byte-identical. Grounding: both manifests say `"version": "5.0.588",` (line 3); line 70 changes from `"@paypal/checkout-components": "5.0.440",` to `"@paypal/checkout-components": "5.0.442",`.

The exact Git tree comparison also identifies 218 policy-out-of-scope `cdn/` paths and one out-of-scope `package-lock.json` change; their contents were not ingested. The `546918e` tree lists `cdn/5.0.588/paypal/checkout-components/tarballs/5.0.440.tgz`, not a `5.0.442` tarball under that artifact directory. This is tree-path evidence, not tarball inspection or a live CDN check. The new pin proves neither publication of a new SDK assembly nor deployment, merchant migration, or a PayPal JS/React upgrade. For independent component changes, see [[changelog-github-paypal-checkout-components]].

Evidence: [prior package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-831ecb3/files/package.json), [current package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/files/package.json), [scoped comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/831ecb3--546918e/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/831ecb3--546918e/diff.patch) and [Git tree at exact SHA](https://github.com/paypal/paypal-sdk-release/tree/546918ea21081ca3d6db4e4f68afd37bc71ad5ac/cdn/5.0.588/paypal/checkout-components/tarballs).

## `@paypal/sdk-release@5.0.588` (tag timestamp 2026-11-16T20:15:32Z)

- **Transition:** `5.0.587` -> `5.0.588`; exact SHA `831ecb39961da23b3cfd6a74855af0920ba6712a`; serial focused delta ingest 2026-11-19, item `github-3df39f7681b2f5f0a360`.
- **Findings:** Checkout Components advances from `5.0.439` to exactly `5.0.440`; the other 11 direct pins are unchanged. The independently ingested component tag reverts the temporary buyer-IP masking signal and retains the protected Hosted Buttons fix. Only `package.json` changed in the retained capsule; the other ten retained files are byte-identical. No GitHub release notes were available.
- **Boundary:** Direct package pins do not establish excluded lockfile/CDN contents, deployed SDK traffic, a merchant migration, or PayPal JS/React changes.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-831ecb3/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-831ecb3/files/package.json), [release record](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.588/2026-11-19/manifest.json), [comparison manifest](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.587--5.0.588/comparison.json).


## `@paypal/sdk-release@5.0.587` (tag timestamp 2026-11-09T21:41:52Z)

- **Transition:** `5.0.586` -> `5.0.587`; exact SHA `71b3985508e813a387c275254680a3c4603f6d41`; serial focused delta ingest 2026-11-19, item `github-e0310775fc5d24f239da`.
- **Findings:** Checkout Components advances from `5.0.438` to `5.0.439`; the other 11 direct pins are unchanged. The independently ingested component tag contains the protected Hosted Buttons helper fix and the temporary buyer-IP masking signal. Only `package.json` changed in the retained capsule; the other ten retained files are byte-identical. No GitHub release notes were available.
- **Boundary:** Direct package pins do not establish excluded lockfile/CDN contents, deployed SDK traffic, a merchant migration, or PayPal JS/React changes.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-71b3985/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-71b3985/files/package.json), [release record](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.587/2026-11-19/manifest.json), [comparison manifest](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.586--5.0.587/comparison.json).


## `@paypal/sdk-release@5.0.586` (tag timestamp 2026-11-09T20:15:07Z)

- **Transition:** `5.0.585` -> `5.0.586`; exact SHA `d34cc9c0c92eb4e3bb8d079bad01aa03482c7626`; serial focused delta ingest 2026-11-19, item `github-223cdb72faeb178e640f`.
- **Findings:** Version-only retained change; all 12 direct dependency pins are unchanged, including Checkout Components `5.0.438`. Only `package.json` changed in the retained capsule; the other ten retained files are byte-identical. No GitHub release notes were available.
- **Boundary:** Direct package pins do not establish excluded lockfile/CDN contents, deployed SDK traffic, a merchant migration, or PayPal JS/React changes.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-d34cc9c/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-19-d34cc9c/files/package.json), [release record](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.586/2026-11-19/manifest.json), [comparison manifest](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.585--5.0.586/comparison.json).


Historical November 3 checkpoint: `@paypal/sdk-release@5.0.585`, delta ingested November 3, 2026 after separately completed `5.0.584`. The `5.0.584` Messaging advance to `1.101.0` is preserved; `5.0.585` changes only the retained package version, leaving all twelve direct component pins unchanged. These pins are composition evidence, not inclusion of unreleased Checkout code or proof of hosted traffic.

Historical October 25 checkpoint: `@paypal/sdk-release@5.0.583` (released 2026-10-19, ingested 2026-10-25). It pins Checkout `5.0.438`, Messaging `1.99.1`, Common `1.0.63` and SDK Client `4.0.205`; the other eight direct pins match baseline `5.0.569`. Each intermediate version remains below and in [[changelog-github-paypal-sdk-release]]. This is not a live upstream-latest or deployed-traffic assertion.

## Evidence boundary

- This repository proves which direct component package versions were assembled by `@paypal/sdk-release@5.0.569` and how that assembly is upgraded, published, and deployed. It does not prove that every component is enabled for a merchant, region, buyer, or transaction.
- Component implementation behavior remains owned by independently collected repositories such as [[source-github-paypal-checkout-components]], [[source-github-paypal-sdk-logos]], and [[source-github-paypal-js]]. Do not transfer behavior between their package versions merely because they appear in this release manifest.
- Upstream provides no GitHub release notes for tag `v5.0.569`. The initial baseline therefore comes from the complete retained capsule rather than a release-note narrative.
- The policy capsule excludes the large transitive `package-lock.json` and embedded CDN tarballs. Direct dependencies are retained in `package.json`; exact transitive dependency or packaged-artifact questions require a supplement pinned to this SHA.

## Grounding excerpts

- `"version": "5.0.585",` - `raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/files/package.json:3`.
- `"@paypal/checkout-components": "5.0.438",` - same package, line 70.
- `"@paypal/messaging-components": "1.101.0",` - same package, line 76.
- `"@paypal/sdk-client": "4.0.205"` - same package, line 78.

- `"version": "5.0.584",` - `raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/files/package.json:3`.
- `"@paypal/checkout-components": "5.0.438",` - same package, line 70.
- `"@paypal/messaging-components": "1.101.0",` - same package, line 76.
- `"@paypal/sdk-client": "4.0.205"` - same package, line 78.

> "Wrapper module to test and release combined client SDK modules for PayPal and Braintree."
>
> `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/README.md:14`

> "Unified SDK wrapper module for tests, shared build config, and deploy."
>
> `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/package.json:4`

> "Error: Only @paypal packages are allowed."
>
> `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/deploy.yml:45-47`

> "Ensure SVGs have been published on CDN"
>
> `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/publish.yml:32-33`

> `return setupSDK(components);`
>
> `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/index.js:3-6`

## Release assembly at `5.0.569`

The package manifest pins twelve direct PayPal components:

| Component | Version | Assembly role |
| --- | --- | --- |
| `@paypal/checkout-components` | `5.0.428` | Checkout presentation and browser runtime |
| `@paypal/messaging-components` | `1.94.0` | Pay Later and promotional messaging |
| `@paypal/applepay-components` | `1.8.2` | Apple Pay browser component |
| `@paypal/googlepay-components` | `1.3.5` | Google Pay browser component |
| `@paypal/card-components` | `1.0.59` | Card component runtime |
| `@paypal/common-components` | `1.0.60` | Shared component behavior |
| `@paypal/example-components` | `1.0.28` | Example component package |
| `@paypal/funding-components` | `1.0.32` | Funding presentation components |
| `@paypal/identity-components` | `5.0.14` | Identity component package |
| `@paypal/legal-components` | `1.2.2` | Legal presentation components |
| `@paypal/muse-components` | `1.3.98` | Muse component package |
| `@paypal/sdk-client` | `4.0.204` | SDK setup runtime used by the wrapper entry point |

The entry point imports `setupSDK` from `@paypal/sdk-client/src` and delegates its `components` argument to that function. The retained function accepts `namespace` and a misspelled `verison` parameter but does not use either parameter. This is source-level wrapper behavior, not a documented merchant API contract.

## Assembly update: `@paypal/sdk-release@5.0.570`

Released 2026-08-25; delta-ingested 2026-10-04 at SHA `0fcbea21c0ee4fb63c0c5ed6441eb51ff33832f8`, after `5.0.569`.

| Direct component | At `5.0.569` | At `5.0.570` |
| --- | --- | --- |
| `@paypal/checkout-components` | `5.0.428` | `5.0.431` |
| `@paypal/messaging-components` | `1.94.0` | `1.95.1` |

All ten other direct pins, development dependencies, scripts and engine requirements are unchanged. Only `package.json` changes within the eleven-file retained capsule; the wrapper, README and workflows are byte-identical. This is assembly evidence, not a new merchant API or proof of enabled/deployed component behavior. No GitHub release notes are available. Excluded lockfile/CDN-artifact changes remain outside the implementation evidence boundary.

Grounding in `raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/files/package.json`: line 3 `"version": "5.0.570",`; line 70 `"@paypal/checkout-components": "5.0.431",`; line 76 `"@paypal/messaging-components": "1.95.1",`; line 78 `"@paypal/sdk-client": "4.0.204"`.

Evidence: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/manifest.json), [note record](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/diff.patch). Older assembly knowledge remains above; release history is in [[changelog-github-paypal-sdk-release]].

Comparison identity and hashes for `5.0.570`: [comparison manifest](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/comparison.json).

## Assembly update: `@paypal/sdk-release@5.0.571`

Released 2026-08-31; delta ingest 2026-10-04 after `5.0.570`, SHA `3a1548a1efda9e86a49c9bfe459e07917c14ece4`. All twelve direct component pins remain unchanged; the retained package edit is version-only.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.570 -> 5.0.571](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.572`

Released 2026-09-01; delta ingest 2026-10-04 after `5.0.571`, SHA `f0dd88b1e8e7d9b86fbe406501c7fc04b1903761`. Checkout Components advances `5.0.431` -> `5.0.432`; the other eleven direct pins remain unchanged.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.571 -> 5.0.572](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.573`

Released 2026-09-07; delta ingest 2026-10-04 after `5.0.572`, SHA `7597acd9ddb49fa50c9948252768401a987c4fb8`. Checkout Components `5.0.432` -> `5.0.433`; Messaging Components `1.95.1` -> `1.96.0`; other ten direct pins unchanged.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.572 -> 5.0.573](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.574`

Released 2026-09-09; delta ingest 2026-10-04 after `5.0.573`, SHA `5f04b0c4743893851fa6465a4ed14179d5024fbc`. Checkout Components `5.0.433` -> `5.0.434`; the other eleven direct pins remain unchanged.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.573 -> 5.0.574](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.575`

Released 2026-09-14; delta ingest 2026-10-04 after `5.0.574`, SHA `8924d8f8be85332d841d8a4dd527a0b1871996bd`. All twelve direct pins remain unchanged; the retained package edit is version-only.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.574 -> 5.0.575](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.576`

Released 2026-09-14; delta ingest 2026-10-04 after `5.0.575`, SHA `7f58511a2151384f823163b30699ec20adad1c61`. All twelve direct pins remain unchanged; the retained package edit is version-only.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.575 -> 5.0.576](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.577`

Released 2026-09-21; delta ingest 2026-10-04 after `5.0.576`, SHA `627d37cee3a23ba7b256eeff8f3e9ca425208465`. Checkout Components `5.0.434` -> `5.0.435`; Messaging Components `1.96.0` -> `1.97.0`; other ten direct pins unchanged.  Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.576 -> 5.0.577](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.578`

Released 2026-09-22; delta ingest 2026-10-04 after `5.0.577`, SHA `2e5394ce06e946b5e51b2aa34f201ecc9b5c5e48`. Common Components `1.0.60` -> `1.0.61`; the other eleven direct pins remain unchanged. Common Components implementation is absent from this capsule; its behavioral delta requires independent exact-version evidence. Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.577 -> 5.0.578](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.579`

Released 2026-09-28; delta ingest 2026-10-04 after `5.0.578`, SHA `da10cb8de5930be798cf44881a175c3c521326c2`. Common Components `1.0.61` -> `1.0.62`; Messaging Components `1.97.0` -> `1.98.0`; other ten direct pins unchanged. Common Components behavior requires independent exact-version evidence; Messaging behavior remains owned by [[source-github-paypal-messaging-components]]. Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.578 -> 5.0.579](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.580`

Released 2026-09-29; delta ingest 2026-10-04 after `5.0.579`, SHA `27aa46b6623c9b20a74d5c58ce060be25be68dc4`. Checkout Components `5.0.435` -> `5.0.436`; the other eleven direct pins remain unchanged. Common remains `1.0.62`, Messaging remains `1.98.0`. Only `package.json` differs in the retained eleven-file capsule; the other ten files, development dependencies, scripts and engine requirements are unchanged. No GitHub release notes or merchant migration are established. Excluded lockfile/CDN changes remain an evidence gap.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.579 -> 5.0.580](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.581`

Released 2026-10-05 at SHA `d37489b5266805670aeecee1cd846ce8242deba2`; delta ingested 2026-10-15 after `5.0.580`. Only `package.json` changes in the retained capsule, and only its version field changes. All twelve direct pins and the ten other retained files are unchanged: Checkout stays `5.0.436`, Messaging `1.98.0`, Common `1.0.62`. No retained tooling/API change or merchant migration is established. Separate release notes are unavailable; excluded lockfile/CDN artifacts may change independently, so this is not a whole-repository or deployed-bundle equivalence claim.

Grounding in this snapshot's `files/package.json`: line 3 `"version": "5.0.581",`; line 70 `"@paypal/checkout-components": "5.0.436",`; line 76 `"@paypal/messaging-components": "1.98.0",`.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.580 -> 5.0.581](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.582`

Released 2026-10-12 at SHA `9e81e2b176ff956e378917927459d35069b598a2`; delta ingested 2026-10-15 after `5.0.581`.

| Direct component | At `5.0.581` | At `5.0.582` |
| --- | --- | --- |
| `@paypal/checkout-components` | `5.0.436` | `5.0.437` |
| `@paypal/messaging-components` | `1.98.0` | `1.99.0` |

The other ten direct pins, development dependencies, scripts and engine requirements are unchanged. Only `package.json` differs in the eleven-file retained capsule; the other ten files are hash-identical. Release notes are unavailable. Excluded lockfile/CDN artifacts remain outside the implementation evidence, and no merchant migration is established by this capsule.

This proves the manifest includes Checkout `5.0.437`, not that hosted traffic uses it. Its independent implementation evidence is in [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. Messaging `1.99.0` has not been independently collected/ingested in this round: consult/recollect [[source-github-paypal-messaging-components]] before assigning behavioral changes to that pin. The assembly release does not update the independently versioned PayPal JS loader or React wrapper.

Grounding in this snapshot's `files/package.json`: line 3 `"version": "5.0.582",`; line 70 `"@paypal/checkout-components": "5.0.437",`; line 76 `"@paypal/messaging-components": "1.99.0",`.

Exact package and release evidence appears under Raw Sources; comparison: [5.0.581 -> 5.0.582](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/diff.patch). Earlier version knowledge is preserved.

## Assembly update: `@paypal/sdk-release@5.0.583`

Released 2026-10-19 at SHA `b544787bd6b5df35e64b98bf91744b24d99cf34d`; delta ingested 2026-10-25 after `5.0.582`.

| Direct component | At `5.0.582` | At `5.0.583` |
| --- | --- | --- |
| `@paypal/checkout-components` | `5.0.437` | `5.0.438` |
| `@paypal/common-components` | `1.0.62` | `1.0.63` |
| `@paypal/messaging-components` | `1.99.0` | `1.99.1` |
| `@paypal/sdk-client` | `4.0.204` | `4.0.205` |

The other eight direct pins, development dependencies, scripts and engine requirements are unchanged. Only `package.json` changes within the eleven-file retained capsule; the ten other files, including the wrapper and workflows, are hash-identical. No GitHub release notes are available. The packet records excluded lockfile/CDN changes but does not retain their contents; this is not whole-repository equivalence or proof of deployed traffic.

This assembly includes Checkout `5.0.438`; its separately maintained implementation evidence belongs to [[source-github-paypal-checkout-components]] and [[changelog-github-paypal-checkout-components]]. The manifest alone does not establish Common `1.0.63`, Messaging `1.99.1` or SDK Client `4.0.205` implementation behavior. No new merchant API, eligibility, migration or PayPal JS loader/React release follows from these assembly pins.

Grounding in `raw/github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/files/package.json`: line 70 `"@paypal/checkout-components": "5.0.438",`; line 71 `"@paypal/common-components": "1.0.63",`; line 76 `"@paypal/messaging-components": "1.99.1",`; line 78 `"@paypal/sdk-client": "4.0.205"`.

Evidence: [comparison manifest](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/diff.patch). Exact raw and release evidence appears below. All earlier assembly history is preserved.

## Assembly update: `@paypal/sdk-release@5.0.584`

Exact SHA `3d4fd1acbe48ca5fffb6900d4f02f20aa96fafb0`; release record `2026-10-26T20:19:53Z` (October 27 in Asia/Shanghai), collected and delta ingested November 3, 2026 after `5.0.583`. Work item `github-edf0e43e5de93cafa1bb`.

The complete [package manifest](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/files/package.json) changes only the package version and `dependencies["@paypal/messaging-components"]`, from `1.99.1` to `1.101.0`. All other eleven direct component pins remain unchanged, including Checkout `5.0.438`, Common `1.0.63` and SDK Client `4.0.205`. Development dependencies, scripts, engines and retained wrapper/workflows are unchanged. The packet's `dependency_changes` array is empty, but this direct manifest edit is present; the automated array is not an exhaustive dependency comparison.

This establishes assembly composition only. Consult independently ingested [[source-github-paypal-messaging-components]] and its [[changelog-github-paypal-messaging-components]] for implementation behavior. The unchanged Checkout pin does not establish inclusion of unreleased `default-branch@dcd6abf` interaction/masking code; keep that independent SHA-qualified evidence separate. No new merchant API, React wrapper, eligibility, migration or hosted rollout is proved by these pins.

**Evidence/reading:** complete assigned delta raw, release record, comparison and cumulative wiki source/changelog read before edits; four located package excerpts ground the findings. Eleven files per snapshot, one modified and ten unchanged, no additions/removals; all 22 prior/current sizes, SHA-256 values and Git blob IDs verified, with ten common files byte-equal. All 220 upstream paths have dispositions: one retained package and 219 policy-excluded lockfile/CDN paths. Excluded contents are not implementation evidence, and unchanged direct pins do not imply an unchanged transitive lockfile or CDN build. Separate release notes are unavailable, as recorded by the empty notes file and manifest. No upstream build, dependency installation, browser or payment execution. Historical activation contradiction, all earlier assembly sections and raw references remain.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/manifest.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.584/2026-11-03/manifest.json), [empty notes record](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.584/2026-11-03/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.583--5.0.584/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.583--5.0.584/diff.patch).

## Assembly update: `@paypal/sdk-release@5.0.585`

Exact SHA `84f436cecece9367c3e87a3c172e4b37c6920ffc`; release record `2026-11-02T20:15:27Z` (November 3 in Asia/Shanghai), collected and delta ingested November 3, 2026 after the completed `5.0.584` ingest. Work item `github-5c62552d1219036b904a`.

The complete [package manifest](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/files/package.json) differs from `5.0.584` only in `version: 5.0.585`. All twelve direct component pins are identical: Messaging `1.101.0`, Checkout `5.0.438`, Common `1.0.63` and SDK Client `4.0.205` remain. Every other package field and the ten other retained files, including wrapper, workflows and scripts, are unchanged. This establishes no new retained API/tooling behavior or merchant migration. It is not whole-repository equivalence: excluded lockfile/CDN paths change independently, and their contents are not retained/read in this capsule.

The unchanged Checkout pin does not establish that the independently ingested unreleased `default-branch@dcd6abf` code is assembled or deployed. Likewise, the assembly number does not upgrade the PayPal JS loader or React wrapper. No hosted traffic, product eligibility, transitive resolution or packaged-artifact equivalence claim is made. The earlier activation documentation warning remains unresolved; this package still defines no `activate` script.

**Evidence/reading:** complete assigned changed package, prior/current manifests, release record/empty notes, comparison and cumulative wiki history read; four exact package excerpts extracted before edits. All 22 prior/current file sizes/SHA-256/Git blob IDs pass; ten common files byte-equal. All 220 upstream paths disposed (one retained, 219 policy-excluded). No packet gaps/unclassified changes, no upstream build/test, dependency installation, browser or payment execution. All earlier version sections, warnings and raw references preserved. Serial review: `tracking/github/repos/paypal/paypal-sdk-release/ingest-review-2026-11-03.md`.

**Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/manifest.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.585/2026-11-03/manifest.json), [empty notes](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.585/2026-11-03/release-notes.md), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.584--5.0.585/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.584--5.0.585/diff.patch).

## Upgrade, publish, and deployment flow

The README exposes add, upgrade, remove, release, and activation operations. It explicitly warns that release triggers npm publication and production deployment, while activation moves a published version into traffic and supports selecting a prior version for rollback.

> [!warning] Upstream activation contradiction
> The README instructs operators to run `npm run activate` and `npm run activate x.x.x`, but the retained `package.json` defines no `activate` script. The capsule therefore establishes the documented operational intent, not an executable activation command at `5.0.569`; live operational tooling may exist outside the retained repository evidence.

The scheduled deployment workflow runs each Monday at `19:00` UTC and can also be dispatched manually. It reinstalls dependencies, optionally upgrades one filtered package, rejects filters outside the `@paypal/` namespace, pins `@krakenjs/zoid` during the scheduled upgrade, and invokes the package release command with npm credentials.

Separate workflows provide:

- pull-request and main-branch validation through `npm test`;
- a release dry run;
- manual dependency upgrade without the scheduled Zoid rejection;
- lockfile regeneration and commit; and
- manual npm publication after checking that SDK logo assets are available on the PayPal CDN.

The logo check reads the resolved `@paypal/sdk-logos` version from the lockfile and requests `paypal-default.svg` from the corresponding versioned CDN directory. Because the lockfile is outside this capsule, the exact logo version used by `5.0.569` is an explicit evidence gap.

Resolution of the `5.0.582` ingest checkpoint (2026-10-15): the independently ingested Messaging `1.99.0` implementation now documents prequalification amount forwarding and authored label/heading/disclaimer changes. See [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]]. The earlier collection/reading gap above is closed; hosted rollout, eligibility and runtime accessibility remain unproven.

## Version-qualified use

Use this repository first when a question asks which component versions formed a specific PayPal SDK release or how PayPal's release assembly was promoted. Then consult the independently versioned component source and changelog for implementation details. At initial baseline ingestion, the `5.0.569` manifest pinned Checkout Components `5.0.428`, while the then-local checkout-components source ended at `5.0.425`; that older snapshot did not establish behavior introduced in `5.0.426` through `5.0.428`. This is historical collection context, not the current endpoint of the independently maintained component history.

For future `@paypal/sdk-release` updates, compare `package.json` first. A component-version change identifies which independent repository may need recollection, but it does not itself establish the component's implementation delta.

## Related

- Company: [[paypal]]
- Concept: [[paypal-checkout]]
- Release history: [[changelog-github-paypal-sdk-release]]
- Checkout runtime: [[source-github-paypal-checkout-components]]
- JS loader and React wrappers: [[source-github-paypal-js]]
- SDK artwork: [[source-github-paypal-sdk-logos]]

## Raw Sources

- Unreleased `default-branch@811d1b3`: [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/files/package.json), [wrapper](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/files/index.js).

- Unreleased `default-branch@546918e`: [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/files/package.json).

- `5.0.585`: [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/files/package.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.585/2026-11-03/manifest.json), [notes](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.585/2026-11-03/release-notes.md).

- `5.0.584`: [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/files/package.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.584/2026-11-03/manifest.json), [notes](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.584/2026-11-03/release-notes.md).

- `5.0.583`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.583/2026-10-24/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.583/2026-10-24/release-notes.md).

- `5.0.582`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-9e81e2b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-9e81e2b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.582/2026-10-15/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.582/2026-10-15/release-notes.md).

- `5.0.581`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-d37489b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-d37489b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.581/2026-10-15/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.581/2026-10-15/release-notes.md).

- `5.0.580`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-27aa46b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-27aa46b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.580/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.580/2026-10-04/release-notes.md).
- `5.0.579`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-da10cb8/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-da10cb8/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.579/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.579/2026-10-04/release-notes.md).
- `5.0.578`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-2e5394c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-2e5394c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.578/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.578/2026-10-04/release-notes.md).
- `5.0.577`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-627d37c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-627d37c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.577/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.577/2026-10-04/release-notes.md).
- `5.0.576`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7f58511/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7f58511/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.576/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.576/2026-10-04/release-notes.md).
- `5.0.575`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-8924d8f/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-8924d8f/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.575/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.575/2026-10-04/release-notes.md).
- `5.0.574`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-5f04b0c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-5f04b0c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.574/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.574/2026-10-04/release-notes.md).
- `5.0.573`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7597acd/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7597acd/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.573/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.573/2026-10-04/release-notes.md).
- `5.0.572`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-f0dd88b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-f0dd88b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.572/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.572/2026-10-04/release-notes.md).
- `5.0.571`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-3a1548a/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-3a1548a/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.571/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.571/2026-10-04/release-notes.md).
- `5.0.570`: [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/manifest.json), [note record](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/release-notes.md).
- Snapshot manifest: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/manifest.json`
- Release manifest: `raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.569/2026-08-21/manifest.json`
- Release-note record: `raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.569/2026-08-21/release-notes.md`
- Package manifest: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/package.json`
- README: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/README.md`
- Wrapper entry point: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/index.js`
- Deployment workflow: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/deploy.yml`
- Publication workflow: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/publish.yml`
