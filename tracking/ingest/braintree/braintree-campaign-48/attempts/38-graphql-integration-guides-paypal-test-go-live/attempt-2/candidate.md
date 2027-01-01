---
title: "Braintree GraphQL PayPal testing and go-live"
type: source
date_ingested: 2026-12-27
original_format: webpage
canonical_url: "https://developer.paypal.com/braintree/graphql/integration_guides/paypal/test-go-live"
raw_files:
  - "braintree/graphql/integration_guides/paypal/test-go-live-2026-12-26.md"
tags: [braintree, paypal-braintree-integration]
---

## Overview

Braintree recommends mocked PayPal responses for sandbox testing. Mocks send no data to the PayPal sandbox and are incompatible with the JavaScript v3 SDK’s PayPal Checkout component. For end-to-end testing, link the PayPal and Braintree sandboxes and use Braintree sandbox API credentials (lines 17–38).

The accounts are separate. Braintree recommends manually matching production settings to sandbox settings. Merchants should update the server with user-specific production credentials. The server’s client token suffices without additional client configuration (lines 44–76).

Limit production tests to a few low-value sales using real payment methods. Sandbox values do not work. Submit sales for settlement and verify bank deposits. Each settled test debits the payment method and incurs applicable fees (lines 79–86).

## Related

- Company [[braintree]]
- Topic [[paypal-braintree-integration]]

## Raw Sources

- [[raw/braintree/graphql/integration_guides/paypal/test-go-live-2026-12-26|December 26, 2026 website snapshot]]
