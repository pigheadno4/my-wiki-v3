---
title: "Stripe: Card Product Codes"
type: source
date_ingested: 2026-05-01
date_updated: 2026-12-01
original_format: webpage
raw_files:
  - "stripe-card-product-codes-2026-11-07.md"
  - "stripe-card-product-codes-2025.md"
tags: [stripe, cards, product-codes, visa, mastercard, brand-product]
---

## Summary

Reference tables for Visa and Mastercard card product codes, accessible via the `brand_product` field on PaymentMethod and Charge objects.

## Key Details

**Field location**: `brand_product` within `card_present` hash on PaymentMethod; also in `payment_method_details.card_present` on Charge after PaymentIntent confirmation.

**Supported networks**: Visa and Mastercard only. May be `null` if not yet collected or network not supported.

**Visa**: 41 product codes (A=Traditional, C=Signature, G=Business, I=Infinite, K=Corporate, L=Electron, N=Platinum, S=Purchasing, V=V Pay, etc.)

**Mastercard**: 200+ product codes (MDS=Standard Debit, MDP=Platinum Debit, MCW=World, MWE=World Elite, MAB=World Elite Business, MCC=Credit mixed BIN, prepaid, B2B, Maestro, installments, etc.)

**Test cards**: 5 Mastercard cards with product codes MDS/MDP/MCW/MWE/MAB.

## November 2026 card product codes

The [November 7, 2026 Stripe capture](https://docs.stripe.com/card-product-codes) explicitly limits stored product codes to card-present transactions and excludes online payments. Its retrieval paragraph begins with e-commerce wording but points to `PaymentMethod.card_present.brand_product` and the corresponding Charge’s `payment_method_details.card_present.brand_product` after successful PaymentIntent confirmation for Terminal. The field may remain null when the code has not been collected or the network is unsupported. The capture names Visa and Mastercard only (raw lines 9–23). See [[stripe]] and [[stripe-terminal#In-Person Fundamentals|Terminal card-present context]].

- Visa code lookup, 46 listed rows (raw lines 25–74).
- Mastercard code lookup, 394 listed rows (raw lines 76–473).
- Testing only, five Mastercard card numbers and corresponding PaymentMethod fixtures covering MDS, MDP, MCW, MWE and MAB. The guide's example inputs accept future expiration, any three-digit CVV and any postal code (raw lines 475–497).

- [[raw/stripe-connect-platform-pricing-tools-card-product-codes-2026-11-07]] — Connect Platform Pricing Tool card-product condition lookup and fixture capture.

## Raw Sources

- [[raw/stripe-card-product-codes-2026-11-07|November 2026 Card Product Codes]]

- [[stripe-card-product-codes-2025]] — verbatim webpage content (full Visa 41-row + Mastercard 200+-row reference tables, test cards)
