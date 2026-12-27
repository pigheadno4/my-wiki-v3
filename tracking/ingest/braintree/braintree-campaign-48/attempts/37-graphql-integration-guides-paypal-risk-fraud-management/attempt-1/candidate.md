---
title: "Braintree GraphQL PayPal risk and fraud management"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/risk-fraud-management"
raw_files:
  - "braintree/graphql/integration_guides/paypal/risk-fraud-management-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

PayPal requires risk data when merchants set up payment methods and process payments. The Braintree GraphQL guide directs merchants to consult PayPal sales about which key-value pairs to send based on their industry and available data. Submit those pairs through `createTransactionRiskContext`, then pass the returned `clientMetadataId` when saving or charging the payment method. Risk evaluation occurs at that step (lines 16–68).

The `chargePayPalAccount` example shows where to pass customer device data in `input.transaction.riskData.deviceData` (lines 74–112). The guide excludes recurring transactions initiated from Vault records from this device data guidance (line 149).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/risk-fraud-management-2026-12-26|December 26, 2026 website snapshot]]
