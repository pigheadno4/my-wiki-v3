---
title: "GitHub changelog: stripe/stripe-cli"
type: source
date_ingested: 2026-08-14
date_updated: 2026-11-30
original_format: github-repo
raw_files:
  - "github/stripe/stripe-cli/snapshots/2026-11-30-2321ed5/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-81a9410/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-f3a9306/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-f3ea38a/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-fe27604/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-3292c33/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-b93a4f3/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-2713dc4/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-4501fc5/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-9830249/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-e04aea5/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-7839c31/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-30-9725e09/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-a915fc6/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-eea8a71/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-1090068/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-4a5d9d6/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-d9aaa68/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-c856aba/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-c78e4ab/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-150fa3f/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-6056ace/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-07050f2/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-14c9c54/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-ba4ee1f/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-f5f390b/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-2f3420a/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-53f08e9/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-8348b88/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/manifest.json"
  - "github/stripe/stripe-cli/snapshots/2026-08-14-a6f4065/manifest.json"
tags: [stripe, stripe-cli, developer-tools, telemetry, changelog, github-repository]
---

## Overview

Package-qualified retained history for `stripe/stripe-cli`. Durable implementation knowledge belongs in [[source-github-stripe-cli]].

## Initial Baseline — `stripe-cli@1.50.0` (2026-08-13)

| Package | Version | Tag | SHA | Ingest mode |
| --- | --- | --- | --- | --- |
| `stripe-cli` | `1.50.0` | `v1.50.0` | `a6f40658b99e4142fd63b2e4b560aa9c7ae337b1` | Full |

**Baseline established:** direct and generated API commands, request controls and dry run, fixture execution, synthetic event triggers, webhook and thin-event listening/forwarding, OAuth and account contexts, request-log transport, and telemetry.

**Release-specific change:** the upstream notes contain one item: capture agent host and self-reported agent identifiers in telemetry. The baseline's other capabilities must not be attributed as newly introduced by `1.50.0`.

**Collection exception:** the immutable first snapshot includes 28 Go test files. Future capsules use the corrected policy that excludes Go tests; this policy reduction is not an upstream product change.

**Future comparison rule:** compare package-qualified stable releases against `stripe-cli@1.50.0`. Use delta ingest for bounded command, fixture, webhook, request, authentication, or telemetry changes with complete classified evidence. Use additive full ingest for a major version, broad architecture change, incompatible command or authentication behavior, missing prior evidence, or capsule-policy change. Preserve older-version findings in the cumulative source.

## `stripe-cli@1.50.0` to `stripe-cli@1.50.1` (2026-08-14)

- **Identity:** tag `v1.50.1`, SHA `4a89968de966ca1978eb4c8da558367233769b4c`; collected 2026-10-06, ingested 2026-10-07.
- **Mode:** user-approved additive full, overriding the collector's contained-patch delta recommendation because authentication safeguards and the capsule-policy boundary deserve full treatment. The one-time focused-reading exception covered all 32 added/modified retained files, affected prior code, the full comparison and cumulative wiki history; inventories, 85 unchanged files and 28 excluded prior tests were mechanically verified. Older findings remain intact.
- **OAuth security:** access-service destinations accept only the exact production/QA origin; credential-bearing requests do not follow redirects. Device/reauth browser destinations require HTTPS and the corresponding trusted host.
- **Login:** `--new-session` attempts to revoke the previous stored OAuth refresh token before login. Revocation errors warn and continue; do not claim guaranteed old-session invalidation.
- **Credential resolution:** plugin mode fallback moves from a private request helper to `Profile.ResolveCredentialsForAnyMode`. The fallback behavior is not newly introduced; payment/listener mode controls remain.
- **Errors:** many retained error origins gain categories; trigger failures preserve wrapped causes. The underlying category/analyzer implementation is not retained.
- **Telemetry:** adds `agent_host_raw`; host-mapping changes for Codex TypeScript and Claude Desktop are note-backed, not implementation-audited. Existing telemetry opt-outs remain.
- **Transport:** expands home-relative Unix-socket paths; WebSockets support dev-host socket routing alongside public-host HTTP CONNECT/TLS when both socket and proxy are configured. This is internal developer tooling, not merchant checkout functionality.
- **Other announcements:** feedback command and CoreCLIHelper credential RPC. Their full implementation/contract is outside the capsule and requires pinned supplemental evidence for detailed queries.
- **Migration impact:** noncanonical `--access-base` overrides are rejected; new-session callers must account for attempted revocation. No new checkout API or payment-method capability is established. The 28 absent Go tests are policy exclusions, not upstream deletions.
- **Updated sections:** cumulative source's version `1.50.1` section and evidence boundary, [[stripe-cli]] authentication/tooling guidance, Stripe company and provider catalog. No cross-company comparison or factual contradiction was identified.

