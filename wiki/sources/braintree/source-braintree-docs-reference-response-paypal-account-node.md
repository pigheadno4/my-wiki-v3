---
title: "Braintree PayPal account response (Node.js)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/reference/response/paypal-account/node"
raw_files:
  - "braintree/docs/reference/response/paypal-account/node-2026-12-26.md"
tags: [braintree, server-sdk, node]
---

## Overview

The December 26, 2026 Node.js reference describes the PayPal Account object returned within `Customer` and `Payment Method` responses (lines 5–10). The HTML fallback capture specifies no SDK package version.

- `email` is unpopulated if the PayPal transaction declines and the payment method was not previously stored in the Vault (lines 30–32).
- For instruments created with third-party payment information through the Grant API or Shared Vault, `granteeDetails` identifies the merchant of record and `grantorDetails` describes the third party. `grantorDetails.sourcePaymentMethodToken` references a payment method in the grantor’s Vault (lines 34–60).

## Related

- Company [[braintree]]
- Topic [[braintree-server-sdk]]

## Raw Sources

- [[raw/braintree/docs/reference/response/paypal-account/node-2026-12-26|December 26, 2026 website snapshot]]
