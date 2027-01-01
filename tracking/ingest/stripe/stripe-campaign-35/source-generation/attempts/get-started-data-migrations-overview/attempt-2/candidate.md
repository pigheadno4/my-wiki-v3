---
title: "Stripe Payment Data Migration Planning"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/overview"
raw_files:
  - "stripe-get-started-data-migrations-overview-2026-11-07.md"
tags: [stripe, payments, data-migration, subscriptions]
---

## November 2026 Stripe data migration planning

Build the Stripe payment integration for one-time payments and subscriptions as applicable. Design a card-information update flow and plan to route new customers to Stripe first, with the guide's goal of reaching all new customers before moving existing customers (raw lines 9–26).

### Coordinate and remap

Determine the payment details and method types to migrate, the customer-record count and timing constraints with the prior processor. Send Stripe Migrations the prior processor, Stripe account number, record count and method types. Introduce the processor to Stripe's team and provide any requested information (raw lines 28–39).

During migration, track the two processors' communication and handle reported issues. The guide says to look for an emailed JSON mapping file from Stripe, parse it to update the merchant database, and plan subscription remapping where applicable before charging existing customers on Stripe. The mapping schema and transfer timing are outside this overview (raw lines 41–49).

### PAN transfer directions and assistance

Stripe points to three distinct paths for sensitive payment data: import from another processor, copy between Stripe accounts, and export to another processor. Stripe assistance requires customer records together with their associated payment data. For customer-only data, use the Customers API. The guide says PAN migration can proceed without Sigma or Data Pipeline, and describes PCI compliance as a shared Stripe and merchant responsibility (raw lines 51–63).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-pan-import#November 2026 Stripe PAN data import]]
- [[raw/stripe-get-started-data-migrations-pan-copy-self-serve-2026-11-07]] — Stripe-to-Stripe PAN copy variant selector.
- [[source-stripe-get-started-data-migrations-pan-export#November 2026 Stripe payment data export]]
- [[source-stripe-get-started-data-migrations-map-payment-data#November 2026 payment data migration mapping]] — Separate input map for existing Stripe Customers.
- [[source-stripe-subscriptions-migration#Decision Matrix]]

## Raw Sources

- [[raw/stripe-get-started-data-migrations-overview-2026-11-07|November 2026 payment data migration overview]]
