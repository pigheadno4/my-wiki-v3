---
title: "Braintree Custom local payment methods (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/local-payment-methods/client-side-custom/javascript/v3"
raw_files:
  - "braintree/docs/guides/local-payment-methods/client-side-custom/javascript/v3-2026-12-26.md"
tags: [braintree, payment-methods, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide covers custom local payment checkout. Merchants must use one merchant account throughout, initialize a client and implement Braintree webhooks. For popups, store `paymentId` server-side before starting to match completed payments even if buyers never return (lines 15–39, 279–381). Lines 119–147 list method-specific requirements and limits.

Redirects require SDK 3.111.0 or later, iframe redirects 3.115.0 or later, and PayPal domain registration in both sandbox and production. Successful return tokenization supplies `tokenizePayload.nonce` for the server (lines 149–275).

When a mobile payment app opens a window unable to communicate with checkout, merchants must configure a fallback URL and button text. The fallback page initializes the local payment component and calls `tokenize()` when tokenization parameters are present (lines 385–452).

The HTML-derived capture spells an iframe sandbox token `allow-top-nagivation` and appears to omit a closing brace in the redirect Promise example (lines 165, 261–268). Version 3.147.0 is a script example (lines 32–34).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-methods]]

## Raw Sources

- [[raw/braintree/docs/guides/local-payment-methods/client-side-custom/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
