---
title: "Stripe — The Billing Alert Notification object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/alert/notifications/object"
raw_files:
  - "stripe-api-billing-alert-notifications-object-2026-11-07.md"
tags: [stripe, billing, usage-based, billing-alerts, alert-notifications, webhooks]
---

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

- [[raw/stripe-api-billing-alert-notifications-object-2026-11-07|Billing Alert Notification object reference, captured 2026-11-07]]
