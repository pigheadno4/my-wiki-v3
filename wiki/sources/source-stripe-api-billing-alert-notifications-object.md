---
title: "Stripe — The Billing Alert Notification object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/alert/notifications/object"
raw_files:
  - "stripe-api-billing-alert-notifications-object-2026-12-29.md"
  - "stripe-api-billing-alert-notifications-object-2026-11-07.md"
tags: [stripe, billing, usage-based, billing-alerts, alert-notifications, webhooks]
---

## December 29, 2026 · The Billing Alert Notification object

Stripe’s `billing.alert_notification` records a notification sent when an alert crosses a threshold or recovers below it. The December example shows `billing_group` in place of `cadence`, while both remain documented nullable attributes.

- `alert` identifies the generating alert and `notification_event` identifies the delivered event. Events API retrieval is time-limited, so Stripe recommends capturing the full event payload at webhook delivery for long-term audits.
- The `alert_type` enum lists only `usage_threshold`. Descriptions of spend and credit balance fields do not establish availability for those alert types.

The November 7, 2026 example showed `cadence` as null (line 18). The December 29, 2026 example shows `billing_group` as null instead (line 18). Both captures retain the same grouping conditions for both fields (lines 62–66). The example edit documents no field removal or migration.

Evidence — [[raw/stripe-api-billing-alert-notifications-object-2026-12-29|The Billing Alert Notification object, December 29]] · December 29, 2026 lines 9–28 for the example and Attributes lines 38–45, 53–66 and 80–84 for actions, alert identity, grouping and event retention.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 object reference documents `billing.alert_notification` as a record of a notification sent for a billing alert. `alert` identifies the Billing Alert definition that generated it. `notification_event` identifies the separate delivered event. `customer` and `notified_at` identify the customer and time sent. The event can be retrieved through the Events API for a limited time. Stripe advises capturing the full event payload at webhook delivery time for long-term audit use (raw lines 30–54 and 71–84).

## Action, value, and alert-type scope

The notification `action` can be `triggered` when the threshold is crossed or `recovered` when the alert drops back below the threshold and sends a recovery notification. These are action enum values. See the usage-alert setup guide for usage-specific webhook behavior (raw lines 38–45).

For usage thresholds, `meter` and aggregation-period timestamps are usage-only fields, and `value` represents the meter event count. The object represents `value` as a string and mentions decimal strings for custom pricing unit alerts. The field descriptions also mention spend- or credit-balance-specific fields and amounts in the smallest currency unit. The captured `alert_type` enum lists only `usage_threshold`. Those broader descriptions leave availability and action support for particular alert types unresolved (raw lines 47–69 and 77–90).

The illustrative notification at raw lines 9–28 includes separate notification, alert and event IDs and shows `livemode: false`. The reference documents false for sandbox objects and for legacy test-mode objects where that mode is available (raw lines 74–75).

## Related Pages

- [[stripe]]
- [[stripe-usage-based-billing]]
- [[source-stripe-usage-based-billing-alerts-setup]] — alert setup and the documented trigger webhook

## Related raw API references

- [[raw/stripe-api-billing-alert-object-2026-11-07|Billing Alert definition object]]
- [[raw/stripe-api-billing-alert-notifications-list-2026-11-07|List Billing Alert Notifications]]

## Raw Sources

- [[raw/stripe-api-billing-alert-notifications-object-2026-12-29|December 29, 2026 · The Billing Alert Notification object]]

- [[raw/stripe-api-billing-alert-notifications-object-2026-11-07|Billing Alert Notification object reference, captured 2026-11-07]]
