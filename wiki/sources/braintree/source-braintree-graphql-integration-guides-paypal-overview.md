---
title: "Braintree GraphQL PayPal integration overview"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/overview"
raw_files:
  - "braintree/graphql/integration_guides/paypal/overview-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

The December 26, 2026 guide describes accepting PayPal payments through Braintree GraphQL APIs alone. After the buyer approves payment at checkout, Braintree sends a single-use payment token to the merchant server, which can use it to process the payment (lines 16–29).

Lines 37–40 distinguish four flows. One-time Payments charges immediately without saving the payment method. Checkout with Vault charges immediately and saves it. Vaulted Payments saves it without an immediate charge. Recurring Payments uses saved payment details for automatic billing.

For linked sandbox testing, create a PayPal Business sandbox account in the same country as the Braintree sandbox account. Lines 53–91 cover account creation, credential retrieval and linking in Braintree.

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/overview-2026-12-26|December 26, 2026 website snapshot]]
