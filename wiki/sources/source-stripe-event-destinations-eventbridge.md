---
title: "Stripe — Send events to Amazon EventBridge"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/event-destinations/eventbridge"
raw_files:
  - "stripe-event-destinations-eventbridge-2026-12-29.md"
  - "stripe-event-destinations-eventbridge-2026-11-07.md"
tags: [stripe, events, eventbridge, workbench, connect]
---

## December 29, 2026 · Send events to Amazon EventBridge

Route selected Stripe events to AWS targets through Amazon EventBridge. Enable Workbench, create a destination for the intended account scope and event types, then associate its partner source with an event bus in the configured AWS account and region within 7 days of destination creation and configure rules and targets.

- If the deadline passes, AWS deletes the pending source, Stripe disables the destination and you must create a new one. An **All events** rule only covers subscribed events delivered to the bus. Inspect its CloudWatch Logs target because account-level `PutEvents` graphs cannot establish Stripe delivery health. Missing logs alone can also reflect filtering, rule configuration or target delivery problems.
- Stripe allows no manual EventBridge resend. Create an archive before production processing to replay events it receives after creation. Use a webhook endpoint for real-time `issuing_authorization.request` decisions or to influence Checkout redirects. EventBridge cannot subscribe to the former or affect redirects through `checkout.session.completed`.

On 2026-11-07, Stripe recommended a CloudWatch Logs target per bus (lines 131–133). On 2026-12-29, it retained that advice and explained how to check rule matches and why neither `PutEvents` graphs nor missing logs alone establish delivery health (lines 131–135). The thin billing example changed from `2026-10-28.preview` to `2026-12-16.preview` (both captures, lines 66–86). The Checkout spelling changed from `checkout_sessions.completed` to `checkout.session.completed`, with the same redirect limitation (November line 296, December line 300).

Evidence — [[raw/stripe-event-destinations-eventbridge-2026-12-29|Send events to Amazon EventBridge, December 29]] · 2026-12-29 lines 9–27, 35–68, 73–86, 89–107 and 123–141 cover setup and monitoring. Lines 145–180, 186–222, 224–242 and 293–300 cover testing, thin event hydration, retries, replay, ordering, versioning, status, payloads and response limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-event-destinations-eventbridge-2026-12-29|December 29, 2026 · Send events to Amazon EventBridge]]

- [[raw/stripe-event-destinations-eventbridge-2026-11-07|November 2026 capture]]
