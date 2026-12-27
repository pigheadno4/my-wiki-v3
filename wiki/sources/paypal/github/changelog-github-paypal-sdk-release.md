---
title: "GitHub changelog: paypal/paypal-sdk-release"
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
tags: [paypal, javascript-sdk, release-automation, changelog, github-repository]
---

## Overview

Package-qualified release history for `paypal/paypal-sdk-release`. Durable assembly and release behavior belongs in [[source-github-paypal-sdk-release]]; this page records version transitions and their evidence.

## Unreleased `default-branch@811d1b3` (2026-12-27 ingest)

- **Transition:** `paypal/paypal-sdk-release` on `main`, `546918ea21081ca3d6db4e4f68afd37bc71ad5ac` -> `811d1b3038e98dd647200f3d61f4937db125c1fa` (2026-12-21T20:14:53Z); focused delta `github-97399660d47e3ebdc664`.
- **Change:** `@paypal/sdk-client@4.0.205` -> `@paypal/sdk-client@4.0.206`. The eleven other direct pins, including Checkout Components `5.0.442` and Messaging Components `1.101.0`, stay the same. Only `package.json` changed among the eleven retained files; the lockfile is outside scope.
- **Impact/migration:** Tagged `@paypal/sdk-release@5.0.588` still pins SDK Client `4.0.205` and Checkout Components `5.0.440`. No hosted rollout or merchant migration follows from this branch change.
- **Updated:** Unreleased pin comparison and raw sources in [[source-github-paypal-sdk-release]], [[paypal-checkout]] and [[paypal]].
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/manifest.json), [prior package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/files/package.json), [current package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-27-811d1b3/files/package.json), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/546918e--811d1b3/comparison.json) and [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/546918e--811d1b3/diff.patch).

## Unreleased `default-branch@546918e` (2026-12-13 ingest)

- **Transition:** tagged `@paypal/sdk-release@5.0.588` at `831ecb39961da23b3cfd6a74855af0920ba6712a` to `main` at `546918ea21081ca3d6db4e4f68afd37bc71ad5ac`; approved focused delta, item `github-eab22f8700f44b9ad883`.
- **Change:** Checkout Components `5.0.440` -> `5.0.442` in `package.json`. The declared assembly version stays `5.0.588`, all other manifest fields stay unchanged, and the other ten retained files are byte-identical. The lockfile and 218 generated CDN paths lie outside the capsule.
- **Impact:** The tree still lists the `5.0.440` Checkout Components tarball for assembly `5.0.588`, with no `5.0.442` tarball listed in that directory. No new tag, deployment or merchant migration is inferred. The tagged assembly pin remains `5.0.440`.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-12-13-546918e/files/package.json), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/831ecb3--546918e/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/default-branch/831ecb3--546918e/diff.patch); separate evidence and scope notes in [[source-github-paypal-sdk-release]].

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

## `@paypal/sdk-release@5.0.585` (2026-11-03 Asia/Shanghai)

- **Transition:** `@paypal/sdk-release@5.0.584` -> `@paypal/sdk-release@5.0.585`; SHA `84f436cecece9367c3e87a3c172e4b37c6920ffc`; serial delta ingest 2026-11-03 after `5.0.584` completed, item `github-5c62552d1219036b904a`. Raw release timestamp `2026-11-02T20:15:27Z`.
- **Changes:** retained package version only. All twelve direct pins unchanged, including Messaging `1.101.0`, Checkout `5.0.438`, Common `1.0.63`, SDK Client `4.0.205`; all other package fields and ten other retained files unchanged.
- **Impact/migration:** no new retained API/tooling behavior or merchant migration established. No proof of unreleased Checkout `dcd6abf` inclusion or automatic PayPal JS/React update. Excluded lockfile/CDN contents and deployment can change independently; unchanged pins are not a whole-repository or deployed-artifact equivalence claim. Notes unavailable; historical activation warning retained.
- **Reading/validation:** complete assigned delta evidence and cumulative wiki history read; four exact excerpts extracted. Twenty-two prior/current size/SHA-256/Git blob checks; ten files byte-equal. All 220 upstream paths disposed (one retained, 219 excluded), no gaps/unclassified changes. Concept first, additive source/changelog, company/catalog/logs; source_count 177 unchanged. No upstream build/browser/payment execution.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-84f436c/files/package.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.585/2026-11-03/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.584--5.0.585/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.584--5.0.585/diff.patch).

## `@paypal/sdk-release@5.0.584` (2026-10-27 Asia/Shanghai)

