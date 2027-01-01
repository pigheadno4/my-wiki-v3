---
title: "Stripe — How Agentic Commerce Suite works for retail"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/sellers/use-cases/retail/how-it-works"
raw_files:
  - "stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-12-29.md"
  - "stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-11-07.md"
tags: [stripe, agentic-commerce, retail, checkout, commerce-protocols, ucp]
---

## December 29, 2026 · How selling through agents works

Sellers can share a catalog feed with Stripe and let Stripe manage agent checkout and payments. When an agent completes an order, Stripe sends the seller `checkout.session.completed` for fulfillment.

- Sellers can use hooks for real-time pricing and availability, order approval, dynamic taxes and shipping. Handling every checkout event through seller-hosted hooks is in US private preview (Stripe-managed checkout for agent purchases, 2026-12-29, line 64). Sellers can also capture payments later or use their own processor.
- The four stages are independent. Examples include using only Stripe’s catalog with external checkout and payments, or running a Universal Commerce Protocol (UCP) checkout with only the Stripe Payments handler.

On 2026-11-07, the introduction and setup link described Agentic Commerce Suite generally (lines 5, 9, 40). On 2026-12-29, the introduction spells out catalog sharing and fulfillment notification, and the same setup link explicitly targets sellers choosing Stripe-managed checkout and payments (lines 5, 9, 40). The default flow, seller options and independent-stage examples were unchanged on both dates (lines 13–38).

Evidence — [[raw/stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-12-29|How selling through agents works, December 29]] · Lines 16–26 show the default purchase flow, lines 33–38 cover seller choices, and line 40 links to Stripe-managed setup.

Related December 29 guidance — [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout#December 29, 2026 · Stripe-managed checkout for agent purchases|Stripe-managed checkout for agent purchases]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 retail architecture guide describes four independently usable stages of Agentic Commerce Suite. In the default flow, a seller uploads a catalog feed. Stripe shares product, price, and availability data with agents, manages checkout, processes the payment, and sends the seller an event to fulfill the order (raw lines 9–29).

## Default responsibilities and seller controls

| Stage | Default Stripe role | Seller options described in the guide |
| --- | --- | --- |
| Catalog | Shares the feed with agents and checks inventory and prices against it. | Provide real-time price and availability through a hook and offer promotions. |
| Checkout | Manages the agent checkout lifecycle, including catalog-based tax and shipping options. | Approve orders, calculate taxes and shipping dynamically, or handle every checkout event through hooks. |
| Payments | Receives the Shared Payment Token from the agent and processes the payment. | Capture later, process payments with the seller's own processor through the checkout confirmation hook, or use Stripe payments in a seller-run checkout. |
| Orders | Sends `checkout.session.completed` when an agent completes an order. | Fulfill the order and handle refunds and disputes. |

The capture's stage table is at raw lines 29–36. The guide gives two modular examples at line 38. A seller can use only the Stripe catalog and run checkout and payments outside Stripe. A seller can also run a Universal Commerce Protocol (UCP) checkout and use only the Stripe Payments handler. See the linked implementation guides for setup, eligibility and protocol details.

## Related Pages

- [[stripe]]
- [[stripe-agentic-commerce]]
- [[stripe-shared-payment-tokens]]
- [[source-stripe-agentic-commerce-for-sellers]] — historical Stripe seller guide
- [[source-stripe-agentic-commerce-custom-integration]] — historical custom integration guide
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout]] — Stripe-managed setup
- [[source-stripe-agentic-commerce-sellers-use-cases-retail-checkout-hooks]] — seller-hosted hooks
- [[ucp]] and [[source-stripe-ucp]] — UCP protocol navigation

## Raw Sources

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-12-29|December 29, 2026 · How selling through agents works]]

- [[raw/stripe-agentic-commerce-sellers-use-cases-retail-how-it-works-2026-11-07|Retail Agentic Commerce Suite architecture, captured 2026-11-07]]