### `1.50.1` Evidence

- [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.1/2026-10-06/manifest.json)
- [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.1/2026-10-06/release-notes.md)
- [Snapshot manifest](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/manifest.json)
- [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.0--1.50.1/comparison.md)
- [OAuth checks](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/files/pkg/login/access_base.go)
- [Login](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/files/pkg/cmd/login.go)
- [Profile helper](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/files/pkg/config/profile.go)
- [Telemetry](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/files/pkg/stripe/analytics_telemetry.go)
- [WebSocket routing](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a89968/files/pkg/websocket/client.go)

## `stripe-cli@1.50.1` to `stripe-cli@1.50.2` (2026-08-19)

- **Identity:** `v1.50.2`, SHA `8348b889fb48c1cf3ed36452ad1885cc195e9330`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** delta; loop-wide user-approved focused reading. All 18 changed retained files and the full comparison read; inventories/hashes and 99 unchanged files checked mechanically; prior history preserved.
- **Updates:** confirmed profile removal (including legacy dotted names), once-per-process dotted-name warnings, reauthorization polling/context summary, and sandbox terminology. Reauthorization compares ID/name/modes, not scopes; unchanged authorization can time out, and timeout/cancel return nil.
- **Migration:** interactive removal asks for confirmation; scripts must supply `--confirm`. Do not interpret deletion as remote revocation or the wording change as an API-mode/schema change.
- **Note-only:** GitHub Actions hardening and upgrade-test retries/Slack notification, outside the capsule.
- **Sections:** source `1.50.2`, concept, company/catalog and log; no cross-company comparison or factual contradiction identified.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-8348b88/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.2/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.2/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.1--1.50.2/comparison.md), [reauth code](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-8348b88/files/pkg/login/oauth_reauth.go).

## `stripe-cli@1.50.2` to `stripe-cli@1.50.3` (2026-08-19)

- **Identity:** `v1.50.3`, SHA `53f08e96b9dfa82bd86670aa34ff50bab60abaac`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** delta with approved focused reading; release/comparison and cumulative pages read, both inventories and all 117 unchanged retained files hash-verified. Historical knowledge preserved.
- **Update:** release-note announcement of `ResolveCredentialsForAnyMode` plugin RPC. Four changed plugin handler/protocol files are policy-excluded. No detailed RPC contract or merchant checkout change is established.
- **Migration/sections:** no retained implementation migration; source announcement/evidence boundary, concept, company/catalog and log updated. No cross-company comparison or factual contradiction identified.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-53f08e9/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.3/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.3/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.2--1.50.3/comparison.md).

## `stripe-cli@1.50.3` to `stripe-cli@1.50.4` (2026-08-21)

- **Identity:** `v1.50.4`, SHA `2f3420a7e878cd883a04be5ba3d47e47243e1214`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 4 changed retained files and complete comparison/cumulative pages read; inventories and 114 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** OAuth whoami adds optional identity/role and fetched account names. Optional identity failures are ignored, account-fetch errors fail; OAuth bypasses --format json and contradicts the no-network help claim. Provision alias, docs-search rendering, sandbox messaging and plugin hints are note-backed with excluded implementations.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. The whoami help/implementation contradiction is flagged in both source and concept. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-2f3420a/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.4/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.4/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.3--1.50.4/comparison.md).

## `stripe-cli@1.50.4` to `stripe-cli@1.50.5` (2026-08-24)

- **Identity:** `v1.50.5`, SHA `f5f390bc37295ec9b69b94a0ca1c195448a30042`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 1 changed retained files and complete comparison/cumulative pages read; inventories and 117 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** OAuth login prompt reordered/reformatted; retained auth-flow logic unchanged. Notes announce Codex detection and docs scroll restoration, with implementation gaps explicit. No payment integration migration established.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. No new factual contradiction identified; prior whoami warning preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-f5f390b/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.5/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.5/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.4--1.50.5/comparison.md).

## `stripe-cli@1.50.5` to `stripe-cli@1.50.6` (2026-08-26)

