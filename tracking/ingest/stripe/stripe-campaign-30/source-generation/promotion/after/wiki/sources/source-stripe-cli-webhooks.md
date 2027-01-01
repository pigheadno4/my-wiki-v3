---
title: "November 2026 Stripe CLI webhook commands"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/webhooks"
raw_files:
  - "stripe-cli-webhooks-2026-11-07.md"
tags: [stripe, cli, webhooks, events, api-testing]
---

## November 2026 Stripe CLI webhook commands

The November 7, 2026 public CLI capture documents sandbox log streaming, webhook listening and forwarding, test fixture triggers, and event resend. Check the version-specific [[source-github-stripe-cli]] and [[source-stripe-cli-reference#Webhook commands]] for the installed-build distinction.

## API request logs

`logs tail` is sandbox-only. Distinct filters must all match and comma-separated alternatives within one filter use any-match. Available filters include Connect/account direction, HTTP method, IP, request path, request status, source and status code or family. `--format JSON` changes log output (raw lines 9–76).

## Listen and forward

The website documents all snapshot events by default and explicit `--thin-events` selection for thin events. Snapshot and thin forwarding have separate options, and each supports a distinct Connect destination. A Dashboard endpoint is unnecessary for listening. The website says the listener signing secret remains the same across `listen` restarts. The listener uses the account API version by default with `--latest` available, and targets a sandbox by default with `--live` for a live request (lines 108–167).

> [!warning] Contradiction
> The website's snapshot/default and thin/opt-in description (lines 112–113, 123–149) differs from the separately retained [[stripe-cli#Version `1.51.0`: explicit webhook subscriptions and account switching|1.51.0 implementation]], which describes bare listen subscribing to both channels and unified `--events` classifying version-prefixed names as thin. The website does not identify an exact CLI build.

## Trigger test events

`trigger` issues Stripe API requests and creates the API objects needed by the fixture. It can produce additional events. Override, add, remove, and skip change fixture execution. `--edit` cannot be combined with those flags. For an event's lifecycle and payload use the separate event catalog (lines 196–210, 340–358).

## Event resend

`events resend` takes an event ID created in the last 30 days. The documented default route is the CLI's local webhook endpoint, with `--webhook-endpoint` for a specific destination. For an event sent to a platform Connect webhook endpoint use `--account` with the event's connected account ID. In that case the docs exclude `--stripe-account`. Resend has its own sandbox default and `--live` option. The illustrated response is non-live and does not confirm delivery (lines 393–434, 436–488).

- [[raw/stripe-cli-events-resend-2026-11-07]] — Exact website event resend reference and age, endpoint and account conditions.

## Related Pages

- [[stripe]] and [[stripe-cli#Checkout-Relevant Workflows]] — provider and CLI webhook workflows.
- [[source-stripe-cli-reference#Webhook commands]] — umbrella website command reference.
- [[source-github-stripe-cli#Triggers and Fixtures]] and [[changelog-github-stripe-cli]] — retained implementations and version history.
- [[source-stripe-cli-resources-http-commands#Fixtures]] — separate website fixture reference.

## Raw Sources

- [[raw/stripe-cli-webhooks-2026-11-07|Stripe CLI webhook commands, 2026-11-07]]
