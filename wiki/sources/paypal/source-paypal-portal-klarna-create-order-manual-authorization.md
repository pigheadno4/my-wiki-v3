---
title: "PayPal · Klarna · Create an order for manual authorization"
type: source
date_ingested: 2027-01-01
original_format: webpage
canonical_url: "https://developer.paypal.com/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization"
raw_files:
  - "paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization-2027-01-01.md"
tags: [paypal, apm, klarna, orders-api, authorization]
---

## Overview

Manual Klarna checkout requires an authorization call after buyer approval. The limited-release guide supports both immediate and deferred submission of the payment source (lines 16–32, 258–274).

## Key takeaways

- Create with `POST /v2/checkout/orders`, `intent=AUTHORIZE`, purchase units, amount and currency. The examples use `PayPal-Request-Id` for idempotency (lines 23–42, 260, 468–471).
- Wait for `APPROVED`, authorize, then call `POST /v2/payments/authorizations/{authorization_id}/capture` using the ID from that authorization response. Send confirmation after capture (lines 27–32, 269–274).

## Details

With Klarna details present at creation, expect `PAYER_ACTION_REQUIRED` and `payer-action`. Without them, the initial order is `CREATED` with `approve`. The guide allows adding the source through `confirm-payment-source` or at authorization (lines 264–274, 489–494).

The create-order table marks country, both name components, billing address, experience context and locale as required within the Klarna object. The sample uses `authorization_expiry` and puts redirects in `experience_context`. The table names `expiration_time` and lists redirects under `application_context` (lines 108–137, 473–483). Check these paths when adapting the example. The create request uses `email_address` and `GB` (lines 113–125). The [[source-paypal-portal-klarna-authorize-payment|authorize request]] uses `email` and `UK` (lines 40–52). The examples cover different operations.

> [!warning] Contradiction · Manual default
> Line 469 permits omission or `NO_INSTRUCTION` for manual authorization. The [[source-paypal-portal-klarna-create-order-auto-authorization|automatic guide]] also permits omission on line 468. Only the explicit values distinguish the two instructions unambiguously.

## Related

- Companies: [[paypal]]
- Concepts: [[paypal-klarna]], [[paypal-apm]]
- [[source-paypal-portal-klarna-create-order|Choose the order flow]]

## Raw Sources

- [[raw/paypal-new/limited-release/alternative-payment-methods/klarna/accept-klarna-payments/create-order/create-order-manual-authorization-2027-01-01|Klarna · Create an order for manual authorization · January 1, 2027]] — PayPal Developer, limited release
