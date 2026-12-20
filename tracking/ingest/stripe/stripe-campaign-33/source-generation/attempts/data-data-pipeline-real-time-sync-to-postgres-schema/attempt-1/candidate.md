---
title: "November 2026 Stripe Data Pipeline PostgreSQL Sync Schema"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/schema"
raw_files:
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md"
tags: [stripe, data-pipeline, postgresql, schema]
---

## November 2026 hosted Data Pipeline PostgreSQL schema

The November 7, 2026 [[stripe|Stripe]] schema guide maps API resources to PostgreSQL tables and column types for managed Data Pipeline real-time sync at API version `2026-03-25.dahlia`. It identifies `_account_id`, `_updated_at` and `_raw_data` as sync metadata and describes `_raw_data` as the complete Stripe API resource JSON. The `charges` projection distinguishes the resource's `created: bigint` from the sync field `_updated_at: timestamptz` and lists `_raw_data` and nested fields such as `billing_details` as `jsonb`. [Version and metadata](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L5-L12) · [Charge columns](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L14-L66)

### Find a table in the captured schema

| Resource group | Dated table and column catalog |
| --- | --- |
| Payments and Billing | [Charges, Checkout Sessions, PaymentIntents, Payment Links, PaymentMethods, refunds and SetupIntents](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L14-L350) · [Billing, invoices, products and subscriptions](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L352-L807) |
| Customers, Connect, balances and payouts | [Customers](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L809-L844) · [Connect accounts, fees, topups and transfers](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L846-L933) · [Balance Transactions and payouts](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L935-L986) |
| Issuing, Radar, Terminal and Tax | [Issuing and Radar](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L988-L1186) · [Terminal and Tax](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L1188-L1244) |
| Identity, Financial Connections, Treasury, Climate and other | [Identity through Treasury](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L1246-L1320) · [Climate, files and test clocks](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L1322-L1391) |

The captured Connect `accounts` label points to `/api/v2/accounts/object`. The same projection lists `controller: jsonb` and the boolean fields `charges_enabled`, `details_submitted` and `payouts_enabled`. These are the documented sync columns and associated API documentation locator. Use the API reference for API request and response contracts. The schema lists names and types, including sensitive-field projections, and leaves actual value population and masking behavior unspecified. [Connect accounts projection](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L846-L873) · [Issuing and Identity column listings](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L1042-L1072) · [Identity VerificationSessions](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07.md#L1246-L1270)

## Related Pages

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#November 2026 hosted Data Pipeline real-time PostgreSQL sync|Managed PostgreSQL sync scope]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure#November 2026 configuring hosted PostgreSQL Data Pipeline sync|Managed PostgreSQL setup]]
- [[source-github-sync-engine#Evidence Boundary|Separate GitHub Sync Engine repository evidence]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-schema-2026-11-07|November 7, 2026 Stripe Data Pipeline PostgreSQL sync schema]]
