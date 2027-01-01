---
title: "Stripe — Non-payment operations for gift cards"
type: source
date_ingested: 2026-12-21
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/gift-cards/operations"
raw_files:
  - "stripe-payments-gift-cards-operations-2026-12-29.md"
  - "stripe-payments-gift-cards-operations-2026-11-07.md"
tags: [stripe, gift-cards]
---

## December 29, 2026 · Non-payment operations

Stripe’s December 29, 2026 private-preview guide requires an existing relationship with a supported third-party gift card provider. It covers activation, reloads, balance checks, full cashouts, voids and operation retrieval.

- Every operation requires a `GiftCard` object and returns a `GiftCardOperation`. For Connect, use `on_behalf_of` to identify the account holding the provider credentials. (L17–23, L127–138)
- For customer-initiated reloads, collect payment separately and wait for success before reloading. Refund the payment separately if the reload fails. Balance checks query the provider in real time. Cashing out converts the entire remaining balance to cash and leaves zero on the card. (L39–74)
- Only `activation`, `reload` and `cashout` operations with status `succeeded`, completed within the last 24 hours and never previously voided, qualify for reversal. The provider can reject a void if other activity depends on the operation. A successful void creates a separate record and leaves the original unchanged. (L84–111)

On November 7, 2026, Stripe described how to request private-preview access without stating an existing provider relationship was required (L9–15). On December 29, 2026, Stripe explicitly requires an existing relationship with a supported third-party gift card provider and directs readers to discuss eligibility with Stripe (L9–15). The examples moved from `2026-10-28.preview` to `2026-12-16.preview` and revised ID placeholders (both captures L29–35, L102–107, L117–121, L131–138). The documented reload recovery and void conditions stayed the same (both captures L43–58, L88–100).

Evidence — [[raw/stripe-payments-gift-cards-operations-2026-12-29|Non-payment operations, December 29]] · December 29, 2026, L9–15 for provider eligibility, Before you begin L21–23 for the required object, Reload a gift card L39–58 and Void a gift card operation L84–111 for recovery and reversal limits.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-payments-gift-cards-operations-2026-12-29|December 29, 2026 · Non-payment operations]]

- [[raw/stripe-payments-gift-cards-operations-2026-11-07|payments/gift-cards/operations · 2026-11-07]]
