---
title: "Stripe — Dynamically update payment amounts with Elements"
type: source
date_ingested: 2026-12-30
original_format: webpage
tags: [stripe, stripe-checkout]
canonical_url: "https://docs.stripe.com/payments/checkout/dynamically-update-amounts"
raw_files:
  - "stripe-payments-checkout-dynamically-update-amounts-2026-12-29.md"
---

## December 29, 2026 · Dynamically update payment amounts with Elements

The December 29, 2026 guide explains how web Elements integrations using the Checkout Sessions API can update payment amounts when customers change their selections. The server validates and recalculates amounts, and the client uses `runServerUpdate` to refresh checkout state and totals.

- Authorize changes under your business rules and calculate prices on the server. Only update active Sessions awaiting payment. Exclude completed or expired Sessions. After confirmation, you generally can’t increase the amount.
- For ad hoc charges, the server can update `line_items` with `price_data` and `quantity`. Updating `line_items` or `price_data` recalculates the Session total and taxes (December 29, 2026, lines 139–143 and 180–192).
- **Contradiction warning, December 29, 2026.** The Node example submits only the additional product (lines 180–192). Update a Checkout Session (November 7, 2026, lines 111–122) requires the entire `line_items` array. The advanced dynamic line-items guide (November 7, 2026, lines 142–148) also specifies that omitting an existing item’s ID removes it. Include the `id` of every existing item you intend to keep alongside the new charge. Otherwise the add-on could replace the original purchase.
- Check Fetch’s `response.ok` inside the update function and throw on failure. Wrap `runServerUpdate` in `try`/`catch` for thrown server errors and timeouts. Separately handle `response.type === 'error'` for Stripe’s failure to retrieve the updated Session.

Evidence — [[raw/stripe-payments-checkout-dynamically-update-amounts-2026-12-29|Dynamically update payment amounts with Elements, December 29]] · December 29, 2026, lines 5–16 for scope and use cases, 18–27 for authorization and timing limits, 29–33 for client refresh and error handling, 35–82 for HTML and JavaScript, 84–137 for React, 139–143 for server updates and tax recalculation, and 145–201 for the Node example, including rejection checks at lines 169–178 and the single-product update at lines 180–192.

See [[source-stripe-api-checkout-sessions-update|Update a Checkout Session]] for the November 2026 line item rules.

See [[source-stripe-checkout-dynamic-line-items|Advanced line item updates]] for the November 2026 line item rules.

## Related

[[stripe]] · [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-dynamically-update-amounts-2026-12-29|December 29, 2026 · Dynamically update payment amounts with Elements]]