- **Identity:** `v1.50.6`, SHA `ba4ee1f3a94ee871280cf56724b36e3d0259bc7b`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 4 changed retained files and complete comparison/cumulative pages read; inventories and 114 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** OAuth JSON support added with an auth-specific schema; no-network/universal-key help claims remain inaccurate. Refresh preserves profile metadata. Plugin metadata carries auto_install/machine_uuid; actual installer and preview Data API guidance are excluded. Scripts should distinguish OAuth and API-key output.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Prior whoami contradiction is version-qualified: JSON support is fixed, help/schema/network mismatch remains. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-ba4ee1f/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.6/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.6/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.5--1.50.6/comparison.md).

## Comparison Records

- [1.50.0 to 1.50.1 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.0--1.50.1/comparison.json)
- [1.50.1 to 1.50.2 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.1--1.50.2/comparison.json)
- [1.50.2 to 1.50.3 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.2--1.50.3/comparison.json)
- [1.50.3 to 1.50.4 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.3--1.50.4/comparison.json)
- [1.50.4 to 1.50.5 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.4--1.50.5/comparison.json)
- [1.50.5 to 1.50.6 comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.5--1.50.6/comparison.json)

## `stripe-cli@1.50.6` to `stripe-cli@1.50.7` (2026-09-01)

- **Identity:** `v1.50.7`, SHA `14c9c5475d3dbcc73414f743f078cb2287de873b`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** user-approved additive full with focused reading (overrides collector delta); 10 changed retained files and complete comparison/cumulative pages read; inventories and 109 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Config-v2 migration library and dual-layout compatibility, unchanged keyring identities, new-profile validation, parsed-host base-URL checks, explicit OAuth switch results and listen 429 classification.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Qualified the stale no-migration comment and excluded orchestration/plugin/reporting evidence. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-14c9c54/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.7/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.7/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.6--1.50.7/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.6--1.50.7/comparison.json).

## `stripe-cli@1.50.7` to `stripe-cli@1.50.8` (2026-09-01)

- **Identity:** `v1.50.8`, SHA `07050f2f66ec753b37d42671b87e29b4bd5e1253`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 1 changed retained files and complete comparison/cumulative pages read; inventories and 118 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Plugin metadata recognizes minimum-core-version errors and optionally extracts the upgrade floor; installation enforcement is note-backed with excluded implementation.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. No new contradiction identified; prior qualified findings preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-07050f2/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.8/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.8/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.7--1.50.8/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.7--1.50.8/comparison.json).

## `stripe-cli@1.50.8` to `stripe-cli@1.50.9` (2026-09-02)

- **Identity:** `v1.50.9`, SHA `6056ace7517ccb15c74ceac40d9c619a96e72cde`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 1 changed retained files and complete comparison/cumulative pages read; inventories and 118 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Telemetry delegates installation detection to a shared helper. Docs context headers, pre-run/telemetry restoration and upgrade-command guidance are note-backed with excluded implementation.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. No new contradiction identified; earlier evidence limitations preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-6056ace/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.9/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.9/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.8--1.50.9/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.8--1.50.9/comparison.json).

## `stripe-cli@1.50.9` to `stripe-cli@1.50.10` (2026-09-02)

- **Identity:** `v1.50.10`, SHA `150fa3f95fe7117561f645878b044f888814242e`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 0 changed retained files and complete comparison/cumulative pages read; inventories and 119 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Release-note announcement of agent report_usage telemetry command; retained capsule unchanged and detailed command behavior outside collection policy.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. No new contradiction identified; an empty retained diff is explicitly not an unchanged-repository claim. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-150fa3f/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.10/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.10/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.9--1.50.10/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.9--1.50.10/comparison.json).

## `stripe-cli@1.50.10` to `stripe-cli@1.50.11` (2026-09-10)

- **Identity:** `v1.50.11`, SHA `c78e4ab82bc58dc816d0fc7edaaeb3792f8e541c`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** user-approved additive full with focused reading (overrides collector delta); 10 changed retained files and complete comparison/cumulative pages read; inventories and 110 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Existing-session login now reauthorizes with a separate non-interactive continuation; completion proxy/cancel limits preserved. Shared device poll/save detaches cancellation after token issuance. API default headers advance, preview events added and uninstall steps documented.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Qualified the scope-change comment against the actual ID/name/mode signature and distinguished current login behavior from historical informational returns. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-c78e4ab/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.11/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.11/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.10--1.50.11/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.10--1.50.11/comparison.json).

