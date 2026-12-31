---
title: "GitHub changelog: paypal/AI-Toolkit"
type: source
date_ingested: 2026-12-31
original_format: github-repo
raw_files:
  - "github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/manifest.json"
tags: [paypal, github, ai-toolkit, developer-tools, mcp, changelog]
---

## Overview

Commit history of the PayPal coding-agent plugin. See [[source-github-ai-toolkit]] for integration details and [[source-paypal-agent-toolkit]] for the separate framework libraries.

## Default branch

### 2026-12-31 | Initial baseline: `default-branch@89ac03f`

- **Identity:** no earlier retained snapshot to `main` at `89ac03f4f7fe27a45163ebeae44a61899735cdd4`. Authored `2026-11-04T03:34:17+05:30`, committed `2026-11-03T15:04:17-07:00`. Collected and ingested 2026-12-31 in full mode as [github-14aa5db61af2c1acbcf5](../../../../tracking/github/repos/paypal/ai-toolkit/ingest-packets/github-14aa5db61af2c1acbcf5/packet.md).
- **Version:** unreleased branch evidence. The package and plugin files report `1.2.0`; discovery found tags through `v1.1.0`. There is no retained prior tag comparison, release record or migration requirement for this first snapshot.
- **Scope:** read all 38 selected files, including two skills, 17 topic references and five commands. Verified the inventory and reviewed the relevant shared wiki sections. No live plugin or payment tests.
- **Developer impact:** separated host-specific sandbox access, guidance and actions. Recorded v5/v6 checkout and Venmo eligibility checks, Vault error handling, direct and Braintree Fastlane token handoffs, and simulated versus verifiable webhook delivery.
- **Cautions:** the edit hook is advisory. The generic React provider check, v5 funding helper claim, Fastlane component mapping, token lifetime and failed-signature response advice need the qualifications in the cumulative source.
- **Sections established:** agent configuration and commands, checkout and saved methods, Fastlane and webhook diagnostics. Compare future selected changes against this commit, not the plugin version string.

## Related

- [[paypal]], [[paypal-ai-toolkit]], [[source-github-ai-toolkit]], [[paypal-checkout]], [[paypal-fastlane]]

## Raw Sources

- [Snapshot and hashes](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/manifest.json), [packet inventory](../../../../tracking/github/repos/paypal/ai-toolkit/ingest-packets/github-14aa5db61af2c1acbcf5/packet.json), [package metadata](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/package.json), [README](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/README.md).
- [Routing](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-routing/SKILL.md), [doctor](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/doctor.md), [error reference](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/commands/explain-error.md), [v6](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/js-sdk-v6.md), [Venmo](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/venmo.md), [Fastlane through Braintree](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/fastlane-braintree.md), [webhook sandbox](../../../../raw/github/paypal/ai-toolkit/snapshots/2026-12-31-89ac03f/files/skills/paypal-best-practices/references/webhook-sandbox.md).
