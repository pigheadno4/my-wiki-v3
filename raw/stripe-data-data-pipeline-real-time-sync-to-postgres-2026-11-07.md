<!-- Source URL: https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Real-time sync to Postgres

Access real-time Stripe data with a direct mapping to the Stripe API.

Data Pipeline continuously streams your Stripe data to a Postgres database. Changes in your Stripe account (for example, a new payment or a customer change) appear in your Postgres database within a few seconds. Sync times vary with change volume, and during [public preview](https://docs.stripe.com/release-phases.md), a row can temporarily show an earlier state. See [Limitations](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres.md#limitations) for changes that can take longer.

Unlike webhooks, which deliver event notifications for individual changes and require you to build and maintain your own data store, Data Pipeline maintains a continuously synchronized copy of all your Stripe data in your Postgres database. This means you can query your complete Stripe dataset without writing event handlers or managing state.

## Data availability 

A data pipeline can include everything in the public Stripe API that supports a list endpoint. See the [real-time sync schema](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/schema.md) for the tables, columns, and Postgres data types available to sync. This means:

- All listable resources are available: charges, customers, subscriptions, payment intents, invoices, and so on.
- Resources that return a single object rather than a list aren’t available. For example, [Balance](https://docs.stripe.com/api/balance.md) is a single object and can’t be synced.
- Data Pipeline only includes data available through the public API.

You control which tables to sync. You can enable or disable syncing for individual tables at any time through the [Dashboard](https://dashboard.stripe.com/data-management/pipeline).

## Next steps 

[Configure Postgres for real-time sync](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/configure.md) to prepare your database and connect it to Stripe.

## Limitations 

During public preview, the following changes can take up to 10 minutes to appear in your Postgres database:

- Updates to `payment_intents`, `invoice_items`, `setup_intents`, `identity_verification_sessions`, `topups`, `quotes`, and `climate_orders`, including status changes. Creates for these tables sync in real time.
- Creates in `checkout_sessions`. Updates to this table sync in real time.

Only the listed operations are subject to these delays. Other changes sync in real time.