## `stripe-cli@1.50.11` to `stripe-cli@1.51.0` (2026-09-17)

- **Identity:** `v1.51.0`, SHA `c856abae2df6f8a32c54b1c0e1bbfbf2abdf261f`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** user-approved additive full with focused reading (overrides collector delta); 22 changed retained files and complete comparison/cumulative pages read; inventories and 98 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Explicit webhook payload/source selection and incompatible forwarding/wildcard validation; deprecated thin flags preserved. Preferred switch command with JSON/legacy alias; OAuth whoami near-expiry refresh and corrected help. Configured-endpoint errors propagate, role errors gain guidance; removed-command shims and other excluded tooling remain qualified.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Historical whoami wording correction and recursive-refresh retry-bound contradiction recorded; reauthorization scope/signature warning preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-c856aba/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.51.0/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.51.0/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.11--1.51.0/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.50.11--1.51.0/comparison.json).

## `stripe-cli@1.51.0` to `stripe-cli@1.51.1` (2026-09-21)

- **Identity:** `v1.51.1`, SHA `d9aaa685aae64dbb32ab735c6e1f7d9c765ed8e4`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** user-approved additive full with focused reading (overrides collector delta); 5 changed retained files and complete comparison/cumulative pages read; inventories and 115 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Reusable pending-login discovery/resume/single-check helpers; caller-cancel preservation and persisted expiry. Legacy pending files need a fresh login; network-error cleanup, expiry floor and uncoordinated writers are qualified. Reserved-name profile migration and new-v2-file stamping library added.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Qualified comments against broader error cleanup, local expiry floor and nonexclusive file creation; earlier contradictions preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-d9aaa68/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.51.1/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.51.1/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.51.0--1.51.1/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.51.0--1.51.1/comparison.json).

## `stripe-cli@1.51.1` to `stripe-cli@1.52.0` (2026-09-24)

- **Identity:** `v1.52.0`, SHA `4a5d9d6c1bb2c70b9403f42847bffc918b7ef6da`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** user-approved additive full with focused reading (overrides collector delta); 3 changed retained files and complete comparison/cumulative pages read; inventories and 117 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Automatic binary-update entrypoint hooks; updater verification/recovery is note-backed with excluded implementation. Plugin metadata no longer sends machine_uuid; auto_install remains. Grok setup announced.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Version-qualified the earlier plugin rollout parameter and separated update wiring from unverified internals; historical warnings preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-4a5d9d6/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.0/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.0/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.51.1--1.52.0/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.51.1--1.52.0/comparison.json).

## `stripe-cli@1.52.0` to `stripe-cli@1.52.1` (2026-09-29)

- **Identity:** `v1.52.1`, SHA `1090068baae4c3d732fd500a9d3dbe4b94bc91a0`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 7 changed retained files and complete comparison/cumulative pages read; inventories and 113 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Custom request headers with overwrite and output-disclosure limits; Endive/preview defaults and expanded snapshot/thin event names. Backend plugin-update defaults follow local override precedence; config field deletion and removed invocation-time chmod.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Version-qualified older plugin default-off behavior and recorded custom-header output/precedence limits; prior warnings preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-1090068/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.1/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.1/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.0--1.52.1/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.0--1.52.1/comparison.json).

## `stripe-cli@1.52.1` to `stripe-cli@1.52.2` (2026-09-30)

- **Identity:** `v1.52.2`, SHA `eea8a7190796cca941af52fdd36c8eda0291198c`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 5 changed retained files and complete comparison/cumulative pages read; inventories and 115 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** OAuth server-provided user-code-prefilled URLs with validated fresh flows and pending-session fallback; qualified Accounts v1 fixture error guidance. Boolean normalization/OpenAPI announcements retain excluded-implementation boundaries.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Qualified the fixture guidance as a broad 400-error hint rather than a verified eligibility diagnosis; earlier warnings preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-eea8a71/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.2/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.52.2/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.1--1.52.2/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.1--1.52.2/comparison.json).

## `stripe-cli@1.52.2` to `stripe-cli@1.53.0` (2026-09-30)

