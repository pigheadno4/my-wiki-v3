<!-- Source URL: https://docs.stripe.com/cli/api_keys -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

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
