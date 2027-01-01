---
title: "Braintree GraphQL PayPal vaulted payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/vaulted-payments"
raw_files:
  - "braintree/graphql/integration_guides/paypal/vaulted-payments-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

The December 26, 2026 Braintree GraphQL guide covers saving PayPal credentials without an immediate payment for future purchases, subscriptions or recurring billing. The merchant server initiates a billing agreement with HTTPS return and cancellation URLs on approved hostnames. The client redirects the payer to PayPal for approval (lines 35–47).

The server tokenizes the approved agreement and passes the resulting payment method ID to `vaultPaymentMethod`. Later, the server calls `chargePaymentMethod` with the vaulted ID and transaction details (lines 235–240 and 293–298).

**Tokenization warning.** The `onApprove` instructions specify payment ID, payer ID and payment token (lines 160–169), while the variables example supplies `merchantAccountId` and `billingAgreement.billingAgreementToken` (lines 200–210).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/vaulted-payments-2026-12-26|December 26, 2026 website snapshot]]
