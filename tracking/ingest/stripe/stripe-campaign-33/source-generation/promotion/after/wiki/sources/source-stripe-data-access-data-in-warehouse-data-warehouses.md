---
title: "November 2026 Stripe Data Pipeline Cloud Data Warehouses"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/data-warehouses"
raw_files:
  - "stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md"
tags: [stripe, data-pipeline, data-warehouses]
---

## November 2026 Data Pipeline cloud data warehouses

The November 7, 2026 [[stripe|Stripe]] guide covers exports to Snowflake on AWS, Azure or Google Cloud, encrypted Amazon Redshift RA3, Databricks, and BigQuery. The AWS destination matrix marks Redshift RA3 unsupported in Zurich, Jakarta and Osaka. The separate BigQuery location rule excludes `asia-south1` and `asia-south2`. Check the respective matrix or rule for the chosen destination. [Destinations and availability](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L5-L45)

Start from **Reporting > Data management** in Dashboard. Each Stripe account can connect to one warehouse account at a time. The guide's general setup section says core data is available within 12 hours after accepting the share and finishing onboarding. Its Snowflake section separately introduces a typical 12-hour window for core data availability before listing its share-acceptance instructions. The Snowflake passage leaves the starting point for its window unspecified, and the guide leaves the relationship between the two timing descriptions unresolved. The later refresh schedule is a separate lookup. To switch warehouses, turn off Data Pipeline and sign up with the new details. An additional Stripe account can sign up with the same warehouse account identifier. [General setup and timing](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L47-L52) · [Snowflake access sequence](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L68-L94) · [Change or reuse a warehouse](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L271-L281)

### Provider setup and verification

- **Snowflake.** Supply the account identifier, cloud and region, then return a Dashboard-provided SQL query's unique value and subscribe. An `ACCOUNTADMIN` accepts the direct share for the seven AWS regions listed in the capture. For other regions or clouds, use the private listing from `JZA07263`. [Snowflake onboarding and regional share accounts](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L56-L94)
- **Redshift.** Use an encrypted RA3 cluster. After signup, check cluster encryption if no share appears after 12 hours. An administrator associates the incoming share with the intended namespaces or the regional AWS account before creating a database from the share. The load replaces unsupported UTF-8 codepoints with `?`. [Redshift compatibility, share and encoding](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L96-L122)
- **Databricks.** Run `current_metastore()` to get the sharing identifier, grant the provider permission, and mount the Stripe Delta Sharing share to a new catalog. Return the Dashboard-provided query's test value from the mounted catalog and activate Databricks. [Databricks identifier, mount and verification](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L124-L163)
- **BigQuery.** The project needs permission to create service accounts and GCS buckets, with the names `stripe`, `stripe_testmode` and `account_validation` free. Assign `Storage Insights Collector Service`, `BigQuery Job User` and `BigQuery Data Editor` at project level. For the dedicated, region-matched intermediate GCS bucket, use Uniform access with public access prevention, give the service account `Storage Object Creator` and `Storage Object User` on the bucket, and configure the 24-hour delete rule. Intermediate files are unencrypted by PGP. The guide recommends GCS Data Read and Data Write audit logs. Supply the project, bucket, region and service-account JSON. Return the most recent matching validation value from `account_validation.penny_test_values` for an account or `account_validation.org_penny_tests` for Organizations Dashboard onboarding, then activate. [BigQuery prerequisites and staging](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L165-L226) · [BigQuery onboarding and test queries](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L228-L269)

### Data views and Snowflake financial reports

The guide covers secure views in all four warehouses. Its `FINANCIAL_REPORT` views are available in Snowflake among those destinations. Before running a Snowflake report query, set the schema and the variables `START_DATE` (inclusive), `END_DATE` (exclusive) and `TIMEZONE` (the time zone for non-UTC datetime columns). Run the setup statements separately before querying, since an unset session variable can cause an error. [Secure views and report availability](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L283-L310) · [Snowflake report variables and example](../../raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07.md#L310-L345)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse#November 2026 Stripe Data Pipeline warehouse access|Data Pipeline warehouse access overview]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage export destinations]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Data Pipeline delivery freshness]]
- [[source-stripe-connect-network-cost-passthrough-platforms#Report and reconcile network costs|Reporting and reconciliation for Connect network costs]]
- [[stripe-financial-reporting#Related routes|Financial reporting and API routes]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-data-warehouses-2026-11-07|November 7, 2026 Stripe Data Pipeline cloud data warehouses]]
