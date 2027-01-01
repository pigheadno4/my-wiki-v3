<!-- Source URL: https://docs.stripe.com/cli/agent/setup -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## agent setup

Set up tooling to help AI coding agents use Stripe. This command detects common agent harnesses and installs the relevant Stripe plugin, skills, and MCP server.

> Supports Claude Code, Codex, Cursor, Grok, Kiro, and OpenClaw.

**Command:** `stripe agent setup`

### Flags

- `--client <client>`
  Limit setup to a specific client.
    - `claude-code`
      Claude Code.
    - `codex`
      Codex.
    - `cursor`
      Cursor.
    - `grok`
      Grok.
    - `kiro`
      Kiro.
    - `openclaw`
      OpenClaw.

- `--force`
  Reinstall agent tooling even if it's already installed.

- `--json`
  Print machine-readable status and planned actions without making changes.

- `--status`
  See the currently installed agent tooling.

- `-y, --yes`
  Skip interactive prompts and set up all detected clients.

### Examples

**Set up detected AI coding clients interactively**

```sh
stripe agent setup
```
