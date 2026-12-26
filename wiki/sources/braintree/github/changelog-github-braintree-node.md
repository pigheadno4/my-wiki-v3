---
title: "GitHub changelog: braintree/braintree_node"
type: source
date_ingested: 2026-10-06
date_updated: 2026-12-26
original_format: github-repo
raw_files:
  - "github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/manifest.json"
  - "github/braintree/braintree_node/snapshots/2026-10-30-5d24276/manifest.json"
  - "github/braintree/braintree_node/snapshots/2026-10-06-deb5227/manifest.json"
  - "github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/manifest.json"
tags: [braintree, node-js-sdk, server-sdk, changelog, github-repository]
---

## Overview

Chronological release synthesis for `braintree/braintree_node`. Cumulative implementation knowledge belongs in [[source-github-braintree-node]] and the linked immutable snapshots.

## `braintree@3.41.1` (ingested 2026-12-26)

Node.js `braintree@3.41.0` to `braintree@3.41.1`, SHA `5a28ddb21445e36e4b5dc5bae8d6115a23553d37`. Approved delta with focused reading. The release record carries the December 1 tag/commit timestamp, not a verified publication time. Its notes are empty.

- **Fix:** Customer lookups such as `gateway.customer.find(12345)` no longer fail locally solely because the ID is a safe integer. Existing token and transaction paths, including refund, reversal and settlement, share the fix. Passing validation permits a request; it does not guarantee a result.
- **Upgrade:** Existing string IDs still work. Keep zero-padded and large identifiers as strings. Fractions and unsafe numbers remain invalid. No change to vault creation, sale options, reversal semantics, dependencies or Node/npm requirements.
- **Coverage:** Three retained files changed, 167 unchanged. All 23 upstream paths accounted for. Added the ID compatibility and vault/transaction sections to [[source-github-braintree-node]] and updated [[braintree-server-sdk]]. Nine offline helper checks per version; no gateway calls.

