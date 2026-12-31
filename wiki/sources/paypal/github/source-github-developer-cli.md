---
title: "GitHub: PayPal Developer CLI"
type: source
date_ingested: 2026-12-31
original_format: github-repo
raw_files:
  - "github/paypal/developer-cli/snapshots/2026-12-31-2124108/manifest.json"
tags: [paypal, github, developer-tools, cli, javascript-sdk, checkout, vault, webhooks, sandbox]
---

## Overview

[paypal/developer-cli at `2124108`](https://github.com/paypal/developer-cli/tree/21241082aabfa04be6ff3943d4252b8231649141) documents the `paypal` command for setting up a v6 Web SDK sample, connecting a sandbox project, testing webhooks and installing coding-agent skills. Its [README](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md#L10) says the CLI is not yet publicly available. The repository does publish an Express webhook listener, a browser inbox and sample event payloads that can be studied or reused independently.

## Key takeaways

- **Do not treat this repository as the CLI installer.** The [private package](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/package.json) is for testing the assets. This commit contains no CLI executable or implementation of the command dispatcher. It has no release tag.
- **The scaffold is pinned.** Its sample revision differs from the one in [[source-github-v6-web-sdk-sample-integration]]. The nine candidate features include checkout with vaulting, not a standalone save-only or returning-buyer editor.
- **Webhook delivery is not proof of payment.** The handler verifies and acknowledges events. It does not capture orders, persist tokens, fulfill purchases or maintain a durable event ledger.

## Details

### What `paypal init` can select

The [selection rule](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md#L119) is the intersection of the [curated IDs](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/init-features.json) and what the sample supplies. The documented listing command is `paypal init --list --sample v6-web-sdk`. It was not run. Even a listed method can depend on merchant configuration, currency and sandbox test data.

| Candidate | Meaning at this commit |
| --- | --- |
| `paypal-payments` | PayPal checkout |
| `paypal-payments-one-time-payment-with-vault` | Save during a one-time PayPal purchase. This is not the separate setup-token flow for saving without paying. |
| `card-fields-one-time-payment` | One-time card payment |
| Six `local-payment-methods-*` IDs | Bancontact, EPS, Multibanco, P24, SEPA and Trustly |

[Source pins](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/scaffold-sources-pin.json) separate the v6 sample (`92f7a09fc6975b2f40a113bd20bc1246bf348461`) from the assets (`642756ce92acb56b802a77ac7c153c22a3ebf3e7`). The revocation list is empty. The [copy instructions](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/README.md#L71) describe a bundled fallback if the published pin cannot be read. A change on a default branch alone does not update a scaffold.

- [Sample comparison](https://github.com/paypal-examples/v6-web-sdk-sample-integration/compare/92f7a09fc6975b2f40a113bd20bc1246bf348461...54e132ef8d48cb7124e953e2a216b150e5fb0b04): the wiki's `54e132e` is two commits beyond the pin, through `a8cdccf` and `54e132e`. Do not assume the CLI delivers the same dependency versions, server code or guides. The sample has its own [[changelog-github-v6-web-sdk-sample-integration|history]]. This comparison checked Git metadata, not a generated project.
- [Asset comparison](https://github.com/paypal/developer-cli/compare/642756ce92acb56b802a77ac7c153c22a3ebf3e7...21241082aabfa04be6ff3943d4252b8231649141): only the pin file differs. Git tree IDs match for both `assets/` and `event-templates/` between the asset pin and this baseline. That verifies the files, not which fallback a given CLI uses.

### Webhook listener without the CLI

1. The [integration guide](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/README.md#L17) places the server files under `server/webhooks/` and the client files under `client/shared/`. The verifier takes headers and a raw buffer on Node.js 20.15+. The supplied router uses Express 5.
2. Mount [`createWebhookRouter()`](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouter.ts#L47) **before** `express.json()` or other body parsers. The default POST route is `/paypal-api/webhooks/events`. It falls through if neither a webhook ID nor development mode is configured. Set `PAYPAL_WEBHOOK_ID` for the intended subscription.
3. The [verifier](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/verifyPayPalWebhook.ts#L18) checks the subscription first. It uses the [original bytes and transmission headers](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/paypalSignature.ts#L50) and a PayPal certificate to verify locally. The [certificate loader](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/paypalCerts.ts#L34) restricts HTTPS hosts and certificate paths, rejects redirects, caches certificates and shares concurrent requests. Local verification can still require a certificate download.
4. The [handler](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouteHandler.ts#L60) requires string `id` and `event_type` fields after verification. It acknowledges valid events, including duplicates, with HTTP 200. It logs each recent ID once, tracking at most 10,000 in process memory. This state is neither shared between instances nor preserved on restart. For production, [persist processed IDs and check the order or capture with PayPal](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/README.md#L62) before fulfillment.

| [Event classification](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/types.ts) | How the listener treats it |
| --- | --- |
| `paypal_sandbox_signed` / `paypal_live_signed` | Verified for the configured webhook ID. Certificate host determines the label. A valid live event is acknowledged and logged but never displayed in the development inbox. |
| `paypal_simulator_signed` | Development only. Uses the Simulator's fixed webhook ID, not a merchant subscription. |
| `local_mock` | Development only. Checks the CLI marker and a signature made with the development secret. A local test is not a PayPal delivery. |

The [development gate](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/environment.ts#L16) requires `PAYPAL_DEV=1`, `PAYPAL_ENVIRONMENT=sandbox` and a non-production `NODE_ENV`. The [CLI path](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/devWebhookVerification.ts) also needs `PAYPAL_DEV_WEBHOOK_SECRET`. Keep development mode off deployed hosts. To test a subscription end to end, use a real sandbox transaction, not a Simulator or local payload.

**Troubleshooting this implementation.** [Limits](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/constants.ts#L23) include 120 requests per connecting IP per minute, a 1 MB body, a five-minute transmission-time window and ten uncached certificate fetches per minute. A proxy can share one IP budget across requests. The [router](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouter.ts#L58) returns 429 for rate limits, 415 for non-JSON and 413 for oversized bodies. The [handler](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouteHandler.ts#L20) returns 401 for failed verification, 400 for a verified but invalid event and 500 when it detects an already-parsed body. These are sample choices, not universal PayPal HTTP requirements.

> [!warning] Contradiction - AI Toolkit Doctor and the CLI listener
> [[source-github-ai-toolkit|Doctor at 89ac03f]] flags a missing REST verification call and suggests HTTP 200 even on failed signatures. Its own webhook reference says 4xx. This listener verifies locally and returns 401 on verification failure. Absence of the postback call does not mean verification was skipped. Do not process an unverified event.

### What the local inbox shows

The [page handler](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookAssistant.ts) can inject the component into served HTML. The [GET and DELETE routes](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouter.ts#L71) exist in development mode with loopback host and browser-origin checks. The [browser component](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/client/webhook-assistant.js#L227) polls every two seconds. Existing entries are visible but the first poll does not count them as new or show a toast. The [inbox](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/inboxEvents.ts#L9) keeps the latest 25 sandbox or test events in memory. Clearing through an ID and receipt time preserves newer events. A redelivery can reappear after clearing even while the log still remembers its ID.

### Reading the 30 event templates

Each JSON file wraps a sample under `payload`. The wrapper's rank and version inventory are not event fields. Inspect the nested event and resource separately. The examples cover orders, authorizations, captures, refunds, sales, subscriptions, vault, disputes, payouts, reporting, balances and compliance. They are not an exhaustive webhook catalog.

| Test | What to check |
| --- | --- |
| [Order approved](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/CHECKOUT.ORDER.APPROVED.json) vs. [order completed](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/CHECKOUT.ORDER.COMPLETED.json#L39) | Approval exposes a capture action. The completion example includes a completed capture. [Capture completed](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/PAYMENT.CAPTURE.COMPLETED.json#L30) links a capture to an order via `resource.supplementary_data.related_ids.order_id`; the [refund](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/PAYMENT.CAPTURE.REFUNDED.json#L12) resource is a refund, not the original capture. |
| [Saved order](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/CHECKOUT.ORDER.SAVED.json) vs. [created token](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/VAULT.PAYMENT-TOKEN.CREATED.json#L16) | `CHECKOUT.ORDER.SAVED` describes an order. In `VAULT.PAYMENT-TOKEN.CREATED`, `resource.id` identifies the token, `resource.customer.id` the customer and `resource.metadata.order_id` the example purchase. The funding source is PayPal, not Venmo. The [deleted token](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/VAULT.PAYMENT-TOKEN.DELETED.json#L16) resource has only `id` and `time_updated`. |
| [Order declined](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/CHECKOUT.ORDER.DECLINED.json#L59) vs. [capture declined](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/PAYMENT.CAPTURE.DECLINED.json) | The order example still says `CREATED`; the capture resource says `DECLINED`. The [inbox labels](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/constants.ts#L56) include `PAYMENT.CAPTURE.DENIED` rather than `DECLINED`. Unknown names [display verbatim](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/client/webhook-assistant-views.js). The label map is not a subscription filter. |
| [Subscription payment failed](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/BILLING.SUBSCRIPTION.PAYMENT.FAILED.json#L94) | The sample subscription remains `ACTIVE` and contains a failed-payment reason and retry date. A failed installment is not the same event as [cancellation](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/event-templates/BILLING.SUBSCRIPTION.CANCELLED.json). |

**Replay caveat:** the 30 stored payloads have only 24 distinct `payload.id` values. Approval and completion share one, as do saved and voided orders. Replaying them unchanged can suppress an inbox entry or a log line because deduplication uses the event ID. The repository does not establish whether the CLI rewrites those IDs before sending.

### Command and telemetry boundaries

The [command table](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md#L95) describes project connect/show/disconnect, local development, webhook registration, triggering, listening, event history and skill installation or update. Listening distinguishes observing from forwarding; triggering distinguishes local tests from PayPal simulation. Skill scope can be project or global. These are documented operations, not evidence of a particular installed skill revision or CLI release.

The [telemetry notice](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md#L17) describes usage reporting as on by default. The first-run prompt concerns the agreements. Before acceptance it describes limited anonymous events; afterward a device ID and, for some commands, project ID can persist. It lists a registrable webhook domain rather than a full URL and excludes credentials and payloads. `DO_NOT_TRACK=1` disables usage telemetry, not required API traffic. The executable was not available here to verify this behavior.

## Related

- Company: [[paypal]]
- Concepts: [[paypal-developer-cli]], [[paypal-checkout]], [[paypal-vault]], [[paypal-ai-toolkit]], [[ai-developer-tools]]
- Separate evidence: [[changelog-github-developer-cli]], [[source-github-v6-web-sdk-sample-integration]], [[source-github-ai-toolkit]], [[source-github-ruleshub]]

## Raw Sources

- [Snapshot manifest](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/manifest.json) for all 51 retained files, [review packet](../../../../tracking/github/repos/paypal/developer-cli/ingest-packets/github-daee4ad4367b57c6ab53/packet.md) and [packet inventory](../../../../tracking/github/repos/paypal/developer-cli/ingest-packets/github-daee4ad4367b57c6ab53/packet.json).
- [Repository README](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/README.md), [license](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/LICENSE), [package metadata](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/package.json), [compiler options](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/tsconfig.json), [feature IDs](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/init-features.json) and [source pins](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/scaffold-sources-pin.json).
- [Webhook guide](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/README.md), [router](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouter.ts), [listener](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/webhookRouteHandler.ts), [verification](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/server/verifyPayPalWebhook.ts), [client](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/client/webhook-assistant.js), [view helpers](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/client/webhook-assistant-views.js) and [stylesheet](../../../../raw/github/paypal/developer-cli/snapshots/2026-12-31-2124108/files/assets/webhooks/client/webhook-assistant.css). The template links above point to example data, not merchant transactions.
