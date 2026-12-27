---
title: "PayPal developer portal · Save Venmo with the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/save-with-purchase/venmo"
raw_files:
  - "paypal-new/sdk/js/save-with-purchase/venmo-2026-12-26.md"
  - "paypal-new/sdk/js/save-with-purchase/venmo-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

The December 26, 2026 guide describes how merchants use JavaScript SDK v6 to save a US buyer’s Venmo account during a one-time purchase for faster return checkout. It calls for a Developer Dashboard app with **Save payment methods** enabled, a client ID and secret, sandbox Venmo buyer and seller accounts, and an HTTPS-capable server (lines 14–27).

The browser initializes `venmo-payments` with `clientId`. The server creates an order with `store_in_vault: "ON_SUCCESS"` and captures it after buyer approval. Check capture errors before fetching the completed order. Store `payment_source.venmo.attributes.vault.id` server-side against the customer ID (lines 48–61, 105–118, 234–266, 307–323, 345–348).

## Changes since July 15, 2026

July documented user ID tokens, merchant eligibility review and live testing, describing sandbox support as limited or unavailable (July lines 19, 54–75, 87–118, 166–176, 558–576). December documents v6 `clientId` initialization, sandbox examples and an order lookup after successful capture (December lines 26–35, 48, 77–94, 307–323, 345–354), without confirming sandbox functionality or revisiting July’s required risk data collection for customer-initiated PayPal and Venmo token payments, likely declines without it, incompatible shipping callbacks or `VAULT.PAYMENT-TOKEN.CREATED` subscription for `APPROVED` vault status without an ID (July lines 185–201, 461–486).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-07-15|July 15, 2026 comparison snapshot]]
