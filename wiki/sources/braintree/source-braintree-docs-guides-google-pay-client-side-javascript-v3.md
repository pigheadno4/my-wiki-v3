---
title: "Braintree Google Pay client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/google-pay/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/google-pay/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, payment-methods, javascript]
---

## Overview

Braintree’s JavaScript v3 guide shows merchants how to integrate Google Pay on the web. Support began in 3.29.0, but the Google Pay v2 integration shown requires 3.40.0 or later. Serve the site and assets over HTTPS, with localhost allowed for sandbox testing (lines 17–23).

Set `googlePayVersion` to `2` in all environments. Production requires a Google-provided `googleMerchantId`. In sandbox it is optional but must be a valid production ID if supplied (lines 49, 318–321).

Check browser readiness with `isReadyToPay`, pass Braintree’s generated request to Google’s `loadPaymentData`, then use `parseResponse` to obtain the nonce for your server (lines 35–91). The guide reports existing v1 integrations still worked despite Google removing v1 documentation (line 312).

## Related

- Company [[braintree]]
- Topic [[braintree-payment-methods]]

## Raw Sources

- [[raw/braintree/docs/guides/google-pay/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
