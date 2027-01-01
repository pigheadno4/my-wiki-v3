<!-- Source URL: https://docs.stripe.com/cli/switch -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Switch

Select the account or sandbox that the CLI uses for subsequent commands. If you don't pass an account ID, the CLI prompts you with an interactive list of accounts and sandboxes to select from.

If you provide an account ID, the CLI selects a sandbox by default. Use `--live` to select live mode. You can only select accounts or sandboxes authorized with the [login](https://docs.stripe.com/cli/login.md) or [reauth](https://docs.stripe.com/cli/reauth.md) commands.

**Command:** `stripe switch`

### Arguments

- `[account_id]`
  The ID of an authorized account or sandbox. Omit it to choose an account or sandbox interactively.

### Flags

- `--live`
  Select live mode for the specified account. Without this flag, the command selects a sandbox.

### Examples

**Choose an account or sandbox interactively**

```sh
stripe switch
```

**Switch to a sandbox**

```sh
stripe switch acct_1234
```

**Switch to an account in live mode**

```sh
stripe switch acct_1234 --live
```
