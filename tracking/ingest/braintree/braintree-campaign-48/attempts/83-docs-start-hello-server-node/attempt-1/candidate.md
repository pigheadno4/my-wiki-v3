---
title: "Braintree Server setup (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/hello-server/node"
raw_files:
  - "braintree/docs/start/hello-server/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The December 26, 2026 Node.js guide shows how to install `braintree` and configure the gateway with the sandbox environment and API credentials (lines 17–43). It specifies no SDK version.

The server generates a client token to initialize the client SDK. Examples show generation with and without `customerId` (lines 51–100). The client sends the server a payment method nonce representing the customer’s payment authorization (lines 103–118).

The guide directs developers to collect client device data and include it in the sale. The examples pass the amount, nonce and device data and request submission for settlement (lines 120–151).

Always develop and test in the sandbox before processing live transactions in production (lines 154–165).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/start/hello-server/node-2026-12-26|December 26, 2026 website snapshot]]
