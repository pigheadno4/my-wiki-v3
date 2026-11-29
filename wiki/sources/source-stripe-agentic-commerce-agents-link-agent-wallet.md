---
title: "Stripe — Link Agent Wallet"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-2026-11-07.md"
tags: [stripe, link, agent-wallet, oauth, agentic-commerce]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide describes Link Agent Wallet for agent payments and financial insights. For a specific purchase, the agent creates a spend request. The customer approves it and Link returns a one-time payment credential. Financial insights read transactions, balances and account details from the accounts the customer chooses to share. One integration can request either or both capabilities through its scopes.

The guide lists agent payments for US and Canadian customers and financial insights for US customers. The agent’s business and the sellers can be outside those countries. These are dated product statements (raw lines 11–38). The separate [[stripe-link-cli|Link CLI concept]] records the US-only scope of its retained `0.13.0` baseline. The November product guide does not version its availability table to that package.

## API, tools and authorization

- Use a customer-specific OAuth access token for the Link API at `api.link.com`. Stripe secret and restricted keys do not authenticate this API. OAuth uses `login.link.com`, and the CLI and SDKs read the token from `LINK_ACCESS_TOKEN`. Stripe server-side SDKs do not cover these endpoints.
- The CLI handles authentication, token storage and refresh, and polling. The TypeScript SDK covers API resources and leaves authentication and credential storage with the application. The guide also lists Go and Python SDKs. This published SDK guidance is separate from the privately implemented SDK in the retained Link CLI repository record.
- Financial insights require a Stripe account registered for Financial Connections. Its publishable key starts the authorization flow. Agent payments do not require a Stripe account. The guide says registering an OAuth client improves the approval prompt. With a hosted agent, the business becomes a data recipient responsible for handling financial information inside its application (raw lines 40–52).

## Related

- [[stripe-agentic-commerce]] covers other agent commerce flows.
- [[stripe-shared-payment-tokens]] covers scoped payment credentials.

## Detail locators

- Use cases and install choices appear at raw lines 11–29. Authentication boundaries and financial data responsibility appear at raw lines 40–52. Raw lines 54–58 link to OAuth and spend setup.

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-2026-11-07|Stripe Link Agent Wallet guide, captured November 7, 2026]]
