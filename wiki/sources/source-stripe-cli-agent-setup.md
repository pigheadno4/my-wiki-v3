---
title: "Stripe — agent setup"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-cli]
canonical_url: "https://docs.stripe.com/cli/agent/setup"
raw_files:
  - "stripe-cli-agent-setup-2026-12-29.md"
  - "stripe-cli-agent-setup-2026-11-07.md"
---

## December 29, 2026 · agent setup

Developers can use `stripe agent setup` to detect AI coding clients and install the relevant Stripe plugin, skills and MCP server. The December 29, 2026 reference lists six clients that developers can target individually with `--client`.

- Use `--client` with `claude-code`, `codex`, `cursor`, `grok`, `kiro` or `openclaw` to limit setup to one client.
- Use `--status` to inspect installed tooling or `--json` to see machine-readable status and planned actions without making changes.
- The example shows interactive setup. `-y` or `--yes` skips prompts and sets up all detected clients. `--force` reinstalls tooling even if already installed.

On November 7, 2026, the command reference listed `claude-code`, `codex` and `cursor` for `--client`. It documented `--skills` for direct installation without a prompt and `--skills-scope` for choosing the current directory (`local`, the default) or home directory (`global`) (lines 9–16, 24–28). On December 29, 2026, it adds `grok`, `kiro` and `openclaw` to the documented choices and omits both skills flags. Skills remain part of setup, and `--json` still previews actions without changes (December lines 7–40, November lines 7, 21–22). The edits establish neither when client support shipped nor whether installed CLI versions still accept the omitted flags or use the earlier scope default.

Evidence — [[raw/stripe-cli-agent-setup-2026-12-29|agent setup, December 29]] · December 29, 2026, `agent setup` lines 5–11, `Flags` lines 13–40 and `Examples` lines 42–48.

## Related

[[stripe]] · [[stripe-cli]]

## Raw Sources

- [[raw/stripe-cli-agent-setup-2026-12-29|December 29, 2026 · agent setup]]

- [[raw/stripe-cli-agent-setup-2026-11-07|Previous November 7 capture for comparison]]

