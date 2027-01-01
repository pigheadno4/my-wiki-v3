---
title: "PayPal developer portal · Upgrade from JavaScript SDK v4 to latest version"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/v4-v6"
raw_files:
  - "paypal-new/v4-v6-2026-12-26.md"
tags: [paypal, web-sdk]
---

## Overview

PayPal’s December 26, 2026 guide moves merchants from deprecated checkout.js (JavaScript SDK v4) and `paypal-checkout` to Web SDK v6. Changing only the script URL breaks the integration. Check country availability first. The capture lists no countries. Merchants using Payments v1 `payment:` and `onAuthorize:` callbacks must migrate their server to Orders v2 before continuing (lines 16–34).

Declare every component in `createInstance()`, then call `findEligibleMethods({ currencyCode })` before rendering. Rendering an ineligible method throws an error (lines 124–158). The card-fields example omits this check even though its comparison table requires it (lines 272–307).

For one-time PayPal payments, replace `paypal.Buttons()` with a payment session. In the capture example, the merchant’s server creates the order and `onApprove` requests capture after buyer approval. The callback passed to `session.start()` must return `{ orderId }`. A plain string causes a runtime error. The sandbox checklist separately verifies `COMPLETED` in the capture response. For v4 integrations using `actions.order.authorize()`, the guide maps `onApprove` to server-side authorization (lines 160–213, 465–468).

The guide uses npm `/sdk-v6` imports for JavaScript and React. Its unpkg IIFE exposes a v5-compatible loader. Check package versions against the web SDK concept before using these imports (lines 103, 129, 401–404).

## Integration detail

For v4 integrations using `onShippingChange`, v6 separates address and shipping option changes into two handlers. Each patches the order independently. Surface patch failures through `onError` because `actions.reject()` is unavailable (lines 329–371).

## Related

- Company [[paypal]]
- Topic [[paypal-web-sdk]]

## Raw Sources

- [[raw/paypal-new/v4-v6-2026-12-26|December 26, 2026 website snapshot]]