- **Transition:** `@paypal/sdk-release@5.0.583` -> `@paypal/sdk-release@5.0.584`; SHA `3d4fd1acbe48ca5fffb6900d4f02f20aa96fafb0`; approved serial delta ingest 2026-11-03, item `github-edf0e43e5de93cafa1bb`. Raw release timestamp `2026-10-26T20:19:53Z`.
- **Changes:** Messaging Components `1.99.1` -> `1.101.0`; the other eleven direct pins remain unchanged. Checkout stays `5.0.438`, Common `1.0.63`, SDK Client `4.0.205`. Only retained `package.json` changes; ten other retained files, scripts and engine requirements unchanged. The packet's empty dependency-change array does not override the direct manifest edit.
- **Impact/migration:** composition only. Independent Messaging implementation remains in its own source/changelog. No evidence that unreleased Checkout `dcd6abf` code is included, no automatic PayPal JS/React version update, and no merchant migration or hosted deployment established. Excluded lockfile/CDN contents and transitive behavior remain outside scope; notes unavailable.
- **Reading/validation:** complete assigned delta evidence and cumulative wiki history read, four exact excerpts extracted, 22 prior/current file sizes/SHA-256/Git blob IDs verified; ten unchanged files byte-equal. All 220 upstream paths disposed (one retained, 219 excluded). Concept first, additive source/changelog, company/catalog/logs; source_count 177 unchanged. No upstream build/browser/payment execution.
- **Evidence:** [snapshot](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/manifest.json), [package](../../../../raw/github/paypal/paypal-sdk-release/snapshots/2026-11-03-3d4fd1a/files/package.json), [release](../../../../raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.584/2026-11-03/manifest.json), [comparison](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.583--5.0.584/comparison.json), [patch](../../../../tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.583--5.0.584/diff.patch).

## `@paypal/sdk-release@5.0.583` (2026-10-19)

- **Transition:** `@paypal/sdk-release@5.0.582` -> `@paypal/sdk-release@5.0.583`; SHA `b544787bd6b5df35e64b98bf91744b24d99cf34d`; serial delta ingest 2026-10-25.
- **Changes:** Checkout Components `5.0.437` -> `5.0.438`, Common Components `1.0.62` -> `1.0.63`, Messaging Components `1.99.0` -> `1.99.1`, SDK Client `4.0.204` -> `4.0.205`. Eight other direct pins unchanged. Only retained `package.json` changes; ten other retained files, scripts and engine requirements unchanged.
- **Impact/migration:** component bill of materials only, not hosted rollout or eligibility. Component implementation requires independent version-qualified evidence. No implied PayPal JS loader/React release or merchant migration. Release notes unavailable; excluded lockfile/CDN artifacts remain outside this implementation evidence.
- **Updated:** additive assembly section and raw links, Checkout concept, company/catalog/logs. All prior version sections and raw references retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-24-b544787/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.583/2026-10-24/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.583/2026-10-24/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.582--5.0.583/diff.patch). See [[source-github-paypal-sdk-release]].

## `@paypal/sdk-release@5.0.582` (2026-10-12)

- **Transition:** `@paypal/sdk-release@5.0.581` -> `@paypal/sdk-release@5.0.582`; SHA `9e81e2b176ff956e378917927459d35069b598a2`; serial delta ingest 2026-10-15.
- **Changes:** Checkout Components `5.0.436` -> `5.0.437`; Messaging Components `1.98.0` -> `1.99.0`; other ten direct pins unchanged. Only retained `package.json` changes; ten other retained files hash-identical.
- **Impact/migration:** manifest inclusion only, not hosted rollout. Checkout implementation belongs to [[source-github-paypal-checkout-components]] and its changelog; Messaging `1.99.0` behavior requires independent collection/ingest. No implied PayPal JS loader/React update or merchant migration. Notes unavailable; excluded lockfile/CDN artifacts remain outside this evidence.
- **Updated:** additive source history and evidence gap, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-9e81e2b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-9e81e2b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.582/2026-10-15/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.582/2026-10-15/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.581--5.0.582/diff.patch). See [[source-github-paypal-sdk-release]].

Subsequent evidence resolution (2026-10-15): Messaging `1.99.0` has now been independently ingested in [[source-github-paypal-messaging-components]] and [[changelog-github-paypal-messaging-components]], closing the preceding entry's collection/reading gap. This does not establish hosted rollout or merchant eligibility; the assembly-only checkpoint above remains historical.

## `@paypal/sdk-release@5.0.581` (2026-10-05)

- **Transition:** `@paypal/sdk-release@5.0.580` -> `@paypal/sdk-release@5.0.581`; SHA `d37489b5266805670aeecee1cd846ce8242deba2`; serial delta ingest 2026-10-15.
- **Changes:** retained package version only; all twelve direct pins unchanged, including Checkout `5.0.436`, Messaging `1.98.0`, Common `1.0.62`. Ten other retained files are hash-identical.
- **Impact/migration:** no retained tooling/API change or merchant migration established. Release notes unavailable. Excluded lockfile/CDN changes are not implementation evidence or proof of deployed traffic.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-d37489b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-15-d37489b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.581/2026-10-15/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.581/2026-10-15/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.580--5.0.581/diff.patch). See [[source-github-paypal-sdk-release]].

