---
title: "PayPal developer portal · Integrate Foreign Exchange as a Service"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v5/checkout/fx/integrate"
raw_files:
  - "paypal-new/v5/checkout/fx/integrate-2026-12-26.md"
  - "paypal-new/v5/checkout/fx/integrate-2026-07-15.md"
tags: [paypal, fxaas]
---

## Overview

Merchants must verify eligibility, obtain contract-based FXaaS activation and use sandbox credentials to generate a server-side token (lines 23–27). Request a quote server-side, set `purchase_units[].payment_instruction.payee_receivable_fx_rate_id` to `fx_id` when creating an Orders v2 order, then capture server-side by order ID after buyer approval. Omitting the rate ID forfeits the grace period after `rate_refresh_time`. PayPal uses the prevailing rate once the applicable window closes (lines 37, 63–64, 179–207, 262–275).

PayPal may suspend the lock between quote and order creation. After a market-event 422, fetch the `new_fx_id` link, redisplay prices and retry with the new ID. Reusing the old ID returns 200 with the new ID and capture uses the new rate (lines 418–425, 482–488).

Line 50 says omitting `base_amount` prevents `quote_amount` calculation, yet the rate-only example returns it and pricing instructions use it (lines 130–167, 173).

For product-specific and rate-only quotes, this integration guide describes `base_currency` as the account’s primary holding currency (lines 46–49 and 113–116). The [[source-paypal-portal-v5-checkout-fx-get-started|setup guide]] describes holding currencies more generally as eligible base currencies.

## Changes since July 15, 2026

December lines 31, 270 and 278 describe the workflow and retry in the diagram text, clarify that the order ID goes in the capture path and identify the successful response as a capture response. July lines 25, 264 and 272 used unrelated diagram text, mentioned the request payload and described order creation success. The old-ID retry rule is unchanged (July line 482, December line 488).

## Related

- Company [[paypal]]
- Topic [[paypal-fxaas]]

## Raw Sources

- [[raw/paypal-new/v5/checkout/fx/integrate-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/v5/checkout/fx/integrate-2026-07-15|July 15, 2026 comparison snapshot]]
