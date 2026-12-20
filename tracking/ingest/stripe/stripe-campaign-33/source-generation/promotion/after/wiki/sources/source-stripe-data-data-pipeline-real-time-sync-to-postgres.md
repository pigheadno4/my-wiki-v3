---
title: "November 2026 Stripe Data Pipeline Real-time PostgreSQL Sync"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres"
raw_files:
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07.md"
tags: [stripe, data-pipeline, postgresql]
---

## November 2026 hosted Data Pipeline real-time PostgreSQL sync

The November 7, 2026 [[stripe|Stripe]] guide describes the public-preview Data Pipeline service continuously syncing a copy of Stripe objects to a PostgreSQL database. It describes changes appearing within a few seconds, with timing varying by change volume and rows temporarily able to show an earlier state. This is a managed synchronized data copy. The guide frames webhooks separately as individual change notifications. [Continuous sync and public-preview timing](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07.md#L5-L11)

### Resource scope and table selection

The guide limits the synchronized copy to public Stripe API resources that have a List endpoint. Singleton resources such as Balance are excluded, along with non-public API data. Enable or disable individual tables in the Stripe Dashboard. The related schema and configuration guides cover the PostgreSQL tables and setup. [Data availability and Dashboard controls](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07.md#L13-L25)

### Preview operations that can take up to ten minutes

- For `payment_intents`, `invoice_items`, `setup_intents`, `identity_verification_sessions`, `topups`, `quotes` and `climate_orders`, updates, including status changes, may take up to ten minutes. The guide describes creates for these tables as real time.
- For `checkout_sessions`, creates may take up to ten minutes. The guide describes updates as real time. It describes other changes outside the listed operations as real time, subject to the stated volume and temporary staleness caveats. [Preview operation list](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07.md#L27-L34) · [General timing caveats](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07.md#L7-L11)

## Related Pages

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure#November 2026 configuring hosted PostgreSQL Data Pipeline sync|Configure managed PostgreSQL sync]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema#November 2026 hosted Data Pipeline PostgreSQL schema|Managed PostgreSQL sync schema]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors#November 2026 hosted Data Pipeline PostgreSQL troubleshooting|Managed PostgreSQL troubleshooting]]
- [[source-github-sync-engine#Overview|GitHub Sync Engine repository overview]]
- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access|Data Pipeline warehouse and storage routes]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-2026-11-07|November 7, 2026 hosted Stripe Data Pipeline PostgreSQL sync]]
