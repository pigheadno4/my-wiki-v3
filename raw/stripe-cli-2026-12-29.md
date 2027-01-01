<!-- Source URL: https://docs.stripe.com/cli -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Stripe CLI reference

## Stripe CLI reference

The Stripe CLI helps you and your agents build, test, and manage your Stripe integration from the command line.
- Create, retrieve, update, and delete [API objects](https://docs.stripe.com/cli/resources.md).
- [Tail API request logs](https://docs.stripe.com/cli/logs/tail.md) in real time.
- [Trigger and listen for events](https://docs.stripe.com/cli/listen.md) without relying on third-party tunneling software.
- [Send funds to Stripe profiles](https://docs.stripe.com/cli/pay.md) with the `stripe pay` plugin.

## Install the Stripe CLI

To install the Stripe CLI, paste the installation script for your operating system into a terminal shell. After the installation completes, start a new terminal session.

If you use this installation method, the CLI applies updates automatically. If you installed using an alternate method, you'll need to [update manually](https://docs.stripe.com/cli/update.md).

## Recommended next steps
- [Install agent tooling](https://docs.stripe.com/cli/agent/setup.md)
- [Log in to a Stripe account](https://docs.stripe.com/cli/login.md)
- [Create a sandbox](https://docs.stripe.com/cli/sandbox.md)

> For more installation options for Windows, macOS, Linux, and Docker, check the [Stripe CLI readme](https://github.com/stripe/stripe-cli#installation).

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

## config

Set, unset, or list the configurable options for the Stripe CLI. You can also open the config file in your default editor.

All commands support the `--project-name` [global flag](https://docs.stripe.com/cli/flags.md). Each project can have its own unique set of options.

**Command:** `stripe config`

### Flags

- `-e, --edit`
  Opens the configuration file in your default editor.

- `--list`
  Lists all configured options (including defaults).

- `--set <option> <value>`
  Set a value for the specified configuration option.

- `--unset <option>`
  Unset the configuration option and remove the key-value pair from the configuration file.

### Examples

**Set a configuration option**

```sh
stripe config --set color on
```

**Unset a configuration option**

```sh
stripe config --unset color
```

**List the currently configured options**

```sh
stripe config --list
```

```
config_version = 2

[profiles.default]
  color = "on"
  device_name = "st-stripe1"
```

## completion

The Stripe CLI supports command autocompletion for Bash, fish, and zsh, on macOS and Linux. This command creates a new shell completion script, then prints instructions on how to add it to your profile.

> Autocompletion isn't supported on Windows.

**Command:** `stripe completion`

### Flags

- `--shell <platform>`
  Optional. The shell for which to generate the autodetection commands. If you don't use this flag, the CLI attempts to detect the platform automatically.
    - `bash`
      Use for Bash environments.
    - `fish`
      Use for fish environments.
    - `zsh`
      Use for zsh environments.

### Examples

**Basic usage**

```sh
stripe completion
```

**Specify a shell**

```sh
stripe completion --shell zsh
```

## Global Flags

Global flags configure behavior across Stripe CLI commands. They can generally be combined with command-specific flags and arguments. Exceptions are noted below.

**Command:** `stripe {command} <arguments>`

### Flags

- `--api-key <stripe_api_key>`
  Use the Stripe account associated with this Stripe API secret key.

- `--color <setting>`
  Enable or disable color output.
    - `on`
      Enable color output.
    - `off`
      Disable color output.
    - `auto`
      Use the default output color based on global settings.

- `--config <config_filepath>`
  Use this file path for the CLI's configuration file (default: `$HOME/.config/stripe/config.toml`).

For `stripe provision`, an alias for [stripe projects add](https://docs.stripe.com/cli/projects/add.md), this flag accepts service configuration as JSON instead of a CLI configuration file path.

- `--device-name <name>`
  Run this command on behalf of another device.

- `-h, --help`
  Provides the help documentation for a given command, including the supported flags and arguments.

- `--log-level <level>`
  Set the level of detail for log messages (default: `info`)
    - `trace`
      Shows the most detailed logs, more verbose than `debug`.
    - `debug`
      Useful for development purposes.
    - `info`
      Shows standard logs that come up.
    - `warn`
      Shows warnings that are detected.
    - `error`
      Shows only errors.

- `-p, --project-name <name>`
  Define a project name for the CLI's current configuration. Using the `--project-name` flag enables multiple configurations across Stripe accounts (stored within one configuration file), and any command can run in the context of a project (default: `"default"`).

- `-v, --version`
  Prints the version of the Stripe CLI. This flag is meant to run without any other flags or arguments set.

## Accounts and sandboxes

A **[Stripe account](https://docs.stripe.com/get-started/account.md)** holds your business's settings and data. [Live mode](https://docs.stripe.com/keys.md#test-live-modes) processes real payments; a [sandbox](https://docs.stripe.com/sandboxes.md) provides isolated testing without moving real money or affecting live data. [Claimable sandboxes](https://docs.stripe.com/sandboxes/claimable-sandboxes.md) don't require an account, and expire after seven days unless you [claim them](https://docs.stripe.com/cli/sandbox.md#sandbox-claim).

## login

Connect the CLI to your Stripe account with a browser-based login flow. The CLI displays a pairing code and opens the Stripe Dashboard, where you confirm the code and configure the CLI's access to accounts, sandboxes, and live mode.

For Stripe CLI versions newer than v1.50.0, an Administrator or IAM Admin must enable CLI access before you can authenticate. Earlier versions are unaffected. To enable or disable CLI access, select the account and environment you want to configure. Then go to Settings → Team and security → [MCP and CLI access](https://dashboard.stripe.com/settings/mcp-and-cli-access) in the Dashboard. Running `stripe login` signs in only the individual user. Revoking the session signs out that user without affecting anyone else.

After approval, the CLI stores your credentials in your operating system's secure credential store (when available) and refreshes the session automatically.

Use [stripe login list](https://docs.stripe.com/cli/login/list.md) to inspect authorized accounts and sandboxes and [stripe switch](https://docs.stripe.com/cli/switch.md) to select another account or sandbox. To change permissions or add accounts or sandboxes, use [stripe reauth](https://docs.stripe.com/cli/reauth.md). To revoke the session and clear its local credentials, use [stripe logout](https://docs.stripe.com/cli/logout.md).

If you need to authenticate with an API key instead, use `stripe login --interactive` or one of the other [API-key options](https://docs.stripe.com/cli/api_keys.md).

> If you're already authenticated, `stripe login` keeps your current session. Use `stripe login --new-session` to revoke the current authentication and log in to a new session.

**Command:** `stripe login`

### Flags

- `-i, --interactive`
  Use interactive configuration mode if you cannot open a browser and would like to manually provide an API key.

- `--non-interactive`
  Print the browser URL, verification code, and next command as JSON, then exit. This behavior activates automatically when standard input isn't a terminal. Run the returned `next_step` command immediately after you approve access in the browser.

- `--complete=<poll-url>`
  Poll the URL provided by the `next_step` output from `stripe login --non-interactive` until you approve access, then save the credentials.

- `--new-session`
  Revoke the current authentication and log in to a new session.

### Examples

**Basic login**

```sh
stripe login
```

**Start login in a non-interactive environment**

```sh
stripe login --non-interactive
```

```
{
  "browser_url": "https://dashboard.stripe.com/stripecli/confirm?...",
  "verification_code": "ABCD-EFGH",
  "next_step": "stripe login --complete 'https://...'"
}
```

**Log in interactively**

```sh
stripe login --interactive
```

```
Enter your API key:
Your API key is: sk_******************************p7dc
...
```

## Authenticate with API keys

Instead of passing [API keys](https://docs.stripe.com/keys.md) directly, we recommend the [login](https://docs.stripe.com/cli/login.md) command. This ensures the CLI stores keys in your operating system's secure credential store when available, and refreshes sessions automatically.

However, if you need to use an API key, these are your options:

- [Interactive login](https://docs.stripe.com/cli/login.md#login-interactive) prompts you to enter an API key manually.
- [Configuration](https://docs.stripe.com/cli/config.md) saves an API key for subsequent commands.
- The [`--api-key` global flag](https://docs.stripe.com/cli/flags.md#flags-api_key) overrides your local configuration for a single command.
- Setting environment variables will override all other credentials and configuration settings.

For sandbox requests, select your [sandbox](https://docs.stripe.com/sandboxes.md) in the Dashboard and copy its secret API key from the [API keys](https://dashboard.stripe.com/apikeys) page. Sandbox secret keys use the `sk_test_` prefix.

You can set two environment variables:

- `STRIPE_API_KEY`: the API key to use.
- `STRIPE_DEVICE_NAME`: the device name, which appears in Dashboard logs.

## login list

List all the accounts and sandboxes currently authorized in the CLI, highlighting the one that's currently active. Each entry in the list shows whether sandbox or live mode is available.

To add accounts or change permissions, use the [reauth](https://docs.stripe.com/cli/reauth.md) command. To change the currently active account or sandbox, use the [switch](https://docs.stripe.com/cli/switch.md) command.

**Command:** `stripe login list`

### Examples

**List authorized accounts and sandboxes**

```sh
stripe login list
```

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

## reauth

Reauthorize the current session to change its permissions, or authorize additional accounts or sandboxes. This command opens the Stripe Dashboard, where you can update consent for the session.

Use the [login list](https://docs.stripe.com/cli/login/list.md) command to view currently authorized accounts and sandboxes. Use the [switch](https://docs.stripe.com/cli/switch.md) command to select one. If the current session expired or was revoked, use the [login](https://docs.stripe.com/cli/login.md) command to authorize again.

**Command:** `stripe reauth`

### Examples

**Change authorization**

```sh
stripe reauth
```

## logout

Revoke the current session and clear its locally stored credentials and context information. After logging out, run [stripe login](https://docs.stripe.com/cli/login.md) to authorize the CLI again.

If you use legacy project profiles authenticated with API keys, use `--all` to clear credentials for every project profile.

**Command:** `stripe logout`

### Flags

- `-a, --all`
  Clear credentials for all project profiles you're currently logged in to.

### Examples

**Revoke the session and clear credentials**

```sh
stripe logout
```

**Clear credentials for all project profiles**

```sh
stripe logout --all
```

## Webhook commands

Listen for [webhook events](https://docs.stripe.com/webhooks.md) and forward them to your application. Trigger and resend webhook events.

## logs tail

Establishes a direct connection to Stripe so you can tail Stripe API request logs from your sandbox in real time.

Multiple filters can be used together and a log entry must match all filters to be shown.

When specifying a filter, multiple values can be provided as a comma-separated list. A log entry only needs to match one of the values.

> `logs tail` only supports displaying request logs from a sandbox.

**Command:** `stripe logs tail`

### Flags

- `--filter-account <values>`
  Filter request logs by the source and destination account.
    - `connect_in`
      Incoming Connect requests.
    - `connect_out`
      Outgoing Connect requests.
    - `self`
      Non-Connect requests.

- `--filter-http-method <values>`
  Filter request logs by HTTP method.
    - `GET`
      HTTP GET requests.
    - `POST`
      HTTP POST requests.
    - `DELETE`
      HTTP DELETE requests.

- `--filter-ip-address <values>`
  Filter request logs by IP address.

- `--filter-request-path <values>`
  Filter request logs that directly match any Stripe path (e.g. `/v1/charges`).

- `--filter-request-status <values>`
  Filter request logs by the response status.
    - `SUCCEEDED`
      Requests that succeeded (HTTP 200, 201, 202 status codes).
    - `FAILED`
      Requests that failed (HTTP 4xx and 5xx status codes).

- `--filter-source <values>`
  Filter request logs by the source of each request.
    - `API`
      Requests created with the Stripe API.
    - `DASHBOARD`
      Requests created from the Dashboard.

- `--filter-status-code <values>`
  Filter request logs by HTTP status code.

- `--filter-status-code-type <values>`
  Filter request logs by the type of HTTP status code.
    - `2XX`
      HTTP 2xx status codes.
    - `4XX`
      HTTP 4xx status codes.
    - `5XX`
      HTTP 5xx status codes.

- `--format <value>`
  Specifies the output format for request logs.
    - `JSON`
      Output logs in JSON format.

### Examples

**Basic usage**

```sh
stripe logs tail
```

```
> Ready! You're now waiting to receive API request logs
2022-01-28 09:47:46 [200] POST /v1/customers [req_abc123]
2022-01-28 09:48:22 [200] POST /v1/charges [req_def456]
2022-01-28 09:48:58 [200] POST /v1/charges [req_ghi789]
...
```

**Use multiple log filters**

```sh
stripe logs tail \
    --filter-http-method POST \
    --filter-status-code-type 4XX
```

**Use multiple values for log filters**

```sh
stripe logs tail --filter-http-method GET,POST
```

## listen

Receive webhook events from Stripe on your local machine via a direct connection to Stripe's API. The `listen` command can receive events based on your account's default API version or the latest version, filter by type of event, or forward events to an application running on a given port.

To forward events with `--forward-to` or `--forward-connect-to`, you must also select the events to forward with `--events`, `--all-snapshot`, or `--all-thin`. Otherwise, the command exits with an error.

> You don't need to configure any webhook endpoints in your Dashboard to receive webhooks with the CLI.
> 
> The webhook signing secret provided will not change between restarts to the `listen` command.

**Command:** `stripe listen`

### Flags

- `-e, --events <events types>`
  A comma-separated list of the events to listen for. Accepts both [snapshot event types](https://docs.stripe.com/api/events/types.md), such as `charge.captured`, and [thin event types](https://docs.stripe.com/api/v2/core/events/event-types.md), such as `v1.billing.meter.no_meter_found`. To listen for all events of one format, use `--all-snapshot` or `--all-thin` instead. The `*` wildcard isn't supported.

- `--all-snapshot`
  Listen for all [snapshot events](https://docs.stripe.com/events/how-events-work.md#event-formats).

- `--all-thin`
  Listen for all [thin events](https://docs.stripe.com/events/how-events-work.md#event-formats).

- `--events-from <value>`
  Listen for snapshot and thin events from only the specified accounts (default: `all`).
    - `@self`
      Events from your account only.
    - `@accounts`
      Events from your connected accounts only.
    - `all`
      Events from your account and your connected accounts.

- `-f, --forward-to <url>`
  The URL to forward events to. Requires `--events`, `--all-snapshot`, or `--all-thin`. A single URL can't receive both snapshot and thin events. Returns a [webhook signing secret](https://docs.stripe.com/webhooks/signatures.md) that you can add to your application's configuration.

- `-H, --headers <values>`
  A comma-separated list of custom HTTP headers to forward.

Ex: `"Key1:Value1, Key2:Value2"`

- `-c, --forward-connect-to <url>`
  The URL to forward events from connected accounts to. Requires `--events`, `--all-snapshot`, or `--all-thin` (default: the `--forward-to` URL).

- `--connect-headers <values>`
  A comma-separated list of custom HTTP headers to forward to any connected accounts. This is useful when testing a [Connect](https://docs.stripe.com/connect.md) platform.

Ex: `"Key1:Value1, Key2:Value2"`

- `-l, --latest`
  Receive events used in the latest API version. By default, webhook events received will depend on your account's default API version.

- `--live`
  Make a live request. Requests run in a sandbox by default.

- `-a, --load-from-webhooks-api`
  Listen for all webhook events based on your existing webhook endpoints configured in the Dashboard and API.

- `-j, --print-json`
  Print JSON objects to stdout. Use `--format json` instead.

- `--print-secret`
  Only print the webhook signing secret and exit.

- `--skip-verify`
  Skip certificate verification when forwarding to HTTPS endpoints.

- `--thin-events <events types>`
  A comma-separated list of thin events to listen for. Use `--events` or `--all-thin` instead.

- `--forward-thin-to <url>`
  The URL to forward thin events to. Use `--forward-to` with `--all-thin` or `--events` instead.

- `--forward-thin-connect-to <url>`
  The URL to forward thin events from connected accounts to. Use `--forward-to` with `--events-from @accounts` and either `--all-thin` or `--events` instead.

### Examples

**Basic usage**

```sh
stripe listen
```

```
> Ready! Your webhook signing secret is whsec_abcdefg1234567
2022-01-28 09:47:46   --> customer.created [evt_abc123]
2022-01-28 09:48:22   --> charge.succeeded [evt_def456]
2022-01-28 09:48:58   --> charge.succeeded [evt_ghi789]
```

**Forward webhook events to an application**

```sh
stripe listen --all-snapshot --forward-to http://localhost:4242
```

**Forward connected account events to an application**

```sh
stripe listen --all-snapshot --forward-connect-to http://localhost:4242
```

**Filter webhook events by type**

```sh
stripe listen --events=payment_intent.succeeded
```

## trigger

[Trigger example webhook events](https://docs.stripe.com/cli/trigger.md) to conduct local testing. These test webhook events are based on real API objects and may trigger other webhook events as part of the test (for example, triggering `payment_intent.succeeded` also triggers `payment_intent.created`).


The [event types documentation](https://docs.stripe.com/api/events/types.md) includes a complete list of webhook events and when they would be triggered.

> Events are triggered by issuing HTTP requests against the Stripe API. Because of this, triggering events causes side effects: all necessary API objects will be created in the process.

**Command:** `stripe trigger`

### Arguments

- `<event>`
  Some supported events are listed below. For the full list, run `stripe trigger --help`.
    - `account.application.deauthorized`
      Occurs whenever a user deauthorizes an application. Sent to the related application only. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-account.application.deauthorized).
    - `account.updated`
      Occurs whenever an account status or property has changed. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-account.updated).
    - `balance.available`
      Occurs whenever your Stripe balance has been updated (e.g., when a charge is available to be paid out). By default, Stripe automatically transfers funds in your balance to your bank account on a daily basis. This event is not fired for negative transactions. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-balance.available).
    - `charge.captured`
      Occurs whenever a previously uncaptured charge is captured. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.captured).
    - `charge.dispute.created`
      Occurs whenever a customer disputes a charge with their bank. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.dispute.created).
    - `charge.failed`
      Occurs whenever a failed charge attempt occurs. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.failed).
    - `charge.refunded`
      Occurs whenever a charge is refunded, including partial refunds. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.refunded).
    - `charge.refund.updated`
      Occurs whenever a refund is updated, on selected payment methods. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.refund.updated).
    - `charge.succeeded`
      Occurs whenever a new charge is created and is successful. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-charge.succeeded).
    - `checkout.session.async_payment_failed`
      Occurs when a payment intent using a delayed payment method fails. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.async_payment_failed).
    - `checkout.session.async_payment_succeeded`
      Occurs when a payment intent using a delayed payment method finally succeeds. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.async_payment_succeeded).
    - `checkout.session.completed`
      Occurs when a Checkout Session has been successfully completed. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-checkout.session.completed).
    - `customer.created`
      Occurs whenever a new customer is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.created).
    - `customer.deleted`
      Occurs whenever a customer is deleted. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.deleted).
    - `customer.source.created`
      Occurs whenever a new source is created for a customer. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.source.created).
    - `customer.source.updated`
      Occurs whenever a source's details are changed. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.source.updated).
    - `customer.subscription.created`
      Occurs whenever a customer is signed up for a new plan. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.subscription.created).
    - `customer.subscription.deleted`
      Occurs whenever a customer's subscription ends. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.subscription.deleted).
    - `customer.subscription.updated`
      Occurs whenever a subscription changes (e.g., switching from one plan to another, or changing the status from trial to active). Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.subscription.updated).
    - `customer.updated`
      Occurs whenever any property of a customer changes. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-customer.updated).
    - `invoice.created`
      Occurs whenever a new invoice is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.created).
    - `invoice.finalized`
      Occurs whenever a draft invoice is finalized and updated to be an open invoice. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.finalized).
    - `invoice.paid`
      Occurs whenever an invoice payment attempt succeeds or an invoice is marked as paid out-of-band. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.paid).
    - `invoice.payment_action_required`
      Occurs whenever an invoice payment attempt requires further user action to complete. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.payment_action_required).
    - `invoice.payment_failed`
      Occurs whenever an invoice payment attempt fails, due either to a declined payment or to the lack of a stored payment method. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.payment_failed).
    - `invoice.payment_succeeded`
      Occurs whenever an invoice payment attempt succeeds. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.payment_succeeded).
    - `invoice.updated`
      Occurs whenever an invoice changes (e.g., the invoice amount). Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-invoice.updated).
    - `issuing_authorization.request`
      Represents a synchronous request for authorization. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-issuing_authorization.request).
    - `issuing_card.created`
      Occurs whenever a card is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-issuing_card.created).
    - `issuing_cardholder.created`
      Occurs whenever a cardholder is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-issuing_cardholder.created).
    - `payment_intent.amount_capturable_updated`
      Occurs when a PaymentIntent has funds to be captured. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.amount_capturable_updated).
    - `payment_intent.canceled`
      Occurs when a PaymentIntent is canceled. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.canceled).
    - `payment_intent.created`
      Occurs when a new PaymentIntent is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.created).
    - `payment_intent.partially_funded`
      Occurs when funds are applied to a customer_balance PaymentIntent and the `amount_remaining` changes. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.partially_funded).
    - `payment_intent.payment_failed`
      Occurs when a PaymentIntent has failed the attempt to create a payment method or a payment. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.payment_failed).
    - `payment_intent.requires_action`
      Occurs when a PaymentIntent transitions to requires_action state. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.requires_action).
    - `payment_intent.succeeded`
      Occurs when a PaymentIntent has successfully completed payment. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_intent.succeeded).
    - `payment_link.created`
      Occurs when a payment link is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_link.created).
    - `payment_link.updated`
      Occurs when a payment link is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_link.updated).
    - `payment_method.attached`
      Occurs whenever a new payment method is attached to a customer. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_method.attached).
    - `payment_method.detached`
      Occurs whenever a new payment method is detached from a customer. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payment_method.detached).
    - `payout.created`
      Occurs whenever a payout is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payout.created).
    - `payout.updated`
      Occurs whenever a payout is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-payout.updated).
    - `plan.created`
      Occurs whenever a plan is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-plan.created).
    - `plan.deleted`
      Occurs whenever a plan is deleted. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-plan.deleted).
    - `plan.updated`
      Occurs whenever a plan is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-plan.updated).
    - `price.created`
      Occurs whenever a price is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-price.created).
    - `price.updated`
      Occurs whenever a price is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-price.updated).
    - `product.created`
      Occurs whenever a product is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-product.created).
    - `product.deleted`
      Occurs whenever a product is deleted. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-product.deleted).
    - `product.updated`
      Occurs whenever a product is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-product.updated).
    - `quote.accepted`
      Occurs whenever a quote is accepted. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-quote.accepted).
    - `quote.canceled`
      Occurs whenever a quote is canceled. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-quote.canceled).
    - `quote.created`
      Occurs whenever a quote is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-quote.created).
    - `quote.finalized`
      Occurs whenever a quote is finalized. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-quote.finalized).
    - `reporting.report_run.succeeded`
      Occurs whenever a requested `ReportRun` completed successfully. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-reporting.report_run.succeeded).
    - `setup_intent.canceled`
      Occurs when a SetupIntent is canceled. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-setup_intent.canceled).
    - `setup_intent.created`
      Occurs when a new SetupIntent is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-setup_intent.created).
    - `setup_intent.setup_failed`
      Occurs when a SetupIntent has failed the attempt to setup a payment method. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-setup_intent.setup_failed).
    - `setup_intent.succeeded`
      Occurs when a SetupIntent has successfully setup a payment method. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-setup_intent.succeeded).
    - `subscription_schedule.canceled`
      Occurs whenever a subscription schedule is canceled. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.canceled).
    - `subscription_schedule.created`
      Occurs whenever a subscription schedule is created. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.created).
    - `subscription_schedule.released`
      Occurs whenever a subscription schedule is released. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.released).
    - `subscription_schedule.updated`
      Occurs whenever a subscription schedule is updated. Read more in our [API documentation](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.updated).

