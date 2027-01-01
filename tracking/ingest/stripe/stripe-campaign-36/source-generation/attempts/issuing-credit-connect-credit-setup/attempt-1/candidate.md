---
title: "Stripe Issuing — Set up credit for connected accounts"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/credit/connect-credit-setup"
raw_files:
  - "stripe-issuing-credit-connect-credit-setup-2026-11-07.md"
tags: [stripe, issuing, issuing-credit, connect, funding]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes extending charge-card credit to connected accounts in the [[source-stripe-issuing-credit|Issuing Credit beta]]. It lists platform registration, business details, profile, branding, and beta enablement as prerequisites. The platform selects eligible connected accounts and sets the limit and period in a `CreditPolicy`. See [[stripe-issuing#Funding]] for related Issuing funding routes (raw lines 9–44).

## Capability and policy activation

1. Request `funding_credit` in addition to `card_issuing` and `transfers` for this charge-card flow. The guide uses Account Create with a US Custom fixture for a new account and Account Update for an existing account. It says the capability can support charges up to the connected account’s credit limit when the platform Issuing account has sufficient available funds (raw lines 46–68).
2. In this specific beta guide, `funding_credit` becomes active on request and Stripe creates an **empty, inactive** policy and sends `issuing_credit_policy.created`. Keep that beta behavior scoped alongside the [[source-stripe-api-capabilities#November 2026 Connect guide to account capabilities|general Connect capabilities guide]], which separates requesting a capability from verified activation (beta guide raw lines 70–76).
3. Separately configure and activate the policy. The sample uses the connected account’s `Stripe-Account` header and `2026-10-28.preview` with `issuing_credit_beta=v1` on the guide’s `/v1/issuing/credit_policy` route. It sets limit, currency, time interval, interval count, period end, days until due, and `status=active`. For month-end, `credit_period_ends_on_days` can use 1–28, or 31 to indicate the last day of the month (raw lines 74–94).
4. The guide describes combined configuration and activation or separate actions, and names `issuing_credit_policy.updated` for policy changes. Response examples give different values for `days_until_due` and historical status, so keep those values scoped to their examples. See [[source-stripe-issuing-credit-manage-credit-terms|the separate terms guide]] for future-dated changes using `upcoming_attributes.effective_at` (setup raw lines 96–154, 160).

## Spend and obligations

After the policy becomes active, connected-account cards draw on the platform’s available spend only when the connected account’s Issuing balance is insufficient, up to the connected account’s credit limit. The guide describes an automatic decline when the account has no available funds and reaches its limit. Stripe creates a `FundingObligation` to track what the account owes throughout the period. See [[source-stripe-issuing-credit-manage-account-obligations|account obligations]] and the generic [[source-stripe-api-issuing-cards-create|Card Create reference]] for the subsequent operations (setup raw lines 154–166).

## Raw Sources

- [[raw/stripe-issuing-credit-connect-credit-setup-2026-11-07|November 7, 2026 capture]]
