---
title: "PayPal developer portal · Integrate the Commerce Cart API to build AI-powered shopping carts"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/commerce-cart-api/integrate"
raw_files:
  - "paypal-new/api/rest/integration/commerce-cart-api/integrate-2026-12-26.md"
tags: [paypal, commerce-cart]
---

## Overview

The December 26, 2026 guide shows how AI agents and LLM applications use PayPal Commerce Cart REST v1 to create, retrieve and update carts and complete purchases for customers. Partners need enabled API access, representative-enabled OAuth scopes and a connected sandbox storefront. Keep credentials and tokens out of client-side code. Verify live credentials, scopes and seller activation before launch. Confirm regional support with PayPal (lines 19–47, 1660–1694, 1723–1725).

- Verify seller support for multi-item carts. Updating `items` removes omitted items. Resolve all validation issues and missing fields before checkout. For `PAYER_ACTION_REQUIRED`, redirect the customer to the `payer-action` link (lines 102–124, 570, 800).
- Call `/complete` only for `CREATED` or `APPROVED`. Despite the general one-source instruction at line 1457, `CREATED` requires exactly one of `paypal` or `paypal_guest`, while `APPROVED` permits `{}` using the customer’s established wallet. Guest checkout requires a vaulted card ID. `COMPLETED` confirms payment and seller order creation and prevents further edits (lines 794–837, 1065–1077).
- A partner can request wallet vaulting at creation or completion with `ON_COMPLETION`. Only a successful purchase can produce a platform-owned token. Check for `VAULTED` before reuse because `FAILED` leaves the purchase complete (lines 1099–1115, 1147–1157).

## Integration detail

After HTTP `500` on `/complete`, payment may already have succeeded. Retry with the original `PayPal-Request-Id` within 72 hours. Without a key, retrieve the cart first and stop if it is `COMPLETED`. A reused completion key replays the original response even if the body changes. Correct `4xx` failures and use a new key (lines 1482, 1507–1509).

## Related

- Company [[paypal]]
- Topic [[paypal-commerce-cart]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/commerce-cart-api/integrate-2026-12-26|December 26, 2026 website snapshot]]
