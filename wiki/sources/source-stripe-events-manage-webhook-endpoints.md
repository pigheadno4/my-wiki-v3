---
title: "Stripe — Manage webhook endpoints"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/events/manage-webhook-endpoints"
raw_files:
  - "stripe-events-manage-webhook-endpoints-2026-12-29.md"
  - "stripe-events-manage-webhook-endpoints-2026-11-07.md"
tags: [stripe, webhooks, events, signature-verification, delivery]
---

## December 29, 2026 · Manage webhook endpoints

Recover missed webhook deliveries with `v1` List Events and verify incoming retries before checking for duplicates. The December guide also explains unsigned signature diagnostics, destination permissions and a signing-secret rotation window of up to 7 days.

- Use `ending_before` with the last successfully delivered event immediately before the outage, subscribed `types` and `delivery_success=false`. Auto-pagination returns events chronologically within the 30-day retention window. Manual processing leaves automatic retries active for up to three days. After verification, skip completed events and return `200` (lines 25–37, 69–101).
- Verify the unmodified UTF-8 body with `Stripe-Signature` and the matching endpoint secret. Optional `secret`, `destination` and `payload` metadata are unsigned. Accept unknown entries and variable order and count. Use IP allowlisting alongside signature verification (lines 143–178, 239–241, 562–569).
- `webhook_read` only lists or retrieves destination configurations. `webhook_write` can subscribe destinations to any account event and read notification payloads and `Event` objects, including snapshots, without access to the triggering resource. Prefer Dashboard configuration. If programmatic management is necessary, isolate `webhook_write` on a dedicated restricted key and protect it as an administrative credential (lines 499–505).

On 2026-11-07, `delivery_success=false` described failed delivery to at least one endpoint, the Ruby retry example parsed JSON without verifying the signature, and secret expiration could be delayed up to 24 hours (lines 35, 101–125, 548). On 2026-12-29, the filter explicitly covers pending deliveries or exhausted attempts at any endpoint, the retry example verifies before deduplication, and the maximum delay is 7 days (lines 35, 101–125, 560). Both retain immediate expiration and one signature per active secret. December adds unsigned metadata warnings and destination permission guidance (lines 161–165, 239, 499–505). It removes November’s introductory public-preview label for thin-event handlers but retains the SDK minimums and the EventBridge exclusion on the public preview release channel (November lines 312–332, 416, December lines 318–336, 420).

Evidence — [[raw/stripe-events-manage-webhook-endpoints-2026-12-29|Manage webhook endpoints, December 29]] · Lines 25–139 for backlog recovery and retries, 141–241 for signature checks, 243–264 for delivery diagnostics, 266–316 for public-preview generation failures, 318–336 and 351–420 for thin-event handlers, 499–505 for permissions and 553–560 for rotation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 managing Stripe webhook endpoints

The November 7 [[stripe]] guide covers delivery outages, signature failures, Workbench diagnostics and public-preview thin-event operations.

### Recover deliveries after an outage

Stripe automatically retries undelivered webhook events for up to three days. The guide backfills events from the past 30 days with [[source-stripe-api-events-list#Filters and pagination|v1 List Events]], using `ending_before` set to the last event successfully delivered just before the outage, `types` for the subscribed types, and `delivery_success=false` for failures to at least one endpoint. Auto-pagination with that cursor returns chronological order. Track in-progress and completed events to avoid duplicate work when manual processing overlaps retries. Manual processing leaves the retry schedule active. Skip an already-processed event and return 200 on subsequent delivery (raw lines 25–101).

### Verify signatures and debug attempts

Verify incoming webhooks before acting. Use the exact unmodified UTF-8 body, `Stripe-Signature` and the matching endpoint secret with snapshot `constructEvent()` or thin `parseEventNotification()`. Dashboard-managed and CLI-forwarded secrets are distinct. Framework body parsing can cause verification failures. The illustrative Ruby backlog endpoint parses JSON without verifying its signature. Apply the guide's separate verification and source IP protections (raw lines 105–147, 161–193, 225–235 and 550–557).

In Workbench's **Event deliveries**, inspect Delivered, Pending or Failed attempts and their HTTP status. Redirects fail delivery. Live endpoints require valid HTTPS, with TLS 1.2 or 1.3. The guide recommends deduplication, queues and a quick 2xx before complex work. Workbench secret rotation can expire the old secret immediately or leave both active for up to 24 hours, with a signature for each active secret (raw lines 237–258 and 495–557).

### Public-preview event-generation failures

When Stripe fails to generate the original Event, it is irrecoverable through destinations, Dashboard and List Events. Stripe emits `v2.core.health.event_generation_failure.resolved` in Workbench Events and Health and to subscribed webhooks. Use the alert impact to poll the affected resource's current state when your integration needs it. The November guide's fixture includes both `impact.related_object_id` and `impact.related_object`, and interprets absent impact context as the example's platform account. The separately dated November 2025 public-preview changelog describes replacing `related_object_id` with `related_object` when moving from private to public preview (guide raw lines 260–310 and changelog raw lines 9–25).

### Public-preview thin-event SDK handlers

The guide's SDK matrix sets minimum versions by language and release channel. The handler uses typed callbacks, a fallback and an optional pre-handle callback that can stop processing. SDK or callback errors surface through `.handle()`. Traditional webhooks supply the endpoint secret and signature header. The documented cloud handler takes the provider envelope and uses the verification-free constructor. EventBridge is excluded from the handler's public preview (raw lines 312–489).

## Related Pages

- [[stripe-webhook-endpoints#Overview|Webhook endpoint operations]]
- [[stripe-event-destinations#Testing and events|Destination testing and health events]]
- [[source-stripe-events-how-events-work#November 2026 how Stripe events work|Event payloads, retention and recovery]]
- [[source-stripe-events-set-up-events#November 2026 setting up Stripe event destinations|Set up event destinations]]
- [[source-stripe-api-v2-core-events-event-types#November 2025 preview event generation failure alert|November 2025 public-preview health alert changelog]]

## Raw Sources

- [[raw/stripe-events-manage-webhook-endpoints-2026-12-29|December 29, 2026 · Manage webhook endpoints]]

- [[raw/stripe-events-manage-webhook-endpoints-2026-11-07|November 2026 capture]]
