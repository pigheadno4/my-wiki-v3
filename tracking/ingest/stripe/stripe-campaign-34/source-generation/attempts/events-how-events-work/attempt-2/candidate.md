---
title: "Stripe — How events work"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/events/how-events-work"
raw_files:
  - "stripe-events-how-events-work-2026-11-07.md"
tags: [stripe, events, webhooks, event-destinations, thin-events]
---

## November 2026 how Stripe events work

The November 7 [[stripe]] guide describes asynchronous event delivery with selection per destination. Choose thin or snapshot when creating a destination. Disabling stops sends, and re-enabling resumes them. The guide gives a maximum of 16 event destinations per live or sandbox account and up to three uniquely versioned snapshot destinations whose versions differ from the account default (raw lines 9–45).

### Payloads and versions

- Thin notifications are unversioned and contain event metadata and identifiers. Retrieve the complete Event for contextual `data` or previous values in `changes`, or fetch the latest resource separately. These API fetches follow normal API versioning (raw lines 47–94 and 123–190).
- Snapshots contain eventually consistent resource state and can include `previous_attributes`. Destination API versions are fixed at creation. For .NET, Java and Go, the destination version must match the SDK generation version for deserialization (raw lines 192–198 and 261–267).
- The delivery section describes the original Event structure using the account API version at event time. It separately discusses the specified version of a test destination, which can use default or latest. Later account upgrades and retrieving old Events with newer v1 requests do not rewrite the original Event objects (raw lines 333–335).

### Permissions, retention and recovery

Dashboard viewing requires Administrator or Developer. API retrieval uses a secret key or a restricted key with resource-specific Read access. Workbench retains event access for 13 months. The retention section says events younger than 15 days provide the full payload, attempt history and manual resend. At 16–30 days, only the full payload is available. Older events have truncated summaries. The manual-retry section separately says resend is available up to 15 days after creation, leaving exact day-15 behavior unclear (raw lines 273–285 and 318–320).

Changing `enabled_events` affects future delivery. Recover available historical full events from the past 30 days via the API. Query each producing account context using `Stripe-Account` for connected accounts or `Stripe-Context` for organization accounts or other account relationships. For snapshots, use [[source-stripe-api-events-list#Filters and pagination|v1 List Events]] with `type`. For thin events, use [[source-stripe-api-v2-core-events-list#List and filter events|v2 List Events]] with `types`, then [[source-stripe-api-v2-core-events-retrieve#Retrieve a recent Event by ID|v2 Retrieve Event]] for the complete Event. Fetch the related resource separately if you need its latest state. Stripe cannot manually resend to EventBridge, and AWS archives cannot recover events never delivered to the bus (raw lines 287–308).

### Retries, ordering and authenticity

Live retries use exponential backoff for up to three days, while sandbox retries happen three times over a few hours. If a destination is disabled or deleted at retry time, later attempts for that event stop. Re-enabling before retry can preserve the attempts. Stripe offers no delivery order guarantee. Track event IDs for duplicates instead of snapshot timestamps. The guide calls for signature verification and Stripe source IP allowlisting before acting on webhook events (raw lines 310–344).

## Related Pages

- [[stripe-event-destinations#Destinations and delivery|Event Destinations delivery]]
- [[stripe-thin-events#Payload and retrieval|Thin event payloads and retrieval]]
- [[source-stripe-event-destinations-eventbridge#November 2026 Stripe Amazon EventBridge destination|Amazon EventBridge]]
- [[source-stripe-event-destinations-eventgrid#November 2026 Stripe Azure Event Grid destination|Azure Event Grid]]
- [[source-stripe-api-v2-core-event-destinations|Core Event Destinations API]]

## Raw Sources

- [[raw/stripe-events-how-events-work-2026-11-07|November 2026 capture]]
