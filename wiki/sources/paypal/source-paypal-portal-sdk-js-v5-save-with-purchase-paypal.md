---
title: "PayPal developer portal · Save PayPal with the JavaScript SDK v5"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/v5/save-with-purchase/paypal"
raw_files:
  - "paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-12-26.md"
  - "paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

The JavaScript SDK v5 guide describes saving a PayPal Wallet for faster return checkout. Payers must log in, purchase and remain on site during payment. Sellers need a Developer account, an existing standard payments or Advanced Credit and Debit Card Payments integration with server-side capture or server-side authorization and capture, a way to uniquely identify payers, vault enablement and live vetting. See lines 30–78 and 111–161 for markets, eligibility and mandatory risk data collection on customer-initiated PayPal or Venmo token transactions.

The server uses the returning payer’s PayPal customer ID to obtain a short-lived `id_token` for the SDK. The warning against saving during purchase conflicts with Orders v2 `ON_SUCCESS` instructions (lines 28, 314). After authorization or capture, `APPROVED` means no vault ID yet. Subscribe to `VAULT.PAYMENT-TOKEN.CREATED` for `resource.id` (lines 535–616). The capture example uses `attribute` where the pending example uses `attributes` (lines 426, 542).

## Changes since July 15, 2026

December explicitly names v5 in the title (July line 5, December lines 6–10). The order-creation section replaces the repeated risk data warning with a reminder and cross-reference, retaining the requirement and changing the FraudNet link (July lines 148–156 and 258–266, December lines 153–161 and 263).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/v5/save-with-purchase/paypal-2026-07-15|July 15, 2026 comparison snapshot]]
