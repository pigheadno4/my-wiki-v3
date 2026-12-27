---
title: "Braintree Hosted Fields tutorial with Node and Express"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/tutorial-hosted-fields-node"
raw_files:
  - "braintree/docs/start/tutorial-hosted-fields-node-2026-12-26.md"
tags: [braintree, web-sdk]
---

## Overview

The December 26, 2026 tutorial uses Node.js, npm, Express and a Braintree sandbox account. The browser uses a reduced-privilege tokenization key and JavaScript SDK 3.147.0 Hosted Fields to tokenize card details and POST a one-time nonce to `/checkout` (lines 99–124, 158–212, 237–241). The Express route uses sandbox API credentials to request a $10 sale with `submitForSettlement: true` (lines 245–328). The tutorial gives no Node SDK version number and warns never to share either API key.

The HTML conversion contains joined words and mislabeled code fences. The test instructions list an already expired `09/22` date and a postal code absent from the form (lines 143–152, 366–373). The example does not establish transaction success.

## Related

- Company [[braintree]]
- Topic [[braintree-web-sdk]]

## Raw Sources

- [[raw/braintree/docs/start/tutorial-hosted-fields-node-2026-12-26|December 26, 2026 website snapshot]]
