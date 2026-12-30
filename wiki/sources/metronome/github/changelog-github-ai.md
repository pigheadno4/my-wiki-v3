---
title: "GitHub changelog: Metronome-Industries/ai"
type: source
date_ingested: 2026-08-15
date_updated: 2026-12-30
original_format: github-repo
raw_files:
  - "github/metronome/ai/supplements/2026-12-30-59193aa-c0dee0e3/manifest.json"
  - "github/metronome/ai/snapshots/2026-10-30-0519b4b/manifest.json"
  - "github/metronome/ai/snapshots/2026-08-15-59193aa/manifest.json"
tags: [metronome, ai, agent-skills, stripe-migration, changelog, github-repository]
---

## Overview

Commit-qualified retained history for `Metronome-Industries/ai`. Cumulative workflow knowledge belongs in [[source-github-ai]]; this page records exact default-branch transitions without fabricating a repository semantic version.

## 2026-12-30: historical supplement to `default-branch@59193aa`

- **Scope:** Two additional files at the August baseline SHA `59193aabd9c43cca32f320d6f68f5d63d04034d4`. No branch movement or new release. The latest ingested revision is still `default-branch@0519b4b`. Both earlier ingest records and snapshots are unchanged.
- **What this adds:** The testing guide and blank scorecard explain how a human evaluates the `metronome-plg-billing` agent in a sandbox. They separate workflow and error checks from configured objects and, when applicable, draft invoice reconciliation. The guide recommends reviewing three to five runs and retesting failures.
- **How to read the examples:** The $54 invoice, the shared price increase with one protected override and the $0.75 storage addition are expected outcomes. Neither document supplies completed results. Do not attribute them to the October Token Billing skill.
- **Updated:** The historical evaluation section in [[source-github-ai]], with links to all three August scenarios. No separate `ai-eval` source or policy change.
- **Evidence:** [August snapshot](../../../../raw/github/metronome/ai/snapshots/2026-08-15-59193aa/manifest.json), [supplement manifest](../../../../raw/github/metronome/ai/supplements/2026-12-30-59193aa-c0dee0e3/manifest.json), [testing guide](../../../../raw/github/metronome/ai/supplements/2026-12-30-59193aa-c0dee0e3/files/tests/dogfood/README.md), [scorecard](../../../../raw/github/metronome/ai/supplements/2026-12-30-59193aa-c0dee0e3/files/tests/dogfood/scorecards/template.md).

## Full Additive Update: `default-branch@0519b4b` (2026-10-29)

- **Boundary:** `59193aabd9c43cca32f320d6f68f5d63d04034d4` to `0519b4b79908312e9dbfe64c5e4451fefc9aa30d`; collected 2026-10-30, ingested 2026-10-31. This is a default-branch commit, not a semantic package version.
- **Mode/read:** approved full additive with focused reading. All 39 changed/new current documents read completely, affected prior replacement/deletion ranges and three deleted scenarios read; unchanged LICENSE, generated inventories, unchanged prior sections and duplicated diff checked mechanically. Shared context read by relevant sections. Full assignment remains 90 paths, approximately 1.74 MB. Both snapshots' 79 file hashes/sizes/blob IDs verified; no full upstream-repository read claim.
- **Inventory:** current capsule 40 files / 319,917 bytes; four additions, 35 modifications, three removals, one unchanged. New group-key and token-billing skills take retained skill count from seven to nine. Provenance records a private upstream sync; no private repository access. Removed dogfood scenarios remain in August raw/history.
- **Group keys:** explicit dimension/cardinality confirmation, compound pricing/presentation coverage, multiplicative scan cost and filter prerequisites; conflicting older examples remain flagged.
- **Token Billing:** canonical catalog IDs and decimal per-million rates; shared token-type metrics, model/token products and provider rates; plan packages, separate Stripe connection/customer/contract routing, entitlement-cache boundaries and independently verified provisioning. Managed sync adds eligible new keys but skips existing rate keys; manual additions/markup changes do not advance its watermark.
- **Corrections:** timestamp failures change from August silent-drop advice to explicit whole-batch 400 validation; PLG examples move from singular addRate/legacy subscription rate to addRates/FLAT with billing_frequency. Preserve August warnings as historical rather than claiming the corrected example is unchanged.
- **Safeguards:** covering_date/cursor active-contract checks; commit-specific discount selectors; payment timing versus rail versus commit access; missing default payment method affects collection rather than finalization; rate read-back and paging cautions.
- **Unresolved risks:** numeric-property serialization, group-key examples, UNIQUE, money-conversion examples, 250-item consequences and CSM burn-rate instructions remain contradictory. Current source and reciprocal concept warnings retain scope; no runtime/account eligibility or payment-success inference.
- **Updated:** four existing concepts first, cumulative source/changelog, company status/catalog, provider index/log and root log. No new source identity or concept; source_count unchanged. All August source/changelog body lines and raw evidence preserved.
- **Execution boundary:** wiki-only ingestion; no credential access, skill execution, provider API calls, OAuth, feedback submission, controlled events, invoices/payments, commit or push.
- **Evidence:** [current snapshot](../../../../raw/github/metronome/ai/snapshots/2026-10-30-0519b4b/manifest.json), [comparison](../../../../tracking/github/repos/metronome/ai/comparisons/default-branch/59193aa--0519b4b/comparison.json), [new group-key skill](../../../../raw/github/metronome/ai/snapshots/2026-10-30-0519b4b/files/skills/metronome-group-keys/SKILL.md), [new token-billing skill](../../../../raw/github/metronome/ai/snapshots/2026-10-30-0519b4b/files/skills/metronome-token-billing/SKILL.md).

## Initial Baseline — `default-branch@59193aa` (2026-06-24)

| Ref | SHA | Collected | Ingest mode |
| --- | --- | --- | --- |
| `main` | `59193aabd9c43cca32f320d6f68f5d63d04034d4` | 2026-08-15 | Full |

**Baseline established:** Seven Metronome agent skills and their references for integration best practices, catalog setup, customer and contract provisioning, PLG billing, CSM reviews, and Stripe UBBv1 migration, plus three dogfood scenarios.

**Important boundaries:** The repository is instruction and example evidence, not an SDK or API schema. The retained baseline contains internal conflicts around numeric property representation, subscription rates, endpoint naming, and Stripe line-item consequences. Dogfood scenarios are expected agent tasks rather than production behavior tests.

**Future comparison rule:** Compare the exact default-branch SHA and selected capsule fingerprint. A contained documentation or example correction may use delta ingest when every retained change is classified. Added or materially redesigned skills, migration policy, write controls, billing workflows, or broad API guidance require full additive review. Never represent the commit SHA as a package release.

**Evidence:**

- Snapshot manifest: `raw/github/metronome/ai/snapshots/2026-08-15-59193aa/manifest.json`
- Repository README: `raw/github/metronome/ai/snapshots/2026-08-15-59193aa/files/README.md`
- Skills root: `raw/github/metronome/ai/snapshots/2026-08-15-59193aa/files/skills/`
- Dogfood scenarios: `raw/github/metronome/ai/snapshots/2026-08-15-59193aa/files/tests/dogfood/scenarios/`