- **Identity:** `v1.53.0`, SHA `a915fc6d89c7d301e0135a97c11656894d66e674`; collected 2026-10-06, ingested 2026-10-07.
- **Mode/read:** approved focused delta; 0 changed retained files and complete comparison/cumulative pages read; inventories and 120 unchanged files checked mechanically. Older knowledge preserved.
- **Updates/impact:** Notes announce stripe version --notes; 120 retained files unchanged. Version command/library/tests are excluded upstream changes, so detailed command behavior requires a pinned supplement.
- **Sections:** additive source/changelog, existing concept, company/catalog and log. Qualified the empty comparison upstream list against the packet's four excluded upstream changes; prior warnings preserved. No cross-company comparison warranted.
- [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-10-06-a915fc6/manifest.json), [release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.53.0/2026-10-06/manifest.json), [notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.53.0/2026-10-06/release-notes.md), [comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.2--1.53.0/comparison.md), [comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.52.2--1.53.0/comparison.json).

## `stripe-cli@1.53.0` to `stripe-cli@1.53.1` (2026-10-07)

- **Identity/mode:** SHA `9725e09740487b1c709b66b8c782f6b7a762bc3a`; ingested 2026-10-30, approved additive full with focused reading (collector delta overridden). Twelve modified/108 unchanged retained files; all 240 prior/current file identities verified. Earlier knowledge preserved.
- **Changes/impact:** non-default profile-scoped OAuth keys, profile-aware refresh/revoke/context operations, propagated whoami context-read errors, stale-name banner guard and RPC event-ID path escaping. Default legacy keys remain; missing named credentials require login rather than an inferred migration. Pending reauth files, scope-only detection limits and revoke-failure behavior remain qualified.
- **Announcements only:** generated resource escaping, removed P400 quickstart, custom-directory updater and OpenClaw setup have excluded implementations. No new checkout payment method or runtime/payment proof.
- **Updated sections:** additive 1.53.1 source and existing CLI concept, company/catalog/logs; no substantive cross-company comparison or new contradiction. Source count unchanged.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-9725e09/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.53.1/2026-10-30/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.53.1/2026-10-30/release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.53.0--1.53.1/comparison.json` and `diff.patch`. Implementation grounding in [[source-github-stripe-cli]].

## `stripe-cli@1.53.1` to `stripe-cli@1.54.0` (2026-10-16)

- **Identity/mode:** SHA `7839c312a40ed89ecc48d16fc5fb8bca7dbfac49`, ingested 2026-10-30; approved additive full/focused reading. Ten changed/new, 113 unchanged retained files; earlier history retained.
- **Changes/impact:** rejects empty/dot positional segments, shared event-resend formatter, paginated authorized accounts, separate immediate-reauth helper, workspace/playground request helpers and plugin minimum-dependency metadata. Ordinary login still uses the non-immediate Reauth path; account paging has no explicit repeated-cursor guard. New structs are not merchant eligibility or dependency-install proof.
- **Announcement boundaries:** published sandbox management and Windows version-selecting install script are excluded implementations. Retained help changes to plural sandboxes create; exact command/alias and full management behavior require pinned supplemental evidence. No runtime/payment execution.
- **Updated sections:** additive 1.54.0 source, existing CLI concept, company/catalog/logs; no new cross-company comparison or unresolved contradiction. Source count unchanged.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-7839c31/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.54.0/2026-10-30/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.54.0/2026-10-30/release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.53.1--1.54.0/comparison.json` and `diff.patch`. Implementation grounding in [[source-github-stripe-cli]].

## `stripe-cli@1.54.0` to `stripe-cli@1.54.1` (2026-10-19)

- **Identity/mode:** SHA `e04aea5379b04001cb449b4e24b2f65ce7af4446`, ingested 2026-10-30; approved focused delta. Zero retained source changes, 123 unchanged files verified; three upstream version/sandbox/test paths are policy-excluded.
- **Finding/impact:** note-backed daily version-check limit and environment opt-out. Exact variable, timing, cache and binary-updater relationship require supplemental evidence. No implementation-level migration inferred; all history preserved.
- **Updated sections:** source 1.54.1, existing concept, company/catalog/logs; no new comparison/contradiction, source count unchanged. No CLI/API/payment execution.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-e04aea5/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.54.1/2026-10-30/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.54.1/2026-10-30/release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.54.0--1.54.1/comparison.json`.

## `stripe-cli@1.54.1` to `stripe-cli@1.55.0` (2026-10-21)

- **Identity/mode:** SHA `98302498324cd6c538324dc874a7260b417aa030`, ingested 2026-10-30; approved focused delta. Four modified/119 unchanged retained files, prior history preserved.
- **Changes/impact:** root SIGINT/SIGTERM handler calls plugin cleanup then exits 1; not a universal crash/SIGKILL/descendant guarantee. Request-local copied telemetry metadata carries bounded HTTP-outcome categories; RequestError exposes stored status. The latter implementation finding is absent from the brief notes. Excluded plugin/reporting code prevents full pipeline/lifecycle claims.
- **Updated sections:** source 1.55.0, existing concept, company/catalog/logs; no new comparison or unresolved contradiction; source count unchanged. No runtime/payment execution.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-9830249/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.0/2026-10-30/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.0/2026-10-30/release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.54.1--1.55.0/comparison.json` and `diff.patch`.

