---
title: "Stripe API: Reactivate a Billing Meter"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter/reactivate"
raw_files:
  - "stripe-api-billing-meter-reactivate-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, reactivation]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `POST /v1/billing/meters/{id}/reactivate`. It requires the meter's string ID and returns a Billing Meter. Reactivation lets the meter accept events again and makes it possible to attach the meter to a price (raw lines 5–14 and 46–53). See [[stripe-usage-based-billing#Core Objects|Billing Meters]].

## Example and related lifecycle references

The secret-key cURL example uses API version `2026-10-28.endive` and illustrates a test-mode meter with `status: active` and `status_transitions.deactivated_at: null` (raw lines 9–15 and 33–39). For state definitions see the [[source-stripe-usage-based-billing-meters-configure#Billing Meter object and status|Billing Meter object reference]]. The [[source-stripe-api-billing-meter-deactivate#Response example discrepancy|separate Deactivate API reference]] records its own response example discrepancy.

## Raw Sources

- [[raw/stripe-api-billing-meter-reactivate-2026-11-07|Reactivate a Billing Meter API, 2026-11-07]]
