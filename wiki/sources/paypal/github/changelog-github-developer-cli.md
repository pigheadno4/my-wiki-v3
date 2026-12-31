---
title: "GitHub changelog: paypal/developer-cli"
type: source
date_ingested: 2026-12-31
original_format: github-repo
raw_files:
  - "github/paypal/developer-cli/snapshots/2026-12-31-2124108/manifest.json"
tags: [paypal, github, developer-tools, cli, checkout, vault, webhooks, changelog]
---

## Overview

Commit history for the public PayPal Developer CLI assets. [[source-github-developer-cli]] covers the listener, scaffold choices and example events. This history is independent of the CLI binary and the [[changelog-github-v6-web-sdk-sample-integration|direct v6 sample]].

## Default branch

### 2026-12-31 | Initial baseline: `default-branch@2124108`

- **Identity:** first retained snapshot of [main at `21241082aabfa04be6ff3943d4252b8231649141`](https://github.com/paypal/developer-cli/commit/21241082aabfa04be6ff3943d4252b8231649141), authored and committed `2026-12-18T09:59:06+05:30`. No prior wiki comparison, Git tag or package release record.
- **Scope:** collected and ingested December 31 as [github-daee4ad4367b57c6ab53](../../../../tracking/github/repos/paypal/developer-cli/ingest-packets/github-daee4ad4367b57c6ab53/packet.md), full mode with focused reading. Read all 51 retained files: seven repository and configuration files including the webhook guide, three browser files, eleven server files and thirty event templates. Verified the manifest and packet inventories mechanically. Tests, lockfile, issue templates and repository housekeeping were outside the selection.
- **Developer impact:** nine candidate v6 feature IDs include PayPal checkout with vaulting. The public Express assets implement local verification, a sandbox/test inbox and duplicate handling. The README describes the CLI as not yet publicly available. No CLI, application or API execution.
- **Version boundaries:** the v6 pin is `92f7a09`, not the wiki sample `54e132e`. The asset pin is `642756c`; its assets and event-template trees match this baseline. This is a baseline of 51 files, not 51 upstream changes.
- **Migration and follow-up:** no package upgrade implied. Compare both pins, the allowed feature IDs, verifier and environment checks, event templates and CLI availability on the next revision. Keep the AI Toolkit diagnostic discrepancy separate from CLI behavior.
- **Sections established:** scaffold selection, integration and verification, local inbox, template interpretation, commands and telemetry.

## Related

- [[paypal]], [[paypal-developer-cli]], [[source-github-developer-cli]], [[paypal-vault]], [[paypal-ai-toolkit]]

## Raw Sources

- [Manifest](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/manifest.json), [packet inventory](../../../../tracking/github/repos/paypal/developer-cli/ingest-packets/github-daee4ad4367b57c6ab53/packet.json), [README](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md), [feature list](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/init-features.json) and [scaffold pins](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/scaffold-sources-pin.json).
- [Webhook assets](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/README.md), [verification](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/verifyPayPalWebhook.ts), [event handler](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouteHandler.ts), [checkout completion](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/CHECKOUT.ORDER.COMPLETED.json), [token creation](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/VAULT.PAYMENT-TOKEN.CREATED.json) and [token deletion](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/VAULT.PAYMENT-TOKEN.DELETED.json).
