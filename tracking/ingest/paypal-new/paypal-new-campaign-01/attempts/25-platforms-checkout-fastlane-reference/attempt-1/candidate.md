---
title: "PayPal developer portal · Platforms · Fastlane reference"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/platforms/checkout/fastlane/reference"
raw_files:
  - "paypal-new/platforms/checkout/fastlane/reference-2026-12-26.md"
  - "paypal-new/platforms/checkout/fastlane/reference-2026-07-15.md"
tags: [paypal, fastlane]
---

## Overview

This unversioned Platforms Fastlane reference covers checkout troubleshooting, authentication, vaulting and component configuration. Make email entry the first step. Load the SDK on checkout `onload` because waiting for buyer interaction might hurt conversion. On every reload, call `triggerAuthenticationFlow()` so the SDK can restore the session or request another one-time password and return a fresh single-use token. Tokens expire three hours after issuance (lines 51, 59–63, 83, 111–119).

A buyer’s new shipping address or card takes effect only after the server sends the token and address data in `/v2/checkout/orders`. Provide a change button even for custom rendering (lines 113–125).

Vaulting before or after transacting requires Create Order `store_in_vault`. Creating a `customer` or `payment_method` before transacting is unsupported, as are MOTO and manual entry (lines 45–47, 67).

The FAQ uses `window.paypal.fastlane.create()` with `addressOptions`, while configuration shows `window.paypal.Fastlane(options)` with `shippingAddressOptions`. Member guidance names `showAddressSelector()`, while the namespace lists `profile.showShippingAddressSelector()` (lines 55, 101, 133–139, 207–209).

## Changes since July 15, 2026

December’s FAQ (lines 39–67) omits July’s US-only payer availability and VPN testing guidance (lines 53–55), which does not establish expanded availability. December specifies contrast below 4.5:1 as the trigger for automatic defaults (line 413), where July said contrast was not 4.5:1 (line 409).

## Related

- Company [[paypal]]
- Topic [[paypal-fastlane]]

## Raw Sources

- [[raw/paypal-new/platforms/checkout/fastlane/reference-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/platforms/checkout/fastlane/reference-2026-07-15|July 15, 2026 comparison snapshot]]
