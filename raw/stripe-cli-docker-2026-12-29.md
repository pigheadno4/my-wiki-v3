<!-- Source URL: https://docs.stripe.com/cli/docker -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Use with Docker

A [Docker image](https://hub.docker.com/r/stripe/stripe-cli) allows you to run the Stripe CLI in a container.

You can set two environment variables that the CLI will use:
- `STRIPE_API_KEY`: the API key to use for the CLI.
- `STRIPE_DEVICE_NAME`: the device name for the CLI, visible in the Dashboard.


Because Docker containers are ephemeral, the [login](https://docs.stripe.com/cli/login.md) command doesn't work without defining a data volume. Use the [`--api-key` flag](https://docs.stripe.com/cli/flags.md#flags-api_key) instead.
