---
title: "Stripe API: Climate Order Object"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order/object"
raw_files:
  - "stripe-api-climate-order-object-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, api]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `climate.order`. It records Frontier fees, carbon-removal subtotal and order total in the smallest currency unit, along with the quantity in `metric_tons` as a decimal string and the Climate Product. The nullable, publicly shareable `beneficiary` reference defaults to the Stripe account if unset (raw lines 43–56 and 82–107). See the [[source-stripe-api-climate-order|Climate Orders API overview]] for operation and event routes.

## Status and delivery

- `awaiting_funds` means a linked funding source is awaiting settlement. `confirmed` means confirmation and payment occurred. `delivered` and `canceled` describe separate outcomes. The capture ends at the `open` label without defining it (raw lines 112–127).
- Reporting fields include `delivered_at`, `delivery_details` and a nullable certificate URL for delivered orders. The reference says a past `expected_delivery_year` identifies a spot purchase delivered within 30 days of purchase. Delay and substitution have separate timestamps (raw lines 73–74, 85–95 and 109–110).
- `cancellation_reason` distinguishes automatic expiration of an unconfirmed order, product unavailability and cancellation by request (raw lines 58–71). See the [[source-stripe-api-climate-order-cancel|Cancel API]] for the separate cancellation and refund conditions.

The sample is a test-mode confirmed order with null `delivered_at` and certificate (raw lines 9–36). See raw lines 55–56 and 91–92 for the beneficiary and delivery detail query links.

- [[source-stripe-climate-orders-how-it-works#November 2026 Climate Orders lifecycle]] — Dated Climate Orders lifecycle, cancellation and delivery evidence.

## Raw Sources

- [[raw/stripe-api-climate-order-object-2026-11-07|Climate Order object reference, 2026-11-07]]
