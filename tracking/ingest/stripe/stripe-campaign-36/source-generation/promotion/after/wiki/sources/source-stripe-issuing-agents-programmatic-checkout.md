---
title: "Stripe Issuing programmatic checkout with a Shared Payment Token"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/agents/programmatic-checkout"
raw_files:
  - "stripe-issuing-agents-programmatic-checkout-2026-11-07.md"
tags: [stripe, issuing, agents, shared-payment-tokens, mpp]
---

## Overview

[[stripe|Stripe]] documents an agent paying on behalf of its business with a controlled virtual Issuing card when the seller advertises a supported programmatic protocol. MPP uses an HTTP `402` payment challenge; UCP advertises the `com.stripe.payments` handler. Browser-only sellers follow the separate virtual-card credential path. See [[source-stripe-issuing-agents|Issuing for agents]] and the distinct seller-side [[source-stripe-machine-payments-mpp-quickstart|MPP quickstart]] (raw lines 9–21 and 102–106).

## Funding and credential boundaries

The buyer starts with an Issuing Card (`ic_*`), creates a buyer-owned PaymentMethod (`pm_*`) without handling the card number or CVC, then issues a seller-scoped Shared Payment Token (`spt_*`). The seller gets the token and never receives the PaymentMethod. Issuing must be enabled and both businesses need Stripe profiles. The PaymentMethod-from-card action requires private-preview access. The guide specifies `2026-04-22.preview` for the PaymentMethod-from-Issuing and SPT requests in this flow (raw lines 23–29 and 44–77).

An authorization must satisfy both ongoing Issuing spending, category and lifecycle controls and the token's seller, amount, currency and expiry scope. It goes through the existing Issuing real-time authorization path before capture and settlement. The token remains usable until expiration, revocation or cumulative captured payments reaching `usage_limits[max_amount]`. The archived guide directs integrators to verify webhook signatures and allowlist Stripe webhook IP addresses. See [[stripe-issuing#Authorizations and transactions|Issuing authorization]] and [[stripe-shared-payment-tokens#Agent Flow|Shared Payment Tokens]] (raw lines 23–42 and 60–62).

## Issuance and presentation

The guide issues the token with `POST /v1/shared_payment/issued_tokens` and a restricted key with `shared_payment_token_write`. It describes using the account secret key only during development. The request passes the buyer's PaymentMethod ID, the seller profile under `seller_details[network_business_profile]`, and usage limits for amount in minor units, ISO currency and Unix expiry. The MPP example hands the returned token to the agent to retry the seller's challenge; other protocols define their own exchange. See the [[source-stripe-shared-payment-tokens|separately versioned token API references]] for their own fixtures and version scope (raw lines 79–106).

## Raw Sources

- [[raw/stripe-issuing-agents-programmatic-checkout-2026-11-07|November 7, 2026 capture]]
