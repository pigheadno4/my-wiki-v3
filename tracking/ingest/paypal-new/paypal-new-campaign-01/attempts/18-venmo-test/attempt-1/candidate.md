---
title: "PayPal developer portal · Test Venmo in sandbox"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/venmo/test"
raw_files:
  - "paypal-new/venmo/test-2026-12-26.md"
  - "paypal-new/venmo/test-2026-07-15.md"
tags: [paypal, checkout]
---

## Overview

To test Pay with Venmo before going live, use PayPal sandbox endpoints and sandbox account details in each API request. Add `buyer-country=US` to the JavaScript SDK code to simulate the button. Venmo is US-only, but developers outside the US can test web login.

Desktop sandbox checkout uses web login. Live desktop QR checkout cannot be tested in the sandbox. Mobile web switches to Venmo when installed and uses web login otherwise.

The sandbox supports one-time checkout and vault setup. Lines 74–83 list exclusions, including subsequent vault purchases and settlement. Lines 63–72 map amounts to simulated errors or `SUCCESS`. For 12.34, the table spells `INSUFFICIENT_FUNDS` differently from `INSUFICIENT_FUNDS` in the risk list on line 55.

## Changes since July 15, 2026

December lines 5–15 add title and description metadata and shorten the introduction compared with July lines 5–9. The desktop QR restriction, vault testing limits and inconsistent insufficient-funds spelling remain documented in July lines 27, 47–49, 61 and 68–77 and December lines 33, 53–55, 67 and 74–83.

## Related

- Company [[paypal]]
- Topic [[paypal-checkout]]

## Raw Sources

- [[raw/paypal-new/venmo/test-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/venmo/test-2026-07-15|July 15, 2026 comparison snapshot]]
