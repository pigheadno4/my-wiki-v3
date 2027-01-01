---
title: "Stripe Financial Connections Use Cases"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/use-cases"
raw_files:
  - "stripe-financial-connections-use-cases-2026-12-29.md"
  - "stripe-financial-connections-use-cases-2026-11-07.md"
tags: [stripe, financial-connections, ach, connect]
---

## December 29, 2026 · Financial Connections use cases

Choose a Financial Connections integration based on whether you need to collect payments, facilitate payouts or access financial data. The December guide adds Canadian pre-authorized debit (PAD) payments in public preview and requires bank account verification before debiting the customer.

- For Canadian PAD, use `SetupIntent`, `PaymentIntent` or Checkout. The customer authenticates with their bank. ACH Direct Debit also lists Invoices and requires account verification. Stripe recommends an optional balance check before processing ACH payments.
- For Custom Connect payouts, use hosted onboarding or `SetupIntent`. The connected account authenticates its own bank account. ACH, Canadian PAD and Custom Connect payouts allow manual entry and microdeposit verification as a fallback. Accounts added through microdeposits provide no additional account data.
- For financial data products, `Financial Connections Sessions` can collect multiple accounts with user consent, including types incompatible with ACH. This flow has neither fallback. Most previously linked accounts can be converted to `PaymentMethod` objects. For hosted agents, Link Agent Wallet provides read-only access to permissioned data, and the company registers as a data recipient with financial institutions.

On 2026-11-07, the guide covered ACH Direct Debit, Connect payouts, financial products and hosted agents (lines 13–33). On 2026-12-29, it added Canadian PAD in public preview, its recommended integrations, mandatory verification before debit and the microdeposit fallback with its data restriction (lines 13–23 and 47–61). The existing ACH and payout verification paths, data-product restrictions and hosted-agent access conditions stayed the same (2026-11-07 lines 37–108, 2026-12-29 lines 27–45 and 63–114).

Evidence — [[raw/stripe-financial-connections-use-cases-2026-12-29|Financial Connections use cases, December 29]] · 2026-12-29 lines 13–25 for integration selection and lines 47–61 for Canadian PAD verification and fallback.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-financial-connections-use-cases-2026-12-29|December 29, 2026 · Financial Connections use cases]]

- [[raw/stripe-financial-connections-use-cases-2026-11-07|November 2026 capture]]
