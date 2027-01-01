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

PayPal’s December 26, 2026 guide covers server-side migration from deprecated Payments v1 to Orders v2 and Payments v2. It specifies no SDK version. Use separate sandbox and live OAuth credentials and sandbox buyer and seller accounts. Platform fees or disbursement mode require PayPal Complete Payments Platform enrollment. Partners acting for sellers need `PayPal-Auth-Assertion` for captures and refunds (lines 33–39, 609).

After buyer approval, the server replaces `execute` with Orders v2 capture for `sale` or authorization for `authorize`, followed in the latter case by Payments v2 capture. List Payments moves to Transaction Search with a different query and response model (lines 449–508, 898–923).

Unlike v1’s effectively final default, Payments v2 authorization capture defaults `final_capture` to `false`. Set it to `true` on the final capture or the authorization remains open, risking unexpected buyer balance holds (lines 801–811, 1047–1053).

Order and authorization captures, order authorization and capture refunds return minimal responses by default. Send `Prefer: return=representation` for full data, including capture IDs and fees. Despite the general minimal-response warning, authorization void defaults to `204 No Content`. Order PATCH returns 204 regardless of that header (lines 45, 483, 783–799).

Limited-release AS2 `intent: order` requires Account Manager enablement and PayPal-only checkout. It excludes multiple sellers and Connected, Managed and Embedded Path partners. Authorize before capture. The AS2 order remains `SAVED` after authorization and reaches `COMPLETED` only after capture with `final_capture: true` (lines 611–660).

Keep IPN listeners until webhooks are live and verified. Verify signatures before processing. Distinguish `CHECKOUT.ORDER.APPROVED` from `PAYMENT.CAPTURE.COMPLETED` (lines 662–693).

## Integration detail

The guide gives `PayPal-Request-Id` a 30-day retention window in v1 and a six-hour default in v2, extendable to 72 hours by Account Manager agreement. Retrying after expiry risks a duplicate charge without an expiry warning (lines 879–887).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/payments-api/v1-v2-migration-2026-12-26|December 26, 2026 website snapshot]]
