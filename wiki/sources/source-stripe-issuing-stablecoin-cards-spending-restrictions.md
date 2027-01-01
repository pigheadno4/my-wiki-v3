---
title: "Stripe Issuing — Stablecoin card spending restrictions"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/spending-restrictions"
raw_files:
  - "stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07.md"
tags: [stripe, issuing, stablecoins, spending-controls, authorizations]
---

## Program-level authorization rules

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Authorizations and transactions|Issuing]] guide says Stripe applies these restrictions across stablecoin-backed card programs, alongside platform-configured spending controls. Stripe declines authorization requests that violate the restrictions and can add requirements. Default limits depend on the program. Use [[source-stripe-issuing-controls-spending-controls#Limits and aggregation|spending controls]] to set lower limits. They cannot raise the program ceiling. [November guide, lines 5–9 and 40–42](../../raw/stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07.md#L5-L42)

## Blocked and weekly-limited merchant categories

The blocked list includes MCCs `5122`, `5723`, `5967`, `6010`, `6011`, `6051`, `7273`, `7800`, `7801`, `7802`, `7995` and `9406`. In particular, `6010` is manual cash disbursement and `6011` is ATM cash disbursement. The separate [[source-stripe-issuing-purchases-atm-usage#Access and restrictions|ordinary Issuing ATM eligibility guide]] covers a different scope. See the dated table for the complete labels. [Blocked categories, lines 11–28](../../raw/stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07.md#L11-L28)

The guide applies weekly per-cardholder limits for `4829` (money transfer), `6211` (securities brokers and dealers) and `6540` (stored-value card purchases and loads). The table leaves the weekly amount and reset boundary unspecified. [Limited categories, lines 30–38](../../raw/stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07.md#L30-L38)

## PIN status and reserve holds

The stablecoin guide says three consecutive incorrect PIN entries block the PIN and set the Card to `inactive`. Consult the [[source-stripe-issuing-cards-pin-management#Online and offline changes and blocks|PIN guide]] for its separately described online and offline mechanics and recovery. For categories such as restaurants and car rentals that can capture more than they authorize, Stripe holds a reserve at authorization. See [[source-stripe-issuing-bridge-stablecoin-cards-hold-details#Reserves and fee reversals|reserve details and fee reversals]]. [November guide, lines 44–46](../../raw/stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07.md#L44-L46)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-spending-restrictions-2026-11-07|November 7, 2026 stablecoin card restrictions guide]]
