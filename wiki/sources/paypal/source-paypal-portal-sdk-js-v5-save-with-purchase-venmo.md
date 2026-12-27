---
title: "PayPal developer portal · Save Venmo with JavaScript SDK v5 at purchase"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/v5/save-with-purchase/venmo"
raw_files:
  - "paypal-new/sdk/js/v5/save-with-purchase/venmo-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

The December 26, 2026 JavaScript SDK v5 guide covers saving a payer’s Venmo account during a US purchase for faster return checkout. Merchants need a PayPal Developer account, submit their business profile for eligibility review and enable **Save payment methods** and **PayPal and Venmo** on the live REST app. The guide directs live testing but describes sandbox support as both limited and unavailable (lines 14–24, 59–80, 553–571).

The server generates a short-lived OAuth `id_token`, which the browser passes through `data-user-id-token`. For returning payers, use the stored PayPal-generated customer ID as `target_customer_id` (lines 82–123, 147–174).

PayPal requires risk data collection for all customer-initiated PayPal and Venmo token payments. Missing data makes declines likely. Venmo vaulting is incompatible with `onShippingAddressChange`, `onShippingChange` and `onShippingOptionsChange` (lines 180–196).

The Orders v2 request example sets `payment_source.venmo.attributes.vault.store_in_vault` to `ON_SUCCESS`. After payer consent in Venmo, the guide assigns authorization or capture to the server according to intent, although the client example also calls `actions.order.capture()` before requesting server capture (lines 219–225, 237–272, 298–311).

A `COMPLETED` capture confirms payment. The `VAULTED` example includes the vault ID under singular `attribute`. Despite line 311, plural `attributes.vault.status` can be `APPROVED` without an ID. Subscribe to `VAULT.PAYMENT-TOKEN.CREATED` to retrieve it after Payment Method Tokens v3 finishes saving. The example distinguishes `resource.id` from `resource.customer.id` (lines 331–378, 456–481, 551).

## Related July 15, 2026 guide

The July 15 unversioned guide and December 26 JavaScript SDK v5 guide have different URLs (July line 5, December line 10). Both document the same risk data requirement, but July repeats it during account setup and order creation (July lines 77–85, 185–193), while December places it under order creation (December lines 178–188).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/v5/save-with-purchase/venmo-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/save-with-purchase/venmo-2026-07-15|July 15, 2026 related guide, different URL]] (also documented in [[source-paypal-portal-sdk-js-save-with-purchase-venmo]])
