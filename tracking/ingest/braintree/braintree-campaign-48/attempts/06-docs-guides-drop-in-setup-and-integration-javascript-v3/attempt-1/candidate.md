---
title: "Braintree Drop-in setup and integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/drop-in/setup-and-integration/javascript/v3"
raw_files:
  - "braintree/docs/guides/drop-in/setup-and-integration/javascript/v3-2026-12-26.md"
tags: [braintree, web-drop-in, javascript]
---

## Overview

The JavaScript v3 guide shows merchants how to create Web Drop-in in a container using a tokenization key or server-generated client token. A button calls `requestPaymentMethod` to obtain `payload.nonce` for the server. Only cards are enabled by default (lines 17–120). The script examples use Drop-in 1.44.1 and 1.48.0 respectively (lines 26 and 88).

Venmo, Apple Pay and Google Pay require configuration and browser support. A customer ID in the client token does not automatically vault these methods. The Venmo sample QR code does not work (lines 237–435). 3D Secure 2 also requires server integration (line 439).

Drop-in was deprecated October 1, 2026, ending features, improvements and bug fixes. Payment processing remains supported until October 1, 2027, when SDK assistance ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree JavaScript SDK (lines 9–13).

## Related

- Company [[braintree]]
- Topic [[braintree-web-drop-in]]

## Raw Sources

- [[raw/braintree/docs/guides/drop-in/setup-and-integration/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
