---
title: "Stripe: Create and Configure a Meter"
type: source
date_ingested: 2026-05-05
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/subscriptions/usage-based/meters/configure"
raw_files:
  - "stripe-billing-subscriptions-usage-based-meters-configure-2026-12-29.md"
  - "stripe-billing-subscriptions-usage-based-meters-configure-2026-11-07.md"
  - "stripe-changelog-basil-2025-03-31-meters-last-agg-formula-2026-11-07.md"
  - "stripe-api-billing-meter-event-adjustment-object-2026-11-07.md"
  - "stripe-api-billing-meter-object-2026-11-07.md"
  - "stripe-usage-based-billing-meters-configure-2025.md"
tags: [stripe, billing, usage-based, meters, ingestion]
---

## December 29, 2026 · Create and configure a meter

A negative quantity doesn’t reduce a Count meter’s event count. Stripe directs users to cancel incorrect Count events and documents negative quantities as a correction option for Sum meters.

- Create and configure a meter in the Dashboard or through the API before recording customer usage. Only the display name can change afterward. Use the meter’s event name in `event_name` and reserve it for that meter.
- Raw ingestion is the default and includes every event, even at the same timestamp. Pre-aggregated ingestion keeps the most recently received event per hourly or daily window, with boundaries determined by the event timestamp in UTC.
- For incorrect events in the current billing period, create a Meter Event Adjustment with the event’s `identifier` within 24 hours of sending the event to Stripe. Cancellation neither updates a finalized invoice nor produces a corrected invoice. Stripe doesn’t support billing adjustments for canceled usage on a finalized invoice sent to a customer.
- For Sum, if negative quantities bring overall cycle usage below zero, Stripe reports zero usage on the invoice line item. The guide gives no negative-quantity correction rule for Last.

November 7, 2026 described negative quantities without specifying a formula and said negative overall cycle usage appears as zero on the invoice line item (line 70). December 29, 2026 scopes that guidance to Sum and explicitly directs Count users to cancel incorrect events because negative quantities don’t reduce the count (lines 60–62). Both captures retain the current-period context, event identifier, 24-hour cancellation limit and finalized-invoice restrictions (November 7 lines 66–68, December 29 lines 56–58). The edit clarifies the documented workflow without establishing a change in service behavior or a correction rule for Last using negative quantities.

Evidence — [[raw/stripe-billing-subscriptions-usage-based-meters-configure-2026-12-29|Create and configure a meter, December 29]] · December 29, 2026 lines 9–43 cover meter setup, lines 45–52 cover configuration attributes and lines 54–70 cover incorrect usage and the `/v1/billing/meter_event_adjustments` request example.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-billing-subscriptions-usage-based-meters-configure-2026-12-29|December 29, 2026 · Create and configure a meter]]

- [[raw/stripe-billing-subscriptions-usage-based-meters-configure-2026-11-07|Previous capture for comparison]]

- [[raw/stripe-changelog-basil-2025-03-31-meters-last-agg-formula-2026-11-07|March 31, 2025 Basil Billing Meter last aggregation changelog]]
- [[raw/stripe-api-billing-meter-event-adjustment-object-2026-11-07|Meter Event Adjustment object, 2026-11-07]]
- [[raw/stripe-api-billing-meter-object-2026-11-07|Billing Meter object, 2026-11-07]]
- [[stripe-usage-based-billing-meters-configure-2025]] — verbatim webpage content (93 lines)
