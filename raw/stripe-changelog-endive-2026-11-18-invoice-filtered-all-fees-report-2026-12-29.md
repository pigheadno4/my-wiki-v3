<!-- Source URL: https://docs.stripe.com/changelog/endive/2026-11-18/invoice-filtered-all-fees-report -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Adds Invoice Filtered All Fees report to the Reporting API

## What’s new

Adds itemized and summarized tax invoice report types to the Reporting API. When creating a report run, set `report_type` to:

- `all_fees.vat_invoice_v2.itemized.2` for detailed fee data.
- `all_fees.vat_invoice_v2.summarized.2` for aggregated fee data.

For either report, provide `parameters[tax_invoice_month]` in `YYYY-MM` format when creating a report run.

## Impact

You can programmatically reconcile fees against a monthly tax invoice. Use the summarized report for aggregated fee data and the itemized report for detailed fee data. Existing integrations aren’t affected.

## Changes

#### REST API

| Parameter | Change | Resources or endpoints |
| --- | --- | --- |
| `tax_invoice_month` | Added | [Reporting.ReportRun#create.parameters](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters), [Reporting.ReportRun.parameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters) |

#### Ruby

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_invoice_month` | Added | [Reporting::ReportRun::Parameter](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [Reporting::ReportRunCreateParams::Parameter](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### Python

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_invoice_month` | Added | [Reporting.ReportRun.Parameter](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [reporting.ReportRunCreateParamsParameter](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### PHP

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_invoice_month` | Added | [Reporting.ReportRun.parameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [Reporting\ReportRun.create().$params.parameter](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### Java

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `taxInvoiceMonth` | Added | [reporting.ReportRun.parameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [reporting.ReportRunCreateParams.parameters](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### Node.js

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `tax_invoice_month` | Added | [Reporting.ReportRun.parameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [Reporting.ReportRunCreateParams.parameters](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### Go

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TaxInvoiceMonth` | Added | [ReportingReportRunParameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [ReportingReportRunParametersParams](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

#### .NET

| Parameter | Change | Resources or methods |
| --- | --- | --- |
| `TaxInvoiceMonth` | Added | [Reporting.ReportRun.Parameters](/api/reporting/report_run/object?api-version=2026-11-18.endive#reporting_report_run_object-parameters), [ReportingReportRunParametersOptions](/api/reporting/report_run/create?api-version=2026-11-18.endive#create_reporting_report_run-parameters) |

## Upgrade

#### REST API

1. [View your current API version](https://docs.stripe.com/workbench/guides.md#view-api-versions) in Workbench.
2. If you use an SDK, upgrade to the corresponding SDK version for this API version.
   - If you don’t use an SDK, update your [API requests](https://docs.stripe.com/api-versions.md#how-versions-are-specified-in-requests) to include `Stripe-Version: 2026-11-18.endive`
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Ruby

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Ruby SDK to [v21.1.0](https://github.com/stripe/stripe-ruby/releases/tag/v21.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Python

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Python SDK to [v17.1.0](https://github.com/stripe/stripe-python/releases/tag/v17.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### PHP

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your PHP SDK to [v23.1.0](https://github.com/stripe/stripe-php/releases/tag/v23.1.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Java

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Java SDK to [v34.2.0](https://github.com/stripe/stripe-java/releases/tag/v34.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Node.js

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Node SDK to [v23.2.0](https://github.com/stripe/stripe-node/releases/tag/v23.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### Go

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your Go SDK to [v87.2.0](https://github.com/stripe/stripe-go/releases/tag/v87.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).

#### .NET

1. [View your current API version](https://docs.stripe.com/upgrades.md#view-your-api-version-and-the-latest-available-upgrade-in-workbench) in Workbench.
2. Upgrade your .NET SDK to [v53.2.0](https://github.com/stripe/stripe-dotnet/releases/tag/v53.2.0)
3. Upgrade the API version used for [webhook endpoints](https://docs.stripe.com/webhooks/versioning.md).
4. [Test your integration](https://docs.stripe.com/testing.md) against the new version.
5. If you use Connect, [test your Connect integration](https://docs.stripe.com/connect/testing.md).
6. In Workbench, [perform the upgrade](https://docs.stripe.com/upgrades.md#perform-the-upgrade). You can [roll back the version](https://docs.stripe.com/upgrades.md#roll-back-your-api-version) for 72 hours.

Learn more about [Stripe API upgrades](https://docs.stripe.com/upgrades.md).
