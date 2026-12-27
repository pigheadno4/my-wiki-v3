---
title: "Braintree Foreign Exchange as a Service server integration (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/fxaas/integration/node"
raw_files:
  - "braintree/docs/guides/fxaaS/integration/node-2026-12-26.md"
tags: [braintree, fxaas, node]
---

## Overview

The Node.js guide covers Braintree FXaaS for eligible UK and EU merchants with a signed contract and an activated merchant account. Review contractual refresh times, expiration intervals and fees (lines 16–32).

The server converts a client request into a GraphQL quote request and passes the returned `exchangeRateQuoteId` to `gateway.transaction.sale` for settlement. Quotes can be reused until refresh. The Node.js example uses camelCase despite snake_case in the prose (lines 40–68, 82).

A market-moving event between quote retrieval and settlement can suspend the rate lock. The merchant settles at the prevailing rate while the buyer pays the quoted amount. Braintree recommends fresh quotes at least every two hours (lines 69–77).

Sandbox tests exclude conversion, payout and FX processing updates. Validate production behavior with your Account Manager (lines 80–94).

## Related

- Company [[braintree]]
- Topic [[braintree-fxaas]]

## Raw Sources

- [[raw/braintree/docs/guides/fxaaS/integration/node-2026-12-26|December 26, 2026 website snapshot]]
