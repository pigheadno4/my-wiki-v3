---
title: "Stripe — Working with balances and transactions in Treasury for platforms legacy v1"
type: source
date_ingested: 2026-12-26
original_format: webpage
canonical_url: "https://docs.stripe.com/treasury/connect/legacy/v1/account-management/working-with-balances-and-transactions"
raw_files:
  - "stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions-2026-11-07.md"
tags: [stripe, treasury-transactions]
---

## Overview

The November 7, 2026 guide explained how financial account balances, platform reserves, transactions and transaction entries worked in Treasury for platforms legacy v1. Stripe warned against building new v1 integrations and pointed to Treasury for platforms v2 (L9–L13).

## Key takeaways and detail locators

- A financial account had a separate balance from its platform or connected account. `cash` was spendable immediately. `outbound_pending` held funds for pending outbound flows. When retrieving the financial account by ID, the guide required the `Stripe-Account` header for a connected account and instructed platforms to omit it for their own financial accounts (L13–L23).

> [!warning] Contradiction
> The guide described `inbound_pending` as reserved for future use and always zero (L20), yet its transaction and entry examples each showed an `inbound_pending` change of 10000 (L133–L137, L375–L380). The examples did not establish that inbound pending funds were available in practice.

- The platform was responsible for restoring a connected account’s negative financial account balance to 0 USD. Stripe immediately held an equivalent amount in the platform’s connected reserve, funded from its payments balance, and released the reserve as the deficit shrank. After 180 days in deficit, Stripe moved reserve funds to bring the financial account back to zero (L50–L54).
- Each transaction represented a change to one balance in one currency. The guide reported USD-only support. An `open` transaction changed sub-balances while its amount remained projected. A nonzero amount led to `posted`, affecting the current balance. A zero amount with all sub-balance amounts zero led to `void`, with no current balance impact (L58–L68, L109–L113, L125–L131).
- The guide described a transaction as immutable when `void` or when `posted` with `inbound_pending` equal to zero (L109–L113). Separately, it ruled out additional entries for a `void` transaction or a `posted` transaction whose entire `balance_impact` was on `cash` (L309–L311).
- A transaction aggregated individual entries. In the 10 USD outbound payment example, the first entry moved funds from `cash` to `outbound_pending`. Posting added a second entry that deducted the held funds (L214–L245, L255–L300). An entry’s `effective_at` marked when it affected or would affect the balance. The example labeled it `effective` if that time had passed and `scheduled` otherwise (L329–L336, L369–L375).
- Both GET list endpoints required `financial_account`. The prose placed it in the request body, while the `curl -G` examples supplied it as a query parameter. Both lists defaulted to creation order and allowed at most one optional time filter, with matching `order_by` (L166–L205, L386–L418).
- Transactions could be filtered by `status`, `flow` and either `created` or `status_transitions.posted_at`. Ordering by `posted_at` required `status=posted`, and filtering by posting time required both settings (L166–L191). Entries could be filtered by `transaction` and either `created` or `effective_at` (L386–L406).
- The guide directed webhook users to the initiating money movement objects because transactions and entries had no webhooks of their own (L208–L210, L421–L423).
- The transaction example marked `treasury.current_balance_amount` for future removal, gave no cutoff date and advised against using it in new integrations (L140–L147).

## Related

- [[stripe]]
- [[stripe-treasury-transactions]]

## Raw Sources

- [[raw/stripe-treasury-connect-legacy-v1-account-management-working-with-balances-and-transactions-2026-11-07|treasury/connect/legacy/v1/account-management/working-with-balances-and-transactions · 2026-11-07]]
