<!-- Source URL: https://docs.stripe.com/cli/tools -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

## Plugin: Stripe Tools

The `stripe tools` plugin lets you manage and configure certain aspects of your Stripe account directly from the command line. It provides access to account operations that aren't available through the standard Stripe CLI.

Each operation is a direct subcommand with named flags. Run `stripe tools` to list all operations, or `stripe tools <operation> --help` to view parameters.

The `stripe tools` plugin requires Stripe CLI version 1.43.5 or later.

To prepare a company incorporation application, run `stripe tools search atlas` to find Atlas operations. You can create or resume a draft application, then review documents, pay, sign, and submit in the Dashboard. See [Prepare an Atlas application with an agent or CLI](https://docs.stripe.com/atlas/agents.md#use-the-stripe-cli).

> The `stripe tools` CLI plugin is in [public preview](https://docs.stripe.com/release-phases.md).