Evidence:
- [Snapshot](../../../../raw/github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/manifest.json): `raw/github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/manifest.json`
- [Release record](../../../../raw/github/braintree/braintree_node/releases/braintree/3.41.1/2026-12-26/manifest.json) and [empty notes](../../../../raw/github/braintree/braintree_node/releases/braintree/3.41.1/2026-12-26/release-notes.md)
- [Comparison](../../../../tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.41.0--3.41.1/comparison.json), [summary](../../../../tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.41.0--3.41.1/comparison.md) and [exact diff](../../../../tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.41.0--3.41.1/diff.patch)
- [Previous helper](../../../../raw/github/braintree/braintree_node/snapshots/2026-10-30-5d24276/files/lib/braintree/util.js#L298), [updated helper](../../../../raw/github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/files/lib/braintree/util.js#L301), [changelog](../../../../raw/github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/files/CHANGELOG.md#L3) and [package metadata](../../../../raw/github/braintree/braintree_node/snapshots/2026-12-26-5a28ddb/files/package.json)

## `braintree@3.41.0` (ingested 2026-10-30)

- Node repository `braintree/braintree_node`, from 3.40.0 to SHA `5d24276b0a8345735c657c45af13b93af40e945d`; user-approved delta with focused reading. Release manifest October 19 timestamp is tag/commit-derived, not verified publication; empty GitHub Release-note body.
- Adds `gateway.transaction.reverse()`: strict path-ID check, one POST, gateway-selected void/full refund. No client-side status decision/fallback. Null/omitted options send a null body; other options are wrapped without a field allowlist or amount normalization. Do not import PHP's restricted reversal signature or infer an amount-specific partial-refund contract.
- Existing response handling resolves gateway validation failures as `success: false`, distinct from rejected path/transport errors. Reversal forwards `apiRequestKey`, but forwarding does not independently establish server eligibility, arbitrary-field acceptance or retry guarantees.
- Adds previous Mastercard external-vault link ID to the signatures used by sale and verification create, plus five validation constants. Direct transaction create/credit already forward attributes without those key checks; existing reordered constants are not new features. Node/npm/dependencies remain unchanged except package version.
- Five modified/165 unchanged retained files, 11 upstream dispositions (five retained/six exclusions), no gaps/unclassified changes. Changed source, affected prior code, response/helper dependencies and cumulative wiki history read; 340 snapshot identities and unchanged changelog tail checked mechanically. Existing concept first; source/company/index/logs updated, all 3.39.0/3.40.0 history and source_count preserved. No SDK/payment execution.

Evidence:
- `raw/github/braintree/braintree_node/snapshots/2026-10-30-5d24276/manifest.json`
- `raw/github/braintree/braintree_node/releases/braintree/3.41.0/2026-10-30/manifest.json`
- `tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.40.0--3.41.0/comparison.json` - adjacent comparison.md/diff.patch
- [[source-github-braintree-node]] - source paths, five located quotes and language-specific boundaries

## `braintree@3.40.0` (2026-09-23)

| Repository / Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree/braintree_node` / `braintree` | `3.39.0` | `3.40.0` | `deb5227f1c4824b1f622115caf2ba4302134d375` | Full additive, focused reading |

**Important findings:** Broad path-traversal hardening with the shared `^[A-Za-z0-9_-]+$` ID/token allowlist; new `achType` transaction search with same-day/standard enum values; announced refund `surchargeAmount` support. Source additionally guards TestingGateway operations and confirms unchanged Address/Dispute callers inherit stricter validation.

**Developer or merchant impact:** Affected path-based calls reject invalid identifiers locally with `NotFoundError` before contacting the gateway. Audit custom IDs and error handling; do not sanitize identifiers into different identities. ACH search is not ACH enablement or a settlement guarantee.

**Migration action:** Review affected identifier inputs and optional search/refund use. Node/npm requirements and dependencies are unchanged. The refund options forwarding path already exists at `3.39.0`; the announcement does not establish new forwarding code or live acceptance of the field.

**Updated source sections:** New full additive `3.40.0` section; path security, ACH search, refund announcement/implementation boundary and preserved runtime knowledge; Server SDK concept, company, provider index and logs. All older source and ledger findings remain.

**Evidence boundary:** 20 changed retained files and 150 unchanged; 21 upstream paths excluded by capsule policy. Focused reading fully covers changed implementation and affected prior code/dependencies; snapshot inventories and unchanged cumulative history checked mechanically. Empty upstream release-note body; repository changelog and exact source are authoritative here. No upstream tests or live payments executed. Node and Ruby package identities must remain repository-qualified.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree_node/releases/braintree/3.40.0/2026-10-06/manifest.json`
- Empty release notes: `raw/github/braintree/braintree_node/releases/braintree/3.40.0/2026-10-06/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree_node/snapshots/2026-10-06-deb5227/manifest.json`
- Comparison: `tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.39.0--3.40.0/comparison.md`
- Comparison manifest: `tracking/github/repos/braintree/braintree_node/comparisons/braintree/3.39.0--3.40.0/comparison.json`
- Changelog: `raw/github/braintree/braintree_node/snapshots/2026-10-06-deb5227/files/CHANGELOG.md`
- Path helper: `raw/github/braintree/braintree_node/snapshots/2026-10-06-deb5227/files/lib/braintree/util.js`
- ACH search: `raw/github/braintree/braintree_node/snapshots/2026-10-06-deb5227/files/lib/braintree/transaction_search.js`
- Refund and transaction guards: `raw/github/braintree/braintree_node/snapshots/2026-10-06-deb5227/files/lib/braintree/transaction_gateway.js`

## `braintree@3.39.0` (2026-08-06)

| Package | From | To | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `braintree` | Initial baseline | `3.39.0` | `7a9270aaf31eb87819add64a768652243f90007c` | Full |

**Important findings:** Added invalid-format and excessive-length PayPal email validation codes; added `ThreeDSecurePassThruNetwork` and pass-through `network` fields on transactions, customers, and card verifications; added `preferredPaymentMethodToken` to client-token generation.

**Developer or merchant impact:** Server integrations can pass network-specific 3DS authentication data and request client-token context for a preferred vaulted payment method. PayPal email validation failures can now be handled through explicit gateway codes.

**Migration action:** No mandatory migration is documented. Treat the fields as optional additions and confirm client-side support and merchant eligibility before exposing a related checkout experience.

**Updated source sections:** Evidence boundary; client tokens and vaulting; PayPal and Venmo; cards and 3DS; exact release findings; Braintree company and provider index.

**Evidence boundary:** This is the first retained Braintree Node baseline, so no prior exact-SHA comparison exists. The upstream release-note record has no body; patch findings come from the retained repository changelog. Broader checkout and server behavior in the source page is cumulative `3.39.0` implementation knowledge, not a list of changes introduced by this release.

**Evidence:**

- Release manifest: `raw/github/braintree/braintree_node/releases/braintree/3.39.0/2026-08-09/manifest.json`
- Empty release-notes record: `raw/github/braintree/braintree_node/releases/braintree/3.39.0/2026-08-09/release-notes.md`
- Snapshot manifest: `raw/github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/manifest.json`
- Repository changelog: `raw/github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/files/CHANGELOG.md`
- Client-token implementation: `raw/github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/files/lib/braintree/client_token_gateway.js`
- 3DS network enum: `raw/github/braintree/braintree_node/snapshots/2026-08-09-7a9270a/files/lib/braintree/three_d_secure_pass_thru_network.js`
