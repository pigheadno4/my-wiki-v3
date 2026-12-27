---
title: "PayPal developer portal · Payment Links and Buttons API use cases"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/payment-links-buttons/use-cases"
raw_files:
  - "paypal-new/payment-links-buttons/use-cases-2026-12-26.md"
  - "paypal-new/payment-links-buttons/use-cases-2026-07-15.md"
tags: [paypal, payment-links]
---

## Overview

The v1 REST guide shows merchants how to create, list, retrieve, replace and delete payment links for PayPal-hosted checkout. Merchants need a PayPal business account, Payment Links and Buttons enabled under Apps and Credentials, and an OAuth 2.0 access token for each call (lines 20–40).

- Lines 441–572 show percentage discounts, handling charged once per line item regardless of quantity, free shipping that overrides account rates, and up to two buyer inputs.
- `PUT` fully replaces product information while preserving the link ID and URL. `PATCH` is unsupported (lines 783–799).
- Deletion is permanent. The DELETE description mentions buttons despite the explicit links-only scope and exclusion of button code (lines 20, 879–902). Sandbox requests accompany non-sandbox response URLs (lines 719–745).

## Changes since July 15, 2026

July lines 42 and 65–70 show flat shipping, while December lines 49 and 72–77 add a per-unit charge to the example. July lines 328–367 move from profile-based taxes and shipping directly to listing links, while December lines 402–574 insert examples for discounts, handling fees, free shipping and two buyer inputs.

## Related

- Company [[paypal]]
- Topic [[paypal-payment-links]]

## Raw Sources

- [[raw/paypal-new/payment-links-buttons/use-cases-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/payment-links-buttons/use-cases-2026-07-15|July 15, 2026 comparison snapshot]]
