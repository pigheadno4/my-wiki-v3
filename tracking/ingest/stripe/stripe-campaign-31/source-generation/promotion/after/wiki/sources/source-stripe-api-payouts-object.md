---
title: "Stripe — Payout object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/payouts/object"
raw_files:
  - "stripe-changelog-acacia-2024-12-18-trace-id-sdk-2026-11-07.md"
  - "stripe-api-payouts-object-2026-11-07.md"
tags: [stripe, api-v1, payouts, reconciliation, balance-transactions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines the [[stripe-payouts|Payout]] object. `amount` is in the smallest currency unit. `arrival_date` is expected bank arrival, accounting for weekends and bank holidays. `automatic` describes scheduled versus manually requested payouts. `method` separately distinguishes `standard` and `instant`. The expandable `destination` points to a bank account or card, while `payout_method` identifies a v2 FinancialAccount (raw lines 45–73 and 90–97).

- [[raw/stripe-changelog-basil-2025-08-27-add-payout-method-to-payouts-2026-11-07]] — 2025-08-27.basil reference. Dated Payout Create and object payout_method field for a v2 FinancialAccount.

- [[raw/stripe-changelog-basil-2025-08-27-payout-payout-method-2026-11-07]] — 2025-08-27.preview reference. Dated preview Payout response field presence and distinct identifier population.

## State and balance references

A payout is `pending` until submitted to the bank, when it becomes `in_transit`. The reference describes transitions to `paid`, `failed` or `canceled`, including cases initially reported `paid` that later become `failed`. The nullable `trace_id` is a beneficiary-bank reference for tracking a payout. Expected arrival and a payout status are separate from verified bank receipt (raw lines 54–55 and 120–124).

- [[source-stripe-connect-manage-connected-account-payouts#November 2026 managing connected-account payouts]] — The separate Connect guide describes tracking and estimated delivery for connected-account payouts.

`balance_transaction` describes the payout's balance impact. `failure_balance_transaction` reverses that entry for a failed or canceled payout. Failure code and message are available when supplied. The distinct `original_payout` and `reversed_by` fields point between an original payout and the payout reversing it (raw lines 60–61, 75–82, 93–94 and 111–112).

- [[raw/stripe-changelog-2015-07-07-transfers-in-transit-provide-status-2026-11-07]] — 2015-07-07 historical Stripe API note. Transfers submitted to the bank that haven't arrived now provide an in_transit status.

### December 2024 Acacia payout trace ID requiredness

The `2024-12-18.acacia` changelog's REST and Node.js change tables make `Payout.trace_id` required on the response object. The prose describes retrieving a payout and sharing the banking partner's trace ID with the connected account to help it track a late or missing payout. The remaining SDK change tables report no binding change, separately from the package upgrades (changelog raw lines 5–55, 59–66).

Requiredness refers to the property. For when a usable trace value is available, see [[source-stripe-payouts-trace-ids#Access Methods|Payout trace ID access]] and the separately dated nullable field description above. The December note does not establish a non-null trace value or completed bank delivery for every payout.

## Reconciliation

Component listing is supported for standard automatic payouts. When `reconciliation_status=completed`, use the Balance Transactions API with the payout filter to list the transactions included in that payout. `in_progress` means the entries will become queryable later. `not_applicable` means listing is unsupported. The non-live manual standard example is pending and has `reconciliation_status=not_applicable` (raw lines 9–35 and 99–109).

- [[raw/stripe-changelog-acacia-2024-11-20-payout-trace-id-api-2026-11-07]] — 2024-11-20.acacia reference. Historical payout trace_id lookup and distinct retrieval status.

## Related

- [[source-stripe-payouts-reconciliation#API Flow]] — Balance Transaction list and expansion workflow.
- [[source-stripe-payouts-trace-ids]] — Separate bank trace tracking and availability.
- [[source-stripe-payouts-instant]] — Separate instant payout eligibility and destinations.

- [[raw/stripe-changelog-2014-03-13-renames-statement-descriptor-field-transfers-2026-11-07]] — 2014-03-13 historical Stripe API change. Renames the statement descriptor field.

## Raw Sources

- [[raw/stripe-changelog-acacia-2024-12-18-trace-id-sdk-2026-11-07|Payout trace ID response requiredness, 2024-12-18.acacia]]
- [[raw/stripe-api-payouts-object-2026-11-07|Payout object API, captured 2026-11-07]]
