---
title: "Braintree GraphQL PayPal transaction management"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/transaction-management"
raw_files:
  - "braintree/graphql/integration_guides/paypal/transaction-management-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

Braintree’s GraphQL guide explains how merchants manage PayPal transactions. `merchantAccountId` determines currency. A successful `chargePayPalAccount` immediately captures and settles funds. `authorizePayPalAccount` authorizes without immediate capture (lines 23, 226–231).

- Include any shipping address collected from the payer in the charge. PayPal validates it. Seller protection is possible, not guaranteed. Check `paymentMethodSnapshot.sellerProtectionStatus` (lines 30–32, 144–165). The shipping Variables block duplicates the response (lines 74–142).
- For multiple shipments, use `partialCaptureTransaction` to capture the authorized total incrementally. Capturing more is generally unavailable but may be possible if both the industry and processor support settlement adjustments (lines 312–319).

The examples target the sandbox. Review settings before going live (line 18).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/transaction-management-2026-12-26|December 26, 2026 website snapshot]]
