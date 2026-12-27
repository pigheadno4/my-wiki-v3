---
title: "Braintree Client SDK setup (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/client-sdk/setup/javascript/v3"
raw_files:
  - "braintree/docs/guides/client-sdk/setup/javascript/v3-2026-12-26.md"
tags: [braintree, web-sdk, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 setup guide lets merchants choose between a preformatted Drop-in payment form and a custom Hosted Fields integration (lines 11–17). For Hosted Fields, load the required client component and add the payment components you need. Braintree recommends updating each component to the latest version (lines 19–40).

Lines 46–82 cover npm installation with `braintree-web@latest-3`. Lines 84–139 cover AMD with Require.js. Both show callbacks and promises for creating an authorized client before initializing Hosted Fields. The direct script and AMD examples use 3.147.0, which identifies the example version only (lines 27, 106–107 and 127–128).

## Related

- Company [[braintree]]
- Topic [[braintree-web-sdk]]

## Raw Sources

- [[raw/braintree/docs/guides/client-sdk/setup/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
