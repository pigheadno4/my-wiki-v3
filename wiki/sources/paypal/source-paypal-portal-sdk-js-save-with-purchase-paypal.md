---
title: "PayPal developer portal · Save PayPal with the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/save-with-purchase/paypal"
raw_files:
  - "paypal-new/sdk/js/save-with-purchase/paypal-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

Merchants can use JavaScript SDK v6 to save a buyer’s PayPal Wallet during a one-time purchase so the buyer can select PayPal at a later checkout without re-entering credentials or payment details (line 14).

- Enable **Save payment methods** for the app, obtain a client ID and secret, and set up an HTTPS-capable server. The browser initializes the SDK with `clientId`. The server obtains an OAuth access token (lines 26–35, 209–255).
- The server creates an Orders v2 order with `store_in_vault: "ON_SUCCESS"`. After buyer approval, `onApprove` asks the server to capture payment (lines 128–137, 257–290, 355–377).
- The example skips the capture response check that troubleshooting calls for before fetching the order (lines 129–137, 458–461). After successful capture, the server retrieves `payment_source.paypal.attributes.vault.id` through `GET /v2/checkout/orders/:id` and stores it against the customer ID (line 47).

## Integration detail

To prevent blocked popups, the guide advises calling `session.start()` directly in the payment button’s click handler without awaiting other work first (lines 453–456).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/save-with-purchase/paypal-2026-12-26|December 26, 2026 website snapshot]]
