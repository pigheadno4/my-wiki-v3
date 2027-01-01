---
title: "Metronome Guide: Threshold Notifications"
type: source
date_ingested: 2026-09-08
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.metronome.com/guides/customers-billing/set-up-notifications/threshold-notifications"
raw_files:
  - "metronome/guides/customers-billing/set-up-notifications/threshold-notifications-2026-12-29.md"
  - "metronome/guides/customers-billing/set-up-notifications/threshold-notifications-2026-07-13.md"
tags: [metronome, alerts, notifications, usage-based-billing]
---

## December 29, 2026 · Threshold notifications

Metronome sends a webhook when a customer's remaining balance reaches or falls below the configured threshold. A top-up that raises the balance above the threshold automatically restores `ok` and lets the notification fire again on the next drop to the threshold.

- Choose credits, commits or both. For `POST /v1/alerts/create`, include `customer_id` to target one customer. Omitting it targets all customers. `threshold` uses the units of `credit_type_id`, including cents for USD. `evaluate_on_create` defaults to `true`, so a customer already at or below the threshold triggers the alert immediately.
- Standard credit and commit thresholds exclude individual seat-scoped credits. Seat balance alerts require a filter identifying the seat group for a seat-based subscription and can target one seat. Match spend thresholds to the invoice line items’ pricing unit. A currency threshold always evaluates to `ok` when the line items use a custom pricing unit.
- Enable **Threshold resolved** for types that send recovery webhooks. For any threshold type, check `customer_status` on demand with `POST /v1/customer-alerts/get` for one customer and alert. Avoid polling across all customers. Reserve `POST /v1/customer-alerts/reset` for exceptional cases because it clears that customer's notification state and forces reevaluation.

The 2026-07-13 guide covered combined balance amounts and general setup (lines 62–68, 202–231). The 2026-12-29 guide adds a combined percentage based on summed remaining balances and original amounts, explains single-customer targeting and documents automatic recovery after a top-up (lines 72–82, 240–389). December also aligns the credit webhook example with the catalog and revises several sample payload fields (2026-07-13 lines 117–182, 2026-12-29 lines 130–192). Both captures identify usage ingestion and metadata changes, including adding commitments or credits, as evaluation triggers and describe sending notifications within minutes of meeting the condition (2026-07-13 lines 233–244, 2026-12-29 lines 391–402).

Evidence — [[raw/metronome/guides/customers-billing/set-up-notifications/threshold-notifications-2026-12-29|Threshold notifications, December 29]] · 2026-12-29 lines 31–126 cover threshold calculations and filters, 128–209 show webhook examples, 211–238 cover setup and status checks, 240–302 cover one-customer targeting, 304–389 explain recovery and reset, and 391–402 give evaluation triggers and timing.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This guide compares Metronome threshold notifications for commit and credit balances, billing-period spend or usage, and invoice totals. It also routes readers to the notification-type catalog, webhook payload examples, UI and API setup, and evaluation triggers.

## Key takeaways

- Commit and credit notifications monitor remaining balances at customer or contract level. The guide explicitly excludes individual seat-scoped credits from those calculations; its separate seat-balance type uses `seat_filter` to scope a seat-based subscription and can optionally narrow to one seat.
- Spend thresholds evaluate usage-based spend before commit and credit drawdown, and exclude commit purchases. Billable-metric usage thresholds compare current-billing-period usage, while invoice thresholds evaluate each active invoice separately after credits, commits, and other adjustments, in the specified currency.
- Notifications can be configured in the UI or through `POST /v1/alerts/create`. The guide says usage ingestion and specified metadata changes trigger evaluation, and that notifications are sent to configured webhooks within minutes after the condition is met.

> [!warning] Action boundary
> The guide presents customer messages and upgrade workflows as possible uses of threshold signals. It documents webhook notification, not automatic spend enforcement, product upgrades, customer access changes, or other merchant action.

## Detail navigation

- `Threshold notification types` contains the alert-type identifiers, aggregation rules, custom-field and grouping filters, pricing-unit cautions, and the current-billing-period definition.
- `Webhook payload examples` shows example property placement for balance, spend, commit, usage, and invoice-total events; treat the shown values as examples, not guarantees for every alert type.
- `Creating and managing threshold notifications` gives the UI steps plus the `/v1/alerts/create` and `/v1/customer-alerts/get` routes, and cautions against scraping the status endpoint in place of webhook consumption.
- `Threshold notification evaluation triggers` names usage ingestion and customer metadata changes as evaluation triggers and gives the guide's source-scoped delivery timing statement.

## Related

- Company: [[metronome]]
- Concepts: [[metronome-alerts-and-notifications]]

## Raw Sources

- [[raw/metronome/guides/customers-billing/set-up-notifications/threshold-notifications-2026-12-29|December 29, 2026 · Threshold notifications]]

- [[raw/metronome/guides/customers-billing/set-up-notifications/threshold-notifications-2026-07-13|Threshold notifications (2026-07-13)]] — complete guide with category definitions, alert-type details, payload examples, setup routes, and evaluation triggers
