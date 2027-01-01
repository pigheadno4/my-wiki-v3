---
title: "Stripe — Set up events"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/events/set-up-events"
raw_files:
  - "stripe-events-set-up-events-2026-12-29.md"
  - "stripe-events-set-up-events-2026-11-07.md"
tags: [stripe, events, webhooks, thin-events, workbench]
---

## December 29, 2026 · Set up events

Configure a server-side webhook endpoint to receive, verify and process selected Stripe event types. Stripe recommends unversioned thin events for new integrations using supported API v1 or v2 resources.

- For thin events, `parseEventNotification()` verifies the signature automatically. Use `fetchRelatedObject()` for current resource state or `fetchEvent()` for additional event data. Choose snapshots only when an integration requires the complete `Event` payload or previous values without another call. Align the snapshot endpoint API version with the SDK, verify with `constructEvent()` and fetch current state before critical action.
- Use the CLI listening secret locally and the Workbench destination secret for a Dashboard-managed endpoint. Restrict incoming webhook requests to Stripe IP addresses. For production API fetches, create a least-privilege live restricted key. Store the API key and endpoint secret in your server platform’s secrets vault. Use environment variables if the platform offers no vault.

> [!warning] Contradiction
> The local test instructions predict `PaymentIntent was successful!`, but the December Ruby `/webhook` example leaves that handler as a TODO. The separate verification example prints the message at `/my/webhook/url` (lines 98–129, 187 and 214–239).

On 2026-11-07 the Node thin example initialized `stripe` but called `client`, the main snapshot example used Node/Express, and the CLI walkthrough used npm and a generic listener (lines 42–54, 81–125, 129–147 and 159–183). On 2026-12-29 the thin example calls `stripe`, the main snapshot example uses Ruby/Sinatra, and the walkthrough shows a macOS/Linux install script and separate `--all-thin` and `--all-snapshot` listeners (lines 42–54, 81–131, 135–152 and 163–187). Format selection, signature verification and production configuration remain the same (November lines 15–34, 77–79, 185–193 and 252–266, December lines 15–34, 77–79, 189–197 and 256–270).

Evidence — [[raw/stripe-events-set-up-events-2026-12-29|Set up events, December 29]] · Lines 15–34, 42–54, 77–131, 135–159, 163–197, 214–239 and 252–270.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 setting up Stripe event destinations

The November 7 [[stripe]] guide recommends unversioned thin notifications for new integrations, including supported API v1 and v2 resources. It recommends snapshots for integrations that require the full Event in the delivered payload or need previous changed values without another call. Snapshot payloads are API-versioned, so align the destination and SDK versions. Fetch current resource state before critical action because the snapshot can be stale (raw lines 15–26 and 77–79).

### Receive and verify webhook events

Use a server endpoint that accepts POSTs. Verify thin notifications with `parseEventNotification()`. Use `fetchRelatedObject()` for current resource state and `fetchEvent()` for additional event data, such as changed fields. For snapshot events, verify with `constructEvent()`, using the raw request body, `Stripe-Signature` and endpoint secret. Both receiver examples verify the signature. The later optional walkthrough gives verification details and adds source-IP allowlisting. The Node thin sample initializes `stripe` but calls `client.parseEventNotification()` without defining `client` in the shown code (raw lines 28–125 and 185–250).

### Local testing and live setup

The local example logs in with the Stripe CLI, forwards to a local endpoint and triggers a mock meter event for thin delivery or `payment_intent.succeeded` for a snapshot. Use the CLI listening secret locally and the Workbench destination secret for a Dashboard-managed endpoint. The sample transcript illustrates the test flow (raw lines 129–193).

For live setup, create a webhook destination in Workbench with the specific event types, endpoint URL and the API version for snapshots. Use its signing secret. Use an appropriate live server-side restricted key for the handler's API fetches. A publishable key cannot authorize those fetches. Supply the credentials from a secrets vault or server environment variables (raw lines 252–268).

## Related Pages

- [[stripe-event-destinations#Destinations and delivery|Event Destinations delivery]]
- [[stripe-thin-events#Payload and retrieval|Thin event payloads and retrieval]]
- [[source-stripe-events-how-events-work#November 2026 how Stripe events work|How events work]]
- [[source-stripe-events-manage-webhook-endpoints#November 2026 managing Stripe webhook endpoints|Manage webhook endpoints]]

## Raw Sources

- [[raw/stripe-events-set-up-events-2026-12-29|December 29, 2026 · Set up events]]

- [[raw/stripe-events-set-up-events-2026-11-07|November 2026 capture]]
