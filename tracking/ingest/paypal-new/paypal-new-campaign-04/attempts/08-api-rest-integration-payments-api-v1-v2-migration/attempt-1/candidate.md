---
title: "PayPal developer portal · Payments API v1 → v2 integration upgrade guide"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/payments-api/v1-v2-migration"
raw_files:
  - "paypal-new/api/rest/integration/payments-api/v1-v2-migration-2026-12-26.md"
tags: [paypal, developer-integration]
---

## Overview

PayPal’s December 26, 2026 guide helps developers migrate existing server-side integrations from deprecated Payments v1 to Orders v2 and Payments v2. It specifies no SDK version. Configure separate sandbox and live OAuth credentials and test with sandbox buyer and seller accounts. Platform fees or disbursement mode require PayPal Complete Payments Platform enrollment. Partners acting for sellers must send `PayPal-Auth-Assertion` on captures and refunds (lines 33–39, 609).

After buyer approval, the server replaces v1 `execute` with Orders v2 capture for `sale` or authorization for `authorize`. The latter requires a separate Payments v2 capture (lines 449–508). List Payments moves to Transaction Search, which has a different query and response model (lines 898–923).

The limited-release `intent: order` AS2 flow requires Account Manager enablement. It supports PayPal checkout only and excludes multiple sellers and Connected, Managed and Embedded Path partners. The server must authorize before capture. Authorization leaves the order `SAVED` until a final capture with `final_capture: true` makes it `COMPLETED` (lines 611–660).

The general warning includes void among minimal JSON responses, but the operation table specifies `204 No Content` by default for authorization void (lines 45, 793–799). Keep IPN listeners until webhooks are live and verified. Verify signatures before processing and distinguish `CHECKOUT.ORDER.APPROVED` from `PAYMENT.CAPTURE.COMPLETED` (lines 662–693).

## Integration detail

The guide gives `PayPal-Request-Id` a 30-day retention window in v1 and a six-hour default in v2, extendable to 72 hours by Account Manager agreement. Retrying after expiry risks a duplicate charge without an expiry warning (lines 879–887).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/payments-api/v1-v2-migration-2026-12-26|December 26, 2026 website snapshot]]
