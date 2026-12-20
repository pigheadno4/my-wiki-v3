---
title: "Stripe: Create and Configure a Meter"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-02
original_format: webpage
raw_files:
  - "stripe-changelog-basil-2025-03-31-meters-last-agg-formula-2026-11-07.md"
  - "stripe-api-billing-meter-event-adjustment-object-2026-11-07.md"
  - "stripe-api-billing-meter-object-2026-11-07.md"
  - "stripe-usage-based-billing-meters-configure-2025.md"
tags: [stripe, billing, usage-based, meters, ingestion]
---

## Summary

Deep-dive on meter creation and configuration for usage-based billing. Covers Dashboard and API creation paths, all configuration attributes, ingestion modes (Raw vs Pre-aggregated), and how to fix incorrect usage data via Meter Event Adjustments.

## Key Details

**Meter configuration attributes:**

| Attribute | Description |
| --- | --- |
| Event name | Unique per meter; must match `event_name` in meter events |
| Event ingestion | Raw (default) or Pre-aggregated |
| Aggregation formula | sum, count, last |
| Payload key overrides | `value_settings.event_payload_key` (default: `value`), `customer_mapping.event_payload_key` (default: `stripe_customer_id`) |

**Ingestion modes:**

- **Raw** (default): every event is standalone; multiple events for the same timestamp all count toward aggregation.
- **Pre-aggregated**: if multiple events arrive within the same hourly or daily window, only the most recently received event is kept. UTC boundaries dictate hour/day intervals.

**Immutability**: after meter creation, only `display_name` can be changed. All other configuration is locked.

**Meter Event Adjustment** — cancel incorrectly recorded events:

- [[raw/stripe-api-v2-billing-meter-event-adjustments-create-2026-11-07]] — Separate v2 Create Meter Event Adjustment endpoint.

- Must specify the `identifier` of the event to cancel
- Only events sent within the last 24 hours can be cancelled
- Cancellations do not update finalized invoices
- Negative quantities are also valid for correcting usage (if aggregate goes negative, Stripe reports 0)

API: `stripe.billing.meterEventAdjustments.create({ type: 'cancel', event_name, cancel: { identifier } })`

### March 2025 Basil last meter aggregation

The March 31 release pins `Stripe-Version: 2025-03-31.basil` and adds `last` alongside `sum` and `count`. The release describes `last` as using the value from the final Meter Event received for a customer in the billing period as the aggregate. Existing meters keep their configured formulas. To use `last`, the change note directs users to create a new Billing Meter (changelog raw lines 9–15, 65–72).

The REST table adds `last` to the `default_aggregation.formula` enum on Billing Meter Create and the returned Billing Meter object. SDK bindings have separate mappings (changelog raw lines 19–61). The capture leaves tie-breaking, late events and empty-period results unspecified. See [[#Billing Meter object and status]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Meter Event Adjustment object

The November 7, 2026 [[stripe]] [API object reference](https://docs.stripe.com/api/billing/meter-event-adjustment/object) describes `cancel` for a single meter event by identifier. Time-period cancellation is unsupported in this capture. An adjustment with `status: pending` is still processing. `status: complete` means the adjustment has been processed (raw lines 38–51). The example shows a test-mode `cancel` adjustment in `pending` status (raw lines 9–20). See [[stripe-usage-based-billing#Core Objects|Usage-Based Billing]] for the adjustment flow.

- [[raw/stripe-api-v2-billing-meter-event-adjustments-object-2026-11-07]] — Exact v2 Meter Event Adjustment object. The source section describes the separately captured v1 object.

## Billing Meter object and status

The November 7, 2026 [[stripe]] [API object reference](https://docs.stripe.com/api/billing/meter/object) documents `billing.meter`. It describes `customer_mapping` for mapping an event to a customer, `value_settings` for calculating an event value and `default_aggregation` for aggregating events. Its nullable `event_time_window` identifies any pre-aggregation window, with `day` and `hour` options (raw lines 41–66 and 86–87).

The object reference lists `active` and `inactive` statuses. An inactive meter accepts no more events and cannot be attached to a price. `status_transitions` records when status changed (raw lines 71–81). The object example shows an active test-mode meter with no recorded deactivation timestamp (raw lines 9–34). See [[stripe-usage-based-billing#Core Objects|Billing Meters]] and the [[source-stripe-api-billing-meter-deactivate#Response example discrepancy|Deactivate API reference]] for operation-specific context.

- [[source-stripe-usage-based-billing-meters-configure#March 2025 Basil last meter aggregation]] — 2025-03-31.basil reference. Billing Meter last formula and separate existing meter boundary.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-meters-last-agg-formula-2026-11-07|March 31, 2025 Basil Billing Meter last aggregation changelog]]
- [[raw/stripe-api-billing-meter-event-adjustment-object-2026-11-07|Meter Event Adjustment object, 2026-11-07]]
- [[raw/stripe-api-billing-meter-object-2026-11-07|Billing Meter object, 2026-11-07]]
- [[stripe-usage-based-billing-meters-configure-2025]] — verbatim webpage content (93 lines)
