---
title: "PayPal developer portal · Save Apple Pay with the JavaScript SDK v5"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/v5/save-with-purchase/apple-pay"
raw_files:
  - "paypal-new/sdk/js/v5/save-with-purchase/apple-pay-2026-12-26.md"
  - "paypal-new/sdk/js/save-with-purchase/apple-pay-2026-07-15.md"
tags: [paypal, vault]
---

## Overview

The JavaScript SDK v5 guide covers saving Apple Pay during checkout with payer consent for merchant-initiated recurring payments without the payer present. Merchants need a PayPal-approved business account, an existing Apple Pay integration and sandbox Apple Pay support. Live eligibility requires a business profile submission and may receive instant approval or undergo review (lines 26–43, 609–615).

The server creates an Orders v2 order with `payment_source.apple_pay.attributes.vault.store_in_vault` set to `ON_SUCCESS` and passes the order ID to the SDK. After payer approval, the server authorizes or captures according to intent. Platforms pass the partner BN code for tracking and `PayPal-Auth-Assertion` for merchant ownership (lines 79–139, 288–296).

Successful authorization or capture triggers saving. `VAULTED` supplies `vault.id`. With `APPROVED`, saving is pending. Subscribe to `VAULT.PAYMENT-TOKEN.CREATED` for `resource.id` and retain `resource.customer.id` to link another Apple Pay method. The webhook example shows a card (lines 202–209, 436–528).

**Conflicting checkout guidance.** Line 17 cites Apple guidelines against returning-buyer use, yet lines 545–553 instruct merchants to display saved Apple Pay and pass the buyer’s selection to Capture Order. The SDK lacks direct display support. The separate merchant-initiated example passes `apple_pay.vault_id` to Create Order (lines 555–580). The Payment Method Tokens v3 deletion example has a malformed URL (lines 535–540).

## Related July 15, 2026 guide

The July and December guides have different URLs. July names the JavaScript SDK without a version (July lines 1–5), while December explicitly identifies JavaScript SDK v5 (December lines 1–11). Both contain conflicting returning-buyer checkout guidance (July lines 11 and 537–545, December lines 17 and 545–553).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/v5/save-with-purchase/apple-pay-2026-12-26|December 26, 2026 website snapshot]]
- [[raw/paypal-new/sdk/js/save-with-purchase/apple-pay-2026-07-15|July 15, 2026 related guide, different URL]]
