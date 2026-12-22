---
title: "Stripe: Virtual Bank Account Numbers (VBANs)"
type: source
date_ingested: 2026-05-05
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/virtual-bank-account-numbers"
raw_files:
  - "stripe-payments-customer-balance-virtual-bank-account-numbers-2026-11-07.md"
  - "stripe-bank-transfers-vban-2025.md"
tags: [stripe, bank-transfers, vban, virtual-bank-account, customer-balance, limits]
date_updated: 2026-12-21
---

## November 2026 · payments/customer-balance/virtual-bank-account-numbers

The November 7, 2026 customer balance guide explains how Stripe allocates permanent virtual bank account numbers for bank transfers, reconciles incoming funds and limits new allocations by region.

- Stripe automatically credits transfers to the assigned customer’s cash balance before reconciling them with a PaymentIntent or Invoice. The VBAN remains assigned to that customer permanently, including for subsequent transfers (L9–11).
- When you create and confirm a PaymentIntent or create an Invoice using the customer balance payment method, Stripe looks for an existing VBAN matching the customer and country. If none matches, Stripe generates a new VBAN for the PaymentIntent. For an Invoice, the November guide also requires an amount due, a condition omitted from the May 5, 2026 guide (L17–19).
- The Funding Instructions API can create a VBAN before a PaymentIntent or Invoice exists. Stripe recommends waiting until a customer is likely to pay by bank transfer and allocating during PaymentIntent or Invoice creation. It advises against allocating to inactive customers or during registration (L21–27).
- The November limits for new VBANs every 24 hours are 10,000 in the US, 5,000 each in the UK and EU, 600 in Japan and 1,000 in Mexico. Stripe directs users who need more to support without promising an increase (L29–37).
- The EU lifetime limit is 50,000 VBANs per account. Separately, Stripe charges a fee for each new EU allocation beyond 1,000. The guide links to pricing without specifying the fee amount (L35).

> [!warning] Contradiction
> The May 5, 2026 guide and the existing bank transfers concept list 1,000 new VBANs every 24 hours for Japan. The November 7, 2026 customer balance guide lists 600 (L36). Neither capture establishes the current limit.

See [[stripe-bank-transfers]].

- [[stripe]]

## Summary

Best practices and limits for VBANs. Covers the permanence of VBAN allocation, the three ways to trigger allocation, per-region daily and lifetime limits, and guidance on avoiding unnecessary VBAN creation.

## Key Details

**VBANs are permanent**: once allocated to a customer, funds sent to that VBAN always go to their cash balance — forever. Stripe reuses an existing VBAN if one matches the country and customer.

**VBAN allocation triggers**:
1. Confirming a PaymentIntent with `customer_balance` PM
2. Creating an Invoice with `customer_balance` PM
3. Calling the Funding Instructions API (proactive, no payment required)

**Best practices**: only allocate VBANs to customers likely to pay via bank transfer. Don't assign to inactive customers or include in registration flows.

**Per-region limits**:

| Region | Daily limit | Lifetime limit | Fee beyond |
| --- | --- | --- | --- |
| US | 10,000 | — | — |
| UK | 5,000 | — | — |
| EU | 5,000 | 50,000 | Yes (beyond 1,000 EU allocations) |
| JP | 1,000 | — | — |
| MX | 1,000 | — | — |

## Raw Sources

- [[raw/stripe-payments-customer-balance-virtual-bank-account-numbers-2026-11-07|payments/customer-balance/virtual-bank-account-numbers · 2026-11-07]]

- [[stripe-bank-transfers-vban-2025]] — verbatim webpage content (36 lines)
