---
title: "Stripe Issuing — Manage connected-account credit terms"
type: source
date_ingested: 2026-12-17
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/manage-credit-terms"
raw_files:
  - "stripe-issuing-credit-manage-credit-terms-2026-12-29.md"
  - "stripe-issuing-credit-manage-credit-terms-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, credit-policy, connect]
---

## December 29, 2026 · Manage credit terms

Stripe documents connected-account `CreditPolicy` creation and `issuing_credit_policy.created` when the funding capability becomes `active`. Platforms can change credit limits immediately, schedule credit periods or withdraw Issuing funding support.

- Lowering `credit_limit_amount` below existing spend can cause immediate authorization declines. Schedule period changes through `upcoming_attributes` with `effective_at` at 00:00 UTC. Stripe recommends notifying the connected account, and the platform’s Collections and Servicing Policy might require it. At activation Stripe applies the changes, finalizes the current `FundingObligation` and creates the next one.
- Deactivation and subsequent `funding_credit` revocation each require a nonnegative connected-account balance. Deactivation is reversible. Stripe declines authorizations if funds are insufficient and continues `FundingObligation` updates for 31 days because earlier authorizations can still be captured. Re-requesting the capability for the same account requires no renewed terms acceptance. With `card_issuing` still active, the platform can issue cards but must fund the connected account’s Issuing balance for card use.

November 7, 2026 line 177 associated policy creation with requesting the capability. December 29, 2026 line 177 associates it with the capability becoming `active`. Both tie `issuing_credit_policy.created` to policy creation and `issuing_credit_policy.updated` to policy updates (lines 177–178). The CreditPolicy examples moved from `2026-10-28.preview` to `2026-12-16.preview` with `issuing_credit_beta=v1` retained. Account placeholders and the sample `effective_at` input changed, while the 00:00 UTC requirement remained (both captures, lines 18–19, 58–66, 129–130, 166–168).

Evidence — [[raw/stripe-issuing-credit-manage-credit-terms-2026-12-29|Manage credit terms, December 29]] · December 29, 2026 lines 45–51, 66, 97–120, 124, 157–171 and 173–178.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes changing credit limits and periods and removing platform-funded spend in the [[source-stripe-issuing-credit|connected-account Issuing Credit beta]]. Its CreditPolicy examples use the singular `/v1/issuing/credit_policy` route with the connected account’s `Stripe-Account` header and `2026-10-28.preview` with `issuing_credit_beta=v1`. See [[stripe-issuing#Funding]] and [[source-stripe-issuing-credit-connect-credit-setup#Capability and policy activation|the separate policy setup guide]] (terms raw lines 5–20).

## Immediate limits and scheduled periods

- Updating `credit_limit_amount` takes effect immediately and triggers `issuing_credit_policy.updated`. Reducing the limit can cause immediate declines when the connected account has already spent more than the new limit (raw lines 11–47).
- A period change uses `upcoming_attributes` and the required `effective_at` timestamp at 00:00 UTC. The guide recommends notifying the connected account, and says a Collections and Servicing Policy may require it. At activation Stripe applies the upcoming fields, emits the policy update event, finalizes the former period’s obligation, and creates a new obligation for the new terms. See [[source-stripe-issuing-credit-manage-account-obligations#Status and lookup|the separate obligation lifecycle]] (terms raw lines 49–120).

## Temporary deactivation and capability revocation

- Set the CreditPolicy inactive to temporarily stop platform Issuing support. The connected account must have a zero or positive balance. Authorizations decline when the connected account has insufficient funds. The guide says the policy can later be reactivated and names `issuing_credit_policy.updated` for deactivation (raw lines 122–157).
- The guide describes continued FundingObligation updates during the next 31 days after deactivation for clearing of authorizations made before deactivation. See [[stripe-issuing#Authorizations and transactions]] and [[source-stripe-api-issuing-transactions#Transaction events|the separate Transaction API events]] for general lifecycle scope (terms raw line 157).
- To revoke funding support, first deactivate the CreditPolicy and verify a nonnegative connected-account balance. The dated v1 Account Update example sets `capabilities[funding_credit][requested]=false`. The guide says re-requesting that capability for the **same** connected account does not require reacceptance of terms. If `card_issuing` remains active, cards can still be issued, and the connected Issuing balance must be funded for card use (raw lines 159–171).

The guide lists `issuing_credit_policy.created` when the policy is created and `issuing_credit_policy.updated` for later changes (raw lines 173–178).

## Raw Sources

- [[raw/stripe-issuing-credit-manage-credit-terms-2026-12-29|December 29, 2026 · Manage credit terms]]

- [[raw/stripe-issuing-credit-manage-credit-terms-2026-11-07|November 7, 2026 capture]]
