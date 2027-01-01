<!-- Source URL: https://docs.stripe.com/data/import-external-data -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Import external data into Stripe

Import data from cloud storage, app stores, and file uploads into Stripe products.

Import data on a recurring basis from [Amazon S3](https://docs.stripe.com/data/import-external-data/connectors/s3.md), [Google Cloud Storage](https://docs.stripe.com/data/import-external-data/connectors/gcs.md), the [Apple App Store](https://docs.stripe.com/data/import-external-data/connectors/apple-app-store.md), or [Google Play](https://docs.stripe.com/data/import-external-data/connectors/google-play.md). You can also upload files one time from the product that uses the data. These import options support usage-based billing, Capital, Stripe Tax, and Revenue Recognition.

## Ways to import 

- **Recurring connector**: Connect your source. Stripe then checks for data to import on a schedule. Set up and manage connections in **Connectors** in [Data management](https://dashboard.stripe.com/data-management/connectors).
- **One-time file upload**: Upload a CSV file from the destination product’s page using its template and instructions. Use this option for backfills and corrections, following the product’s requirements.

In **Import sets** in [Data management](https://dashboard.stripe.com/data-management), you can view import processing status, review file processing details after completion, and download errors to resolve them. For product-specific status and errors, check the destination product’s import page.

## Connectors 

Select a connector for your source. For bucket imports, choose a data template that matches the destination product and file format.

[Amazon S3](https://docs.stripe.com/data/import-external-data/connectors/s3.md): Import CSV, TSV, JSON, or JSON Lines files from an S3 bucket. Use data templates for Billing meter events, Capital underwriting (public preview), and other supported data.

[Google Cloud Storage](https://docs.stripe.com/data/import-external-data/connectors/gcs.md): Import files from a Google Cloud Storage bucket into Stripe using a matching data template.

[Apple App Store®](https://docs.stripe.com/data/import-external-data/connectors/apple-app-store.md): Import auto-renewable subscription data from the Apple App Store on a schedule for Revenue Recognition.

[Google Play](https://docs.stripe.com/data/import-external-data/connectors/google-play.md): Import Google Play financial reports on a schedule for Revenue Recognition.

[Shopify](https://docs.stripe.com/use-stripe-apps/shopify.md): Import Shopify transactions into Stripe Tax for threshold monitoring, reporting, and filing.

[Campfire (Private preview)](https://docs.stripe.com/use-stripe-apps/campfire.md): Include Campfire invoice sales in Stripe Tax reporting and filing as you send invoices or receive payments. Request access to the private preview to connect your workspace.

[Rillet (Private preview)](https://docs.stripe.com/use-stripe-apps/rillet.md): Include fully paid Rillet invoices in Stripe Tax reporting and filing. Request access to the private preview to connect your organization.

[QuickBooks (Private preview)](https://docs.stripe.com/use-stripe-apps/quickbooks.md): Record QuickBooks Online invoices and refund receipts in Stripe Tax when you email them from QuickBooks. Request access to the private preview to connect your account.

## Import into a specific product 

Follow the destination product’s guide for setup requirements, file formats, processing details, and corrections.

| Product | When and how to import |
| --- | --- |
| Revenue Recognition | Recognize revenue from external sales, adjust recognition schedules, exclude transactions, or add journal entries. [Upload CSV files](https://docs.stripe.com/revenue-recognition/data-import.md). |
| Stripe Tax | Include external sales in tax obligation monitoring and reporting. [Upload transaction CSV files](https://docs.stripe.com/tax/imports.md). |
| Billing meter events | Record meter events to bill customers for their usage. [Upload usage in the Dashboard](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-in-bulk-dashboard.md) or [import files from Amazon S3](https://docs.stripe.com/billing/subscriptions/usage-based/recording-usage-in-bulk.md). |
| Capital (Public preview) | Include non-Stripe transactions in Capital underwriting for connected accounts. [Upload transaction CSV files or set up Amazon S3 imports](https://docs.stripe.com/capital/import-non-stripe-data.md). |

## Verify import and product processing 

Verify both milestones before treating an import as complete:

1. **Import result**: In [Data management](https://dashboard.stripe.com/data-management) or the product’s import page, check processing status and record-level errors. Resolve any failed records.
2. **Business result**: Follow the [destination product’s guide](https://docs.stripe.com/data/import-external-data.md#product-imports) to verify its reports or other output. A successful file import doesn’t mean the product has finished processing the data.

For manual Revenue Recognition imports, reports typically update in 3–4 hours, but mobile app store imports have a different timeline. Stripe fetches Apple App Store data on a schedule, and Revenue Recognition processing takes approximately 24 hours after connector import. Check the report’s data freshness timestamp before re-importing data that isn’t visible yet. For timing by data source and interface, see [Revenue Recognition data freshness](https://docs.stripe.com/revenue-recognition/data-freshness.md).

### Request access to ingesting data that isn’t currently supported.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/data/import-external-data" \
  -d '{"email": "EMAIL", "preview": "udap_ingestion_preview"}'
```
