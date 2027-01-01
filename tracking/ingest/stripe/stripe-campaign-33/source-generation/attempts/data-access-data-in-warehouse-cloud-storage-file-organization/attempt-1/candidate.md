---
title: "November 2026 Stripe Data Pipeline Cloud Storage File Organization"
type: source
date_ingested: 2026-12-06
original_format: webpage
canonical_url: "https://docs.stripe.com/data/access-data-in-warehouse/cloud-storage/file-organization"
raw_files:
  - "stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md"
tags: [stripe, data-pipeline, cloud-storage]
---

## November 2026 Data Pipeline cloud storage file organization

The November 7, 2026 [[stripe|Stripe]] file organization guide places production data under `livemode` and testing data, including sandbox data, under `testmode`. To verify a load, look up the table's dataset and use the corresponding SUCCESS file in the appropriate mode. The marker represents completion of its documented table group. [Mode directories and marker selection](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L7-L11)

| Table group | Completion file and timing |
| --- | --- |
| Listed API-backed tables | Stripe generates `coreapi_SUCCESS` for each run date after the listed tables complete loading. The group has a 12-hour data freshness requirement and a 6-hour refresh interval. [Rule and complete table mapping](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L13-L134) |
| Listed Connect API-backed tables | Stripe generates `connect-coreapi_SUCCESS` for each run date after the listed connected-account tables complete loading. This group also has a 12-hour data freshness requirement and a 6-hour refresh interval. [Rule and complete Connect mapping](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L136-L247) |
| Derived analytics, billing, cost, other, Radar, Tax and Terminal tables | Look up the corresponding dataset marker. The guide describes daily refresh intervals tied to dataset freshness requirements of 28 to over 100 hours, and appearances in a share according to the respective intervals. The per-run-date generation rule is explicit for the two API-backed groups above. The derived-data section specifies which marker to check and leaves its generation cadence unspecified. [Rule and complete derived mapping](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L249-L287) |

### Derived markers shared by tables

A marker can differ from the table name or cover more than one table. For example, use `activity_report_SUCCESS` for both `activity_report_itemized` and `connected_account_activity_report_itemized`. The listed Tax tables, including `tax_transactions` and `tax_transaction_line_items`, use `stripetax_sigma_SUCCESS`. Look up each table in the complete mapping before checking its file. [Itemized activity mappings](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L262-L267) · [Tax mappings](../../raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07.md#L280-L285)

## Related Pages

- [[source-stripe-data-access-data-in-warehouse-cloud-storage#November 2026 Data Pipeline cloud storage exports|Cloud storage exports and per-table latest load metadata]]
- [[source-stripe-data-access-data-in-warehouse-cloud-storage-connection#November 2026 Data Pipeline cloud storage connection management|Missing-table troubleshooting]]
- [[source-stripe-data-data-pipeline-data-freshness#November 2026 Data Pipeline delivery freshness|Data Pipeline delivery freshness]]
- [[source-stripe-data-export-customizations#November 2026 Stripe Data Pipeline export customizations|Data Pipeline export field and row customizations]]
- [[stripe-financial-reporting#Result files and events|Financial reporting result files and events]]

## Raw Sources

- [[raw/stripe-data-access-data-in-warehouse-cloud-storage-file-organization-2026-11-07|November 7, 2026 Stripe Data Pipeline cloud storage file organization]]
