---
title: "Stripe Financial Connections for ACH Direct Debit"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/ach-direct-debit-payments"
raw_files:
  - "stripe-financial-connections-ach-direct-debit-payments-2026-11-07.md"
tags: [stripe, financial-connections, ach, verification, payment-methods]
---

## November 2026 Financial Connections for ACH Direct Debit

The November 7 [[stripe]] guide requires bank account verification before ACH Direct Debit. Financial Connections is the default for hosted ACH flows. The `automatic` verification method includes manual entry and microdeposit fallback. `instant` uses Financial Connections without that fallback, and `microdeposits` uses manual entry and microdeposit verification only. Manual entry and microdeposit verification do not grant balances, ownership or transactions. Direct integrations have additional steps such as collecting a Nacha mandate. The guide recommends attaching a Customer with email and phone to retrieve previously linked accounts later and simplify authentication (raw lines 9–54).

### Additional account data

After activating Financial Connections, submit the application from Dashboard settings and obtain approval before using additional account data. For non-Connect ACH using dynamic payment methods, request data in ACH Dashboard settings or override with API permissions. Account and routing numbers are required for ACH debits, and other data types are optional. When explicitly passing `payment_method_types`, include the Financial Connections data permissions on every API call. The guide's Checkout example shows the permissions but omits `payment_method_types` itself (raw lines 56–106).

### Resolve the account ID from the payment

For refresh and retrieval, expand the PaymentIntent's `payment_method` and read `us_bank_account.financial_connections_account`. If the customer used the manual-entry fallback, this field is null (raw lines 108–132).

## Related Pages

- [[stripe-ach-direct-debit#Verification|ACH verification]]
- [[source-stripe-ach-direct-debit#Timing and verification|ACH timing and verification]]
- [[source-stripe-api-financial-connections-sessions-create#Permissions and client return|Separate Financial Connections Session Create]]
- [[source-stripe-financial-connections#November 2026 Stripe Financial Connections overview|Financial Connections overview]]

## Raw Sources

- [[raw/stripe-financial-connections-ach-direct-debit-payments-2026-11-07|November 2026 capture]]
