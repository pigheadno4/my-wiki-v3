---
title: "Braintree PayPal App Switch (iOS v7)"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/docs/guides/paypal/features/app-switch/ios/v7"
raw_files:
  - "braintree/docs/guides/paypal/features/app-switch/ios/v7-2026-12-26.md"
tags: [braintree, paypal-braintree-integration, ios]
---

## Overview

The December 26, 2026 Braintree iOS v7 guide limits PayPal App Switch to US merchants for one-time Pay Now, saved payments and saving with purchase. One-time Continue is unsupported. With App Switch enabled, tokenization attempts to open PayPal for eligible buyers with the app installed. Otherwise the SDK falls back to web authentication (lines 28–45).

- Enable PayPal, complete onboarding, register and configure universal links, handle app switching and initialize `BTPayPalClient` during app load. The allowlist uses `paypal` for v7 and `paypal-app-switch-checkout` for v6. Optional return URI fallback is available from SDK 6.41 (lines 73–149, 184).
- Returning alone does not establish approval. A nonce signals approval. For saving with purchase, request billing agreement consent and send the nonce to the server for `gateway.transaction.sale` with `storeInVaultOnSuccess: true` (lines 262–295, 347–384).
- The guide warns that mobile SDK certificates expired March 30, 2026, causing SSL/TLS failures on affected versions, and directs iOS merchants to upgrade to 6.17.0+ (lines 17–24).

> [!warning] Different iOS v7 App Switch instructions
> The September 16, 2026 beta guide [[source-braintree-docs-guides-paypal-app-switch-ios-v7]] uses `paypal-app-switch-checkout` and requires `userAuthenticationEmail` (lines 77–90, 203–205 and 243). This December 26 guide assigns that scheme to v6 and uses `paypal` for v7. It describes buyer email as optional and strongly recommended (lines 139–149 and 314–316). Keep the two configurations separate.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/docs/guides/paypal/features/app-switch/ios/v7-2026-12-26|December 26, 2026 website snapshot]]
