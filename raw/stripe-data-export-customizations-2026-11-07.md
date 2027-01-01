<!-- Source URL: https://docs.stripe.com/data/export-customizations -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Customize your data exports

Use Data Pipeline to customize your data exports and delivery options.

Data Pipeline allows you to make several customizations to your data export to best support your needs.

## Pause table syncing

You can click into any table and select **Pause sync**. This stops future syncs of this table to your warehouse or cloud storage destination.

## Set a custom schedule

By default, tables are delivered to your destination on a set cadence, with loads every 3 hours (for example 00:00 UTC, 03:00 UTC, and so on). With custom scheduling, you can select which data loads you want to subscribe to, for example if you prefer data to only be loaded once a day.

## Pause your pipeline

You can pause your entire pipeline, and unpause at any time. This means that you won’t receive data for any tables.

## Dashboard report exports

You can automatically deliver standard dashboard reports like Revenue Recognition, Balance Summary, and Payout Reconciliation to your data warehouses using your configured data pipeline. Click **Export** next to the report and choose where to send the report as a CSV file.
