---
title: "Stripe Issuing — Dispute Settlement Details"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/dispute-settlement-details"
raw_files:
  - "stripe-issuing-dispute-settlement-details-2026-11-07.md"
tags: [stripe, issuing, disputes, settlement, reconciliation]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes DisputeSettlementDetail for eligible Issuing platforms that request access from their account manager or Stripe Support. Stripe creates the detail from a card network clearing record. It initially has no Settlement, with an `issuing_dispute_settlement_detail.created` event. When reconciliation sets its Settlement link, Stripe sends `issuing_dispute_settlement_detail.updated`. See [[stripe-issuing#Disputes]] and the separate [[source-stripe-api-issuing-disputes-object#Evidence, status and outcomes|Dispute object status and balance transaction reference]] (detail guide raw lines 9–24).

## Signed money movement

The detail’s `amount` reflects money movement and `event_type` describes the dispute stage. The guide describes positive amounts as credits to the issuer and negative amounts as debits. Its sign paragraph names `issuing_dispute_settlement.amount`, while the fixture’s object label is `issuing.dispute_settlement_detail`. The capture leaves that wording difference unresolved (raw lines 26–51).

Filing and win usually mean credit. Representment or pre-arbitration and loss usually mean debit. Actual amounts may have reversed signs, a stage can occur on multiple updates, and a final dispute outcome can have no separate financial event. The guide gives two examples: an initial filing credit with no later representment debit can mean no additional win credit or update, and a representment debit can mean no further loss debit or update (raw lines 53–68).

## Settlement reconciliation and availability

- `settlement.net_total_amount` includes dispute flows in the overall settlement-period aggregate. To reconcile `settlement.transaction_amount`, sum `amount` on the associated Issuing Transactions and DisputeSettlementDetails. See [[source-stripe-api-issuing-settlements-object#May 2026 preview Issuing Settlement Mastercard network|the separate Settlement reporting context]] (detail guide raw lines 13–15, 70–72).
- The guide links the List reference and illustrates `GET /v1/issuing/dispute_settlement_details` and a response containing a Settlement link, with no settlement filter in the sample request. The guide states that DisputeSettlementDetails are unavailable in test mode (raw lines 74–110).

- [[source-stripe-issuing-settlements]] — November 2026 Stripe guide — Settlements.

## Raw Sources

- [[raw/stripe-issuing-dispute-settlement-details-2026-11-07|November 7, 2026 capture]]
