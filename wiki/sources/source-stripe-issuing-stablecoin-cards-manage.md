---
title: "Stripe Issuing — Manage a stablecoin-backed card program"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/stablecoin-cards/manage"
raw_files:
  - "stripe-issuing-stablecoin-cards-manage-2026-11-07.md"
tags: [stripe, issuing, stablecoins, bridge, statements, support]
---

## Statements and complaints

The November 7, 2026 [[stripe|Stripe]] [[stripe-issuing#Overview|Issuing]] guide says card-network rules require platforms to provide statements at least monthly. Generate a PDF for an individual card and month with the Bridge Statements API. Its illustrated request is a POST to `/v0/cardholders/{stripe_cardholder_id}/cards/{stripe_card_id}/statements/{YYYYMM}.pdf` with PDF requested from Bridge. The Stripe Dashboard does not provide these statements. [November guide, lines 22–34](../../raw/stripe-issuing-stablecoin-cards-manage-2026-11-07.md#L22-L34)

Give cardholders a clear complaint channel and resolve the complaints. Report **all complaints received** each month to Stripe **before the fifth calendar day of the following month** through the secure form supplied at onboarding. The date is for monthly reporting. See [[source-stripe-issuing-customer-support#Complaints|separate acknowledgement, resolution and escalation guidance]]. [November guide, lines 36–40](../../raw/stripe-issuing-stablecoin-cards-manage-2026-11-07.md#L36-L40)

## Dashboard duties and sandbox

Use the Stripe Dashboard to view cards, cardholders, authorizations and transactions, and manage disputes, spending and fraud settings. Use the Bridge Dashboard Customers section to inspect verification, missing information and the `cards` endorsement. The customer page can show access as `Pending` when the customer needs to reconfirm information. Bridge does not offer a sandbox Dashboard. Check test customers in the Bridge sandbox API. See [[source-stripe-issuing-bridge-stablecoin-cards#Consumer and commercial onboarding|Bridge endorsement and onboarding]]. [November guide, lines 42–47](../../raw/stripe-issuing-stablecoin-cards-manage-2026-11-07.md#L42-L47)

## Cardholder servicing

The guide directs platforms to meet the servicing requirements and timelines of their own market and lists US Regulation E and Regulation Z as examples. It calls out card freezes, lost or stolen cards and account closures, balance and transaction inquiries, disputes, complaints and wallet problems. Stripe attributes required consumer-program phone support to card-network rules. Its guide describes phone support as optional for commercial programs. Managed Support can offer English or Spanish service under a generic or branded greeting. [November guide, lines 49–61](../../raw/stripe-issuing-stablecoin-cards-manage-2026-11-07.md#L49-L61)

## Raw Sources

- [[raw/stripe-issuing-stablecoin-cards-manage-2026-11-07|November 7, 2026 stablecoin-backed card servicing guide]]
