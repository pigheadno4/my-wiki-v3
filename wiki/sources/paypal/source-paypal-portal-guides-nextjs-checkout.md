---
title: "PayPal developer portal · Build a checkout with Next.js"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/guides/nextjs-checkout"
raw_files:
  - "paypal-new/guides/nextjs-checkout-2026-12-26.md"
tags: [paypal, checkout]
---

## Overview

The December 26, 2026 guide builds a single-item, one-time PayPal Checkout in Next.js 16 App Router. It lists Node.js 18+ and a PayPal Developer account with Sandbox app credentials as prerequisites (lines 51–60). The Pages Router needs an API route in place of Server Actions (line 404).

The merchant’s React client renders the JavaScript SDK v6 button. On click, a Server Action uses `@paypal/paypal-server-sdk` to create the order and return its ID. After buyer approval, `onApprove` calls the merchant’s capture action. The example shows confirmation after that call resolves without inspecting the returned status (lines 95–98, 200–203, 287–295). Cancellation or closing the popup before approval leaves the order uncaptured and moves no money (line 428).

- Keep the secret server-side. Look up or validate the amount on the server. The example uses USD 9.99 (lines 127–129, 181–186, 228–231, 424).
- Never use real card details in Sandbox. For production, set the provider environment explicitly and switch to live credentials (lines 305–307, 359–360, 416).
- The overview says Pay Later works out of the box, but the FAQ lists it as an additional component (lines 34, 434–436).

## Integration detail

For multiple checkout buttons on one page, the guide recommends sharing one `PayPalProvider` because multiple providers load the SDK multiple times (lines 309–312).

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/guides/nextjs-checkout-2026-12-26|December 26, 2026 website snapshot]]
