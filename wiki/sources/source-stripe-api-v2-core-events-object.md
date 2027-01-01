---
title: "November 2026 Stripe API v2 Event Object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/events/object"
raw_files:
  - "stripe-changelog-clover-2025-11-17-thin-events-changes-2026-11-07.md"
  - "stripe-api-v2-core-events-object-2026-11-07.md"
tags: [stripe, events, api-v2]
---

## Event envelope and references

The Event object has `object=v2.core.event`, a unique `id`, a `type`, creation timestamp and `livemode`. Nullable `changes` contains before and after changes for the primary related object. Nullable `context` is the authentication context needed to fetch an event or its related object. Nullable `data` holds additional event data, and nullable top-level `reason` describes the reason for the event. Nullable `related_object` references a relevant API resource. When a thin event has a corresponding snapshot event, nullable `snapshot_event` carries that snapshot Event ID (raw lines 48–81).

- [[source-stripe-api-v2-core-events-event-types#September 2026 Endive thin events for v1 resources]] — The September Endive general availability note lists newly available v1 thin event types. The envelope and follow-up reference fields above describe the separate Event object.

- [[source-stripe-api-v2-core-events-ping#Send a destination ping]] — Destination ping example with a separate Event envelope and related Event Destination.

### November 2025 preview thin event envelope changes

The November 17, 2025 preview adds `changes` to the `V2.Core.Event` object. Its optional `before` and `after` fields give previous and new values for modified fields of the related object. They are sparse field changes. The release lists support for these exact event types. (November changelog lines 9–28.)

- `v2.core.account.closed`, `v2.core.account.created`, and `v2.core.account.updated`.
- `v2.core.account[configuration.customer].capability_status_updated`, `v2.core.account[configuration.merchant].capability_status_updated`, `v2.core.account[configuration.recipient].capability_status_updated`, and `v2.core.account[configuration.storer].capability_status_updated`.
- `v2.core.account[defaults].updated`.
- `v2.money_management.outbound_payment.updated`, `v2.money_management.outbound_transfer.updated`, and `v2.money_management.payout_method.updated`.

REST and SDK change tables place the addition on the Event object. The direct REST upgrade uses `Stripe-Version: 2025-11-17.preview` and separately addresses webhook endpoint versioning. The note gives no complete payload fixture, absent-value or array encoding, delivery-order rule, or mapping to snapshot events. See [[stripe-thin-events#Payload and retrieval|thin event payload and retrieval]], [[source-stripe-api-v2-core-events-event-types#Trigger and family locators|event trigger locators]] and [[source-stripe-api-changelog#Named release families and preview companions|preview release navigation]]. (Lines 40–99.)

## Billing Meter example

The non-live fixture has a `v2.core.event` envelope with `type=v1.billing.meter.error_report_triggered` and a related Billing Meter URL under `/v1/billing/meters/`. Its `data.reason` contains validation error details and its top-level `reason` and `context` are null. The fixture illustrates the Event object (raw lines 9–46). See [[source-stripe-api-v2-core-events#Thin events and follow-up fetches|Core Events thin payload and follow-up fetches]] for the notification and retrieval workflow.

## Related Pages

- [[stripe|Stripe]]
- [[stripe-thin-events#Payload and retrieval]]
- [[source-stripe-api-v2-core-events]]
- [[source-stripe-api-v2-overview#Events, testing, and logs]]
- [[source-stripe-api-events-object]] for the v1 snapshot Event object.

- [[source-stripe-api-v2-core-events-ping]] — Test an Event Destination through the separately documented Ping API and its example mismatch.

## Raw Sources

- [[raw/stripe-changelog-clover-2025-11-17-thin-events-changes-2026-11-07|November 17, 2025 preview thin event envelope changes changelog]]
- [[raw/stripe-api-v2-core-events-object-2026-11-07|Event object API reference]]
