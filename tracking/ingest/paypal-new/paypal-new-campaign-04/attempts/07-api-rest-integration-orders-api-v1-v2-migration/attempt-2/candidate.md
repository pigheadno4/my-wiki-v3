---
title: "PayPal developer portal · Orders API v1 → v2 integration upgrade guide"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration/orders-api/v1-v2-migration"
raw_files:
  - "paypal-new/api/rest/integration/orders-api/v1-v2-migration-2026-12-26.md"
tags: [paypal, developer-integration]
---

## Overview

PayPal’s December 26, 2026 guide covers developers migrating existing server-side Orders REST API v1 integrations to v2. OAuth 2.0 remains unchanged. Test with sandbox credentials and sandbox buyer and seller accounts. Use separate live credentials for production (lines 23–34, 789, 809–810).

- Replace v1 `SALE` with `CAPTURE`. After buyer approval, the server replaces v1 `/pay` with Orders v2 `/capture` or `/authorize` according to intent. Authorization returns an authorization ID. To capture the authorized payment, the server makes a separate Payments v2 capture call using that ID. Buyer approval alone does not establish payment completion (lines 573–631, 670–676, 797).
- Redesign cancellation. Orders v2 has no delete endpoint or `CANCELED` state. The guide suggests recording cancellation locally and withholding capture or authorization so the order expires (lines 633–641).
- Move redirects and checkout preferences into each payment source’s `experience_context`. Top-level `application_context` is deprecated. Handle approval links dynamically using `approve` without `payment_source` and `payer-action` with it (lines 227, 732–761).
- Platform fees and disbursement mode require PayPal Complete Payments Platform approval. Line 396 directs developers to set disbursement mode at creation and says capture-time values are ignored. Line 876 also permits pre-capture `PATCH` and warns that capture-time values may instead trigger validation errors.
- Orders v2 accepts `notify_url` without sending IPN. Verify webhook signatures before processing and confirm `PAYMENT.CAPTURE.COMPLETED` delivery before retiring live IPN listeners (lines 645–680, 910).

## Integration detail

The December guide recommends `PayPal-Request-Id` for idempotent retries of create, capture and authorize calls (lines 781 and 848).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration/orders-api/v1-v2-migration-2026-12-26|December 26, 2026 website snapshot]]
