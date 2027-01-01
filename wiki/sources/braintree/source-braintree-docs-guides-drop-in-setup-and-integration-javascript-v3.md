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

- Configure PayPal in the gateway. Use `flow: 'vault'` for Vault or `flow: 'checkout'` with `amount` and `currency` for Checkout (lines 140–200).
- Venmo, Apple Pay and Google Pay require configuration and browser support. A customer ID in the client token does not automatically vault these methods (lines 237–435).
- The Venmo sample QR code does not work. Some browsers may open a new tab, redirect back and refresh the page, potentially breaking a single-page app. `allowNewBrowserTab: false` limits Venmo to browsers supporting it without a redirect (lines 243–295).
- 3D Secure 2 also requires server integration (line 439).

Braintree dates Drop-in deprecation to October 1, 2026, ending new features, improvements and bug fixes. Payment processing is supported until October 1, 2027, when SDK assistance ends and processing may be suspended at any time. Braintree directs merchants to migrate to the Braintree JavaScript SDK (lines 9–13).

> [!warning] Contradiction in Drop-in lifecycle dates
> The December 26 website uses October 1, 2026 for deprecation and October 1, 2027 for unsupported status. The [[source-github-braintree-web-drop-in|Web Drop-in README]] at 5e6de78 uses September 1 in both years. The two schedules disagree. Neither date by itself confirms that processing stopped.

## Related

- Company [[braintree]]
- Topic [[braintree-web-drop-in]]

## Raw Sources

- [[raw/braintree/docs/guides/drop-in/setup-and-integration/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
