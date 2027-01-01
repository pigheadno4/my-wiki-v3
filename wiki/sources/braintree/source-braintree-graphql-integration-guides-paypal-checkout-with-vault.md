---
title: "Braintree GraphQL PayPal checkout with vault"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/checkout-with-vault"
raw_files:
  - "braintree/graphql/integration_guides/paypal/checkout-with-vault-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

Braintree’s GraphQL checkout-with-vault guide combines an immediate PayPal payment with saving the payment method for future transactions. The merchant server must set `requestBillingAgreement` to `true` in `createPayPalOneTimePayment` and use HTTPS return and cancel URLs with approved hostnames (lines 16–46).

The client redirects the payer to PayPal for approval. The server’s `onApprove` callback passes the payment ID, payer ID and payment token to `tokenizePayPalOneTimePayment` to obtain `paymentMethod.id` (lines 205–218).

**Warning** — For optional risk context, the guide directs merchants to pass `clientMetadataId` in `chargePaymentMethod` at `riskData.deviceData.correlation_id`. The example instead calls `chargePayPalAccount`, omits that field and selects `billingAgreementWithPurchasePaymentMethod` inside `transaction` but returns it outside (lines 155–157, 284–347).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/checkout-with-vault-2026-12-26|December 26, 2026 website snapshot]]
