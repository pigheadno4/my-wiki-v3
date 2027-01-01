---
title: "Stripe Financial Connections for ACH Direct Debit"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/ach-direct-debit-payments"
raw_files:
  - "stripe-financial-connections-ach-direct-debit-payments-2026-12-29.md"
  - "stripe-financial-connections-ach-direct-debit-payments-2026-11-07.md"
tags: [stripe, financial-connections, ach, verification, payment-methods]
---

## December 29, 2026 · Collect a bank account to use ACH Direct Debit payments with account data

Verify the customer’s bank account before initiating an ACH Direct Debit. Stripe recommends the default `automatic` method because instant verification is unavailable for some accounts, but customers who use the manual microdeposit fallback cannot share additional account data.

- `automatic` allows manual entry and microdeposit verification, which takes 1 to 2 business days. `microdeposits` uses only that route. With `instant`, failed verification prevents payment or setup with that account. Offer another payment method when the `PaymentIntent` or `SetupIntent` reaches `requires_payment_method`.
- Hosted ACH flows default to Financial Connections. Businesses using non-hosted integrations must complete additional steps such as Nacha mandate collection. For additional data, activate Financial Connections, submit the Dashboard application and obtain approval.
- For non-Connect ACH with dynamic payment methods, configure permissions in the Dashboard or override them through the API. When passing `payment_method_types` directly, specify permissions on every call. For data refreshes and retrieval, expand the `PaymentIntent`’s `payment_method` and read `us_bank_account.financial_connections_account`. Manual fallback leaves it `null`.

On November 7, 2026, Stripe described the three verification methods and the manual fallback’s data limits (lines 24–32). On December 29, 2026, Stripe retained those choices and clarified why it recommends `automatic`, the 1 to 2 business days needed for microdeposit verification, and how to handle failed `instant` verification (lines 24–38). The permission rules and account ID lookup remained the same (November 7, lines 56–100 and 108–132, December 29, lines 62–106 and 114–138).

Evidence — [[raw/stripe-financial-connections-ach-direct-debit-payments-2026-12-29|Collect a bank account to use ACH Direct Debit payments with account data, December 29]] · December 29, 2026, Enable Financial Connections, lines 24–49, Request access to additional account data, lines 62–102, and Finding the Financial Connections Account ID, lines 114–138.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-financial-connections-ach-direct-debit-payments-2026-12-29|December 29, 2026 · Collect a bank account to use ACH Direct Debit payments with account data]]

- [[raw/stripe-financial-connections-ach-direct-debit-payments-2026-11-07|November 2026 capture]]
