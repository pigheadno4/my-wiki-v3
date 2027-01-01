---
title: "PayPal developer portal · Integrate PayPal REST APIs"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/api/rest/integration"
raw_files:
  - "paypal-new/api/rest/integration-2026-12-26.md"
tags: [paypal, developer-integration]
---

## Overview

PayPal’s REST integration guide covers accepting payments and managing carts and orders. Choose the Commerce Cart API for agent-initiated checkout to create, update and complete carts. For buyer-initiated checkout, use Orders v2 to create, update, authorize and capture orders (lines 13, 31–36).

Exchange your client ID and client secret for an OAuth 2.0 access token. Make REST calls from your server and keep the client secret out of the browser. Test against `api-m.sandbox.paypal.com`, then switch to live credentials and `api-m.paypal.com` for production. Subscribe to webhooks for events outside your system (lines 17–23).

Migrate Orders v1 integrations to Orders v2. Payments v1 is deprecated, and its migration covers both Orders v2 and Payments v2 (lines 44–45).

## Integration detail

The guide marks the Payment Method Tokens v3 reference for saving payment methods to the vault for future transactions as US only (line 53).

## Related

- Company [[paypal]]
- Topic [[paypal-developer-integration]]

## Raw Sources

- [[raw/paypal-new/api/rest/integration-2026-12-26|December 26, 2026 website snapshot]]