## `stripe-cli@1.55.0` to `stripe-cli@1.55.1` (2026-10-22)

- **Identity/mode:** SHA `4501fc5a6e58dacab6a60a089e93317cc7b84861`, ingested 2026-10-30; approved focused delta. One modified/122 unchanged retained files; older history preserved.
- **Changes/impact:** multipart merges generated parameters with duplicate-key checks, emits expand fields, uses file basenames, propagates file/field/boundary errors and closes the writer before returning. Bodies remain buffered; no upload size/path-trust guarantee added. Multipart-aware dry run does not open files or prove upload success. OpenAPI/operation/template selection remains excluded.
- **Updated sections:** source 1.55.1, existing CLI concept, company/catalog/logs; no new comparison/contradiction, count unchanged. No upload/CLI/API/payment execution.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-4501fc5/manifest.json`; same snapshot `files/pkg/requests/base.go`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.1/2026-10-30/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.1/2026-10-30/release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.0--1.55.1/comparison.json` and `diff.patch`.

## `stripe-cli@1.55.1` to `stripe-cli@1.55.2` (2026-10-26)

- **Identity/mode:** SHA `2713dc4726cefb2ae5c9107330f0c0d5f922140f`, ingested 2026-10-30; approved focused delta, 123 unchanged retained files, nine assigned paths.
- **Changes/impact:** upstream notes announce forwarding macOS signing secrets and failing install.sh without a SHA-256 tool. Both implementations are excluded; no signature/notarization or checksum-order/coverage audit claimed. No retained implementation change or new payment feature established.
- **Updated sections:** existing concept first, cumulative source/changelog, company/catalog/logs; all older history and source count preserved. No runtime/install/payment execution.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-2713dc4/manifest.json`; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.2/2026-10-30/manifest.json` and `release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.1--1.55.2/comparison.json` and `diff.patch`.

## `stripe-cli@1.55.2` to `stripe-cli@1.55.3` (2026-10-27)

- **Identity/mode:** SHA `b93a4f3e0562b551febc89f5d349ff27cf4450c1`, ingested 2026-10-30; approved focused delta, two added/ten modified retained files fully read with affected prior code, 113 unchanged verified, 21 assigned paths.
- **Changes/impact:** parent-grouped account text/TUI via active OAK context-status requests in batches of 100, with plain-list/standalone fallbacks; JSON accounts remain flat. whoami adds optional authorized based on account/mode membership, not a deletion/scope diagnosis or automatic switch; false alone still returns success. invalid_scope refresh now attempts OAuth cleanup and requires re-login, with cleanup errors ignored. Issuing/charge/refund/tax-ID trigger additions are note-only because recipes are excluded.
- **Updated sections:** concept first, cumulative source/changelog, company/catalog/logs through 1.55.3; older findings, contradictions and source count preserved. No new comparison page or runtime/API/payment proof.
- **Evidence:** `raw/github/stripe/stripe-cli/snapshots/2026-10-30-b93a4f3/manifest.json`; retained cmd/login/request files; `raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.3/2026-10-30/manifest.json` and `release-notes.md`; `tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.2--1.55.3/comparison.json` and `diff.patch`.

## `stripe-cli@1.55.3` to `stripe-cli@1.55.4` (2026-10-30)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `435fdeac11c5987db092202b019a984857ed3b44`, released 2026-10-30, ingested 2026-11-30. 4 changed retained paths; 122 unchanged files verified by hash. Effective packet: 13 paths. Earlier history preserved.
- **Changes/impact:** Authenticated whoami adds optional Network Business Profile output; the CLI updates its Endive API-version defaults and expands event allowlists. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.4/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.4/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.3--1.55.4/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.3--1.55.4/comparison.json) · [pkg/cmd/whoami.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/cmd/whoami.go) · [pkg/proxy/events_list.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/proxy/events_list.go) · [pkg/requests/network_business_profile.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/requests/network_business_profile.go) · [pkg/requests/stripe_version_header.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-435fdea/files/pkg/requests/stripe_version_header.go).

