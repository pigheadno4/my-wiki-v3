---
title: "Braintree Getting started on the client (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/start/hello-client/javascript/v3"
raw_files:
  - "braintree/docs/start/hello-client/javascript/v3-2026-12-26.md"
tags: [braintree, web-sdk, javascript]
---

## Overview

The December 26, 2026 JavaScript v3 guide calls Drop-in the easiest setup but directs merchants to migrate to the Braintree JavaScript SDK. Drop-in was deprecated October 1, 2026, ending new features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when assistance ends and processing may be suspended at any time (lines 9–15).

The Drop-in 1.48.0 examples use a server-generated client token (lines 23–102). The browser calls `requestPaymentMethod` and posts the single-use nonce to the merchant’s server, which can create a transaction or update customer payment methods (lines 128–216).

Use sandbox credentials and test values. Real payment data won’t work in the sandbox. Switch to production credentials at launch (lines 106–126).

> [!warning] Contradiction in Drop-in lifecycle dates
> The December 26 website uses October 1, 2026 for deprecation and October 1, 2027 for unsupported status. The [[source-github-braintree-web-drop-in|Web Drop-in README]] at 5e6de78 uses September 1 in both years. The two schedules disagree. Neither date by itself confirms that processing stopped.

## Related

- Company [[braintree]]
- Topic [[braintree-web-sdk]]

## Raw Sources

- [[raw/braintree/docs/start/hello-client/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
