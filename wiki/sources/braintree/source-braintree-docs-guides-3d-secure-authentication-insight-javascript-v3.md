---
title: "Braintree 3DS Authentication Insight (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/3d-secure/authentication-insight/javascript/v3"
raw_files:
  - "braintree/docs/guides/3d-secure/authentication-insight/javascript/v3-2026-12-26.md"
tags: [braintree, 3d-secure, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide helps merchants decide whether to perform 3D Secure verification using the payment method nonce. For the supplied nonce and merchant account, `psd2` indicates likely PSD2 SCA scope and requires 3D Secure. `unregulated` indicates no expected SCA coverage, while `unavailable` means scope could not be determined (lines 16–28).

- Pass `authenticationInsight.merchantAccountId` to Hosted Fields during tokenization. The callback example has an extra `)` on line 44. See lines 49–61 for the Promise example.
- For a vaulted payment method, enable Authentication Insight and specify the merchant account ID when creating a nonce through a server SDK (lines 63–142).
- The Irish test card’s result depends on the merchant account’s acquirer country (lines 144–153).

## Related

- Company [[braintree]]
- Topic [[braintree-3d-secure]]

## Raw Sources

- [[raw/braintree/docs/guides/3d-secure/authentication-insight/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
