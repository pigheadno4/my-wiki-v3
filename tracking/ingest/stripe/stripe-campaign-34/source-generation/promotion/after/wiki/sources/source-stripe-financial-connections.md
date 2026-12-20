---
title: "Stripe Financial Connections"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections"
raw_files:
  - "stripe-financial-connections-2026-11-07.md"
tags: [stripe, financial-connections, ach, connect, bank-accounts]
---

## November 2026 Stripe Financial Connections overview

The November 7 [[stripe]] overview describes access to user-permissioned financial account data. It groups use cases into verifying bank accounts for ACH Direct Debit, collecting accounts for Connect payouts, and building data products. It also describes Link as a way to save and reuse bank account details across Stripe businesses. The listed data types are current and available balances, account owners' names and mailing addresses, and transaction history (raw lines 5–11 and 54–68).

### Business and bank account geography

The captured availability list names 36 business country codes for use with **US bank accounts**. The business and bank account geographies are separate. See the exact country list at raw lines 13–52. The overview routes to detailed setup, testing and event material separately (raw lines 70–78).

## Related Pages

- [[source-stripe-api-financial-connections-accounts#Overview|Financial Connections Accounts API]]
- [[source-stripe-api-financial-connections-sessions-create#Permissions and client return|Session Create permissions]]
- [[source-stripe-financial-connections-fundamentals#November 2026 Financial Connections integration fundamentals|Integration fundamentals]]
- [[source-stripe-financial-connections-ach-direct-debit-payments#November 2026 Financial Connections for ACH Direct Debit|ACH Direct Debit]]
- [[source-stripe-connect-payouts-bank-accounts#November 2026 Financial Connections for Connect payouts|Connect payouts]]
- [[source-stripe-financial-connections-testing#November 2026 Financial Connections testing|Testing]]

## Raw Sources

- [[raw/stripe-financial-connections-2026-11-07|November 2026 capture]]
