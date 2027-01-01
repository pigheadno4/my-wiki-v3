---
title: "Stripe — Link Agent Wallet OAuth for Hosted Agents"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-12-29.md"
  - "stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-11-07.md"
tags: [stripe, link, agent-wallet, oauth, authorization]
---

## December 29, 2026 · Authorize your agent with Link Agent Wallet

Register a confidential OAuth application in the Stripe Dashboard in live mode and obtain Stripe approval before requesting access to a customer’s Link account for a hosted agent. The guide requires a Stripe account and customers based in the US or Canada, with financial insights limited to US customers.

- Register 1 to 10 unique HTTPS redirect URIs with paths and match each callback exactly. Request only approved scopes. Payments require `payment_methods.agentic`. External account data requires Financial Connections data access registration, and financial insights require matching scopes and `authorization_details`.
- Keep the client secret and refresh tokens server-side. Validate `state`, exchange the single-use code within 10 minutes and check the actual grant. Refresh before expiry, save each replacement refresh token immediately and revoke the grant and delete local tokens on disconnect.

> [!warning] Contradiction
> The parameter table calls PKCE optional but recommended for confidential clients. The security requirements say to always send PKCE with `code_challenge_method=S256` (lines 67–68 and 172).

On November 7, 2026, the guide directed developers to apply through a form and receive credentials from Stripe (lines 21–26). On December 29, 2026, it documents live-mode Dashboard registration, Stripe review, credential retrieval after approval and reauthorization for changed scopes (lines 21–47). Customer geography, exact callback matching and the single-use 10-minute code exchange remain unchanged (November 7 lines 15–16, 24 and 77–80, December 29 lines 15–16, 28 and 97–99).

Evidence — [[raw/stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-12-29|Authorize your agent with Link Agent Wallet, December 29]] · December 29, 2026 lines 11–47 cover eligibility, registration and review, 59–85 cover parameters and scopes, 87–143 cover callback, exchange and rotation, and 145–177 cover token use, revocation and security.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 [[stripe|Stripe]] guide covers the authorization-code flow for a hosted agent accessing a customer’s Link account. The hosted flow uses a registered confidential OAuth client with exactly registered redirect URIs and server-side credentials. This guide lists a Stripe account as a prerequisite for this hosted setup and scopes customers to the US or Canada, with financial insights limited to US customers. The separate Link Agent Wallet overview says agent payments generally do not require a Stripe account. Keep the prerequisite scoped to this hosted guide (raw lines 9–30 and product overview raw line 48).

## Authorization and token lifecycle

- Request only needed scopes. Payments require `payment_methods.agentic`. Financial insights require matching `financial_insights` scopes and `authorization_details`. Use the actual granted scopes and authorization details from the token response because a customer may approve a subset.
- Use an exact registered callback and validate `state`. Exchange the single-use authorization code within 10 minutes. A customer decline or scope ineligibility returns an error to the callback. The parameter table calls PKCE optional but recommended for confidential clients. The security section directs integrations to always send PKCE. Use `S256` when sending a challenge, since other methods are rejected.
- The exchange and refresh examples send the Stripe **publishable key** as the Authorization bearer and the OAuth client secret in the body to `login.link.com`. Refresh before the access token expires. Each refresh rotates the refresh token and invalidates the previous one, so persist the replacement immediately.
- On disconnect, revoke the refresh token and delete local tokens. Revoking the refresh token ends the grant and invalidates access tokens from it. Keep client secrets and refresh tokens on the server.

## Detail locators

- Authorization parameter and scope tables are at raw lines 32–66. Callback and token exchange are at raw lines 68–109. Rotation, environment-variable guidance and revocation are at raw lines 111–149. Security requirements are at raw lines 151–158.
- [[stripe-link-cli]] and [[source-github-link-cli]] describe the separate versioned CLI device-code flow.

## Raw Sources

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-12-29|December 29, 2026 · Authorize your agent with Link Agent Wallet]]

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-11-07|Stripe Link Agent Wallet hosted OAuth guide, captured November 7, 2026]]