## `@paypal/sdk-release@5.0.580` (2026-09-29)

- **Transition:** `@paypal/sdk-release@5.0.579` -> `@paypal/sdk-release@5.0.580`; SHA `27aa46b6623c9b20a74d5c58ce060be25be68dc4`; delta/focused ingest 2026-10-04.
- **Changes:** Checkout Components `5.0.435` -> `5.0.436`; the other eleven direct pins remain unchanged. Common remains `1.0.62`, Messaging remains `1.98.0`.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-27aa46b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-27aa46b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.580/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.580/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.579--5.0.580/diff.patch).

## `@paypal/sdk-release@5.0.579` (2026-09-28)

- **Transition:** `@paypal/sdk-release@5.0.578` -> `@paypal/sdk-release@5.0.579`; SHA `da10cb8de5930be798cf44881a175c3c521326c2`; delta/focused ingest 2026-10-04.
- **Changes:** Common Components `1.0.61` -> `1.0.62`; Messaging Components `1.97.0` -> `1.98.0`; other ten direct pins unchanged. Common Components behavior requires independent exact-version evidence; Messaging behavior remains owned by [[source-github-paypal-messaging-components]].
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-da10cb8/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-da10cb8/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.579/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.579/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.578--5.0.579/diff.patch).

## `@paypal/sdk-release@5.0.578` (2026-09-22)

- **Transition:** `@paypal/sdk-release@5.0.577` -> `@paypal/sdk-release@5.0.578`; SHA `2e5394ce06e946b5e51b2aa34f201ecc9b5c5e48`; delta/focused ingest 2026-10-04.
- **Changes:** Common Components `1.0.60` -> `1.0.61`; the other eleven direct pins remain unchanged. Common Components implementation is absent from this capsule; its behavioral delta requires independent exact-version evidence.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-2e5394c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-2e5394c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.578/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.578/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.577--5.0.578/diff.patch).

## `@paypal/sdk-release@5.0.577` (2026-09-21)

- **Transition:** `@paypal/sdk-release@5.0.576` -> `@paypal/sdk-release@5.0.577`; SHA `627d37cee3a23ba7b256eeff8f3e9ca425208465`; delta/focused ingest 2026-10-04.
- **Changes:** Checkout Components `5.0.434` -> `5.0.435`; Messaging Components `1.96.0` -> `1.97.0`; other ten direct pins unchanged.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-627d37c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-627d37c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.577/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.577/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.576--5.0.577/diff.patch).

## `@paypal/sdk-release@5.0.576` (2026-09-14)

- **Transition:** `@paypal/sdk-release@5.0.575` -> `@paypal/sdk-release@5.0.576`; SHA `7f58511a2151384f823163b30699ec20adad1c61`; delta/focused ingest 2026-10-04.
- **Changes:** All twelve direct pins remain unchanged; the retained package edit is version-only.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7f58511/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7f58511/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.576/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.576/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.575--5.0.576/diff.patch).

## `@paypal/sdk-release@5.0.575` (2026-09-14)

- **Transition:** `@paypal/sdk-release@5.0.574` -> `@paypal/sdk-release@5.0.575`; SHA `8924d8f8be85332d841d8a4dd527a0b1871996bd`; delta/focused ingest 2026-10-04.
- **Changes:** All twelve direct pins remain unchanged; the retained package edit is version-only.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-8924d8f/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-8924d8f/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.575/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.575/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.574--5.0.575/diff.patch).

## `@paypal/sdk-release@5.0.574` (2026-09-09)

- **Transition:** `@paypal/sdk-release@5.0.573` -> `@paypal/sdk-release@5.0.574`; SHA `5f04b0c4743893851fa6465a4ed14179d5024fbc`; delta/focused ingest 2026-10-04.
- **Changes:** Checkout Components `5.0.433` -> `5.0.434`; the other eleven direct pins remain unchanged.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-5f04b0c/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-5f04b0c/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.574/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.574/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.573--5.0.574/diff.patch).

## `@paypal/sdk-release@5.0.573` (2026-09-07)

- **Transition:** `@paypal/sdk-release@5.0.572` -> `@paypal/sdk-release@5.0.573`; SHA `7597acd9ddb49fa50c9948252768401a987c4fb8`; delta/focused ingest 2026-10-04.
- **Changes:** Checkout Components `5.0.432` -> `5.0.433`; Messaging Components `1.95.1` -> `1.96.0`; other ten direct pins unchanged.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7597acd/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-7597acd/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.573/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.573/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.572--5.0.573/diff.patch).

