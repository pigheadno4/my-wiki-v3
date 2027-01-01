<!-- Source URL: https://docs.stripe.com/cli/sandbox -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## sandbox

Create and claim Stripe [sandboxes](https://docs.stripe.com/sandboxes.md).

**Command:** `stripe sandbox <command> [flags]`

### Subcommands

- `create [name]`
  If you're [logged in](https://docs.stripe.com/cli/login.md) to an account, this command creates a new sandbox within it. By default, it copies the live account's settings and data. If you don't pass a name, the CLI prompts you for one.

If you're logged out but [pass an API key](https://docs.stripe.com/cli/api_keys.md), this command opens the sandbox management page in the Stripe Dashboard of the associated account.

If you're logged out and provide no credentials, this command creates a [claimable sandbox](https://docs.stripe.com/sandboxes/claimable-sandboxes.md), which doesn't require an account. Its credentials expire after 7 days, unless you [claim it](https://docs.stripe.com/cli/sandbox.md#sandbox-claim).

Your temporary sandbox credentials are saved to your CLI profile so that other commands work without needing to log in. The test API key has these additional limits:

- 1,000 requests per key in a three-day fixed window.
- 50 requests per second per key.

- `claim`
  If you created a claimable sandbox, you can claim it within 7 days by linking it to a Stripe account. This command opens a claim URL in your default browser that lets you link the sandbox to a new or existing Stripe account.

After claiming, replace the temporary key with a regular sandbox API key to use regular sandbox rate limits.

### Flags for sandbox create

- `--create-blank`
  Create a blank sandbox instead of copying the active live account's settings and data. Requires `--country` and a CLI login with an active live account.

- `--country <code>`
  The two-letter country code for a blank sandbox, such as `US`. Required with `--create-blank` and only valid with that flag. Requires a CLI login with an active live account.

- `-s, --show-headers`
  Show request and response headers for sandbox creation. Requires a CLI login with an active live account.

- `--email <address>`
  For claimable sandbox creation, use this email address to prefill the account registration form when you claim the sandbox. Required unless `--from-git` is used. Mutually exclusive with `--from-git`.

- `--from-git`
  For claimable sandbox creation, infer your email and full name from `git config user.email` and `git config user.name`. Requires `git config user.email` to be set. Mutually exclusive with `--email`.

- `--full-name <name>`
  Your full name for claimable sandbox creation (optional). Overrides the name inferred when `--from-git` is used.

- `--non-interactive`
  Skip interactive prompts. When creating a sandbox under an active live account, provide a name and run `stripe login` afterward to authorize CLI access. For claimable sandbox creation or the Dashboard fallback, print output directly without waiting for input.

### Flags for sandbox claim

- `--non-interactive`
  Print the claim URL directly without waiting for input.

### Examples

**Create a sandbox with an email**

```sh
stripe sandbox create --email you@example.com
```

```
Setting up your sandbox... done.
{
  "secret_key": "rkcs_test_abc123",
  "publishable_key": "pk_test_def456",
  "claim_url": "https://dashboard.stripe.com/onboard_sandbox/0000000...",
  "account_id": "acct_ghi789",
  "expires_at": "2026-06-23"
}

Use the keys above to start building your integration.

This sandbox expires 2026-06-23 (in 7 days). Claim it before then by using the above claim_url or running `stripe sandbox claim`.
```

**Create a sandbox from Git configuration**

```sh
stripe sandbox create --from-git
```

```
Using email: you@example.com (from git config)
Setting up your sandbox... done.
{
  "secret_key": "rkcs_test_abc123",
  "publishable_key": "pk_test_def456",
  "claim_url": "https://dashboard.stripe.com/onboard_sandbox/0000000...",
  "account_id": "acct_ghi789",
  "expires_at": "2026-06-23"
}

Use the keys above to start building your integration.

This sandbox expires 2026-06-23 (in 7 days). Claim it before then by using the above claim_url or running `stripe sandbox claim`.
```

**Claim your sandbox**

```sh
stripe sandbox claim
```

```
Claim your sandbox (acct_ghi789) by visiting the claim link below.

Press Enter to open the browser or visit https://dashboard.stripe.com/onboard_sandbox/000000...
```
