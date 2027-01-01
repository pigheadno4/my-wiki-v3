---
title: "Adyen · Get your Affirm public API key"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/payment-methods/affirm/public-api-key"
raw_files:
  - "adyen/docs/payment-methods/affirm/public-api-key/2026-12-27.md"
tags: [adyen, online-payments, docs]
---

## Overview

Adyen’s guide explains how to retrieve the Affirm public API key for your merchant account through the Management API. You need the key to use Affirm.js on your website, for example to display promotional messaging. Processing Affirm payments with Adyen does not require this key (lines 19–23).

## Key takeaways

First build your Affirm integration and add Affirm in your Customer Area. Your Management API credential must have the `Management API — Payment methods read` role (lines 31–33).

Choose the request environment according to the key you need. Test returns your Affirm sandbox key and live returns your live key (line 23).

Send `GET /merchants/{merchantId}/paymentMethodSettings` with your merchant account ID in the path and `pageSize=100`. Find the entry with `type` equal to `affirm` and read `affirm.publicApiKey` from that entry (lines 39–41).

If Affirm is absent and `_links.next` is present, send a GET request to `_links.next.href`. Continue until you find Affirm or the response omits `_links.next` (line 43). Lines 45–59 illustrate a response containing the key.

> [!info] Scope and limitations
> The public API key is required for Affirm.js on your website. You can process Affirm payments with Adyen without it. The environment you query determines whether you retrieve a sandbox or live key (lines 21–23).

## Related

- [[adyen]] · [[adyen-online-payments]]

## Raw Sources

- [[raw/adyen/docs/payment-methods/affirm/public-api-key/2026-12-27|December 27, 2026 snapshot]]
