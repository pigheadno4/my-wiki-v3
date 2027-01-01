---
title: "Stripe Financial Connections"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections"
raw_files:
  - "stripe-financial-connections-2026-12-29.md"
  - "stripe-financial-connections-2026-11-07.md"
tags: [stripe, financial-connections, ach, connect, bank-accounts]
---

## December 29, 2026 · Stripe Financial Connections

Businesses can use Stripe Financial Connections to instantly verify bank accounts for ACH or Canadian pre-authorized debit (PAD) payments and access financial data that users agree to share. Other uses include collecting accounts for Connect payouts and building data products.

The December 29 overview lists 36 business country codes for use with US and Canadian bank accounts. Canada appears as a bank account country but is absent from the business country list. Supported data includes current and available balances, owners’ names and mailing addresses, and transaction history.

On November 7, 2026, the overview named US bank accounts and ACH verification (lines 9, 15 and 56). On December 29, 2026, it also named Canadian bank accounts and Canadian PAD verification and collection (lines 9, 15 and 56–58). Both captures list the same 36 business country codes (lines 17–52).

Evidence — [[raw/stripe-financial-connections-2026-12-29|Stripe Financial Connections, December 29]] · Lines 7–11, Availability lines 13–52, Use cases lines 54–62 and Supported data types lines 64–70.

Related — [[stripe]] · [[stripe-financial-connections]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-financial-connections-2026-12-29|December 29, 2026 · Stripe Financial Connections]]

- [[raw/stripe-financial-connections-2026-11-07|November 2026 capture]]
