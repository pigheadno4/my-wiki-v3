---
title: "Stripe — API permissions reference"
type: source
date_ingested: 2026-12-20
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/keys/permissions-reference"
raw_files:
  - "stripe-keys-permissions-reference-2026-12-29.md"
  - "stripe-keys-permissions-reference-2026-11-07.md"
tags: [stripe, api-keys]
---

## December 29, 2026 · API permissions reference

Match the HTTP method and exact endpoint path to Stripe’s recommended permission when creating or editing a secret API key. For Accounts v2, assign the appropriate read or write permission for each configuration your integration uses.

- All permissions support direct API calls. Permissions marked `(Direct)` cannot authorize Connect call patterns.
- A POST request can use a read permission. Stripe recommends `invoice_read` for `POST /v1/invoices/create_preview` and `invoice_write` for `POST /v1/invoices`.

November 7, 2026 described restricted API keys and recommended `v2_account_storer_write` for `POST /v2/core/accounts` (L9–13, L776). December 29, 2026 describes searchable secret key permissions, lists `v2_account_merchant_write` for that request and explicitly directs readers to select permissions by configuration (L9–15, L761, L907–920). Both captures retain the Connect restriction and the invoice preview exception (November L13, L304–305, December L13, L306–307).

Evidence — [[raw/stripe-keys-permissions-reference-2026-12-29|API permissions reference, December 29]] · L9–19, L252–253, L274–277, L306–307, L757–773, L789–801, L840–845 and Accounts v2 permissions L907–920.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-keys-permissions-reference-2026-12-29|December 29, 2026 · API permissions reference]]

- [[raw/stripe-keys-permissions-reference-2026-11-07|keys/permissions-reference · 2026-11-07]]
