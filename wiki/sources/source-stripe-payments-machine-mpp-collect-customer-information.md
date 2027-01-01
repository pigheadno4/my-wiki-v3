---
title: "Stripe — Collect customer information for machine payments"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/machine/mpp/collect-customer-information"
raw_files:
  - "stripe-payments-machine-mpp-collect-customer-information-2026-11-07.md"
tags: [stripe, machine-payments]
---

## Overview

The November 7, 2026 guide explains how sellers with an existing MPP endpoint can collect request context and fulfillment details, associate repeat payments with a Stripe Customer, and supplement missing billing information when an agent pays with a Shared Payment Token (SPT).

## Key takeaways and detail locators

- Use request headers and metadata for logging, traffic analysis and access controls. Clients and proxies can alter or omit these signals, so they cannot establish identity. Attach only non-sensitive context to PaymentIntent metadata through `mppx`’s `paymentIntentOptions` (L15–49). The sandbox example checks `user_agent` in the Dashboard (L53–63).
- Collect only the data needed for the transaction or fulfillment. Require the agent to supply it in the request body or URL parameters and validate required fields before issuing a payment challenge. Identify invalid or missing fields and their expected formats. The name and email example checks only for presence and returns HTTP 400 on failure (L65–105).
- Attach the authenticated account’s Customer ID to the PaymentIntent. For unauthenticated requests, agent-provided details can help group payments but do not prove identity. Mark Customers created through this flow with metadata and handle duplicates and incorrect associations (L108–114).
- Defer expensive work and side effects until the request supplies a payment credential. A `paymentIntentOptions` resolver lets `mppx` validate the credential first when possible. The example searches by email for a Customer marked `machine_payment: 'true'` or creates one using a challenge-based idempotency key. Payment validation and fulfillment follow separately (L116–165). The sandbox test checks the Customer’s payments in the Dashboard (L169–179).
- For SPT payments, retrieve the granted token to fill gaps in customer or billing data and inform fulfillment and risk decisions. The example returns `undefined` if credential parsing fails or the SPT is absent, then uses the public preview Stripe Node SDK for retrieval when an SPT is present. Billing contact details, card brand and card country depend on the payment method. Handle missing values (L181–229).

## Related

- [[stripe]]
- [[stripe-machine-payments]]

## Raw Sources

- [[raw/stripe-payments-machine-mpp-collect-customer-information-2026-11-07|payments/machine/mpp/collect-customer-information · 2026-11-07]]
