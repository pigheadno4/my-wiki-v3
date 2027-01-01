---
title: "November 2026 Stripe Data Pipeline PostgreSQL Troubleshooting"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/common-errors"
raw_files:
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-12-29.md"
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md"
tags: [stripe, data-pipeline, postgresql, troubleshooting]
---

## December 29, 2026 · Resolve common errors with real-time sync to Postgres

Stripe recommends the Supabase Session pooler on port `5432` for Data Pipeline real-time sync to Postgres. After setup, use the pipeline status to diagnose write failures, stale data or a stalled initial backfill.

- In Supabase, open **Connect** and the **Direct** tab, choose **Session pooler** and set **Type** to **URI**. The **Transaction pooler** on port `6543` assigns connections per transaction. **Direct connection** defaults to IPv6 and requires the Supabase IPv4 add-on for Stripe to connect.
- Substitute the dedicated Stripe database username and password, retaining the `.{{PROJECT_REFERENCE}}` username suffix. Store the connection string securely and share it only through the Stripe Dashboard.
- For **Sync error**, check database availability, capacity, Stripe source IP access, user credentials and permissions, CA validity after certificate rotation or renewal, and managed schema integrity. For **Active** with stale data, check table selection, recent Stripe changes and external writes. During **Backfilling**, maintain availability and capacity and leave managed tables and schemas unchanged. Run the sync error checks if backfill stalls or fails. Keep credentials and private keys out of support requests.

November 7, 2026 directed Supabase users to select **URI** and **Session pooler** in **Connection string**, with port `5432` shown in the example (lines 23–28). December 29, 2026 directs users to the **Direct** tab, explicitly recommends Session pooler on `5432` and explains transaction pooling on `6543` and the IPv6 default for direct connections (lines 23–30). The direct connection IPv4 add-on condition, credential handling and post-setup diagnostics stayed the same (November 7, lines 23–72 and December 29, lines 25–74).

Evidence — [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-12-29|Resolve common errors with real-time sync to Postgres, December 29]] · Find your connection URL, lines 15–37. Debug issues after your pipeline is established, lines 39–74.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 hosted Data Pipeline PostgreSQL troubleshooting

The November 7, 2026 [[stripe|Stripe]] troubleshooting guide covers the managed Data Pipeline PostgreSQL connection at setup, and the **Sync error**, **Active** with stale data, and **Backfilling** states after setup. [Troubleshooting scope](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L5-L13) · [Established pipeline states](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L37-L72)

### Initial Supabase connection

In the Supabase Dashboard, choose a **URI** and select **Session pooler** for the IPv4 endpoint Stripe requires. Use a direct connection only when the project has the IPv4 add-on. Replace the initial username component and password with the dedicated Stripe database user's credentials and retain the project-reference suffix. Enter the updated connection string in Stripe Dashboard and store the credentials securely. [Supabase connection settings](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L15-L35)

### Diagnose by pipeline state

- **Sync error.** Check provider status, database availability, storage, connection capacity, network rules allowing all documented Stripe source IPs, and the dedicated user's password and permissions. After certificate rotation or renewal, check that the configured CA certificate is still valid. Confirm Stripe-managed tables and schema remain intact. Send Support the pipeline name, error start time and relevant database configuration changes if unresolved. Keep the connection string, password and private keys out of the support request. [Sync error checks](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L41-L52)
- **Active with stale or missing data.** Confirm the affected table is selected, check recent upstream Stripe object changes, allow time for sync, and check for external writes to Stripe-managed tables or schema. If the stale condition persists, send the pipeline name, table, sample Stripe object IDs and approximate expected update time to Support, omitting database credentials. [Active-state checks](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L54-L62)
- **Backfilling.** Duration depends on selected data and database capacity. Keep the database reachable, maintain storage and connection capacity, and protect the managed schema and tables from changes. If the state stalls or becomes **Sync error**, follow those checks and give Support the pipeline name and approximate backfill start time if needed. [Backfill checks](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07.md#L64-L72)

## Related Pages

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-configure#November 2026 configuring hosted PostgreSQL Data Pipeline sync|Managed Data Pipeline setup and prerequisites]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#November 2026 hosted Data Pipeline real-time PostgreSQL sync|Managed sync scope and preview timing]]
- [[source-github-sync-engine#Evidence Boundary|Separate GitHub Sync Engine repository evidence]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-12-29|December 29, 2026 · Resolve common errors with real-time sync to Postgres]]

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors-2026-11-07|November 7, 2026 Stripe Data Pipeline PostgreSQL troubleshooting]]
