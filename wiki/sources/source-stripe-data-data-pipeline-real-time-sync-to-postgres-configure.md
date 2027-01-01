---
title: "November 2026 Configuring Stripe Data Pipeline PostgreSQL Sync"
type: source
date_ingested: 2026-12-06
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/configure"
raw_files:
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-12-29.md"
  - "stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md"
tags: [stripe, data-pipeline, postgresql, configuration]
---

## December 29, 2026 · Configure Postgres for real-time syncing

Connect a PostgreSQL database you own or manage to Stripe Data Pipeline for backfill and near-real-time sync. The December 29, 2026 guide specifies PostgreSQL 17 or later for Supabase and 13 or later for all other providers.

- Supabase OAuth requires no database password entry or pooler selection. If prompted, choose a new or existing project. Stripe enables SSL enforcement and temporary access on an existing project. Keep `stripe_sdp_data` or change only the suffix after `stripe_sdp_`. For manual Supabase setup, select **Postgres** and use the Supabase connection string. Neon also offers Dashboard OAuth.
- For manual setup, use a dedicated non-administrator account with `CONNECT` and `CREATE`, username and password authentication, and a separate schema per pipeline. IAM database authentication is unsupported. Lakebase requires a long-lived native role password because its one-hour OAuth passwords are unsupported.
- For live sync, allow every listed Stripe address and range. Stripe uses SSL and recommends hostname and certificate verification. After confirming connectivity, Stripe creates and manages the schema and tables. Keep access read-only because external writes can cause sync errors and inconsistent data. Don’t modify or drop managed objects.

November 7, 2026 gave a general PostgreSQL 13 minimum and a short Supabase OAuth procedure (lines 19–24 and 89–95). December 29, 2026 specifies 17 or later for Supabase and retains 13 or later elsewhere. It details Supabase authorization, existing-project settings, schema naming and the manual connection option (lines 19–27 and 92–104). Both captures describe the same backfill followed by near-real-time sync and warn against modifying managed objects (November 7 lines 153–161 and December 29 lines 162–170).

Evidence — [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-12-29|Configure Postgres for real-time syncing, December 29]] · Use a supported PostgreSQL version, lines 22–27. Connect your database in the Dashboard, Supabase, lines 92–104. What Stripe configures, lines 162–170.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## November 2026 configuring hosted PostgreSQL Data Pipeline sync

The November 7, 2026 [[stripe|Stripe]] Data Pipeline guide describes configuring a PostgreSQL destination you own or manage for Stripe's managed sync. Supabase and Neon can connect through Dashboard OAuth using an existing project or a new project provisioned during setup. For providers using manual setup, the capture specifies PostgreSQL 13 or later, username and password authentication and a dedicated Stripe database user with `CONNECT` and `CREATE` on the database. The manual workflow has no IAM database authentication. If syncing every available table, the guide estimates about 1 GB of storage per 100,000 charges, with actual use varying by account and table selection. [Provider choice and manual prerequisites](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L7-L48) · [OAuth provider setup](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L87-L103)

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors#November 2026 hosted Data Pipeline PostgreSQL troubleshooting]] — PostgreSQL connection and replication errors surfaced by Data Pipeline.

### Separate schemas and secure the connection

- Use a dedicated schema for each pipeline. When syncing several Stripe accounts to one database, use Advanced setup for distinct schema names. In the documented live setup, permit inbound connections from every address and range in the dated Stripe source list because the service can use any of them. [Schema isolation and documented network ranges](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L50-L81)
- Stripe connects over SSL. For other PostgreSQL vendors, the connection string with `sslmode=require` requires encryption. To verify the server name and certificate, select that option in Advanced setup and supply the CA certificate. [SSL and verification guidance](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L83-L85) · [Manual vendor setup](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L135-L151)
- For Lakebase, the one-hour OAuth passwords are unsupported for this workflow. Enable native PostgreSQL password connections and use a dedicated role with a long-lived password. The guide says Stripe always uses `sslmode=verify-full` with Lakebase's publicly trusted certificate. [Lakebase authentication and verification](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L105-L133)

### Leave sync tables under Stripe management

After connectivity is confirmed, Stripe creates the specified schema, using `stripe` when a connection string is supplied, and creates and manages a table for each enabled object. It backfills the selected tables and then syncs changes on a near-real-time basis. Read-only queries and analytics tools can use the managed tables. External writes or dropping managed objects can cause sync errors or inconsistent data. [Managed schema, backfill and access](../../raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07.md#L153-L161)

## Related Pages

- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres#November 2026 hosted Data Pipeline real-time PostgreSQL sync|Managed sync scope and preview timing]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-schema#November 2026 hosted Data Pipeline PostgreSQL schema|Managed PostgreSQL schema]]
- [[source-stripe-data-data-pipeline-real-time-sync-to-postgres-common-errors#November 2026 hosted Data Pipeline PostgreSQL troubleshooting|Managed PostgreSQL troubleshooting]]
- [[stripe-financial-reporting#Related routes|Stripe financial reporting routes]]

## Raw Sources

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-12-29|December 29, 2026 · Configure Postgres for real-time syncing]]

- [[raw/stripe-data-data-pipeline-real-time-sync-to-postgres-configure-2026-11-07|November 7, 2026 configuring Stripe Data Pipeline PostgreSQL sync]]
