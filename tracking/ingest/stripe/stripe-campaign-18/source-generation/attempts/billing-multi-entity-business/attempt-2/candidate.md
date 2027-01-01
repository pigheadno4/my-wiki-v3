---
title: "Stripe Billing for a Multi-Entity Business"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/billing/multi-entity-business"
raw_files:
  - "stripe-billing-multi-entity-business-2026-11-07.md"
tags: [stripe, billing, connect, legal-entities, subscriptions]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] guide says each legal entity requires a separate Stripe account. It recommends a Connect platform as the integration entry point with connected accounts that have full Dashboard access. Each account owns its Customers, Subscriptions and product catalog. The app routes checkout to the relevant entity, and the backend uses the shared platform API key and target account ID to make a direct charge. The guide describes settlement to that entity’s bank account (raw lines 7–25).

## Account-scoped billing operations

Use a catalog for each connected account when making direct charges. Product IDs and lookup-key names need only be unique within the connected account. Retain the Customer ID and Stripe account ID together so entitlement checks use the correct account's invoices and subscriptions. Configure revenue recovery per account. The guide describes consolidation through warehouse exports for metrics and Revenue Recognition for accounting (raw lines 27–33). When reporting taxes as a single entity across two Stripe accounts, it describes exporting and combining those two accounts’ reports (raw lines 47–49).

## Payment method cloning limits

The guide lists `card` and `us_bank_account` as the supported clone types. It excludes clones from a connected account to another connected account or to the platform account (raw lines 59–67).

## Related Pages

- [[stripe-subscriptions#Customer Models]] — The Billing customer and subscription model.
- [[source-stripe-api-accounts]] — Connect Accounts API overview.
- [[stripe-accounts-v2]] — Accounts v2 configurations and roles.

## Raw Sources

- [[raw/stripe-billing-multi-entity-business-2026-11-07|Stripe guide captured November 7, 2026]]
