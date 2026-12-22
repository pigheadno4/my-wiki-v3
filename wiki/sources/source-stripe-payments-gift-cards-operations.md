---
title: "Stripe — Non-payment operations for gift cards"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/gift-cards/operations"
raw_files:
  - "stripe-payments-gift-cards-operations-2026-11-07.md"
tags: [stripe, gift-cards]
---

## Overview

The November 7, 2026 private-preview guide describes how to use the GiftCard API to activate and reload gift cards, check balances, cash out remaining value, reverse eligible operations and retrieve operation results. It also covers separate payment recovery and Connect credential selection.

## Key takeaways and detail locators

- Request preview access through an Account Executive or `terminal-gift-cards@stripe.com`. The guide lists the requested integration and business information. Every operation requires a `GiftCard` object and returns a [GiftCardOperation](https://docs.stripe.com/api/third-party-gift-cards/gift-card-operation/object.md?api-version=preview). The API examples use `2026-10-28.preview`. (L9–17, L23, L29–37)
- Activation can include an initial balance. Reload adds funds to an existing card and can also be used to issue a gift card refund. For a customer-initiated reload, collect payment separately and wait for it to succeed before reloading. If the reload fails, refund that payment separately. (L25–58)
- Balance checks query the provider in real time because activity outside Stripe can change the balance. Cashing out converts the entire remaining balance to cash and sets the balance to zero. `previous_balance` shows the amount cashed out. (L60–82)
- Only a successful `activation`, `reload` or `cashout` completed within the last 24 hours and never previously voided is eligible for reversal. Balance checks and voids cannot be reversed. The provider can reject a void if later activity depends on the original operation, which then stands. (L84–100)
- A successful void creates a separate operation and leaves the original record unchanged. Reload and cashout void responses include the resulting balance. Retrieve an operation by ID and optionally pass `expand[]=gift_card` to include the full card. (L102–125)
- For Connect operations, set `on_behalf_of` to the account holding the gift card provider credentials. (L127–138)

## Related

- [[stripe]]
- [[stripe-gift-cards]]

## Raw Sources

- [[raw/stripe-payments-gift-cards-operations-2026-11-07|payments/gift-cards/operations · 2026-11-07]]
