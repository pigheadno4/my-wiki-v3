---
title: "Stripe API: Update a Checkout Session"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/checkout/sessions/update"
raw_files:
  - "stripe-api-checkout-sessions-update-2026-11-07.md"
tags: [stripe, checkout, checkout-sessions, payment-intents, api]
---

## Overview

The November 7, 2026 [[stripe]] reference documents `POST /v1/checkout/sessions/{id}` to update and return a Checkout Session. The Session ID is required. The secret-key cURL example uses API version `2026-10-28.endive` and illustrates a metadata change on an open, unpaid, hosted test Session (raw lines 5–18, 65–98, 103–106 and 137–139). See [[stripe-checkout]] for the broader Checkout workflow.

- [[raw/stripe-changelog-acacia-2024-09-30-checkout-update-method-2026-11-07]] — Acacia introduction of Checkout Session metadata updates.

## Line-item updates

Resend the entire `line_items` array. Keep an item by sending its ID and edit it by sending its ID with the changed fields. Add an item with `price` or `price_data` plus `quantity`. An omitted item ID removes the existing item. Place items in the desired order (raw lines 111–124).

## PaymentIntent update restrictions

The endpoint's `payment_intent_data` subset applies only to active `elements` Sessions in `payment` mode. Updating it when the PaymentIntent requires customer action or confirmation **abandons the current attempt** and resets the Intent to `requires_payment_method`. These parameters cannot be updated once the Intent is processing, requires capture, succeeds, or is canceled (raw lines 129–132).

## Other fields and workflows

`collected_information` can be set only on `embedded_page` or `elements` Sessions. See raw lines 108–109 and 126–135 for collected information, metadata clearing and shipping options. The linked query sections contain nested field details. See [[source-stripe-checkout-dynamic-line-items|Dynamic line items]] and [[source-stripe-checkout-dynamic-shipping|Dynamic shipping]] for the separately dated UI examples.

## Raw Sources

- [[raw/stripe-api-checkout-sessions-update-2026-11-07|Update a Checkout Session API, 2026-11-07]]
