---
title: "PayPal developer portal · Save cards with the JavaScript SDK"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/sdk/js/save-with-purchase/cards"
raw_files:
  - "paypal-new/sdk/js/save-with-purchase/cards-2026-12-26.md"
tags: [paypal, vault]
---

## Overview

Merchants can charge a payer and save their credit or debit card at checkout using JavaScript SDK v6 Card Fields and Orders v2. The guide addresses merchants without SAQ A compliance in listed markets. It requires a PayPal Developer account, an existing card integration and PayPal approval for advanced card processing. Enable Vault in sandbox and complete production onboarding for live processing (lines 16–81, 104–111, 1012–1014).

The client examples check `advanced_cards` eligibility for `VAULT_WITH_PAYMENT` and start a one-time payment session. The server must omit `payment_source.card.attributes.vault` unless the payer opts in. `ON_SUCCESS` ties saving to successful authorization or capture. The guide limits 3D Secure to countries with a PSD2 mandate (lines 145–162, 354–431).

The server authorizes or captures according to order intent. Payment can finish before vaulting. For `VAULTED`, store `vault.id` and `vault.customer.id`. For `APPROVED`, subscribe to `VAULT.PAYMENT-TOKEN.CREATED` to obtain the vault ID from `resource.id` after saving. List tokens by customer ID and pass the payer-selected vault ID to Orders v2 for another purchase (lines 549–598, 676–767, 787–797).

The response prose describes `onApprove()`, while v6 examples use `cardSession.submit()` and check `state` before requesting capture. The sandbox HTML calls Orders directly with a bearer token despite the server-side instructions (lines 195–214, 358, 488–496, 551–556, 847–979).

## Integration detail

For a returning payer who opts to save another card, include the PayPal-generated customer ID under `payment_source.card.attributes.customer.id` when creating the order to link the new card to that customer (December lines 437–484).

## Related

- Company [[paypal]]
- Topic [[paypal-vault]]

## Raw Sources

- [[raw/paypal-new/sdk/js/save-with-purchase/cards-2026-12-26|December 26, 2026 website snapshot]]
