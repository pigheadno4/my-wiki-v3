---
title: "Stripe — Deprecated direct SEPA Credit Transfer migration to EUR bank transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/direct-sepa-ct-sources-migration"
raw_files:
  - "stripe-payments-customer-balance-direct-sepa-ct-sources-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 snapshot preserves a superseded guide for migrating direct SEPA Credit Transfer integrations from Sources or Charges to EUR bank transfers on PaymentIntents. It describes how to run both integrations during testing and when to retire the legacy integration.

## Key takeaways and detail locators

- The guide points to [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md) as its replacement. Stripe described Sources as deprecated and removal of local payment method support as planned. The warning specifically directs ACH Credit Transfer users to migrate to the Payment Methods API and mentions USD bank transfers, although the guide covers EUR and SEPA (L5–19).
- The guide applies to legacy SEPA Credit Transfers on Sources or Charges. For Sources integrations, check for the `sepa_credit_transfer` payment method type. The guide directs merchants to enable EUR bank transfers in Dashboard payment method settings (L21–32).
- For the optional individual-customer test, record the bank details from the test customer's Source under `sepa_credit_transfer`. Build the PaymentIntents integration for that same customer while retaining the existing Sources implementation (L34–39).
- After testing the integration, retrieve the customer's funding instructions through **Cash balance** → **View balance details** in the Dashboard or through the Funding Instructions API. The guide says to verify that the new instructions differ from the recorded Source bank details (L40–41).
- The guide permits removing the Sources or Charges integration and relying entirely on PaymentIntents after validating the migration for individual customers in both test and live mode (L43–45).

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-direct-sepa-ct-sources-migration-2026-11-07|payments/customer-balance/direct-sepa-ct-sources-migration · 2026-11-07]]
