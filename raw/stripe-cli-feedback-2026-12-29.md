<!-- Source URL: https://docs.stripe.com/cli/feedback -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## feedback

Share feedback on any part of Stripe, such as the docs, APIs, the Dashboard, or the CLI, directly from your terminal. The command uses your CLI login or API key.

In an interactive terminal, the command prompts for required values you don't pass. In a non-interactive terminal or with `--json`, provide all required values as flags.

> This isn't a support channel, and Stripe can't respond to feedback submitted here. For help with your account or integration, go to [Stripe Support](https://support.stripe.com).

**Command:** `stripe feedback`

### Flags

- `--sentiment <value>`
  Required. Your feedback's sentiment: `positive`, `negative`, or `neutral`.

- `--message <text>`
  Required. Your feedback message, from 10 to 2000 characters.

- `--context <text>`
  Required. What you were trying to do, from 10 to 2000 characters.

- `--feature <value>`
  Optional. The product area your feedback concerns, such as `cli`, `docs`, or `payments`. Run `stripe feedback --help` for all supported values.

- `--actor <value>`
  Optional. Who is submitting the feedback: `human` or `agent`. Defaults to `agent` when run by a recognized coding agent, otherwise `human`.

- `--json`
  Print the result as JSON and disable interactive prompts. Defaults to `false`.

### Examples

**Basic usage**

```sh
stripe feedback --sentiment positive \
  --message "The fixtures docs made trigger overrides easy." \
  --context "Testing webhook handlers with stripe trigger"
```

```
Thanks — feedback recorded (id: pfbk_123)
```
