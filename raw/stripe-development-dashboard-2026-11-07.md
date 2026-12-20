<!-- Source URL: https://docs.stripe.com/development/dashboard -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Developers Dashboard

Use the Developers Dashboard to view API request and event activity.

> [Workbench](https://docs.stripe.com/workbench.md) replaces the Developers Dashboard, and we automatically enable it for all new Stripe accounts by default. Configure this setting from the [Developers](https://dashboard.stripe.com/settings/developers/preferences) settings in the Dashboard.
> 
> The Developers Dashboard has the following limitations that Workbench doesn’t have:
> 
> - **v2 API request logs don’t appear.** Use [Workbench](https://docs.stripe.com/workbench/overview.md#request-logs) to view v2 API request logs.
> - **Thin events don’t appear.** Use [Workbench](https://docs.stripe.com/workbench/overview.md#events) to view thin events and snapshot events.
> - **Event destinations aren’t supported.** Use [Workbench](https://docs.stripe.com/workbench/overview.md#webhooks) to send thin events through webhooks, Amazon EventBridge, or Azure Event Grid.

The Developers Dashboard collects information about each request in your account—use the Dashboard to view common integration errors, requests that failed, webhook events, and so on.

## Get started

- [View request logs](https://docs.stripe.com/development/dashboard/request-logs.md): Learn how to filter API request logs and view log entries in the Developers Dashboard.
- [View events and event object payloads](https://docs.stripe.com/development/dashboard/events.md): View events triggered by your account and their event object payload in the Developers Dashboard.

## Features

- **Determine the reason a request failed:** Manage your Stripe integration from the Developers Dashboard. Find your default API version and all versions used by your account, or filter API request logs and view log entries.

- **Set up local webhook event listeners:** Events let you know when something interesting happens in your account. Use the Developers Dashboard and the Stripe CLI to set up a webhook listener on your local machine, then trigger events to test your setup.

- **Manage access to your application:** All accounts have a *publishable* and *secret* key pair for each sandbox and in live mode. Use the Developers Dashboard to expire an existing key, restrict traffic to an IP address, or create a restricted API key for microservices used by your application.

- **Monitor a webhooks integration:** When you send an API request, we log one or more events for your account. Use the Developers Dashboard to view events triggered by your account so you know which events to monitor in your webhooks integration.
