---
title: "Braintree GraphQL PayPal one-time payments"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/one-time-payments"
raw_files:
  - "braintree/graphql/integration_guides/paypal/one-time-payments-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

The December 26, 2026 Braintree GraphQL guide covers a single immediate PayPal payment without vaulting. Merchants create a risk context and use `paypalRiskCorrelationId` for client setup and payment creation. STC requires it. Use `clientMetadataId` for the charge’s `riskData.deviceData.correlation_id` despite identical example values (lines 26–31, 63–64, 152, 297–307).

- Full-page redirect uses Data Collector and `createPayPalOneTimePayment`. The return URL needs an approved HTTPS hostname and the cancel URL must use HTTPS. After approval, tokenize the returned payment and payer IDs. The mutation example is incomplete (lines 73–92, 148–157, 226–257).
- The unversioned `braintree.paypalCheckout` button example tokenizes on approval and sends the nonce to the server. It does not establish SDK v6 compatibility (lines 94–145).

Both flows use `chargePaymentMethod` for capture (lines 273–285).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/one-time-payments-2026-12-26|December 26, 2026 website snapshot]]
