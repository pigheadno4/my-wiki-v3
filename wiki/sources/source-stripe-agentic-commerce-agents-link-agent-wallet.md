---
title: "Stripe — Link Agent Wallet"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-2026-12-29.md"
  - "stripe-agentic-commerce-agents-link-agent-wallet-2026-11-07.md"
tags: [stripe, link, agent-wallet, oauth, agentic-commerce]
---

## December 29, 2026 · Link Agent Wallet

An agent can pay from a customer-funded Link balance without further approval for purchases at or below the customer’s approval threshold. In the separate spend-request flow, the customer approves a specific purchase and Link returns a one-time payment credential for the agent to use.

- Requested scopes determine which capabilities the integration can combine. The guide lists agent payments for US and Canadian customers and financial insights for US customers. The integrating business and sellers can be elsewhere.
- The Link API uses a customer-specific OAuth token. Agent payments require no Stripe account. Reading financial data from accounts the customer shares requires a Stripe account registered for Financial Connections. A hosted agent makes the company responsible for handling that data in its application.

November 7, 2026 described either or both of two capabilities, approved spend requests and financial insights (lines 15–18). December 29, 2026 adds customer-funded Link balance payments with an inclusive approval threshold and allows any combination of capabilities within the requested scopes (lines 15–19). The midnight ticket purchase is an example. The original spend-request and financial insights flows remain unchanged.

Evidence — [[raw/stripe-agentic-commerce-agents-link-agent-wallet-2026-12-29|Link Agent Wallet, December 29]] · December 29, 2026, lines 15–19 for payment approval and scopes, 36–39 for customer countries and 43–53 for authentication and data responsibility.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-2026-12-29|December 29, 2026 · Link Agent Wallet]]

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-2026-11-07|Stripe Link Agent Wallet guide, captured November 7, 2026]]
