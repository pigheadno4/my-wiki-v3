---
title: "Stripe Issuing — Obligation amounts, transactions, and adjustments"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/manage-account-obligations/obligations-transactions-adjustments"
raw_files:
  - "stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-12-29.md"
  - "stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, funding-obligations, credit-ledger]
---

## December 29, 2026 · Obligation amounts, transactions, and adjustments

A platform can record off-card adjustments against a connected account’s `FundingObligation` without moving funds. Credits reduce the amount owed and increase available credit, while debits increase the amount owed and decrease available credit.

Stripe automatically creates a credit ledger for users onboarded to Charge Card. The December examples use `2026-12-16.preview` with `issuing_credit_beta=v1` and the connected account’s `Stripe-Account` header.

- Confirm a credit adjustment by checking `amount_outstanding` through retrieval or `issuing_funding_obligation.updated`.
- Use `credit_ledger_entries` filtered by `funding_obligation` for a consolidated statement. If you make no ledger adjustments, you can list Issuing transactions using `funding_obligation_for_account`.

On November 7, 2026, the example showed a 20 USD debit raising available credit from 950 USD to 970 USD, contrary to the debit rule (lines 62–68, 72, 80–81). On December 29, 2026, the example shows 930 USD, resolving that discrepancy. Both examples raise the obligation from 50 USD to 70 USD and describe book transfers only (December lines 62, 66, 74–75). The example API version changed from `2026-10-28.preview` to `2026-12-16.preview`, and account and obligation placeholders were reformatted. The beta flag and request fields stayed the same (November lines 90–97, 110 and December lines 84–91, 104).

Evidence — [[raw/stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-12-29|Obligation amounts, transactions, and adjustments, December 29]] · Lines 9–49 for obligation lookup, 62–91 for adjustment effects and creation, 109–143 for adjustment listing and confirmation, 145–207 for statement options and 239–245 for webhook triggers.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes FundingObligation readback and off-card ledger adjustments for connected accounts using the Issuing Credit beta. Its v1 examples send the connected account’s `Stripe-Account` header and `2026-10-28.preview` with `issuing_credit_beta=v1`. It says there is at most one pending obligation per connected account. Its current-period List example uses `limit=1` and shows a finalized `unpaid` item, and its separate past-due example sends `status=past_due`. See [[source-stripe-issuing-credit-manage-account-obligations#Status and lookup|obligation lifecycle and lookup]] (adjustments guide raw lines 5–50).

## Record off-card adjustments

Credit adjustments reduce what the connected account owes and increase available credit. The guide’s general debit description says debits increase the amount owed and decrease available credit. These adjustments are book entries with no funds moved by recording them. The example’s debit correction increases the obligation from USD 50 to USD 70 and also shows available credit rising from USD 950 to USD 970. The capture leaves this difference from the stated debit direction unresolved (raw lines 52–85).

The example creates an adjustment on `/v1/issuing/credit_ledger_adjustments` with `amount_type`, amount, currency, reason, and the obligation ID. List adjustments in the connected-account context and filter by `funding_obligation`. Confirm `amount_outstanding` on the related FundingObligation through Retrieve or `issuing_funding_obligation.updated`. See [[source-stripe-issuing-credit-available-credit|the separate Credit Ledger available-credit readback]] (adjustments guide raw lines 83–149).

## Statement activity and events

Use `credit_ledger_entries` with the obligation ID and pagination to assemble a statement spanning authorizations, cleared card transactions, repayments, and off-card entries. The example distinguishes source types `issuing_transaction` and `issuing_credit_ledger_adjustment`. If no ledger adjustments are used, the guide also shows the ordinary [[raw/stripe-api-issuing-transactions-list-2026-11-07|Issuing Transaction List]] filtered by `funding_obligation_for_account`. See [[source-stripe-api-issuing-transactions-object#Links and optional fields|generic Transaction object links]] and [[stripe-issuing#Authorizations and transactions]] (adjustments guide raw lines 151–243).

The guide names `issuing_funding_obligation.created` for new period obligations, `issuing_funding_obligation.updated` for obligation status, amount, or repayment changes, and `issuing_credit_ledger_adjustment.created` for new adjustments (raw lines 245–251).

## Raw Sources

- [[raw/stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-12-29|December 29, 2026 · Obligation amounts, transactions, and adjustments]]

- [[raw/stripe-issuing-credit-manage-account-obligations-obligations-transactions-adjustments-2026-11-07|November 7, 2026 capture]]
