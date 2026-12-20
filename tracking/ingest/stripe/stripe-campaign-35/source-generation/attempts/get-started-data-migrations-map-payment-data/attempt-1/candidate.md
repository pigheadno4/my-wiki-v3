---
title: "Stripe Payment Data Migration Mapping"
type: source
date_ingested: 2026-12-12
original_format: webpage
canonical_url: "https://docs.stripe.com/get-started/data-migrations/map-payment-data"
raw_files:
  - "stripe-get-started-data-migrations-map-payment-data-2026-11-07.md"
tags: [stripe, payments, data-migration, customers]
---

## November 2026 payment data migration mapping

Stripe's standard migration process creates new Customer records alongside imported payment method data. When customers already exist in Stripe, use an old-to-existing Customer map to attach imported payment data without creating duplicate Customer records (raw lines 5–9).

After submitting the migration intake form, reply in the same email thread with a two-column CSV. Use `old_customer_id` for the former processor's unique Customer identifier and `stripe_customer_id` for the corresponding Stripe `cus_…` identifier. To find Stripe IDs, filter the Customers list in Dashboard, choose **Export**, and include the `ID` field (raw lines 11–22 and 27–33).

### Existing customer data and default cards

The tool described in the November 7 capture preserves existing customer-level fields and appends cards that are new to the Customer. A card marked as the default in the imported data file overrides the previous Dashboard default card. The guide does not specify its card-matching criteria or how it handles conflicting mapping rows (raw lines 35–37).

## Related Pages

- [[stripe]]
- [[source-stripe-get-started-data-migrations-overview#November 2026 Stripe data migration planning]]
- [[source-stripe-ach-migrate-from-processor#Key Details]] — Separate returned ACH migration mapping.
- [[source-stripe-subscriptions-migration-toolkit#CSV route and defaults]] — Separate subscription import CSV.

## Raw Sources

- [[raw/stripe-get-started-data-migrations-map-payment-data-2026-11-07|November 2026 existing Customer migration mapping guide]]
