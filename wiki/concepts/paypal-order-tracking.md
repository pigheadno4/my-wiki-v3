---
title: "PayPal package tracking"
type: concept
category: technology
tags: [paypal, order-tracking]
---

## PayPal package tracking

Use the tracking guide for the API version in your integration. The Orders v2 instructions cover captured orders. The carrier and shipping status references here are for the Add Tracking API v1. See [[paypal-checkout]] for the order flow.

## Sources

- [[source-paypal-portal-api-orders-v2-track-orders-integrate]] - 2026-12-26 · Orders v2 package tracking for captured orders only, covering physical goods paid for with PayPal, one tracker per shipped package and payer notifications
- [[source-paypal-portal-api-orders-v2-track-orders-use]] - 2026-12-26 · Orders v2 guide to adding package tracking only to `COMPLETED` captures, updating trackers and canceling them permanently
- [[source-paypal-portal-api-tracking-track-orders-integrate]] - 2026-12-26 · Add Tracking API v1 for physical goods outside Orders v2, including seller protection eligibility and the 20-transaction add limit. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations
- [[source-paypal-portal-api-tracking-track-orders-use]] - 2026-12-26 · Add Tracking API v1 guide for managing transaction trackers, including partial batch failures and the five-update limit per tracker. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations
- [[source-paypal-portal-track-orders]] - 2026-12-26 · Package tracking for shipped physical goods paid for with PayPal after payment capture. Use Orders v2 for all new integrations and deprecated Add Tracking API v1 only for existing integrations that don’t use Orders v2
- [[source-paypal-portal-track-orders-carriers]] - 2026-12-26 · Add Tracking API v1 carrier reference for choosing country-specific or global values and handling unlisted carriers with `OTHER` and `carrier_name_other`, with a separate reference for Orders v2
- [[source-paypal-portal-track-orders-shipping-status]] - 2026-12-26 · Add Tracking API v1 shipping statuses and when to set them. Adding tracking through `/v1/shipping/trackers-batch` is deprecated. Use Orders v2 for new integrations, without shipping statuses when adding tracking
