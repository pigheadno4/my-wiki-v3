---
title: "Stripe — Set up events"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/events/set-up-events"
raw_files:
  - "stripe-events-set-up-events-2026-11-07.md"
tags: [stripe, events, webhooks, thin-events, workbench]
---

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

- [[raw/stripe-events-set-up-events-2026-11-07|November 2026 capture]]