### Flags

- `--stripe-account <account_id>`
  Set a header identifying the connected account.

- `--override [resource]:[path1].[path2]=[value]`
  Override the param at `path1.path2` for the `resource`. Example: `--override plan:product.name=overrideName`. To index into an array, use bracket notation: `--override "checkout_session:line_items[0].quantity=10"`. In some shells, you may need to wrap the value in quotes to prevent shell interpretation of special characters like brackets.

- `--add [resource]:[path1].[path2]=[value]`
  Add the param `path1.path2` to the `resource`. Example: `--add payment_intent:customer=customerId`

- `--remove [resource]:[path1].[path2]`
  Remove the param at `path1.path2` from the `resource`. Example: `--remove customer:description`

- `--skip [param]`
  Skip specific steps in the trigger. Use the step names that the command prints in `Setting up fixture for: <name>` lines. If a later step references a skipped step, the trigger fails at that step.

- `--edit`
  Edit the fixture directly in your default IDE before triggering. Cannot be used with `--add`, `--remove`, `--override`, or `--skip`.

### Examples

**Trigger an event**

```sh
stripe trigger invoice.payment_succeeded
```

```
Setting up fixture for: customer
Running fixture for: customer
Setting up fixture for: payment_method
Running fixture for: payment_method
Setting up fixture for: invoiceitem
Running fixture for: invoiceitem
Setting up fixture for: invoice
Running fixture for: invoice
Setting up fixture for: invoice_pay
Running fixture for: invoice_pay
Trigger succeeded! Check dashboard for event details.
```

