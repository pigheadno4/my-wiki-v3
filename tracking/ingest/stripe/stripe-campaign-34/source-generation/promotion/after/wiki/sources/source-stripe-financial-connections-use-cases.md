---
title: "Stripe Financial Connections Use Cases"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/use-cases"
raw_files:
  - "stripe-financial-connections-use-cases-2026-11-07.md"
tags: [stripe, financial-connections, ach, connect]
---

## November 2026 Financial Connections use cases

The guide distinguishes integrations that need ACH-compatible bank accounts from those that primarily need financial data. Additional financial data can be requested across the described integration paths, subject to customer consent.

| Use case | Integration path | Collection boundary |
| --- | --- | --- |
| ACH Direct Debit | SetupIntent, PaymentIntent, Checkout or Invoices. The verification section also points to Payment Element. | Verify the account before accepting a debit. The guide recommends balance data as an optional check before payment. |
| Custom Connect payouts | Hosted onboarding or SetupIntent. | The connected account authenticates its own bank account. It can optionally share ownership information for onboarding. |
| Financial data products | Standalone Financial Connections Sessions. | A session can collect multiple accounts and additional account types, including types incompatible with ACH. Request balances, ownership or transactions for the data product. |
| Hosted agent financial insights | Link Agent Wallet. | The agent gets read-only access to permissioned bank-account and credit-card data, and the business registers as a data recipient with financial institutions. |

The guide directs ACH payment and Connect payout implementations to the recommended collection flows for ACH-compatible accounts. Manual entry and microdeposits are fallback choices for ACH or Custom Connect payouts, but accounts added through microdeposits provide no additional account data. The described standalone Sessions flow for data products has neither fallback. The guide says most previously linked Accounts can be converted to PaymentMethods and separately warns that a Sessions-linked account may lack ACH compatibility.

## Related Pages

- [[stripe]]
- [[stripe-ach-direct-debit#Verification]]
- [[source-stripe-api-financial-connections-sessions-create#Example and related routes]]
- [[source-stripe-agentic-commerce-agents-link-agent-wallet#Overview]]

## Raw Sources

- [[raw/stripe-financial-connections-use-cases-2026-11-07|November 2026 capture]]
