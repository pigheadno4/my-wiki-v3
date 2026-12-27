---
title: "Braintree Apple Pay client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/apple-pay/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/apple-pay/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, apple-pay, javascript]
---

## Overview

The December 26, 2026 guide integrates Braintree JavaScript v3 with Safari’s Apple Pay API. Web Apple Pay requires SDK 3.4.0 or higher. Drop-in users follow separate instructions. Check browser, session version and device capabilities and create the Apple Pay instance before showing the button. Testing requires an environment-matched iCloud account (lines 7–51).

Create and begin a fresh session on an explicit customer gesture. Validate the merchant, tokenize the authorized payment token through Braintree and send the nonce to your server. The examples direct you to transact before reporting success (lines 115–156 and 229–331).

Visa recurring payments require MPAN support. Unsupported networks may still return DPANs. The recurring, automatic reload and deferred request structures require Safari 16.5+ (lines 158–227).

## Related

- Company [[braintree]]
- Topic [[braintree-apple-pay]]

## Raw Sources

- [[raw/braintree/docs/guides/apple-pay/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
