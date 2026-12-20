---
title: "Stripe Issuing — Available credit and flow of funds"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/manage-account-obligations/available-credit"
raw_files:
  - "stripe-issuing-credit-manage-account-obligations-available-credit-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, connect, funding, authorizations]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes retrieving a connected account’s `credit_available` from `/v1/issuing/credit_ledger`. The request uses the connected account’s `Stripe-Account` header and `2026-10-28.preview` with `issuing_credit_beta=v1`. The guide recommends that returned value for showing remaining credit, and says the connected account’s available credit and Issuing balance together determine spend capacity. The illustrated response is non-live and supplies no reconciliation arithmetic for its sample values (raw lines 5–35).

> [!warning] Contradiction
> The separate [[source-stripe-issuing-credit-manage-account-obligations#Available credit and flow of funds|account-obligations guide]] says it supplies no available-credit field and describes calculating the limit minus outstanding obligations. This companion explicitly describes the Credit Ledger field. The two dated captures leave their difference unresolved (available-credit guide raw lines 9–35 and account-obligations guide raw lines 281–290).

## Authorization, hold, and capture

- The guide lists possible declines when the connected account exceeds available credit, or when the platform's available Issuing balance and the connected account's available Issuing balance are both zero. Unpaid FundingObligations can limit the connected account’s remaining credit (raw lines 37–43, 256–261).
- The platform-funded walkthrough shows an authorization hold on the connected account and a simultaneous hold on the platform Issuing balance. The platform hold reserves funds from other connected accounts and shows originating account, authorization, and balance-transaction links in its fixture (raw lines 45–117).
- Stripe describes transferring funds to the connected Issuing account before capture and creation of the Issuing Transaction, and releasing the platform hold. The Transfer example links the Issuing Transaction and an Issuing destination balance transaction. If a transaction has no original authorization and the connected account has insufficient funds, the guide says the platform transfer and transaction creation still occur. See [[stripe-issuing#Authorizations and transactions]] for general lifecycle scope and [[stripe-connect-transfers#Transfers|Connect Transfers]] for the separate resource contract (available-credit raw lines 119–239).

## Refunds and disputes

When Stripe identifies the original funding source, a connected-funded refund returns to the connected Issuing balance. For platform-funded spend, the guide describes decreasing the connected account’s FundingObligation and returning funds to the platform. Refunds exceeding spend can create a negative `amount_total` with the guide’s “Needs refund” label. Won disputes follow the same credit routing described for refunds. Lost disputes produce no credit. See [[stripe-issuing#Funding]] and [[stripe-issuing#Disputes]] for related routes (raw lines 241–254).

## Raw Sources

- [[raw/stripe-issuing-credit-manage-account-obligations-available-credit-2026-11-07|November 7, 2026 capture]]