**List supported events**

```sh
stripe trigger --help
```

```
Supported events:
  balance.available
  charge.captured
  charge.dispute.created
  charge.failed
  charge.refunded
  charge.succeeded
...
```

## events resend

Resend an event to the Stripe CLI's local webhook endpoint, which forwards it to any running [stripe listen](https://docs.stripe.com/cli/listen.md) session. To resend the event to a specific webhook endpoint instead, pass `--webhook-endpoint=we_123456`. You can only resend events from the last 30 days.

To resend an event that belongs to a connected account, pass the connected account ID with `--account`. Without `--webhook-endpoint`, Stripe delivers the event to the Stripe CLI's local Connect webhook endpoint, so a running `stripe listen` session receives it as a Connect event. Don't use `--stripe-account` with this command. It sends the request as the connected account, and the request fails with an error about configuring webhook endpoints on a connected account.

**Command:** `stripe events resend`

### Arguments

- `<event_id>`
  The ID of the event to resend.

### Flags

- `--account=<account_id>`
  The ID of the connected account that the event belongs to (`acct_123456`). Use this flag to resend a connected account's event to your platform's Connect webhook endpoints. Don't use `--stripe-account` to resend a connected account's event.

- `-c, --confirm`
  Skip the warning prompt and automatically confirm the command being entered.

- `--dark-style`
  Use a darker color scheme better suited for lighter command-line environments.

- `-e, --expand <value>`
  Response attributes to expand inline (target nested values with `nested[param]=value`).

- `-i, --idempotency <key>`
  Set an idempotency key for the request, preventing the same request from replaying within 24 hours.

- `--live`
  Make a live request. Requests run in a sandbox by default.

- `-s, --show-headers`
  Show response HTTP headers.

- `--stripe-account <account_id>`
  Specify the Stripe account to use for this request.

- `-v, --stripe-version <version>`
  Specify the Stripe API version to use for this request.

- `--webhook-endpoint=<endpoint_id>`
  Resend the event to the given webhook endpoint ID (`we_123456`). To resend a connected account's event with `--account`, use a Connect webhook endpoint on your platform that listens for the event's type.

### Examples

**Basic usage**

```sh
stripe events resend evt_1PH9HU2eZvKYlo2CrSrLx8y1
```

**Resend an event from a connected account**

```sh
stripe events resend evt_1PH9HU2eZvKYlo2CrSrLx8y1 --account=acct_1032D82eZvKYlo2C
```

**Response**

```
{
  "id": "evt_1PH9HU2eZvKYlo2CrSrLx8y1",
  "object": "event",
  "api_version": "2019-02-19",
  "created": 1715885036,
  "data": {
    "object": {
      "id": "card_1PH9HQ2eZvKYlo2CcwDOwdFV",
      "object": "card",
      "address_city": null,
      "address_country": null,
      "address_line1": null,
      "address_line1_check": null,
      "address_line2": null,
      "address_state": null,
      "address_zip": "12345",
      "address_zip_check": "pass",
      "brand": "Visa",
      "country": "US",
      "customer": "cus_Q7O3jQBjZLlpRL",
      "cvc_check": "pass",
      "dynamic_last4": null,
      "exp_month": 12,
      "exp_year": 2034,
      "fingerprint": "Xt5EWLLDS7FJjR1c",
      "funding": "credit",
      "last4": "4242",
      "metadata": {},
      "name": "user@gmail.com",
      "tokenization_method": null,
      "wallet": null
    }
  },
  "livemode": false,
  "pending_webhooks": 0,
  "request": {
    "id": "req_nqyTqVZmNKel38",
    "idempotency_key": "4bbe6edd-6d4e-4770-bf5a-f006cdf0e394"
  },
  "type": "customer.source.created"
}
```

## API resources and HTTP commands

The Stripe CLI supports two ways to create, update, and list objects based on API resources: resource commands and HTTP commands.

**Resource commands** directly manage API resources and provide different arguments, flags, and functionality based on which API resource is used.

**HTTP commands** are convenient shorthand for HTTP requests to the Stripe API. These requests can operate on individual API objects or lists of objects.

## resources

