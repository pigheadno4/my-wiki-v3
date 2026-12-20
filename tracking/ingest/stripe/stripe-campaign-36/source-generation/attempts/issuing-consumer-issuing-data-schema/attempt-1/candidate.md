---
title: "Stripe Issuing — Consumer Credit Issuing data schema"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/consumer-issuing/data-schema"
raw_files:
  - "stripe-issuing-consumer-issuing-data-schema-2026-11-07.md"
tags: [stripe, issuing, consumer-credit, sigma, data-pipeline]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] capture documents analytical tables for Consumer Credit Issuing. Stripe says most of this data is available in Dashboard Sigma and through Stripe Data Pipeline for warehouses, and points Sigma subscribers to the Dashboard for the latest schema. The described `batch_timestamp` records Data Pipeline processing and is absent from Sigma. See [[source-stripe-data-query-issuing-data#November 2026 Stripe Issuing data queries]] for the separate authorization, transaction, and card joins in the general Issuing guide (consumer schema raw lines 5–16 and 26).

## Funding and consumer statements

- `issuing_funding_obligations` tracks amounts the platform owes Stripe and repayment status. It distinguishes total, paid, outstanding, and funds paid from the `issuing_credit_reserved` balance. The guide says the status becomes `past_due` after `due_at` and authorizations start to decline if the obligation is unpaid after `grace_period_ends_at`. Credit-period windows apply to connected-account obligations, with no meaning at platform level and no visibility for reserve obligations. The transaction-period windows are also hidden for reserve obligations. See [[stripe-issuing#Funding]] for the broader funding context (raw lines 11–40).
- `connected_account_issuing_credit_statement` tracks the consumer side. It records opening and closing balances, UTC-midnight period start, period end and due dates, the minimum payment, and a File API URL for the generated statement PDF (raw lines 201–220).

## Accounts, credit policy, and underwriting

- The guide maps this program’s consumers to `connected_accounts`. `connected_account_issuing_credit_policies` captures the credit limit, period and due-day rules, status, and previous and upcoming values. The guide places the effective time for upcoming changes at 00:00 UTC. The historical `connected_account_issuing_credit_policy_archive` links to the policy through `credit_policy_id` and lists no applicable API reference (raw lines 42–110).
- `connected_account_issuing_credit_underwriting_records` separates consumer applications from proactive reviews through `created_from`. The stated 30-day decision deadline applies to application-initiated underwriting. The table stores decision types, reasons, amounts, and reporting or exception information as applicable (raw lines 170–199).

## Ledger and repayments

- `connected_account_issuing_credit_ledger_entries` records an amount, currency, and the object responsible through `source_id` and `source_type`. The listed types include authorizations, adjustments, repayments, disputes, and transactions. One-off entries in `connected_account_issuing_credit_ledger_adjustments` have their own reason and description fields (raw lines 112–142).
- `connected_account_issuing_credit_repayments` describes consumer repayments collected by the platform. It allocates amounts to fees, interest, and principal. The regular `balance_transaction_id` records the repayment's balance impact and `failure_balance_transaction_id` identifies the reversal on failure. The documented `status` values are `created`, `canceled`, `failed`, `processing`, and `succeeded`. The schema separately includes `status_transitions_reversed_at` (raw lines 144–168).

The capture describes Sigma and Data Pipeline tables. The linked API references and integration examples are separate contract and workflow references.

## Raw Sources

- [[raw/stripe-issuing-consumer-issuing-data-schema-2026-11-07|November 7, 2026 capture]]
