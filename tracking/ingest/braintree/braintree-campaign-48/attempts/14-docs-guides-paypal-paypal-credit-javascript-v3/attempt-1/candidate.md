---
title: "Braintree PayPal Credit (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/paypal-credit/javascript/v3"
raw_files:
  - "braintree/docs/guides/paypal/paypal-credit/javascript/v3-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, javascript]
---

## Overview

The December 26, 2026 guide limits PayPal Credit to eligible merchants using Braintree JavaScript v3. It describes an additional checkout button for a reusable credit line. **The guide is deprecated. Use Pay Later Offers instead** (lines 9–15).

Merchants must first integrate the PayPal Checkout component with Vault or Checkout. The SDK minimum is 3.14.0, while examples require 3.90.0 or later (lines 20–28). Set `fundingSource` to `paypal.FUNDING.CREDIT`, specify the flow and `offerCredit: true`, tokenize after approval and send the nonce to your server to create a transaction (lines 34–52).

**Warning** — The full Vault and Checkout examples omit `offerCredit: true`. HTML conversion flattened comments and code together, making the captured snippets unsuitable for direct execution (lines 76, 82, 103 and 109).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/paypal-credit/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
