---
title: "November 2026 Stripe CLI webhook commands"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/cli/webhooks"
raw_files:
  - "stripe-cli-webhooks-2026-12-29.md"
  - "stripe-cli-webhooks-2026-11-07.md"
tags: [stripe, cli, webhooks, events, api-testing]
---

## December 29, 2026 · Webhook commands

Stripe CLI lets developers receive and forward webhooks locally, trigger test events and resend existing events. Using `--forward-to` or `--forward-connect-to` requires explicit event selection, and a single URL cannot receive both snapshot and thin events.

- Use `--events` for named snapshot or thin events, or `--all-snapshot` or `--all-thin` for an entire format. `*` is unsupported. `--events-from` defaults to both your account and connected accounts. Use `@self` or `@accounts` to narrow the source. The guide recommends replacing the older thin forwarding flags with `--forward-to` and the appropriate event and account selectors.
- `trigger` creates API objects and may generate additional events. A later step that references a skipped fixture step fails. To resend a connected account's event from the last 30 days, pass its connected account ID with `--account`. Using `--stripe-account` sends the request as that account and causes an error.

On November 7, 2026, the guide described all snapshot events by default, separate thin flags and a `--forward-to` example without a selector (lines 112–149, 184–188). On December 29, 2026, it requires explicit event selection for `--forward-to` and `--forward-connect-to`, unifies named event selection and documents account filtering and recommended replacements for the thin flags (lines 112–149, 174–181). It also clarifies fixture dependencies and local Connect routing while retaining the 30-day resend limit (November 7 lines 354–358, 395–407, December 29 lines 374–378, 421–435, 461–462).

Evidence — [[raw/stripe-cli-webhooks-2026-12-29|Webhook commands, December 29]] · `logs tail` lines 9–17, `listen` lines 108–181 and 198–208, `trigger` lines 216–230 and 360–399, `events resend` lines 419–475.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-cli-webhooks-2026-12-29|December 29, 2026 · Webhook commands]]

- [[raw/stripe-cli-webhooks-2026-11-07|Stripe CLI webhook commands, 2026-11-07]]
