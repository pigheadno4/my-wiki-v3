---
title: "Braintree Hosted Fields setup and integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/hosted-fields/setup-and-integration/javascript/v3"
raw_files:
  - "braintree/docs/guides/hosted-fields/setup-and-integration/javascript/v3-2026-12-26.md"
tags: [braintree, web-sdk, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide shows merchants how to set up the SDK, pass a client to `braintree.hostedFields.create` and replace ordinary card inputs with containers in a checkout form (lines 9–67 and 73–101).

In the example, customer submission triggers a tokenization attempt. On success, the callback receives a nonce for the merchant to send to its server for a transaction. The sample only logs the nonce. Failure returns a `BraintreeError`. Braintree strongly recommends card verification when vaulting (lines 156–179).

The sample loads SDK 3.147.0 (lines 103–104), while the linked creation and tokenization references target 3.92.1 (lines 69 and 179).

## Related

- Company [[braintree]]
- Topic [[braintree-web-sdk]]

## Raw Sources

- [[raw/braintree/docs/guides/hosted-fields/setup-and-integration/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
