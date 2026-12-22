---
title: "Stripe — Checkout prices migration guide"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/checkout/migrating-prices"
raw_files:
  - "stripe-payments-checkout-migrating-prices-2026-11-07.md"
tags: [stripe, checkout]
---

## Overview

The November 7, 2026 guide explains how to migrate one-time and recurring Checkout integrations from plans, SKUs and ad hoc line items to the Prices API. It covers server-side Session creation and item retrieval while leaving client-side code unchanged.

## Key takeaways and detail locators

- The guide allowed existing integrations to continue without new features. Existing API calls could pass new plans or recurring prices in `plan`. It gives no shutdown date or assurance of present-day compatibility. (L9–17)
- Each Price belongs to one Product. A Product can have multiple Prices with different amounts, currencies or recurring billing cycles. (L19–23)
- For one-time payments, `mode` becomes required and the examples use `mode=payment`. Move `name`, `description` and `images` to the Product. Checkout displays the first image. Move `amount` to `unit_amount` and `currency` to the corresponding Price or inline `price_data` fields. (L25–46, L57–66)
- The server can pass a catalog Price ID in `line_items[].price` or define `price_data` at Session creation. Inline pricing can reference an existing Product through `price_data.product` or supply details through `price_data.product_data`. (L48–52, L69–96)
- For subscriptions, move `subscription_data.items` into the single `line_items` array and set `mode=subscription` whenever any item recurs. Existing plan IDs can stand in for recurring Price IDs. A one-time setup fee can use a separate catalog Price or an inline item in the same Session. (L99–137)
- The plan example mentions a trial, but the displayed request contains no trial configuration and shows only the migrated request. (L108–121)
- Session responses replace `display_items` with `line_items`, which is omitted by default. Expand `line_items` during Session creation to include it. The `checkout.session.completed` webhook also omits items by default. Retrieve them separately through `/v1/checkout/sessions/{CHECKOUT_SESSION_ID}/line_items`. (L140–166)

> [!warning] Contradiction
> The dated expansion example sends `payment_method_types[]` (L149). The Checkout concept records its removal from Session creation in the Endive Node 23.0.0 and PHP 22.0.0 SDKs. The example illustrates expansion and does not establish compatibility with those SDK versions.

## Related

- [[stripe]]
- [[stripe-checkout]]

## Raw Sources

- [[raw/stripe-payments-checkout-migrating-prices-2026-11-07|payments/checkout/migrating-prices · 2026-11-07]]
