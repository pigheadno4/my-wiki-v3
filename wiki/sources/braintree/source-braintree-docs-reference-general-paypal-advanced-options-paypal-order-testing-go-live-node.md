---
title: "Braintree PayPal Order testing and go-live (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/general/paypal-advanced-options/paypal-order/testing-go-live/node"
raw_files:
  - "braintree/docs/reference/general/paypal-advanced-options/paypal-order/testing-go-live/node-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, node]
---

## Overview

The December 26, 2026 Braintree Node.js guide covers PayPal Order testing and go-live. Full testing requires linking the PayPal and Braintree sandboxes using PayPal sandbox API credentials. Using the merchant’s PayPal business account as the test customer causes declines in both the linked flow and production. Some fake nonces may stop working after linking (lines 17–56).

Nothing transfers to production. Recreate settings and configure the server with production credentials. The integration accepts only one API key set. Braintree recommends a designated API user because deleting or suspending an individual key owner could break the gateway connection and cause failed transactions (lines 63–75). The client needs no configuration changes because it obtains its token from the server (lines 90–105).

Test each intended payment method with a couple of low-value sales, submit them for settlement and verify bank deposits. Production requires real payment methods. Settled tests debit funds and incur fees (lines 106–113).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/reference/general/paypal-advanced-options/paypal-order/testing-go-live/node-2026-12-26|December 26, 2026 website snapshot]]
