---
title: "Stripe Issuing — Create a dispute"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/issuing/disputes/create"
raw_files:
  - "stripe-api-issuing-disputes-create-2026-11-07.md"
tags: [stripe, issuing, disputes, evidence, api]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/issuing/disputes`. Successful creation returns an Issuing Dispute with `status=unsubmitted`. Individual evidence fields are optional at creation. Stripe checks that all required evidence is present during the separate [[source-stripe-api-issuing-dispute-submit|Submit operation]]. See [Dispute reasons and evidence](https://docs.stripe.com/issuing/purchases/disputes.md#dispute-reasons-and-evidence) for reason-specific detail (raw lines 5–7 and 59–61).

> [!warning] Contradiction
> The November 2026 Consumer Credit Issuing integration guide points to Create for network submission. The separate Create reference returns an `unsubmitted` object and places the required-evidence check at submission (integration guide raw line 774 and Create raw lines 5–7 and 59–61). See [[source-stripe-issuing-consumer-issuing-integrate#Repayments and disputes]].

- [[source-stripe-issuing-purchases-disputes-how-to-submit]] — November 2026 Stripe guide — How to submit Issuing disputes.

## Inputs and example

The table labels `transaction` optional and describes it as the Issuing Transaction ID. For Treasury FinancialAccounts transactions it points to `treasury.received_debit`, without specifying the request syntax or a complete set of valid selectors. Optional `amount` is in the Card's currency and smallest unit and defaults to the full transaction amount. The remaining optional inputs are `evidence` and `metadata` (raw lines 45–57).

- [[source-stripe-api-treasury-received-debits-object]] — Treasury Received Debit object. The Issuing request continues to leave its selector syntax unspecified.

The `2026-10-28.endive` request example passes a transaction ID, fraudulent reason and an explanation. The non-live response illustrates `unsubmitted` with other evidence fields null. The fixture does not demonstrate validated submission or a network decision (raw lines 9–43).

## Related

- [[source-stripe-api-issuing-disputes]] — Issuing Disputes API family and events.
- [[source-stripe-disputes-api]] — separate merchant-side dispute operations.
- [[stripe-issuing#Disputes]] — issuer dispute lifecycle.

## Raw Sources

- [[raw/stripe-api-issuing-disputes-create-2026-11-07|Create an Issuing Dispute, captured 2026-11-07]]
