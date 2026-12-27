---
title: "Braintree Go live (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/go-live/node"
raw_files:
  - "braintree/docs/start/go-live/node-2026-12-26.md"
tags: [braintree, payment-platform, node]
---

## Overview

Braintree’s Node.js guide directs merchants to contact Sales for a production account. Nothing transfers from sandbox. Recreate processing settings and any recurring billing plans or settings you use (lines 17–26, 50–52).

Configure the server with the production environment, merchant ID and one user’s production key pair. Braintree recommends a dedicated API user with Account Admin permissions because suspending or deleting an individual user could disrupt payments. The captured guide describes its gateway example as using the latest Node SDK without specifying a numeric version. Clients receiving client tokens from the server need no configuration changes (lines 29–77).

Test a couple of low-value sales per payment method, submit for settlement and confirm bank deposits. Sandbox values fail. Settled production tests debit real payment methods and incur fees (lines 80–86).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-platform]]

## Raw Sources

- [[raw/braintree/docs/start/go-live/node-2026-12-26|December 26, 2026 website snapshot]]
