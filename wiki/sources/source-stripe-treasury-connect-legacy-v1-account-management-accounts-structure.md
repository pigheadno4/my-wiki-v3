---
title: "Stripe — Treasury for platforms legacy v1 account structure"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/accounts-structure"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-accounts-structure-2026-11-07.md"
tags: [stripe, treasury-for-platforms]
---

## Overview

The November 7, 2026 guide described Connect account ownership, eligibility, financial account access and funds movement for legacy Treasury for platforms v1. Stripe warned against building new v1 integrations because v1 lacked many features introduced in Treasury for platforms v2 (L11–L17).

## Key takeaways and detail locators

- The platform needed Connect. Both the platform and its connected accounts were `Account` objects. Sellers or service providers owned their connected accounts (L17).
- The guide distinguished Accounts API versions from Treasury integration versions. Accounts v2 did not support Treasury workflows. For accounts created with Accounts v2, platforms could use Accounts v1 to manage `treasury` and `card_issuing` capabilities (L19–L21).
- Eligible connected accounts, including Custom accounts, had to operate without a Stripe-hosted dashboard. The platform had to collect requirements, bear loss liability, vet accounts for fraud, communicate terms updates, handle information requests and provide support. The guide required a minimum API version without specifying it (L23–L25).
- Stripe automatically assigned the platform a `FinancialAccount` at onboarding. Requesting `treasury` for a connected account added requirements to its `Account` object. The platform could create financial accounts for that connected account, but they remained inaccessible until the platform collected the required information from its owner (L30).
- Connect balances tracked pending and available funds separately from financial account balances. The platform could move funds between its own payments and financial account balances (L34–L41).
- The platform could use Payouts to send funds from its payments balance to its own financial account or its connected accounts’ financial accounts. It could also send funds from its financial account to connected accounts’ financial accounts. Movement between financial accounts required `OutboundPayment` objects because Transfers affected the Stripe account balance (L41–L43).

> [!warning] Contradiction
> The diagram description showed two-way movement between each account’s balances (L35). The text explicitly prohibited moving funds from a platform end-user’s financial account to that user’s connected account (L34).

## Related

- [[stripe]]
- [[stripe-treasury-for-platforms]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-accounts-structure-2026-11-07|treasury/connect/legacy/v1/account-management/accounts-structure · 2026-11-07]]
