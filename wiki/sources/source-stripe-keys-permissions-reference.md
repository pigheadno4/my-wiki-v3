---
title: "Stripe — API permissions reference"
type: source
date_ingested: 2026-12-20
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/permissions-reference"
raw_files:
  - "stripe-keys-permissions-reference-2026-11-07.md"
tags: [stripe, api-keys]
---

## Overview

The November 7, 2026 reference maps HTTP methods and v1 and v2 endpoint paths to recommended restricted API key (RAK) permissions. Permissions assigned when creating a key determine which resources and methods it can access. All permissions support direct API calls, but permissions marked (Direct) cannot authorize Connect call patterns.

## Key takeaways and detail locators

- **Permission scope** (L9–13). Stripe states that every API endpoint belongs to at least one RAK permission. The table identifies a recommended permission for each listed request without establishing that it is the only possible grant.
- **Request lookup** (L303–305). Match both the HTTP method and the exact path. Stripe recommends `invoice_write` for `POST /v1/invoices` and `invoice_read` for `POST /v1/invoices/create_preview`.
- **Account and Person Tokens** (L773–778). The table recommends `token_write` for `POST /v2/core/account_tokens` and `POST /v2/core/accounts/{account_id}/person_tokens`. It recommends `token_read` for GET requests to each corresponding path with `/{id}` appended.
- **PaymentIntent coverage** (`# API permissions reference`, `/v1/payment_intents` rows). The capture lists `payment_intent_read` for `GET /v1/payment_intents` and `payment_intent_write` for `POST /v1/payment_intents/{id}/capture`. It supplies no mapping for `POST /v1/payment_intents`.

## Related

- [[stripe]]
- [[stripe-api-keys]]
- [[source-stripe-api-authentication#API keys and workload identity]]

## Raw Sources

- [[raw/stripe-keys-permissions-reference-2026-11-07|keys/permissions-reference · 2026-11-07]]
