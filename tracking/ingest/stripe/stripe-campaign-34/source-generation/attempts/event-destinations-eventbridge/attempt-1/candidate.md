---
title: "Stripe — Send events to Amazon EventBridge"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/event-destinations/eventbridge"
raw_files:
  - "stripe-event-destinations-eventbridge-2026-11-07.md"
tags: [stripe, events, eventbridge, workbench, connect]
---

## November 2026 Stripe Amazon EventBridge destination

The November 7 [[stripe]] guide creates an EventBridge destination in Workbench or through the Event Destinations API. Enable Workbench for the Dashboard flow. Select the event source and types, then provide the AWS account ID and region. The API example creates a thin usage-billing destination at `2026-10-28.preview`. The guide uses `@accounts` for a platform's connected accounts, `@organization_members` for an organization's member accounts, and `@organization_members/@accounts` for connected accounts across its member platforms (raw lines 9–87).

### Associate the AWS source and configure rules

Associate the partner source with an AWS event bus within seven days of destination creation. If the pending source expires, AWS deletes it, Stripe disables the destination and a new destination is required. An active destination still needs the AWS association for delivery. A destination can be disabled manually or after AWS misconfiguration. After association, set up rules and targets. A rule cannot deliver event types that the Stripe destination did not enable (raw lines 89–139 and 213–218).

### Delivery, replay and payloads

- Live delivery retries use exponential backoff for up to three days. Sandbox retries occur three times over a few hours. If disabled or deleted when Stripe retries, future retries for the event stop. Re-enabling before the attempt can preserve them. Stripe offers no manual EventBridge resend (raw lines 178–188).
- An AWS archive can replay events it received after creation. It cannot recover events Stripe never delivered. A rule dead-letter queue does not catch errors inside an asynchronously invoked target. Event arrival order is not guaranteed. Use Stripe event IDs to identify duplicates because distinct snapshot events can share the same `created` second (raw lines 190–207).
- The AWS envelope wraps the Stripe event in `detail`. Thin notifications have references for fetching the full event or resource. A resource fetch obtains current state. The guide illustrates snapshot and thin triggers, plus a dated `customer.created` payload (raw lines 141–176 and 220–287).

### API version and response-dependent events

The guide attributes the original Event structure to the account API version when the event occurs, independently of per-request overrides. Later upgrades or retrieval with a newer API version do not rewrite existing Events. Separately, the same guide says a test destination can use the account default or latest API version and that the outbound Event is structured for the destination's specified version (raw lines 209–211).

EventBridge cannot subscribe to `issuing_authorization.request` for real-time decisions. A Checkout completion notification delivered to EventBridge cannot influence Checkout redirects. The guide uses the literal spelling `checkout_sessions.completed` in this paragraph. Use the separate Checkout reference below for its event-name guidance (raw lines 289–296).

## Related Pages

- [[stripe-event-destinations#Destinations and delivery|Event Destinations delivery]]
- [[source-stripe-api-v2-core-event-destinations-create#Choose transport, payload, and event scope|Core Event Destination Create]]
- [[source-stripe-api-checkout-sessions-object#Session status and payment status|Checkout Session event-name guidance]]
- [[source-stripe-api-webhook-endpoints-create|Webhook Endpoint Create]]

## Raw Sources

- [[raw/stripe-event-destinations-eventbridge-2026-11-07|November 2026 capture]]
