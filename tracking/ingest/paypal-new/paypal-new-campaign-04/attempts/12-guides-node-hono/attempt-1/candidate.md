---
title: "PayPal developer portal · PayPal Checkout with Node.js and Hono"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/guides/node-hono"
raw_files:
  - "paypal-new/guides/node-hono-2026-12-26.md"
tags: [paypal, checkout]
---

## Overview

The December 26, 2026 guide builds a one-time PayPal Checkout Sandbox demo with Node.js, Hono, TypeScript and JavaScript SDK v6. Developers need Sandbox app credentials. The browser receives the public Client ID, while the secret stays on the server and out of version control (lines 51–60 and 194–205).

The browser sends an item ID. The merchant’s Hono server looks up the price and uses `@paypal/paypal-server-sdk` to create a capture-intent order. After buyer approval, `onApprove` calls the merchant’s capture endpoint. Approval alone moves no money. The demo displays success when the capture response reports `COMPLETED` (lines 338–404 and 408–440).

The overview lists USD 9.99, but the server catalogue uses GBP 9.99 (lines 30 and 363). The overview describes Pay Later as working out of the box, while the FAQ calls it an additional component (lines 34 and 512–514). The demo does not establish payment method eligibility.

Use only Sandbox buyer credentials or test cards. Before production, the guide recommends handling cancellations and SDK errors, storing order and capture status, and returning meaningful API errors (lines 442–457).

## Integration detail

If the buyer cancels or closes the popup before approval, `onApprove` does not fire. The order remains created and uncaptured, and no money moves (lines 504–506).

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/guides/node-hono-2026-12-26|December 26, 2026 website snapshot]]
