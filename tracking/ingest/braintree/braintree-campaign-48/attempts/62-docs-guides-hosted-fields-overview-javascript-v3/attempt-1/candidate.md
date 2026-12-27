---
title: "Braintree Hosted Fields overview (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/hosted-fields/overview/javascript/v3"
raw_files:
  - "braintree/docs/guides/hosted-fields/overview/javascript/v3-2026-12-26.md"
tags: [braintree, web-sdk, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide describes Hosted Fields for merchants seeking SAQ A eligibility while controlling checkout styling and layout. Certain payment fields must be hosted securely on an external payment gateway’s domain and presented in a frame or through a redirect. Hosted Fields uses iframes for card number, CVV, expiration date and postal code input (lines 16–26).

The comparison distinguishes using Hosted Fields alongside PayPal Checkout from Drop-in’s PayPal button, which requires both Control Panel enablement and Drop-in configuration (lines 42–52).

Merchants must include the PayPal disclosure from line 64 in their own privacy notice and present it to buyers at or before collection (lines 62–64).

## Related

- Company [[braintree]]
- Topic [[braintree-web-sdk]]

## Raw Sources

- [[raw/braintree/docs/guides/hosted-fields/overview/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
