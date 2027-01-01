---
title: "Stripe Issuing — Issuing Credit private-preview overview"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit"
raw_files:
  - "stripe-issuing-credit-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, connect, funding, preview]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes Issuing Credit as a private preview for a platform applying Issuing funds to cards issued to connected accounts. The guide says platform funds can authorize and fund transactions when the connected account lacks sufficient funds. Its opening also mentions a platform exposure limit and leaves its mechanics unspecified (raw lines 5–13).

The platform extends the credit through its Issuing balance. A `CreditPolicy` sets the limit and repayment terms for each connected account. A `FundingObligation` tracks and manages its credit usage. The guide frames the integration as charge-card-like, with payment in full at the end of each credit period. See [[stripe-issuing#Funding]], the separate [[source-stripe-api-issuing-funding-instructions|Funding Instructions API]], and the [[source-stripe-issuing-consumer-issuing|Consumer Credit Issuing program overview]] for their respective flows (Issuing Credit raw lines 15–27).

## Preview access and related guides

The capture directs platforms to contact a Stripe account representative or Sales for preview access. It documents a `Stripe-Version` header consisting of the integrator’s base version with `issuing_credit_beta=v1;` appended for Credit API requests. It gives no base-version pin or access outcome. Gymbox is the guide series’ fictional example (raw lines 9, 23–27).

- [[source-stripe-issuing-credit-connect-credit-setup|Connected-account credit setup]]
- [[source-stripe-issuing-credit-manage-credit-terms|Manage credit terms]]
- [[source-stripe-issuing-credit-manage-account-obligations|Manage account obligations]]
- [[source-stripe-issuing-credit-test-credit|Sandbox validation]]

These companion guides cover the setup and operations linked by the overview (raw lines 29–32).

## Raw Sources

- [[raw/stripe-issuing-credit-2026-11-07|November 7, 2026 capture]]
