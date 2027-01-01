---
title: "Stripe Issuing — Obligation amounts, transactions, and adjustments"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/manage-account-obligations/obligations-transactions-adjustments"
raw_files:
  - "stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, funding-obligations, credit-ledger]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes FundingObligation readback and off-card ledger adjustments for connected accounts using the Issuing Credit beta. Its v1 examples send the connected account’s `Stripe-Account` header and `2026-10-28.preview` with `issuing_credit_beta=v1`. It says there is at most one pending obligation per connected account. Its current-period List example uses `limit=1` and shows a finalized `unpaid` item, and its separate past-due example sends `status=past_due`. See [[source-stripe-issuing-credit-manage-account-obligations#Status and lookup|obligation lifecycle and lookup]] (adjustments guide raw lines 5–50).

## Record off-card adjustments

Credit adjustments reduce what the connected account owes and increase available credit. The guide’s general debit description says debits increase the amount owed and decrease available credit. These adjustments are book entries with no funds moved by recording them. The example’s debit correction increases the obligation from USD 50 to USD 70 and also shows available credit rising from USD 950 to USD 970. The capture leaves this difference from the stated debit direction unresolved (raw lines 52–85).

The example creates an adjustment on `/v1/issuing/credit_ledger_adjustments` with `amount_type`, amount, currency, reason, and the obligation ID. List adjustments in the connected-account context and filter by `funding_obligation`. Confirm `amount_outstanding` on the related FundingObligation through Retrieve or `issuing_funding_obligation.updated`. See [[source-stripe-issuing-credit-available-credit|the separate Credit Ledger available-credit readback]] (adjustments guide raw lines 83–149).

## Statement activity and events

Use `credit_ledger_entries` with the obligation ID and pagination to assemble a statement spanning authorizations, cleared card transactions, repayments, and off-card entries. The example distinguishes source types `issuing_transaction` and `issuing_credit_ledger_adjustment`. If no ledger adjustments are used, the guide also shows the ordinary [[raw/stripe-api-issuing-transactions-list-2026-11-07|Issuing Transaction List]] filtered by `funding_obligation_for_account`. See [[source-stripe-api-issuing-transactions-object#Links and optional fields|generic Transaction object links]] and [[stripe-issuing#Authorizations and transactions]] (adjustments guide raw lines 151–243).

The guide names `issuing_funding_obligation.created` for new period obligations, `issuing_funding_obligation.updated` for obligation status, amount, or repayment changes, and `issuing_credit_ledger_adjustment.created` for new adjustments (raw lines 245–251).

## Raw Sources

- [[raw/stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-11-07|November 7, 2026 capture]]
