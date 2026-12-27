---
title: "Braintree PayPal client integration (JavaScript v3)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/client-side/javascript/v3"
raw_files:
  - "braintree/docs/guides/paypal/client-side/javascript/v3-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, javascript]
---

## Overview

The guide covers PayPal JavaScript SDK v5 and v6 through Braintree JavaScript v3. Examples require Braintree 3.90.0 or higher. Merchants must verify and link their PayPal account and generate a server-side client token. The guide flags deprecated `checkout.js` (lines 9–19).

For v6, use an active Braintree account, a merchant or platform PayPal REST app, HTTPS and a client token. Tokenization keys are excluded. The npm minimum is `@paypal/paypal-js` 9.3.0 (lines 190–224).

After buyer approval, examples tokenize order and payer IDs or a billing token for a nonce. Vault alone saves without charging. Subscription billing runs on the merchant backend (lines 226–506). Pay Later requires transaction eligibility (lines 711–732).

The Checkout with Vault example references an undeclared `paypalCheckoutV6Instance` (lines 531–546). The dynamic update example omits the amount breakdown described in line 637 (lines 669–676).

> [!warning] Pay Later guidance conflicts
> This December 26 client guide directs merchants who want Pay Later with a combination of features to Vaulted Payments (line 858). The December 26 [[source-braintree-docs-guides-paypal-vault-javascript-v3]] explicitly excludes Pay Later from the Vault flow and directs merchants to Checkout with Vault (line 37). Check the intended flow before using the client guide’s recommendation.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/client-side/javascript/v3-2026-12-26|December 26, 2026 website snapshot]]