Resource commands make API requests using the CLI for a given resource. The Stripe CLI has commands to interact with all types of Stripe API resources.

A complete list of available resources and examples are included in the
[API Reference Guide](https://docs.stripe.com/api.md). Select **Stripe CLI** from the language dropdown to see a complete example for each resource.

Use the `help` command on any resource to see what operations you can perform. For example, run `stripe customers --help` to see help for the [Customers](https://docs.stripe.com/api/customers.md) resource.

Use `stripe resources` to see a complete list of available resources.

> All commands support making live requests with the `--live` flag.

**Command:** `stripe {resource command}`

### Arguments

- `<operation>`
  Operation to perform on API object. Each type of API resource includes a set of operations that you can perform (such as `delete`, `list`, and `retrieve`).

### Flags

- `--param=value`
  Parameters to attach to the operation being performed.

- `-d, --data <value>`
  Additional data to send with an API request. Supports setting nested values (e.g `nested[param]=value`).

### Examples

**List supported operations**

```sh
stripe customers --help
```

```
Available Operations:
  create
  delete
  list
...
```

**Create a resource**

```sh
stripe customers create \
    --email=billing@example.com \
    --name="Jenny Rosen" \
    --description="My First Test Customer"
```

**Update a resource**

```sh
stripe customers update cus_9s6XKzkNRiz8i3 \
    -d "metadata[key]=value"
```

**Retrieve a resource**

```sh
stripe customers retrieve cus_9s6XKzkNRiz8i3
```

**Response**

```
{
  "id": "cus_9s6XKzkNRiz8i3",
  "object": "customer",
  "address": null,
  "balance": 0,
  "created": 1680893993,
  "currency": null,
  "default_source": null,
  "delinquent": false,
  "description": "My First Test Customer",
  "discount": null,
  "email": "billing@example.com",
  "invoice_prefix": "0759376C",
  "invoice_settings": {
    "custom_fields": null,
    "default_payment_method": null,
    "footer": null,
    "rendering_options": null
  },
  "livemode": false,
  "metadata": {},
  "name": "Jenny Rosen",
  "next_invoice_sequence": 1,
  "phone": null,
  "preferred_locales": [],
  "shipping": null,
  "tax_exempt": "none",
  "test_clock": null
}
```

## get

Make GET HTTP requests to retrieve an individual API object (or set of objects).

You can pipe the output of this command to other tools. For example, you could use [jq](https://stedolan.github.io/jq/) to extract information from JSON the API returns, and then use that information to trigger other API requests.

See the [API reference](https://docs.stripe.com/api.md) for a complete list of supported URL paths.

**Command:** `stripe get`

### Arguments

- `<id>`
  ID of the API object to retrieve.

- `<path>`
  URL path of the API object or set of objects to fetch.

### Flags

- `-c, --confirm`
  Skip the warning prompt and automatically confirm the command being entered.

- `--dark-style`
  Use a darker color scheme better suited for lighter command-line environments.

- `-d, --data <value>`
  Additional data to send with an API request. Supports setting nested values (e.g `nested[param]=value`).

- `-b, --ending-before <object_id>`
  Retrieve the previous page in the list. Pagination uses a cursor that depends on the ID of an object in the list.

- `-e, --expand <value>`
  Response attributes to expand inline (target nested values with `nested[param]=value`).

- `-i, --idempotency <key>`
  Set an idempotency key for the request, preventing the same request from replaying within 24 hours.

- `-l, --limit <number>`
  Number of objects to return, between 1 and 100 (default: 10).

- `--live`
  Make a live request. Requests run in a sandbox by default.

- `-s, --show-headers`
  Show response HTTP headers.

- `-a, --starting-after <object_id>`
  Retrieve the next page in the list. Pagination uses a cursor that depends on the ID of an object in the list.

- `--stripe-account <account_id>`
  Specify the Stripe account to use for this request.

- `-v, --stripe-version <version>`
  Specify the Stripe API version to use for this request.

### Examples

**Get a specific charge by ID**

```sh
stripe get ch_1OKcnt2eZvKYlo2C99k9lfXl
```

**Response**

```
{
  "id": "ch_1OKcnt2eZvKYlo2C99k9lfXl",
  "object": "charge",
  "amount": 1000,
  "amount_captured": 1000,
  "amount_refunded": 0,
  "application": null,
  "application_fee": null,
  "application_fee_amount": null,
  "balance_transaction": "txn_1032Rp2eZvKYlo2CpErRBj09",
  "billing_details": {
    "address": {
      "city": null,
      "country": null,
      "line1": null,
      "line2": null,
      "postal_code": null,
      "state": null
    },
    "email": null,
    "name": null,
    "phone": null
  },
  "calculated_statement_descriptor": "Stripe",
  "captured": true,
  "created": 1701937169,
  "currency": "usd",
  "customer": null,
  "description": "Created by docs.stripe.com/ demo",
  "disputed": false,
  "failure_balance_transaction": null,
  "failure_code": null,
  "failure_message": null,
  "fraud_details": {},
  "invoice": null,
  "livemode": false,
  "metadata": {
    "order_id": "6735"
  },
  "on_behalf_of": null,
  "outcome": {
    "network_status": "approved_by_network",
    "reason": null,
    "risk_level": "normal",
    "risk_score": 23,
    "seller_message": "Payment complete.",
    "type": "authorized"
  },
  "paid": true,
  "payment_intent": "pi_1Gt0RG2eZvKYlo2CtxkQK2rm",
  "payment_method": "pm_1OKcns2eZvKYlo2CKsdIIi44",
  "payment_method_details": {
    "card": {
      "amount_authorized": 1000,
      "brand": "visa",
      "checks": {
        "address_line1_check": null,
        "address_postal_code_check": null,
        "cvc_check": "pass"
      },
      "country": "US",
      "exp_month": 12,
      "exp_year": 2024,
      "extended_authorization": {
        "status": "disabled"
      },
      "fingerprint": "Xt5EWLLDS7FJjR1c",
      "funding": "credit",
      "incremental_authorization": {
        "status": "unavailable"
      },
      "installments": null,
      "last4": "4242",
      "mandate": null,
      "moto": null,
      "multicapture": {
        "status": "unavailable"
      },
      "network": "visa",
      "network_token": {
        "used": false
      },
      "overcapture": {
        "maximum_amount_capturable": 1000,
        "status": "unavailable"
      },
      "three_d_secure": null,
      "wallet": null
    },
    "type": "card"
  },
  "radar_options": {},
  "receipt_email": null,
  "receipt_number": "1684-0467",
  "receipt_url": "https://pay.stripe.com/receipts/payment/CAcaFwoVYWNjdF8xMDMyRDgyZVp2S1lsbzJDKP6nmbIGMga3cB9wS6A6LBZL8h0qdoMC7kO1KupX02DAl5VwFXa4PrlrciExsDqlMq4dJYzVswnEzUi4",
  "redaction": null,
  "refunded": false,
  "refunds": {
    "object": "list",
    "data": [],
    "has_more": false,
    "url": "/v1/charges/ch_1OKcnt2eZvKYlo2C99k9lfXl/refunds"
  },
  "review": null,
  "shipping": null,
  "source_transfer": null,
  "statement_descriptor": null,
  "statement_descriptor_suffix": null,
  "status": "succeeded",
  "transfer_data": null,
  "transfer_group": null
}
```

**List the most recent 50 charges**

```sh
stripe get /v1/charges --limit 50
```

**Cancel past due subscriptions**

```sh
stripe get /v1/subscriptions -d status=past_due \
    | jq ".data[].id" \
    | xargs -I % -p stripe delete /v1/subscriptions/% --confirm
```

## post

Make POST HTTP requests to the Stripe API. The `post` command supports API features like idempotency keys and expandable objects.

See the [API reference](https://docs.stripe.com/api.md) for a complete list of supported URL paths.

**Command:** `stripe post`

### Arguments

- `<path>`
  URL path of the API object to either create or update.

### Flags

- `-c, --confirm`
  Skip the warning prompt and automatically confirm the command being entered.

- `--dark-style`
  Use a darker color scheme better suited for lighter command-line environments.

- `-d, --data <value>`
  Additional data to send with an API request. Supports setting nested values (e.g `nested[param]=value`).

- `-e, --expand <value>`
  Response attributes to expand inline (target nested values with `nested[param]=value`).

- `-i, --idempotency <key>`
  Set an idempotency key for the request, preventing the same request from replaying within 24 hours.

- `--live`
  Make a live request. Requests run in a sandbox by default.

- `-s, --show-headers`
  Show response HTTP headers.

- `--stripe-account <account_id>`
  Specify the Stripe account to use for this request.

- `-v, --stripe-version <version>`
  Specify the Stripe API version to use for this request.

### Examples

**Create a payment intent**

```sh
stripe post /v1/payment_intents \
    -d amount=2000 \
    -d currency=usd \
    -d "payment_method_types[]=card"
```

**Response**

```
{
  "id": "pi_1Gt0Ix2eZvKYlo2CwZBLZZfa",
  "object": "payment_intent",
  "amount": 2000,
  "amount_capturable": 0,
  "amount_details": {
    "tip": {}
  },
  "amount_received": 0,
  "application": null,
  "application_fee_amount": null,
  "automatic_payment_methods": null,
  "canceled_at": null,
  "cancellation_reason": null,
  "capture_method": "automatic",
  "client_secret": "pi_1Gt0Ix2eZvKYlo2CwZBLZZfa_secret_3LwqYVg0STglik0tqpkBQodvA",
  "confirmation_method": "automatic",
  "created": 1591919971,
  "currency": "usd",
  "customer": null,
  "description": "Created by docs.stripe.com/ demo",
  "invoice": null,
  "last_payment_error": null,
  "latest_charge": null,
  "livemode": false,
  "metadata": {},
  "next_action": null,
  "on_behalf_of": null,
  "payment_method": null,
  "payment_method_configuration_details": null,
  "payment_method_options": {
    "card": {
      "installments": null,
      "mandate_options": null,
      "network": null,
      "request_three_d_secure": "automatic"
    }
  },
  "payment_method_types": [
    "card"
  ],
  "processing": null,
  "receipt_email": null,
  "redaction": null,
  "review": null,
  "setup_future_usage": null,
  "shipping": null,
  "statement_descriptor": null,
  "statement_descriptor_suffix": null,
  "status": "requires_payment_method",
  "transfer_data": null,
  "transfer_group": null
}
```

## delete

Make DELETE HTTP requests to the Stripe API.

See the [API reference](https://docs.stripe.com/api.md) for a complete list of supported URL paths.

**Command:** `stripe delete`

### Arguments

- `<path>`
  URL path of the API object to delete.

### Flags

- `-c, --confirm`
  Skip the warning prompt and automatically confirm the command being entered.

- `--dark-style`
  Use a darker color scheme better suited for lighter command-line environments.

- `-d, --data <value>`
  Additional data to send with an API request. Supports setting nested values (e.g `nested[param]=value`).

- `-e, --expand <value>`
  Response attributes to expand inline (target nested values with `nested[param]=value`).

- `-i, --idempotency <key>`
  Set an idempotency key for the request, preventing the same request from replaying within 24 hours.

- `--live`
  Make a live request. Requests run in a sandbox by default.

- `-s, --show-headers`
  Show response HTTP headers.

- `--stripe-account <account_id>`
  Specify the Stripe account to use for this request.

- `-v, --stripe-version <version>`
  Specify the Stripe API version to use for this request.

### Examples

**Delete a customer**

```sh
stripe delete /v1/customers/cus_9s6XKzkNRiz8i3
```

```
Are you sure you want to perform the command: DELETE?
Enter 'yes' to confirm:
```

**Response**

```
{
  "id": "cus_9s6XKzkNRiz8i3",
  "object": "customer",
  "deleted": true
}
```

## fixtures

Use a JSON file to issue a series of API requests. This can be useful when generating sample data, executing specific flows, or testing API behavior.

The structure of the JSON file outlines the set of requests to perform, known as _fixture requests_. When you specify a request's `name`, the CLI stores the response so you can reference the output in subsequent requests. The `path` property specifies the Stripe URL route for the API resource used in the request (e.g. `/v1/customers`).

For example, to reference the response for the request named `json_path`:

- Accessing attributes in responses: `${name:json_path}`
- Accessing environment variables: `${.env:VARIABLE_NAME|<optional default value>}`

Fixture queries must start with `${` and end with `}` and can be included in fixture requests. `name` is the name of the request assigned as part of the fixture (`fixtures[].name`) and `json_path` is a dot-path to the specific variable requested. For example:

- Use `${cus_jenny_rosen:id}` to access a top-level attribute.
- Use `${cus_jenny_rosen:address.country}` to access nested data.
- Use `${pi_jenny_rosen:payment_method_types.0}` to access an item in a list by its index (here, the first item).
- Use `${.env:PHONE}` to access environment variables (supports `.env` files).

Environment variables can specify default values with the pipe character (`|`). For example:

- `${.env:EMAIL|jane@stripe.com}`
- `${.env:CUSTOMER|cus_1234}`

**Command:** `stripe fixtures`

### Arguments

- `<filepath>`
  Use the JSON file at the given path that includes fixture requests to run.

### Fields

- `_meta`
  Metadata used by CLI during execution.
    - `template_version`
      Version of the template that is running (enables us to support potentially backwards-incompatible changes).

- `fixtures`
  List of requests to execute.
    - `name`
      Name of the request, used to later reference the response
    - `expected_error_type`
      Indicates that this request is expected to return an error of the specified [error type](https://docs.stripe.com/error-codes). When set, the fixture continues executing subsequent requests even if this request returns an error matching the specified type. If the error type does not match, the fixture fails. Common values include `card_error` and `invalid_request_error`.
    - `path`
      Stripe URL path for this request. URL paths can include variables from other fixture queries.
    - `method`
      HTTP method for the request: GET, POST, or DELETE.
    - `params`
      Parameters to include with the request. Accepted values include strings, integers, booleans, nested JSON structures, and fixture queries.

### Flags

- `--override [param]:[path1].[path2]=[value]`
  Override parameters in the fixture. Example: --override plan:product.name=overrideName

- `--add [param]:[path1].[path2]=[value]`
  Add parameters in the fixture. Example: --add customer:name=TestUser

- `--remove [param]:[path1].[path2]`
  Remove parameters from the fixture. Example: --remove customer:description

- `--skip [param]`
  Skip specific steps in the fixture, identified by the step `name`. If a later step references a skipped step, the fixture fails at that step. Example: --skip pi_jenny_rosen_capture

### Examples

**Sample fixture**

```sh
{
  "_meta": {
    "template_version": 0
  },
  "fixtures": [
    {
      "name": "cus_jenny_rosen",
      "path": "/v1/customers",
      "method": "post",
      "params": {
        "name": "Jenny Rosen"
      }
    },
    {
      "name": "pi_jenny_rosen",
      "path": "/v1/payment_intents",
      "method": "post",
      "params": {
        "customer": "${cus_jenny_rosen:id}",
        "amount": 2000,
        "currency": "usd",
        "payment_method": "pm_card_visa",
        "capture_method": "manual",
        "return_url": "https://www.example.com",
        "confirm": true
      }
    },
    {
      "name": "pi_jenny_rosen_capture",
      "path": "/v1/payment_intents/${pi_jenny_rosen:id}/capture",
      "method": "post"
    }
  ]
}
```

**Run fixtures**

```sh
stripe fixtures ./fixtures.json
```

```
Setting up fixture for: cus_jenny_rosen
Running fixture for: cus_jenny_rosen
Setting up fixture for: pi_jenny_rosen
Running fixture for: pi_jenny_rosen
Setting up fixture for: pi_jenny_rosen_capture
Running fixture for: pi_jenny_rosen_capture
```

## help

Get help for any Stripe CLI command. You can also use the `--help` or `-h` flags.

> Every command will also accept the `-h` or `--help` flag to see help for that command.

**Command:** `stripe help`

### Examples

**Basic usage**

```sh
stripe help login
```

```
Log in to your Stripe account to set up the CLI.
...

Usage:
  stripe login [flags]
  stripe login [command]
...

Flags:
      --complete string   Complete a browser login by polling the given
                          URL (from 'stripe login --non-interactive')
  -h, --help              help for login
...
```

## docs

Browse docs.stripe.com from the terminal. Read any documentation page by
passing its path, or use the `api` and `search` subcommands to look up API
reference pages and search documentation by keyword.

**Command:** `stripe docs`

### Arguments

- `<path>`
  Path of the docs.stripe.com page to read (for example, `/payments` or `/api/customers`).

### Flags

- `--no-pager`
  Write output directly to stdout instead of opening an interactive pager.

- `--non-interactive`
  Write output directly to stdout without the interactive browser.

### Examples

**Read a documentation page**

```sh
stripe docs /payments
```

**Read an API reference page**

```sh
stripe docs /api/customers
```

## docs search

Search docs.stripe.com from the terminal by keyword or phrase.

**Command:** `stripe docs search`

### Arguments

- `<query>`
  Keyword or phrase to search for on docs.stripe.com.

### Examples

**Search by keyword**

```sh
stripe docs search refund
```

**Search by phrase**

```sh
stripe docs search "dispute evidence"
```

## docs api

Look up Stripe API reference documentation by resource name, HTTP method
and path, or event type.

**Command:** `stripe docs api`

### Arguments

- `<method|resource|event>`
  Identifier used to look up an API reference page.
    - `resource`
      Resource name (for example, `product` or `customer`).
    - `<method> <path>`
      HTTP method and path (for example, `GET /v1/products` or `POST /v1/products/{id}`).
    - `<event>`
      Event type (for example, `charge.succeeded` or `payment_intent.created`).

### Examples

**Look up a resource**

```sh
stripe docs api product
```

**Look up by HTTP method and path**

```sh
stripe docs api GET /v1/products
```

**Look up an event type**

```sh
stripe docs api charge.succeeded
```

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

## Additional commands

See additional functionality supported by the Stripe CLI.

## version

Get the version of the Stripe CLI and check if software updates are available.

**Command:** `stripe version`

### Examples

**Basic usage**

```sh
stripe version
```

```
stripe version 1.3.0
A newer version of the Stripe CLI is available.
```

## Update the Stripe CLI

If you used the [recommended installation method](https://docs.stripe.com/cli/install.md), the Stripe CLI defaults to automatic update. The CLI checks for newer versions as you use it and automatically installs patch or minor versions.

We recommend updating automatically, but you can deactivate it by setting the `STRIPE_NO_AUTO_UPDATE` environment variable.

> If you used an alternate installation method, automatic upgrades might not be active. Check the [Stripe CLI readme](https://github.com/stripe/stripe-cli#upgrading) for platform-specific update options.

## terminal quickstart

The Stripe CLI no longer includes the `terminal quickstart` command, which only supported the deprecated Verifone P400 reader. To test your Terminal integration with a simulated reader, see [Connect to a reader](https://docs.stripe.com/terminal/payments/connect-reader.md).

**Command:** `stripe terminal quickstart`

## open

Shortcut to open the Stripe documentation or Dashboard in your browser.

> Dashboard shortcuts use `/test/` URLs by default and don't follow the CLI's selected sandbox. Select a sandbox in the Dashboard to work with its data, or use `--live` to open live mode.

**Command:** `stripe open`

### Arguments

- `<shortcut>`
  Shortcut used to quickly open a page on [stripe.com](https://stripe.com).
    - `api`
      https://docs.stripe.com/api
    - `apiref`
      https://docs.stripe.com/api
    - `cliref`
      https://docs.stripe.com/cli
    - `dashboard`
      https://dashboard.stripe.com/test
    - `dashboard/apikeys`
      https://dashboard.stripe.com/test/apikeys
    - `dashboard/atlas`
      https://dashboard.stripe.com/test/atlas
    - `dashboard/balance`
      https://dashboard.stripe.com/test/balance/overview
    - `dashboard/billing`
      https://dashboard.stripe.com/test/billing
    - `dashboard/connect`
      https://dashboard.stripe.com/test/connect/overview
    - `dashboard/connect/accounts`
      https://dashboard.stripe.com/test/connect/accounts/overview
    - `dashboard/connect/collected-fees`
      https://dashboard.stripe.com/test/connect/application_fees
    - `dashboard/connect/transfers`
      https://dashboard.stripe.com/test/connect/transfers
    - `dashboard/coupons`
      https://dashboard.stripe.com/test/coupons
    - `dashboard/customers`
      https://dashboard.stripe.com/test/customers
    - `dashboard/developers`
      https://dashboard.stripe.com/test/developers
    - `dashboard/disputes`
      https://dashboard.stripe.com/test/disputes
    - `dashboard/events`
      https://dashboard.stripe.com/test/events
    - `dashboard/invoices`
      https://dashboard.stripe.com/test/invoices
    - `dashboard/logs`
      https://dashboard.stripe.com/test/logs
    - `dashboard/orders`
      https://dashboard.stripe.com/test/orders
    - `dashboard/orders/products`
      https://dashboard.stripe.com/test/orders/products
    - `dashboard/payments`
      https://dashboard.stripe.com/test/payments
    - `dashboard/payouts`
      https://dashboard.stripe.com/test/payouts
    - `dashboard/radar`
      https://dashboard.stripe.com/test/radar
    - `dashboard/radar/list`
      https://dashboard.stripe.com/test/radar/list
    - `dashboard/radar/reviews`
      https://dashboard.stripe.com/test/radar/reviews
    - `dashboard/radar/rules`
      https://dashboard.stripe.com/test/radar/rules
    - `dashboard/settings`
      https://dashboard.stripe.com/test/settings
    - `dashboard/subscriptions`
      https://dashboard.stripe.com/test/subscriptions
    - `dashboard/subscriptions/products`
      https://dashboard.stripe.com/test/subscriptions/products
    - `dashboard/tax-rates`
      https://dashboard.stripe.com/test/tax-rates
    - `dashboard/terminal`
      https://dashboard.stripe.com/test/terminal
    - `dashboard/terminal/hardware_orders`
      https://dashboard.stripe.com/test/terminal/hardware_orders
    - `dashboard/terminal/locations`
      https://dashboard.stripe.com/test/terminal/locations
    - `dashboard/topups`
      https://dashboard.stripe.com/test/topups
    - `dashboard/transactions`
      https://dashboard.stripe.com/test/balance
    - `dashboard/webhooks`
      https://dashboard.stripe.com/test/webhooks
    - `docs`
      https://docs.stripe.com/

### Flags

- `--list`
  List all supported shortcuts.

- `--live`
  Open the Dashboard in live mode. By default, Dashboard shortcuts use `/test/` URLs.

### Examples

**Basic usage**

```sh
stripe open dashboard/webhooks
```

**Open the Dashboard in live mode**

```sh
stripe open dashboard/apikeys --live
```

**List available shortcuts in live mode**

```sh
stripe open --live --list
```

```
open supports the following shortcuts:

shortcut                              url
--------                              ---------
api               => https://docs.stripe.com/api
apiref            => https://docs.stripe.com/api
cliref            => https://docs.stripe.com/cli
dashboard         => https://dashboard.stripe.com
dashboard/apikeys => https://dashboard.stripe.com/apikeys
dashboard/atlas   => https://dashboard.stripe.com/atlas
...
```

## CLI Plugins

Plugins extend the Stripe CLI with additional commands. Run `stripe plugin list` to display the plugins available for your platform.

Explore the references for [Stripe Projects](https://docs.stripe.com/cli/projects.md), [Stripe pay](https://docs.stripe.com/cli/pay.md), and [Stripe Tools](https://docs.stripe.com/cli/tools.md) for installation instructions and commands.

## Plugin: Stripe Projects

[Stripe Projects](https://docs.stripe.com/projects.md) is a CLI plugin that lets you provision and manage third-party services such as databases, hosting, and AI providers directly from your terminal. Credentials are encrypted and stored in a project vault, and environment variables are automatically synced to your local `.env`.

> Stripe Projects is in preview. Commands and flags might change. Run `stripe projects --help` or `stripe projects <command> --help` to view the latest reference for your installed version.

## projects init

Initialize a new Stripe Projects workspace in the current directory. This creates project state files, an `AGENTS.md` context document for AI agents, and adds credential paths to `.gitignore` automatically.

Files created:
- `.projects/state.json`: Shared project state (safe to commit)
- `.projects/state.local.json`: Local machine associations (do not commit)
- `.projects/vault/vault.json`: Encrypted credential cache (do not commit)
- `.env`: Plaintext environment variables for local development (do not commit)
- `AGENTS.md`: LLM context file listing provider docs and env var names

**Command:** `stripe projects init`

### Arguments

- `<project-name>`
  Optional name for the project. Defaults to the current directory name.

### Flags

- `--from <url>`
  Initialize from a shared stack URL generated by `stripe projects share`. This provisions the same set of services into a new project.

### Examples

**Initialize a new project**

```sh
stripe projects init my-app
```

**Initialize from a shared stack URL**

```sh
stripe projects init --from https://projects.dev/s/abc123
```

## projects list

List all Stripe projects associated with your Stripe account. Returns each project's name, ID, and creation date. Use the project ID with `stripe projects pull`.

**Command:** `stripe projects list`

### Examples

**List all projects**

```sh
stripe projects list
```

```
NAME           ID                CREATED
my-app         proj_abc123       2026-05-01
staging-env    proj_def456       2026-04-15
```

## projects pull

Pull an existing Stripe Project into a new local directory. Creates local state files and writes a `.env` file populated with the project's credentials. Run this from an empty directory.

To find a project ID, run `stripe projects list`.

**Command:** `stripe projects pull`

### Arguments

- `<project-id>`
  The ID of the project to pull. Retrieve project IDs with `stripe projects list`.

### Examples

**Pull a project into a new directory**

```sh
stripe projects pull proj_abc123
```

## projects status

Show the current status of your project, which includes linked providers, provisioned resources, plan tiers, and service health.

**Command:** `stripe projects status`

### Examples

**Show project status**

```sh
stripe projects status
```

```
Project:  my-app (proj_abc123)

PROVIDER     SERVICE    TIER      STATUS
vercel       project    hobby     ✓ healthy
supabase     project    free      ✓ healthy
openrouter   api        free      ✓ healthy
```

## projects catalog

Browse the full service catalog, or inspect a specific provider's available services and plan tiers. Use this to discover service identifiers and plan names before running `stripe projects add`.

**Command:** `stripe projects catalog`

### Arguments

- `<provider>`
  Optional provider name to inspect. Omit to list all available providers.

### Examples

**List all available providers**

```sh
stripe projects catalog
```

**Inspect a provider's services and plans**

```sh
stripe projects catalog supabase
```

**Return the catalog as structured JSON**

```sh
stripe projects catalog supabase --json
```

## projects search

Search the service catalog by keyword. Returns providers and services matching the search term.

**Command:** `stripe projects search`

### Arguments

- `<keyword>`
  The search term to match against provider and service names.

### Examples

**Search for database services**

```sh
stripe projects search database
```

## projects add

Provision a service from a provider into your current project. The CLI authenticates with the provider, provisions the resource, saves encrypted credentials to `.projects/vault/vault.json`, and writes environment variables to `.env`.

Run `stripe projects billing add` before provisioning paid plan tiers.

**Command:** `stripe projects add`

### Arguments

- `<provider>/<service>`
  The provider and service to provision, for example `vercel/project` or `supabase/project`. Run `stripe projects catalog` to browse available providers and services.

### Flags

- `--config <json>`
  Pass a provider-specific configuration as a JSON string. Use it to specify plan tiers or provider options in non-interactive mode.

### Examples

**Add a service (interactive)**

```sh
stripe projects add vercel/project
```

**Add a service with a specific plan tier (non-interactive)**

```sh
stripe projects add amplitude/analytics \
  --config '{"plan_tier":"plus-v3-10k-mtu-monthly"}' \
  --no-interactive \
  --accept-tos
```

**Add a service and return JSON output**

```sh
stripe projects add openrouter/api \
  --no-interactive \
  --json \
  --yes
```

## projects link

Associate an existing provider account with your project without provisioning a new resource. Use this when you already have an account with a provider and want to connect it to your project.

The recommended first step in agent-driven workflows is to establish provider connections before running `stripe projects add`.

**Command:** `stripe projects link`

### Arguments

- `<provider>`
  The provider to associate, for example `vercel` or `supabase`.

### Examples

**Associate a provider account**

```sh
stripe projects link vercel
```

## projects remove

Remove a provisioned service from your project. This deprovisions the resource in the provider's system and removes it from your project state.

> This is a destructive operation. It deprovisions and deletes the resource in the provider's system. Back up any data before proceeding. You can't undo this action.

**Command:** `stripe projects remove`

### Arguments

- `<provider>/<service> | <resource-id>`
  The service to remove, specified as `<provider>/<service>` or by resource ID.

### Examples

**Remove by provider and service**

```sh
stripe projects remove supabase/project
```

**Remove by resource ID**

```sh
stripe projects remove res_abc123
```

## projects upgrade

Upgrade a provisioned service to a higher plan tier. You'll receive a prompt to select a plan and confirm billing using the payment method on file.

Run `stripe projects billing add` first if you haven't set up billing.

**Command:** `stripe projects upgrade`

### Arguments

- `<provider>/<service> | <resource-name>`
  The service to upgrade, specified as `<provider>/<service>` or by resource name.

### Examples

**Upgrade a specific service**

```sh
stripe projects upgrade vercel/project
```

**Upgrade by resource name**

```sh
stripe projects upgrade primary-db
```

## projects open

Open the provider's dashboard in your default browser.

**Command:** `stripe projects open`

### Arguments

- `<provider>`
  The provider whose dashboard to open.

### Examples

**Open the Supabase dashboard**

```sh
stripe projects open supabase
```

**Open the Vercel dashboard**

```sh
stripe projects open vercel
```

## projects rotate

Rotate credentials for a provisioned service. This generates new API keys or secrets at the provider and updates the project vault.

After rotating, run `stripe projects env --pull` to refresh your local `.env` with the new credentials.

**Command:** `stripe projects rotate`

### Arguments

- `<provider>/<service> | <resource-id>`
  The service whose credentials to rotate, specified as `<provider>/<service>` or by resource ID.

### Examples

**Rotate credentials by provider and service**

```sh
stripe projects rotate supabase/project
```

**Rotate credentials by resource ID**

```sh
stripe projects rotate res_abc123
```

## projects env

Manage project environment variables, named environments, and environment resource membership. Running `stripe projects env` without flags or subcommands lists environment variable names with their values redacted.

Use `--pull` to sync credentials for the active environment to that environment's configured output file. Run `--pull` manually when:

- You're setting up the project on a new machine, or after cloning the repo.
- A teammate provisioned or rotated a resource and you need the updated credentials.
- Your environment output file was deleted or corrupted and you need to restore it.
- You switched environments or changed environment membership and need to refresh local credentials.

> `.projects/vault/vault.json` and environment output files, such as `.env`, are added to `.gitignore` by `stripe projects init`. Never commit either file.

**Command:** `stripe projects env`

### Subcommands

- `env list`
  List project environments and mark the active environment.

- `env show`
  Show the active environment, its output file, and resource membership.

- `env create <name> --output <path>`
  Create an environment and make it active.

- `env use <name>`
  Switch the active environment for this checkout.

- `env update --name <new-name>`
  Rename the active environment.

- `env update --output <path>`
  Change the active environment's output file.

- `env delete <name>`
  Delete an environment.

- `env add <resource_name>`
  Add an existing project resource to the active environment.

- `env remove <resource_name>`
  Remove a project resource from the active environment.

### Flags

- `--pull`
  Sync credentials for the active environment to that environment's configured output file.

- `--output <path>`
  Set the output file when creating an environment or changing the active environment's output file.

- `--name <new-name>`
  Rename the active environment.

### Examples

**List project environments**

```sh
stripe projects env list
```

**Create an environment and make it active**

```sh
stripe projects env create development --output .env.dev
```

**Add an existing resource to the active environment**

```sh
stripe projects env add dev-db
```

## projects billing

Manage the payment method and spend limits used for paid provider plans under Stripe Projects. We associate the payment methods with your Stripe account.

**Command:** `stripe projects billing`

### Subcommands

- `billing show`
  Display the payment method currently on file for Stripe Projects billing.

- `billing add`
  Add or update the payment method used for Stripe Projects billing. We require it before you can provision any paid plan tier.

- `billing update`
  Set or update global or per-provider monthly spend limits.

### Flags for billing update

- `--limit <amount>`
  Set a monthly spend cap in USD. It applies globally unless you also specify `--provider`.

- `--provider <provider>`
  Scope the spend limit to a specific provider. Per-provider limits take precedence over the global limit.

### Examples

**View the payment method on file**

```sh
stripe projects billing show
```

**Add or update a payment method**

```sh
stripe projects billing add
```

**Set a global 50 USD per month spend cap**

```sh
stripe projects billing update --limit 50
```

**Set a 20 USD per month cap for Supabase only**

```sh
stripe projects billing update --limit 20 --provider supabase
```

## projects spend

View the current and previous month's spend, broken down by provider.

**Command:** `stripe projects spend`

### Examples

**View spend by provider**

```sh
stripe projects spend
```

```
PROVIDER      THIS MONTH   LAST MONTH
vercel        0.00 USD     0.00 USD
supabase      0.00 USD     0.00 USD
openrouter    1.24 USD     3.87 USD
────────────────────────────────────
TOTAL         1.24 USD     3.87 USD
```

## projects share

Generate a shareable URL that encodes your project's service stack—providers and services only. Credentials are _never_ included in shared URLs.

Teammates can recreate the same stack in a new directory using `stripe projects init --from <url>`, or merge it into an existing project using `stripe projects import`.

**Command:** `stripe projects share`

### Examples

**Generate a share URL**

```sh
stripe projects share
```

```
Share URL: https://projects.dev/s/abc123
```

## projects import

Add services from a shared stack URL to your existing project. Unlike `stripe projects init --from`, this command merges the imported services into your current project's state without creating a new project.

**Command:** `stripe projects import`

### Arguments

- `<url>`
  A shared stack URL generated by `stripe projects share`.

### Examples

**Import services from a shared stack URL**

```sh
stripe projects import https://projects.dev/s/abc123
```

## projects llm-context

List the LLM guidance URLs for your project's active providers, and sync each provider's guidance into a local agent skill file for AI coding agents (Claude, Codex, Gemini, Cursor, and similar tools). Add `--fetch` to print the guidance inline, or `--provider <name>` to limit it to one provider.

**Command:** `stripe projects llm-context`

### Examples

**List guidance for your project's providers**

```sh
stripe projects llm-context
```

## Plugin: Stripe pay

Use the `stripe pay` plugin to send money to another business identified by a Stripe profile. Fees and delivery timing depend on the payment route.

The financial-account transfer workflow is in preview for eligible US and UK businesses and supports same-currency transfers in USD, GBP, and USDC. For this workflow, senders need a funded Stripe Treasury financial account. Recipients need either a Treasury financial account or a payout-enabled bank account linked to their Stripe profile.

Financial-account transfers take priority. If the sender has no eligible financial account or the recipient isn't configured for transfers, the command offers the recipient's configured [payment link](https://docs.stripe.com/get-started/account/profile.md#payment-link), if available. Open the URL and complete payment in Checkout. Returning or opening the URL doesn't send money.

Identify the recipient using a Stripe profile handle, such as `@recipient`, or a profile network ID, such as `profile_...`.

If the user doesn't provide an exact handle or network ID, use [Stripe Directory](https://docs.stripe.com/directory.md#agents) to find and verify candidate businesses. Ask the user to choose the exact recipient before continuing. Don't guess the recipient.

Install the plugin with `stripe plugin install pay`.

If the authenticated account doesn't have a Stripe profile, an interactive session can help create one. For non-interactive use, pass `--create-profile-if-missing` with `--profile-handle`,
`--profile-display-name`, and `--profile-email`.

This command can move money. Use `--format json --dry-run` to review transfer details without sending money or submitting an approval request. If the command requires confirmation, review the details with the user and rerun with `-y`.

## Authentication

Authenticate with OAuth or a restricted API key. Use `stripe whoami` to verify the active account before sending money.

### OAuth

Run `stripe login` and sign in as an **Administrator** or **Super Administrator** on the account.

### Restricted API key

If you use a restricted API key (RAK), enable **Write** access for **Stripe Profiles**, **Money Management**, and **Approval Requests**.

## pay

Send money to another business identified by a Stripe profile handle or network ID. Fees and delivery timing depend on the payment route.

Install the plugin with `stripe plugin install pay`.

Financial-account transfers, including transfers to bank accounts, take priority. If the sender has no eligible financial account or the recipient isn't configured for transfers, the command returns the recipient's configured payment link, if available. Insufficient funds and currency errors alone don't trigger this fallback.

The payment link fallback requires only a recipient. With `--format json`, the result has `status: payment_link_available`, `payment_link_url`, and `transfer_sent: false`. Give the user the URL to complete payment in Checkout, where they must enter the amount and check the currency. Transfer arguments don't carry over.

Returning or opening the URL doesn't confirm payment, and `-y` doesn't pay the link. A `--dry-run` can return the same URL without sending money.

The following instructions describe the financial-account transfer workflow.

In an interactive terminal, you can omit the recipient, amount, and currency and enter them in the interactive form. For a new financial-account transfer with `--format json`, you must provide all three arguments.

The command lists your eligible open financial accounts. If one account is eligible, the command selects it automatically. If multiple accounts are eligible, interactive sessions show a selector. JSON runs return the available accounts and require you to rerun with `--financial-account fa_...`. Ask the user to choose the source account instead of guessing.

For agent or scripted use:

1. Run `stripe whoami` to verify the active Stripe account. If authentication fails, ask the user to run `stripe login`.
2. To review without sending money or submitting an approval request, run `stripe pay @recipient 10.00 usd --format json --dry-run` with the exact recipient, amount, and currency that the user requested. Include `--financial-account fa_...` if the user supplied a source financial account.
3. Review the returned source financial account, recipient, amount, currency, fee, delivery timing, internal note, and memo with the user before submitting the transfer. Preserve the exact recipient, amount, currency, and source financial account. Explicitly pass `--financial-account` with the selected account ID when submitting.
4. After the user confirms those details, remove `--dry-run` to submit the transfer. If the command returns `confirmation_required`, review the returned details with the user and rerun the same command with `-y`. Don't assume every transfer requires Dashboard approval.

If the result has `status: approval_required`, follow the contract in the returned JSON:

- If the result includes `approval_url` and `next_step.command`, give the user the approval link and wait for them to approve or reject the request. After the user confirms approval, run the exact command in `next_step.command`. Don't change its recipient, amount, currency, or financial account.
- If the result includes `approvals_dashboard_url` without `next_step`, tell the user that the request was submitted for review. Stripe sends the transfer automatically after approval, so don't rerun the pay command or poll it.

A resume command checks approval once. If the request is still pending, return the approval link and wait instead of polling. Resumable approval requests expire after 5 minutes. If a request expires or is rejected, report that no transfer was sent and don't reuse its `--approval-id`. Only start a new transfer from the review step if the user explicitly asks to start over.

To verify the workflow without sending money, run `stripe pay @recipient 10.00 usd --financial-account fa_... --format json --dry-run`. JSON dry runs complete without `-y`. They resolve the profile, source financial account, recipient, transfer rail, and confirmation details, but don't create a profile, recipient, approval request, or outbound payment.

Supported currencies are `usd`, `gbp`, and `usdc`.

**Command:** `stripe pay [recipient] [amount] [currency]`

### Arguments

- `[recipient]`
  Destination Stripe profile handle, such as `@recipient`, or profile network ID, such as `profile_...`. Optional in an interactive terminal and required with `--format json`.

- `[amount]`
  Positive decimal amount in major units, for example `10.00`. Optional in an interactive terminal and required for financial-account transfers with `--format json`. Precision is currency-specific. Not used for payment links.

- `[currency]`
  Currency code to transfer. Supported values are `usd`, `gbp`, and `usdc`. Optional in an interactive terminal and required for financial-account transfers with `--format json`. For payment links, check the currency in Checkout.

### Flags

- `--internal-note, -n <note>`
  Optional internal note that isn't shown to the recipient. Must contain only ASCII characters and be 50 characters or fewer.

- `--memo, -m <memo>`
  Optional recipient-facing memo. Must contain only ASCII characters and be 22 characters or fewer.

- `--financial-account <financial-account>`
  Source financial account ID, such as `fa_...`. The account must be open, eligible for network transfers, and support the selected currency.

- `-y, --yes`
  Confirm the transfer without an interactive prompt when required. Review the transfer details before using this option.

- `--format <format>`
  Use non-interactive, machine-readable JSON output. Follow the returned confirmation or approval instructions. Payment link results return a URL without sending money.

- `--dry-run`
  Validate and review the transfer without creating a profile, recipient, approval request, or outbound payment. In JSON mode, completes without `-y`.

- `--approval-id <approval-request>`
  Resume a previously approved request. Use the exact command returned in `next_step.command`; the recipient, amount, currency, and financial account must match the approval.

- `--create-profile-if-missing`
  Create a Stripe profile if the authenticated account doesn't have one. Requires `--profile-handle`, `--profile-display-name`, and `--profile-email`.

- `--profile-handle <handle>`
  Stripe profile handle to create with `--create-profile-if-missing`.

- `--profile-display-name <display-name>`
  Display name for the Stripe profile created with `--create-profile-if-missing`.

- `--profile-email <email>`
  Email address for the Stripe profile created with `--create-profile-if-missing`.

### Examples

**Enter transfer details interactively**

```sh
stripe pay
```

**Send a transfer to a Stripe profile handle**

```sh
stripe pay @profile-handle 10.00 usd
```

**Send a transfer with a profile network ID**

```sh
stripe pay profile_... 10.00 usd
```

**Preview a transfer**

```sh
stripe pay @profile-handle 10.00 usd \
  --financial-account fa_... \
  --internal-note "Invoice 1234" \
  --memo "PROFILE PAY" \
  --dry-run
```

**Review a transfer as JSON**

```sh
stripe pay @profile-handle 10.00 usd \
  --financial-account fa_... \
  --format json \
  --dry-run
```

## Plugin: Stripe Tools

The `stripe tools` plugin lets you manage and configure certain aspects of your Stripe account directly from the command line. It provides access to account operations that aren't available through the standard Stripe CLI.

Each operation is a direct subcommand with named flags. Run `stripe tools` to list all operations, or `stripe tools <operation> --help` to view parameters.

The `stripe tools` plugin requires Stripe CLI version 1.43.5 or later.

To prepare a company incorporation application, run `stripe tools search atlas` to find Atlas operations. You can create or resume a draft application, then review documents, pay, sign, and submit in the Dashboard. See [Prepare an Atlas application with an agent or CLI](https://docs.stripe.com/atlas/agents.md#use-the-stripe-cli).

> The `stripe tools` CLI plugin is in [public preview](https://docs.stripe.com/release-phases.md).

## tools search

Search for supported account operations by keyword or description. Run `stripe tools <operation> --help` to view full parameter details for any result.

**Command:** `stripe tools search`

### Arguments

- `<query>`
  Keyword to match against operation names and descriptions.

### Examples

**Search for branding operations**

```sh
stripe tools search "branding"
```

```
Found 2 matching operations:

## get_brand_settings
  Lists all branding settings.
  → stripe tools get_brand_settings --help

## update_brand_settings
  Body params: checkout_background_color*, checkout_border_style, checkout_button_color, ...
  Updates branding settings.
  → stripe tools update_brand_settings --help
```

## tools operations

Operations are direct subcommands of `stripe tools`. Each operation accepts named flags for its parameters.

Use `stripe tools` to see all available operations. Use `stripe tools <operation> --help` to view parameter details for a specific operation.

Use `stripe tools search <query>` to find operations by keyword or description.

> All operations support making live requests with the `--live` flag.

**Command:** `stripe tools`

### Arguments

- `<operation>`
  The operation to run, for example `get_brand_settings` or `update_brand_settings`. Run `stripe tools` to see all available operations.

### Flags

- `--param=value`
  Named flags for operation parameters. Each parameter becomes a flag with a hyphenated name (for example, `--primary-color` for the `primary_color` API parameter).

- `--body <json>`
  Pass parameters as a JSON object instead of named flags. Named flags override values in `--body`.

- `--json`
  Output the API response as structured JSON.

- `--live`
  Make a live request. Requests run in a sandbox by default.

### Examples

**List available operations**

```sh
stripe tools
```

```
Usage: stripe tools <command> [options]

Search and execute Stripe API operations from the command line.
Run `stripe tools <command> --help` for parameter details.
Run `stripe tools search <query>` to find commands by keyword or description.

Commands:
  get_brand_settings       Lists all branding settings.
  update_brand_settings    Updates branding settings.
  search <query>           Search operations by keyword or description

Options:
  --color        Turn on/off color output (on, off, auto)  [string]
  --log-level    Log level (debug, info, trace, warn, error)  [default: "info"]
  --version      Show plugin version
  --help         Show this help message
```

**View parameters for an operation**

```sh
stripe tools get_brand_settings --help
```

```
Lists all merchant branding settings for hosted surfaces and receipts.

Usage:
  stripe tools get_brand_settings [--param=value] [flags]

Required Parameters:
      (none)

Optional Parameters:
      --expand <string>
          Specifies which fields in the response should be expanded.
      --use-default-styles true|false
          If true, returns Stripe's default branding styles if unset on
          merchant instead of nil. Defaults to true.

Flags:
      --body <string>   JSON parameters (escape hatch)
      --json            Output structured JSON
      --live            Use live-mode API key
```

**Run a read operation**

```sh
stripe tools get_brand_settings --live --json
```

**Update with named flags**

```sh
stripe tools update_brand_settings \
    --live \
    --primary-color "rgb(82, 95, 127)" \
    --contrast-color "rgb(80, 93, 124)" \
    --font-color "rgb(0, 0, 0)" \
    --checkout-background-color "rgb(255, 255, 255)" \
    --checkout-use-brand-colors false \
    --use-logo-instead-of-icon false
```

**Update with a JSON body**

```sh
stripe tools update_brand_settings \
    --live \
    --body '{"primary_color":"rgb(82,95,127)","contrast_color":"rgb(80,93,124)","font_color":"rgb(0,0,0)","checkout_background_color":"rgb(255,255,255)","checkout_use_brand_colors":false,"use_logo_instead_of_icon":false}'
```

## Use with Docker

A [Docker image](https://hub.docker.com/r/stripe/stripe-cli) allows you to run the Stripe CLI in a container.

You can set two environment variables that the CLI will use:
- `STRIPE_API_KEY`: the API key to use for the CLI.
- `STRIPE_DEVICE_NAME`: the device name for the CLI, visible in the Dashboard.


Because Docker containers are ephemeral, the [login](https://docs.stripe.com/cli/login.md) command doesn't work without defining a data volume. Use the [`--api-key` flag](https://docs.stripe.com/cli/flags.md#flags-api_key) instead.

## Telemetry

By default, the Stripe CLI collects usage telemetry. This data helps us improve the developer experience by prioritizing popular features, finding and fixing bugs, and optimizing performance.

## What data we collect
- Command usage (which commands are run, how often)
- Error rates and types
- Performance (command execution times)
- Operating system and CLI version
- If detected, the name of AI coding agents using the CLI
- The ID of the Stripe account the CLI is using, a random identifier that the CLI generates and saves on your machine, and the request IDs of API requests the CLI makes
- The names of the flags you pass, and some command arguments, such as the event name you pass to `stripe trigger`
- Reports of unexpected errors, including the error message and stack trace, with API keys, secrets, and email addresses removed

## What we don't collect
- API keys or authentication credentials
- Your name, email, or other personal information
- Source code or file contents
- Flag values
- Business data from your Stripe account

To opt out, set the `STRIPE_CLI_TELEMETRY_OPTOUT` environment variable to `1`.

After updating your shell startup file or running `setx` on Windows, open a new terminal session for the change to take effect.

## Uninstall the Stripe CLI

Before uninstalling, run [stripe logout --all](https://docs.stripe.com/cli/logout.md) to remove your login credentials. Then delete the CLI installation directory and [configuration files](https://docs.stripe.com/cli/config.md) using the commands for your operating system.

The recommended installer puts the CLI in `~/.stripe/bin` on macOS and Linux, or `%USERPROFILE%\.stripe\bin` on Windows. If you set `STRIPE_INSTALL_DIR` during installation, use that directory instead.

Configuration files are in `~/.config/stripe` on macOS and Linux, or `%USERPROFILE%\.config\stripe` on Windows. If you set `XDG_CONFIG_HOME`, the commands use the `stripe` directory inside it.

> If you installed the CLI using an [alternate method](https://github.com/stripe/stripe-cli#installation), uninstall the same way.

## License

The Stripe CLI is licensed under the [Apache License 2.0](https://github.com/stripe/stripe-cli/blob/master/LICENSE).
