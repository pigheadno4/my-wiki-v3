<!-- Source URL: https://docs.stripe.com/data/data-pipeline -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Data Pipeline

Use Data Pipeline to sync data to Postgres or a data warehouse.

[Stripe Data Pipeline](https://dashboard.stripe.com/settings/stripe-data-pipeline) syncs Stripe data to Postgres, a data warehouse, or cloud storage without writing code. Use it to query API-resource data for your application or combine reporting data with other business data for financial analysis. The available datasets, schema, and update timing depend on the sync model you choose. If you have questions about support for your data destination, contact [Stripe support](https://support.stripe.com/contact/email?topic=third_party_integrations&subject=Stripe%20Data%20Pipeline%20%28SDP%29).

## Choose your sync model 

Choose a sync model based on the data, and update timing your workload needs before you set up a destination. Real-time Postgres sync and analytical exports differ in coverage and schema, not only delivery speed.

| Selection criterion | Real-time Postgres sync | Analytical exports to a warehouse or cloud storage |
| --- | --- | --- |
| Intended workload | Query recent invoice status for your application with [real-time Postgres sync](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres.md). | Analyze recognized revenue alongside other business data with [warehouse exports](https://docs.stripe.com/data/access-data-in-warehouse/data-warehouses.md) or [cloud storage exports](https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage.md). |
| Coverage | Public Stripe API resources that support list endpoints. Doesn’t include derived reporting datasets. | API-backed data and derived reporting datasets, including Revenue Recognition and fee reporting. Availability varies by region and product. |
| Schema | API resources mapped to Postgres tables. See the [real-time sync schema](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres/schema.md). | API-backed and derived reporting tables. See the [Stripe data schema](https://docs.stripe.com/data/schema.md). |
| Freshness | Usually a few seconds. Some operations can take up to 10 minutes during public preview. See [sync limitations](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres.md#limitations). | Dataset-specific cadence and freshness measured in hours. See [dataset freshness](https://docs.stripe.com/data/data-pipeline/data-freshness.md#dataset-freshness). |
| Consistency and completeness | During public preview, a row can temporarily show an earlier state. | `Data landed` is the delivery time, not `Data as of`. For API-backed data, `Data as of` indicates the timestamp through which the snapshot includes all data. This varies for derived datasets. See [data freshness](https://docs.stripe.com/data/data-pipeline/data-freshness.md). |

## Get started 

[How Data Pipeline works](https://docs.stripe.com/data/access-data-in-warehouse.md): Learn what you can do with Data Pipeline.

[Sync real-time data to Postgres (Public preview)](https://docs.stripe.com/data/data-pipeline/real-time-sync-to-postgres.md): Continuously sync Stripe data to your Postgres database to power your application without maintaining webhook infrastructure.

[Export data to Google Cloud storage](https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/google-cloud-storage.md): Automate recurring data exports from Stripe to your Google Cloud Storage.

[Export data to Amazon S3 storage](https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/aws-s3-storage.md): Automate recurring data exports from Stripe to your Amazon S3 Storage bucket.

[Export data to Azure Blob storage](https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/azure-blob-storage.md): Automate recurring data exports from Stripe to your Azure Blob Storage.

[Customize your data exports](https://docs.stripe.com/data/export-customizations.md): Customize your data exports and delivery options with Data Pipeline.
