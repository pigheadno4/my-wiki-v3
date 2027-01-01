---
title: "Stripe Issuing — Manage connected-account obligations"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/manage-account-obligations"
raw_files:
  - "stripe-issuing-credit-manage-account-obligations-2026-12-29.md"
  - "stripe-issuing-credit-manage-account-obligations-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, connect, funding-obligations]
---

## December 29, 2026 · Manage account obligations

Stripe creates a `FundingObligation` after the platform activates the connected account’s `CreditPolicy`. It tracks cleared spend owed to the platform for each credit period and excludes pending authorizations.

- Stripe associates `issuing_credit_policy.created` with the connected account’s capability becoming `active`. At each period boundary, Stripe finalizes the previous obligation’s `amount_total` and creates a new obligation.
- The platform must separately record successful collections through `/pay`. If it closes the credit line and reports the reason before collecting in full, later recoveries cannot reduce the remaining charged-off balance.

> [!warning] Contradiction
> The December 29 guide says Stripe provides no available-credit field and gives `credit_limit_amount` minus the sum of all connected-account obligations’ `amount_outstanding` (lines 279–288). The earlier November wiki entry identifies a preview Credit Ledger `credit_available` field in the companion guide. This capture does not resolve the difference.

November 7, 2026 tied `issuing_credit_policy.created` to requesting the connected account’s capability (line 175). December 29, 2026 ties it to the capability becoming `active` (line 173). Both distinguish policy activation from policy creation and require separate repayment recording (November lines 9–11, 186–196, December lines 9–11, 184–194). The examples advance from `2026-10-28.preview` to `2026-12-16.preview`, retain `issuing_credit_beta=v1` and revise sample identifiers (November lines 92–94, 137–139, 199–205, 257–261, December lines 90–92, 135–137, 197–203, 255–259). They establish no migration requirement.

Evidence — [[raw/stripe-issuing-credit-manage-account-obligations-2026-12-29|Manage account obligations, December 29]] · Lines 9–11, 42–81, 169–194 and 218–224 cover activation, lifecycle, webhooks and repayment. Lines 279–288 and 489–509 cover available credit, refunds, disputes and declines.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes FundingObligations for connected accounts using [[source-stripe-issuing-credit|Issuing Credit]]. An activated `CreditPolicy` defines the limit and terms. A `FundingObligation` tracks what the connected account owes the platform over one credit period and includes cleared transactions. Pending authorizations are tracked separately. At the period boundary, Stripe finalizes the prior obligation total and creates a new obligation, with `issuing_funding_obligation.created` (raw lines 5–49). See [[stripe-issuing#Funding]] and the separate [[source-stripe-issuing-consumer-issuing-data-schema#Funding and consumer statements|Consumer Credit analytics scope]].

## Status and lookup

- `pending` accrues current-period spend. `unpaid` has a finalized `amount_total` and must be fully paid by `due_at`, which depends on the credit period end and CreditPolicy `days_until_due`. `past_due` follows an unmet due date. `charged_off` follows the program’s verified written schedule, and collection can continue in that state. Stripe might report past-due or charged-off obligations to bank partners. `needs_refund` is a negative total when refunds or won disputes exceed spend and the platform owes the connected account. The diagram also includes changes away from `paid` (raw lines 51–83 and 180–188).
- The connected-account List example that purports to retrieve the current period uses only `limit=1` and displays an `unpaid` obligation. The separate `past_due` example includes a status filter. These requests use the connected account header and `2026-10-28.preview` with `issuing_credit_beta=v1`. The Transaction List example filters `funding_obligation_for_account` and illustrates separate account and platform obligation IDs. See [[source-stripe-api-issuing-transactions-object#Links and optional fields|the separate Transaction object links]] for general schema (obligation guide raw lines 85–169).
- The guide lists `issuing_credit_policy.created` and `issuing_credit_policy.updated` for program policy changes, and `issuing_funding_obligation.created` and `issuing_funding_obligation.updated` for obligation creation and status, amount, or repayment changes (raw lines 171–178).

## Collection and repayment recording

The platform collects repayment from the connected account and separately records successful payments on the FundingObligation. The guide says Stripe Payments APIs do not automatically update the obligation. It shows `/pay` with incremental `amount`, which increases `amount_paid` and reduces `amount_outstanding`. Full payment sets `paid` from `unpaid`, `past_due`, or `charged_off` and triggers `issuing_funding_obligation.updated`. The same `/pay` route uses `amount_paid` to correct the recorded total. Metadata uses a separate update example that also emits the obligation updated event (raw lines 180–279).

The guide’s charged-off example permits recording later collections before the platform closes the credit line and reports the reason. If the platform closes the line and reports the reason before full collection, the remaining charged-off outstanding amount persists and later collections cannot be applied to reduce it (raw lines 190–222).

## Available credit and flow of funds

- In this workflow, available credit is `credit_limit_amount` minus the sum of `amount_outstanding` across the connected account’s FundingObligations. The guide describes it alongside available Issuing balance. It cites exceeding available credit or both available platform and connected-account Issuing balances being zero as potential decline causes. See [[source-stripe-issuing-credit-available-credit|the dedicated available-credit guide]] (obligation guide raw lines 281–290, 506–511).

> [!warning] Contradiction
> The November 2026 account-obligations guide says it supplies no available-credit field and gives the calculation above. The companion [[source-stripe-issuing-credit-available-credit#Overview|available-credit guide]] recommends the preview Credit Ledger field. The captures leave the difference unresolved (account-obligations raw lines 281–290, available-credit raw lines 9–35).

- The platform-funded example describes a hold reserving funds in the platform’s Issuing balance at authorization. The guide says Stripe transfers funds to the connected Issuing account before capture and creation of the Issuing Transaction, then releases the platform hold. The obligation accrues the cleared transaction (raw lines 38–41, 329, 368 and 441–489). The guide also says the transfer and transaction-creation flow can apply when there was no original authorization and connected-account funds are insufficient. See [[source-stripe-issuing-credit-obligation-adjustments|the separate adjustments guide]] for its accounting detail (account obligations raw lines 292–489).
- If Stripe determines a refunded purchase was funded by the connected account, it credits that account’s balance. For platform-funded spend, the guide describes reducing the connected account’s obligation and transferring the refund back to the platform. Lost disputes produce no credit. Won disputes follow the refund-style treatment. Refunds exceeding spend can make the obligation total negative (raw lines 491–504).

## Related raw references

- [[raw/stripe-issuing-credit-manage-account-obligations-obligation-payments-2026-11-07|Obligation payments]] — Dated companion selector for repayment collection and obligation recording.

## Raw Sources

- [[raw/stripe-issuing-credit-manage-account-obligations-2026-12-29|December 29, 2026 · Manage account obligations]]

- [[raw/stripe-issuing-credit-manage-account-obligations-2026-11-07|November 7, 2026 capture]]
