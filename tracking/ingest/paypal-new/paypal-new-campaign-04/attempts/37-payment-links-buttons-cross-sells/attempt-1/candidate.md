---
title: "PayPal developer portal · Cross-sells"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/cross-sells"
raw_files:
  - "paypal-new/payment-links-buttons/cross-sells-2026-12-26.md"
tags: [paypal, payment-links]
---

## Overview

The PayPal Payment Links and Buttons v1 REST API lets merchants attach up to five other payment links to a primary link. Their integration can use each returned `payment_link` URL to direct buyers to a related product without another API call (lines 19, 46 and 94).

Merchants need a PayPal Business account, Payment Links and Buttons enabled in Apps and Credentials, and an OAuth 2.0 access token for each call. Both primary and referenced links must use `LINK` mode. Referenced links must already exist, be `ACTIVE` and match the primary link’s seller and currency (lines 21–32).

`POST` and `PUT` accept an ordered array of distinct IDs excluding the primary link’s own ID. `POST` and `GET` expand references into objects and omit `cross_sells` when empty (lines 31–42 and 415–424).

**Warning** — `PUT` replaces the whole resource. Resend the fields and cross-sells to retain. Omitting `cross_sells` or sending an empty array clears all cross-sells (lines 310–318 and 361–363).

## Integration detail

A detail `GET` re-resolves each reference and silently skips links deleted after creation. The returned array can therefore be shorter than the one submitted (December lines 209–223).

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/cross-sells-2026-12-26|December 26, 2026 website snapshot]]
