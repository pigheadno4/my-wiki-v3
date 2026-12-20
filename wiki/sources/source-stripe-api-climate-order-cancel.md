---
title: "Stripe API: Cancel a Climate Order"
type: source
date_ingested: 2026-11-30
original_format: webpage
canonical_url: "https://docs.stripe.com/api/climate/order/cancel"
raw_files:
  - "stripe-api-climate-order-cancel-2026-11-07.md"
tags: [stripe, climate, carbon-removal, orders, refunds]
---

## Cancel API

The November 7, 2026 [[stripe]] reference documents `POST /v1/climate/orders/{id}/cancel`. It requires the Climate Order's string ID and returns the canceled order. The secret-key cURL example uses API version `2026-10-28.endive` and illustrates a test-mode order with `cancellation_reason: requested` and `status: canceled` (Cancel raw lines 9–55). See the [[source-stripe-api-climate-order|Climate Orders API overview]] for the operation family.

## Refund and notice conditions

- **User-triggered cancellation in the API reference.** Cancel within 24 hours of creation. Stripe refunds `amount_subtotal` and retains `amount_fees` (Cancel raw line 7).
- **Frontier cancellation in the API reference.** Frontier may cancel a reservation when suppliers fail to deliver. The reference says Stripe provides 90 days' advance notice and refunds `amount_total` (Cancel raw line 7).
- **Delay or supplier substitution in the webhooks guide.** Stripe documents a 30-day cancellation choice with a full refund after notice of a delay or substitution, linking the same Cancel API. Its substitution branch applies when the buyer orders from an individual supplier that fails. It describes email and the relevant event at least 60 days before the end of the delivery year. The lifecycle guide describes at least 60 days' advance email and webhook notice for delay or failure and excludes spot purchases from its delay and supplier-failure handling (webhooks raw lines 29–37, lifecycle raw lines 47–56).
- **Frontier nonfulfillment in the webhooks guide.** If Frontier cannot fulfill within two years of the original expected delivery date, the guide describes a full refund, a decision at least 60 days before the order is due, and an email plus `climate.order.canceled` when canceled (webhooks raw lines 39–43).

The captures give different timing and amount rules for these triggers. They leave precedence unresolved where the API and guide wording overlap.

- [[source-stripe-api-climate-order#November 2026 Climate Orders webhook events]] — Dated Climate Orders delivery, product and cancellation event guidance.

## Raw Sources

- [[raw/stripe-api-climate-order-cancel-2026-11-07|Cancel a Climate Order API, 2026-11-07]]
- [[raw/stripe-climate-orders-how-it-works-2026-11-07|How Climate Orders work, 2026-11-07]]
- [[raw/stripe-climate-orders-webhooks-2026-11-07|Climate Orders webhooks, 2026-11-07]]
