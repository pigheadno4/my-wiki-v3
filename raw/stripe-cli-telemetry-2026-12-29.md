<!-- Source URL: https://docs.stripe.com/cli/telemetry -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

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
