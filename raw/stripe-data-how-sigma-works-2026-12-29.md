<!-- Source URL: https://docs.stripe.com/data/how-sigma-works -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How Stripe Sigma works

Learn what you can do with Stripe Sigma.

The available data within Stripe Sigma is read-only. Queries can’t modify existing data or create new transactions.

[Stripe Sigma](https://dashboard.stripe.com/sigma/queries) provides an interactive SQL environment in the Stripe Dashboard for querying your transactional data. Use Stripe Sigma to create custom financial reports for accounting and reconciliation, build reports from pre-configured templates, and track key metrics. All data is read-only and includes information about payments, subscriptions, customers, payouts, and so on.

## Try Stripe Sigma for free in sandboxes 

Stripe Sigma is free to use in [sandboxes](https://docs.stripe.com/sandboxes.md), with no usage limits. You can run unlimited queries against your test data at no cost. Activities in sandboxes don’t count toward your charge-based entitlement and don’t incur any fees. Use sandboxes to explore Stripe Sigma’s capabilities before committing to a paid plan.

## Create a saved query 

Reports give you the data required for your accounting and reconciliation workflows. To create a report in Stripe Sigma, ask the assistant to generate a query or select **Write my own query with SQL** in the query editor. The reports you generate can differ from those you generate in the Stripe Dashboard in the following ways:

- **Data availability:** For financial reports, you can find the most recent day of available data by selecting **month to date** or opening the date picker calendar. In Stripe Sigma, the `data_load_time` parameter provides the timestamp that data is available through.

- **Time zone:** Financial reports in the Stripe Dashboard filter reports by the local time zone by default, but you can switch them to use the UTC time zone. Stripe Sigma filters templates by the UTC time zone.

- **Date range:** A selected date range for Stripe Dashboard financial reports, such as Jan. 13 to Jan. 14, filters reports from January 13 00:00:00 up to January 14 23:59:59. A chosen date range filter for Stripe Sigma templates for January 13 to January 14 filters reports from Jan 13 00:00:00 up to January 13 23:59:59.

- **Currency:** Financial reports in the Stripe Dashboard always filter data to a single currency. By default, the Stripe Sigma report templates return all currencies. You can add a `WHERE` clause to your Stripe Sigma query to restrict your results to a single currency.

- **Metadata:** Financial reports allow you to include metadata. Stripe Sigma templates don’t include it. You can add metadata to your reports by following the `Metadata to column` Stripe Sigma template.

Reports follow the same availability rules as the Stripe Dashboard. Payout Reconciliation reports are only available for users with the **Automatic payouts** setting enabled, and Connect variants of reports are only available for users on [Stripe Connect](https://docs.stripe.com/connect.md).

### Report templates 

You can also create a report using a [template](https://docs.stripe.com/data/write-queries.md#templates). By default, these reports run on the last completed month that all data is available for. To change the dates, make a copy of the template and edit the report date intervals. Use the listed templates to generate their related reports and their connected variants:

| Report group | Stripe Sigma template name | API report type |
| --- | --- | --- |
| **Balance report** | Itemized balance change from activity report | `balance_change_from_activity.itemized.3` |
| Itemized payouts | `payouts.itemized.3` |
| **Payout reconciliation report** | Detailed payout reconciliation | `payout_reconciliation.itemized.5` |
| Itemized ending balance reconciliation report | `ending_balance_reconciliation.itemized.4` |

## Create and manage metrics 

Create metrics from your Stripe Sigma reports and organize them in [metric groups](https://dashboard.stripe.com/custom-metrics) to monitor your most important metrics daily. Edit the [Stripe Sigma chart](https://docs.stripe.com/data/write-queries.md#view-download-query-results) on your metric to customize the metric preview. Metric groups that don’t have a chart enabled display the number of rows in the report.
![Demonstrates Sigma custom report groups](https://b.stripecdn.com/docs-statics-srv/assets/custom-reports.537d49b1fa1765a58d7237cf251d4a01.png)

You can add up to 20 Stripe Sigma reports across all metric groups. Only the author of the metric group can edit or delete the metric group. If you delete a metric group, it doesn’t impact the reports in that group.

## Unsubscribe from Stripe Sigma 

If you currently have an active Stripe Sigma subscription and want to cancel it, go to your [Stripe Sigma settings](https://dashboard.stripe.com/settings/sigma) and click **Cancel Stripe Sigma subscription**. You can continue using Stripe Sigma until the end of the billing cycle, at which point the subscription ends.

## See also

- [Query transaction data](https://docs.stripe.com/data/query-transactions.md)
- [Query Billing data](https://docs.stripe.com/data/query-billing-data.md)
- [Query connected account data](https://docs.stripe.com/data/query-connect-data.md)
- [Query all fees data](https://docs.stripe.com/data/query-all-fees-data.md)