## `stripe-cli@1.55.4` to `stripe-cli@1.55.6` (2026-10-30)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `3292c3301c85bcf9ab034e6e6146dbcf67c27416`, released 2026-10-30, ingested 2026-11-30. 0 changed retained paths; 126 unchanged files verified by hash. Effective packet: 9 paths. Earlier history preserved.
- **Changes/impact:** All 126 retained files match 1.55.4; the notes contain no substantive release entries. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-3292c33/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.6/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.6/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.4--1.55.6/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.4--1.55.6/comparison.json).

## `stripe-cli@1.55.6` to `stripe-cli@1.55.7` (2026-11-03)

- **Identity/mode:** Approved full additive ingest with focused reading, SHA `2a0f453462e6cd48a436f42350cf518002773c4d`, released 2026-11-03, ingested 2026-11-30. 1 changed retained paths; 125 unchanged files verified by hash. Effective packet: 135 paths. Earlier history preserved.
- **Changes/impact:** Release notes announce release approval for checksum signing and automatic updates; retained code avoids writing the default URL back to the shared telemetry client. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.7/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.7/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.6--1.55.7/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.6--1.55.7/comparison.json) · [pkg/stripe/analytics_telemetry.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2a0f453/files/pkg/stripe/analytics_telemetry.go).

## `stripe-cli@1.55.7` to `stripe-cli@1.55.8` (2026-11-03)

- **Identity/mode:** Approved full additive ingest with focused reading, SHA `fe27604785a9c608ad346c3b4a23023debaaa8ef`, released 2026-11-03, ingested 2026-11-30. 2 changed retained paths; 124 unchanged files verified by hash. Effective packet: 135 paths. Earlier history preserved.
- **Changes/impact:** Release notes announce signed-checksum verification in CLI installers; retained Go source updates dependencies and the fixture merge import. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-fe27604/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.8/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.8/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.7--1.55.8/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.7--1.55.8/comparison.json) · [go.mod](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-fe27604/files/go.mod) · [pkg/fixtures/fixtures.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-fe27604/files/pkg/fixtures/fixtures.go).

## `stripe-cli@1.55.8` to `stripe-cli@1.55.9` (2026-11-09)

- **Identity/mode:** Approved full additive ingest with focused reading, SHA `2ad4184bca509810ddaf087911bd2069cf8d1eed`, released 2026-11-09, ingested 2026-11-30. 6 changed retained paths; 120 unchanged files verified by hash. Effective packet: 135 paths. Earlier history preserved.
- **Changes/impact:** The module declares Go 1.27.3; release notes announce macOS 13 Ventura or later. Script installs are recommended for automatic updates, and fixture-supplied API destinations are restricted. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.9/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.9/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.8--1.55.9/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.8--1.55.9/comparison.json) · [README.md](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/README.md) · [go.mod](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/go.mod) · [pkg/fixtures/fixtures.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/fixtures/fixtures.go) · [pkg/login/oauth_accounts.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/login/oauth_accounts.go) · [pkg/stripe/client.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/stripe/client.go) · [pkg/stripe/url.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2ad4184/files/pkg/stripe/url.go).

## `stripe-cli@1.55.9` to `stripe-cli@1.55.10` (2026-11-10)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `cb778872cf48291bd53050554ade5321191dbb7c`, released 2026-11-10, ingested 2026-11-30. 3 changed retained paths; 123 unchanged files verified by hash. Effective packet: 12 paths. Earlier history preserved.
- **Changes/impact:** POSIX config reads continue with a warning if permission repair fails; writes refuse an unsafe destination. OAuth device polling starts at two seconds and backs off on slow_down. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.10/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.10/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.9--1.55.10/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.9--1.55.10/comparison.json) · [pkg/config/config.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/config/config.go) · [pkg/login/login.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/login/login.go) · [pkg/login/oauth_device.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-cb77887/files/pkg/login/oauth_device.go).