## `@paypal/sdk-release@5.0.572` (2026-09-01)

- **Transition:** `@paypal/sdk-release@5.0.571` -> `@paypal/sdk-release@5.0.572`; SHA `f0dd88b1e8e7d9b86fbe406501c7fc04b1903761`; delta/focused ingest 2026-10-04.
- **Changes:** Checkout Components advances `5.0.431` -> `5.0.432`; the other eleven direct pins remain unchanged.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-f0dd88b/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-f0dd88b/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.572/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.572/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.571--5.0.572/diff.patch).

## `@paypal/sdk-release@5.0.571` (2026-08-31)

- **Transition:** `@paypal/sdk-release@5.0.570` -> `@paypal/sdk-release@5.0.571`; SHA `3a1548a1efda9e86a49c9bfe459e07917c14ece4`; delta/focused ingest 2026-10-04.
- **Changes:** All twelve direct component pins remain unchanged; the retained package edit is version-only.
- **Impact/migration:** composition evidence only; no retained tooling/API change or merchant migration established. Ten retained files unchanged; no release notes. Excluded lockfile/artifacts can change independently.
- **Updated:** additive source history, Checkout assembly concept, company/catalog/logs. Prior history retained.
- **Evidence:** [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-3a1548a/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-3a1548a/files/package.json), [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.571/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.571/2026-10-04/release-notes.md), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/comparison.json), [details](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.570--5.0.571/diff.patch).

## `@paypal/sdk-release@5.0.570` (2026-08-25)

- **Transition:** `@paypal/sdk-release@5.0.569` -> `@paypal/sdk-release@5.0.570`; SHA `0fcbea21c0ee4fb63c0c5ed6441eb51ff33832f8`; delta ingest 2026-10-04.
- **Changes:** Checkout Components `5.0.428` -> `5.0.431`; Messaging Components `1.94.0` -> `1.95.1`. Other ten direct pins unchanged.
- **Impact/migration:** component bill-of-materials update only; no retained wrapper/workflow/API change. Consult each component's version-qualified source before attributing features. No merchant migration established by this evidence.
- **Updated sections:** cumulative source assembly update, Checkout concept, company summary, catalog/logs. Existing baseline preserved.
- **Boundary:** no GitHub release notes; excluded lockfile and CDN artifacts may change despite unchanged direct pins. No build, browser or payment execution.
- **Evidence:** [release](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/manifest.json), [notes](raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.570/2026-10-04/release-notes.md), [snapshot](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/manifest.json), [package](raw/github/paypal/paypal-sdk-release/snapshots/2026-10-04-0fcbea2/files/package.json), [comparison](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/comparison.md), [patch](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/diff.patch).

Comparison identity and hashes: [comparison manifest](tracking/github/repos/paypal/paypal-sdk-release/comparisons/sdk-release/5.0.569--5.0.570/comparison.json).

## `@paypal/sdk-release@5.0.569` (2026-08-18)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `@paypal/sdk-release` | Initial baseline | `5.0.569` | `71e5116c56355a60bc8af337720116047d4d6ab8` | Full |

**Important findings:** Established the first policy-controlled release-assembly baseline. The package pins twelve direct PayPal browser components, delegates setup to `@paypal/sdk-client@4.0.204`, and records Checkout Components `5.0.428`, Messaging Components `1.94.0`, Apple Pay Components `1.8.2`, and Google Pay Components `1.3.5` among the assembled versions.

**Developer or merchant impact:** Use this release as a component bill of materials, not as proof of product eligibility or component behavior. The manifest can identify which independently versioned repository needs inspection for a detailed implementation question.

**Migration action:** None for the initial baseline. For a later release, compare the direct dependency table and recollect any changed checkout-focused component repository before attributing behavior to the assembly update.

**Updated source sections:** release assembly; wrapper entry point; upgrade, publish, and deployment flow; evidence boundary; PayPal Checkout concept and company summary.

**Evidence boundary:** GitHub release notes were unavailable. The retained capsule excludes the transitive lockfile and CDN tarballs, so exact transitive versions and packaged artifacts require a SHA-pinned supplement. The README documents `npm run activate`, but the retained package manifest defines no `activate` script; treat activation as unresolved operational documentation rather than a verified command.

**Evidence:**

- Release manifest: `raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.569/2026-08-21/manifest.json`
- Release-note record: `raw/github/paypal/paypal-sdk-release/releases/sdk-release/5.0.569/2026-08-21/release-notes.md`
- Snapshot manifest: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/manifest.json`
- Package manifest: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/package.json`
- README: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/README.md`
- Deployment workflow: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/deploy.yml`
- Publication workflow: `raw/github/paypal/paypal-sdk-release/snapshots/2026-08-21-71e5116/files/.github/workflows/publish.yml`
