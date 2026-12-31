---
title: "GitHub changelog: paypal/ruleshub"
type: source
date_ingested: 2026-12-31
original_format: github-repo
raw_files:
  - "github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/manifest.json"
tags: [paypal, github, ruleshub, developer-tools, migration, checkout, changelog]
---

## Overview

Commit history of PayPal's rule packs and installer. [[source-github-ruleshub]] records the integration details. [[source-github-ai-toolkit]] tracks the separate plugin that links to these packs.

## Default branch

### 2026-12-31 | Initial baseline: `default-branch@f46b10a`

- **Identity:** no previous retained snapshot to [main at `f46b10ae1349799a8c9d17d5180887f996bac898`](https://github.com/paypal/ruleshub/commit/f46b10ae1349799a8c9d17d5180887f996bac898). Authored and committed `2026-11-06T11:17:45-07:00`. Collected and ingested December 31, 2026 as [github-0d144f56140f690dbe01](../../../../tracking/github/repos/paypal/ruleshub/ingest-packets/github-0d144f56140f690dbe01/packet.md), full mode with focused reading.
- **Version and scope:** a branch baseline, not a tagged `1.0.0` release. Read all 193 selected files across seven packs and repository context. Verified the Git blobs, file hashes and generated inventories. No earlier retained comparison or release record. The upstream merge differs from first parent `524b790` only in three C# examples outside this selection; the baseline does not represent 193 new upstream changes.
- **Developer impact:** identified installer writes and mapped the AI Toolkit's external references. Separated standard and expanded checkout, Braintree and platform flows, US financing, legacy REST migration, and v4/v5 Web SDK migration.
- **Migration:** no dependency upgrade required by this baseline. Review generated integrations for conflicting credential options, eligibility checks, callbacks, token exchange and reuse, Fastlane field casing and capture confirmation. Treat the pack's React and wallet availability statements as dated guidance.
- **Sections established:** installation, pack selection, routing and compatibility, checkout and save callbacks, returning buyers, Fastlane and server checks. Compare later snapshots by commit, separately from the toolkit, npm packages and official sample.

## Related

- [[paypal]], [[paypal-ruleshub]], [[source-github-ruleshub]], [[paypal-ai-toolkit]], [[paypal-checkout]], [[paypal-vault]]

## Raw Sources

- [Snapshot manifest](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/manifest.json), [packet inventory](../../../../tracking/github/repos/paypal/ruleshub/ingest-packets/github-0d144f56140f690dbe01/packet.json), [README](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/README.md), [package metadata](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/package.json), [installer](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/bin/postinstall.js) and [CLI](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/bin/cli.js).
- [Standard](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/paypal-checkout/standard-checkout/rules.md), [Expanded](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/paypal-checkout/expanded-checkout/rules.md), [Enterprise](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/paypal-checkout/enterprise-checkout/rules.md), [BNPL US](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/paypal-bnpl-us/rules.md), [NVP/SOAP](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/upgrade-nvp-soap-to-rest/rules.md), [v4 upgrade](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/upgrade-to-v6/v4-to-v6-upgrade/rules.md) and [v5 upgrade](../../../../raw/github/paypal/ruleshub/snapshots/2026-12-31-f46b10a/files/upgrade-to-v6/v5-to-v6-upgrade/rules.md).