## `stripe-cli@1.55.10` to `stripe-cli@1.55.11` (2026-11-11)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `f3ea38a25b2836cd127125331b6569e94833928f`, released 2026-11-11, ingested 2026-11-30. 2 changed retained paths; 124 unchanged files verified by hash. Effective packet: 11 paths. Earlier history preserved.
- **Changes/impact:** Fixture runs now validate protected headers before making requests. Sandbox display and quota changes are release-note only. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-f3ea38a/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.11/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.11/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.10--1.55.11/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.10--1.55.11/comparison.json) · [go.mod](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-f3ea38a/files/go.mod) · [pkg/fixtures/fixtures.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-f3ea38a/files/pkg/fixtures/fixtures.go).

## `stripe-cli@1.55.11` to `stripe-cli@1.55.12` (2026-11-17)

- **Identity/mode:** Approved full additive ingest with focused reading, SHA `78a032ff933e9924ff306123fbe373c1ee885c55`, released 2026-11-17, ingested 2026-11-30. 2 changed retained paths; 124 unchanged files verified by hash. Effective packet: 135 paths. Earlier history preserved.
- **Changes/impact:** Removes built-in stripe databases registration; the plugin metadata helper can optionally fall back to public metadata on an expired key. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.12/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.12/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.11--1.55.12/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.11--1.55.12/comparison.json) · [pkg/cmd/root.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/files/pkg/cmd/root.go) · [pkg/requests/plugin.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-78a032f/files/pkg/requests/plugin.go).

## `stripe-cli@1.55.12` to `stripe-cli@1.55.13` (2026-11-18)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `f3a930601580dacceb9a0e25881d0a70334adbc1`, released 2026-11-18, ingested 2026-11-30. 0 changed retained paths; 126 unchanged files verified by hash. Effective packet: 9 paths. Earlier history preserved.
- **Changes/impact:** Notes announce clearer Directory installation guidance and plugin-cache messaging, plus directory as a feedback area. No retained files changed. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-f3a9306/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.13/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.13/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.12--1.55.13/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.12--1.55.13/comparison.json).

## `stripe-cli@1.55.13` to `stripe-cli@1.55.14` (2026-11-19)

- **Identity/mode:** Approved delta ingest with focused reading, SHA `81a9410bccb7c3fab4b46e48dc357b6e2cb17a91`, released 2026-11-19, ingested 2026-11-30. 1 changed retained paths; 125 unchanged files verified by hash. Effective packet: 10 paths. Earlier history preserved.
- **Changes/impact:** Command-invocation telemetry copies metadata before sending asynchronously; the npm publishing environment change is notes-only. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-81a9410/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.14/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.14/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.13--1.55.14/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.13--1.55.14/comparison.json) · [pkg/cmd/root.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-81a9410/files/pkg/cmd/root.go).

## `stripe-cli@1.55.14` to `stripe-cli@1.55.15` (2026-11-24)

- **Identity/mode:** Approved full additive ingest with focused reading, SHA `2321ed5e14fa8af784f8ffe092d4dd9bfbbe295e`, released 2026-11-24, ingested 2026-11-30. 2 changed retained paths; 124 unchanged files verified by hash. Effective packet: 135 paths. Earlier history preserved.
- **Changes/impact:** Protected fixture references now require an earlier uniquely named step; Authorization is limited to the session-token field. Notes announce plugin AutoMTLS and system-executable agent setup. No CLI build, API or payment execution performed.
- **Updated sections:** Existing concept, cumulative source/changelog, company, index and logs; no new source or change to source count.
- **Evidence:** [Snapshot](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2321ed5/manifest.json) · [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.15/2026-11-30/manifest.json) · [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.55.15/2026-11-30/release-notes.md) · [Comparison](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.14--1.55.15/comparison.md) · [Comparison record](../../../../tracking/github/repos/stripe/stripe-cli/comparisons/stripe-cli/1.55.14--1.55.15/comparison.json) · [go.mod](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2321ed5/files/go.mod) · [pkg/fixtures/fixtures.go](../../../../raw/github/stripe/stripe-cli/snapshots/2026-11-30-2321ed5/files/pkg/fixtures/fixtures.go).

## Baseline Evidence

- [Release record](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.0/2026-08-14/manifest.json)
- [Release notes](../../../../raw/github/stripe/stripe-cli/releases/stripe-cli/1.50.0/2026-08-14/release-notes.md)
- [Snapshot manifest](../../../../raw/github/stripe/stripe-cli/snapshots/2026-08-14-a6f4065/manifest.json)
- [Telemetry implementation](../../../../raw/github/stripe/stripe-cli/snapshots/2026-08-14-a6f4065/files/pkg/stripe/analytics_telemetry.go)
