---
title: "Stripe API: Deactivate a Billing Meter"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/billing/meter/deactivate"
raw_files:
  - "stripe-api-billing-meter-deactivate-2026-11-07.md"
tags: [stripe, billing, usage-based, meters, deactivation]
---

## Overview

The November 7, 2026 [[stripe]] API reference documents `POST /v1/billing/meters/{id}/deactivate`. It requires the meter's string ID and returns a Billing Meter. The reference says a deactivated meter stops accepting new meter events and cannot be attached to a price (Deactivate raw lines 5–14 and 46–53). See [[stripe-usage-based-billing#Core Objects|Billing Meters]].

## Response example discrepancy

The secret-key cURL example uses API version `2026-10-28.endive`. Its test-mode response reports `status: active` alongside a populated `status_transitions.deactivated_at` (Deactivate raw lines 9–15 and 30–39). The separate Billing Meter object reference documents `active` and `inactive` and assigns the event and price restrictions to `inactive` (object raw lines 71–81). The discrepancy leaves the operation's returned status unresolved.

## Raw Sources

- [[raw/stripe-api-billing-meter-deactivate-2026-11-07|Deactivate a Billing Meter API, 2026-11-07]]
- [[raw/stripe-api-billing-meter-object-2026-11-07|Billing Meter object reference, 2026-11-07]]
