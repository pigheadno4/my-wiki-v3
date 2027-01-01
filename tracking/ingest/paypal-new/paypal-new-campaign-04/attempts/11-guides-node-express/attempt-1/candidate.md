---
title: "PayPal developer portal · PayPal Checkout with Node.js and Express"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/guides/node-express"
raw_files:
  - "paypal-new/guides/node-express-2026-12-26.md"
tags: [paypal, checkout]
---

## Overview

The December 26, 2026 guide builds a one-time PayPal Checkout Sandbox demo with Node.js, Express, TypeScript and JavaScript SDK v6. Developers need a PayPal Developer account and Sandbox app credentials. The browser receives the public Client ID. Keep the Secret on the server and exclude `.env` from version control (lines 51–60, 194–206).

The buyer clicks the PayPal button to start a payment session. The browser sends an item ID, and the merchant’s Express server looks up the price and creates the order through `@paypal/paypal-server-sdk` (lines 323–410). Buyer approval triggers `onApprove`, which requests server-side capture. The page reports success only when the capture response has status `COMPLETED` (lines 414–449). Cancellation before approval leaves the order uncaptured and moves no money (line 516).

The description says $9.99 USD, but the server catalogue specifies 9.99 GBP (lines 30, 368). The overview says Pay Later works out of the box, while the FAQ lists it as an additional component (lines 34, 522–524).

Never use real card details in Sandbox. Before production, the guide recommends handling cancellations and SDK errors, recording order and capture status in your database, improving HTTP errors and refactoring the demo (lines 451–467).

## Integration detail

The session’s `start()` call takes a `createOrder()` result that must resolve to an object with an `orderId` property. The guide identifies a missing `orderId` as a possible reason the button appears unresponsive (lines 333–351, 476–479).

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/guides/node-express-2026-12-26|December 26, 2026 website snapshot]]
