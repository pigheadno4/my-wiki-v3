---
title: "Stripe — Link Agent Wallet OAuth for Hosted Agents"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/agentic-commerce/agents/link-agent-wallet/oauth"
raw_files:
  - "stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-11-07.md"
tags: [stripe, link, agent-wallet, oauth, authorization]
---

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

- [[raw/stripe-agentic-commerce-agents-link-agent-wallet-oauth-2026-11-07|Stripe Link Agent Wallet hosted OAuth guide, captured November 7, 2026]]
