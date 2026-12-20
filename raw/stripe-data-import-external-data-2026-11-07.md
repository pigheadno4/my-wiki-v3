<!-- Source URL: https://docs.stripe.com/data/import-external-data -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Import external data into Stripe

Automatically import and map external data from other sources with no-code connectors.

Use the [Stripe Dashboard](https://dashboard.stripe.com/data-management) to automatically upload data from other sources into Stripe. Under **Data Management**, you can:

- Connect your Apple App Store data to import subscriber data.
- View the processing status of your Import Sets.
- Get detailed information on file processing after completion.
- Download and resolve Import Set errors.

## Supported use cases 

We support the following use cases:

- Importing an Apple App Store subscriber report to power [Revenue Recognition reports](https://dashboard.stripe.com/revenue-recognition).

- Importing a Google Play report to power Revenue Recognition reports.

- Importing a JSON file of bulk metered events to power [usage based billing](https://docs.stripe.com/billing/subscriptions/usage-based.md).

- Manually uploading a file as a one-time import.

- [Third-party transaction data imports](https://docs.stripe.com/tax/imports.md) to [Stripe Tax](https://docs.stripe.com/tax.md) for comprehensive tax reporting.

- Setting up recurring imports with a data connector, such as Amazon S3.

## Get started 

[Amazon S3](https://docs.stripe.com/data/import-external-data/connectors/s3.md): Automate recurring file imports from your Amazon S3 bucket to Stripe.

[Apple App Store®](https://docs.stripe.com/data/import-external-data/connectors/apple-app-store.md): Use the Apple App Store to Stripe to automate recurring file imports.

[Google Play Store](https://docs.stripe.com/data/import-external-data/connectors/google-play.md): Automate recurring file imports from Google Play Store to Stripe.

### Request access to ingesting data that isn’t currently supported.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/data/import-external-data" \
  -d '{"email": "EMAIL", "preview": "udap_ingestion_preview"}'
```
