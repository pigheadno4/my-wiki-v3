---
title: "Stripe Financial Connections — Financial insights for agents"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/financial-connections/agents/financial-insights"
raw_files:
  - "stripe-financial-connections-agents-financial-insights-2026-11-07.md"
tags: [stripe, financial-connections, link, oauth, agentic-commerce]
---

## November 2026 Financial Connections insights for agents

The November 7 [[stripe]] guide covers permissioned transaction, balance and account details for US consumers using Link Agent Wallet and the Link CLI. Register as a Financial Connections data recipient in the Stripe account whose publishable key starts OAuth. Data retrieval uses `api.link.com`. Without Financial Connections registration, the agent can request only `read_link_transactions`. The `read_external_transactions`, `read_balances` and `read_source_details` actions require registration (raw lines 9–30 and 62–71).

### Request and verify access

Pass URL-encoded JSON `authorization_details` with type `source` and the needed actions in the OAuth request. The read-only example uses `userinfo:read`; the payment example adds `payment_methods.agentic`. The separate hosted OAuth guide lists matching `financial_insights` scopes, says Link reconciles the two forms, and directs callers to inspect the grants actually returned. The customer chooses which accounts to share and whether to share future Link accounts (insights raw lines 32–71; hosted OAuth raw lines 44–66 and 99–109).

### Query sources, transactions and balances

- **Sources:** `sources list` exposes eligibility, `granted_actions` and external connection status. Sources use `card` and `bank_account` rather than payment-method field names (raw lines 73–113).
- **Transactions:** `transactions list` has inclusive date filters, origin, repeatable source filters, forward and backward cursors, and a limit of 1–100. Continue while `has_more` is true, using the last ID for the next page. Category can be null and settlement status is open-ended (raw lines 115–180).
- **Balances:** `balances list` distinguishes cash posted/current from available and credit posted/current from used, which includes pending charges. Values use currency minor units. The USD example uses cents (raw lines 182–219).

### Pending data and revocation

A new connection may return `202` with `external_data_retrieval_pending`. Retry after a few seconds; the guide calls 30 seconds typical. Revoked account access returns an authorization error and requires the customer to reconnect if they want access restored. The captured guide says no sandbox is available and describes testing with live accounts and production OAuth (raw lines 221–232 and 246–261).

## Related Pages

- [[source-stripe-agentic-commerce-agents-link-agent-wallet#API, tools and authorization|Link Agent Wallet tools]]
- [[source-stripe-agentic-commerce-agents-link-agent-wallet-oauth#Authorization and token lifecycle|Hosted OAuth]]
- [[source-github-link-cli#Financial Insights in `0.13.0`|Link CLI Financial Insights in 0.13.0]]
- [[source-stripe-financial-connections#November 2026 Stripe Financial Connections overview|Financial Connections product overview]]

## Raw Sources

- [[raw/stripe-financial-connections-agents-financial-insights-2026-11-07|November 2026 capture]]
