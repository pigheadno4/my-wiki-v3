---
title: "Stripe Issuing — Dispute object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/disputes/object"
raw_files:
  - "stripe-api-issuing-disputes-object-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines `issuing.dispute`. The expandable `transaction` names the disputed transaction. The object describes `amount` in the Card currency's smallest unit and says it may differ from the transaction amount. It separately describes `currency` as the transaction currency. The capture does not reconcile the fields if those currencies differ (raw lines 32–50 and 142–143).

## Evidence, status and outcomes

- The `evidence` object has exactly two non-null fields, the dispute `reason` and the corresponding evidence field for that reason. See the [evidence field query](https://docs.stripe.com/api/issuing/disputes/object.md?query=evidence) for nested detail (raw lines 52–53).
- States are `unsubmitted`, `submitted`, `expired`, `lost` and `won`. The object describes `submitted` as submitted to Stripe. [[source-stripe-api-issuing-dispute-submit]] documents the separate operation that submits to the card network. Submission does not establish a won dispute or movement of funds (raw lines 124–140).
- `loss_reason` is absent unless the dispute is lost. Stripe advises clients to handle new enum values. The capture marks `eci5_token_transaction_with_tavv` and `transaction_3ds_required` deprecated. See raw lines 58–119 for the scoped loss-reason descriptions.
- The nullable `balance_transactions` list is includable through `expand` and omitted by default. Its entries describe balance transactions associated with the dispute (raw lines 43–44).

The non-live example shows an unsubmitted fraudulent dispute with a matching evidence object. It supplies no submission validation or adjudication evidence (raw lines 9–30).

- [[source-stripe-api-balance-transactions-object#September 2026 Endive Issuing dispute provisional credit transaction types]] — 2026-09-30.endive reference. Dated balance transaction types for Issuing dispute provisional credits.

- [[source-stripe-issuing-dispute-settlement-details]] — November 2026 Stripe guide — Dispute Settlement Details.

- [[source-stripe-issuing-purchases-disputes]] — November 2026 Stripe guide — Issuing disputes.

- [[source-stripe-issuing-purchases-disputes-fraud-liability]] — November 2026 Stripe guide — Fraud liability.

## Related

- [[source-stripe-api-issuing-disputes]] — Issuing Dispute routes and separate outcome and funds events.
- [[source-stripe-disputes-api]] — merchant-side disputes.
- [[stripe-issuing#Disputes]] — issuer dispute lifecycle.

## Raw Sources

- [[raw/stripe-api-issuing-disputes-object-2026-11-07|Issuing Dispute object, captured 2026-11-07]]
