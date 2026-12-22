---
title: "Stripe — Deprecated direct ACH Credit Transfers migration to USD bank transfers"
type: source
date_ingested: 2026-12-21
original_format: webpage
canonical_url: "https://docs.stripe.com/payments/customer-balance/direct-sources-migration"
raw_files:
  - "stripe-payments-customer-balance-direct-sources-migration-2026-11-07.md"
tags: [stripe, bank-transfers]
---

## Overview

The November 7, 2026 capture documents a deprecated guide for direct Sources or Charges API integrations using legacy ACH Credit Transfers. It describes moving to USD bank transfers on PaymentIntents and identifies [Migrate to the Payment Intents and Payment Methods APIs](https://docs.stripe.com/payments/payment-methods/transitioning.md) as its successor.

## Key takeaways and detail locators

- Stripe required existing ACH Credit Transfers users to migrate to the Payment Methods API. It had deprecated Sources and described removal of local payment method support as planned, without reporting that removal was complete. (L9–17)
- Check the **Eligible** tab in Dashboard payment method settings. If ACH Credit Transfers appears, check whether the Sources integration passes `ach_credit_transfer`. The guide rules out legacy use if either check fails. Activate USD bank transfers in payment method settings. (L21–32)
- For the optional individual-customer test, attach a Credit Transfer Source to a test customer and save its `ach_credit_transfer` bank details. Build the PaymentIntents integration for that customer while keeping the Sources implementation running. (L34–39)
- After testing the new integration, compare the saved bank details with the customer’s funding instructions under **Cash balance** → **View balance details** in the Dashboard or retrieve the instructions through the Funding Instructions API. (L40–41)
- Remove the legacy Sources or Charges integration only after verifying the migration for individual customers in both sandbox and live mode. The optional test alone does not establish that both checks passed. (L43–45)

## Related

- [[stripe]]
- [[stripe-bank-transfers]]

## Raw Sources

- [[raw/stripe-payments-customer-balance-direct-sources-migration-2026-11-07|payments/customer-balance/direct-sources-migration · 2026-11-07]]
