<!-- Source URL: https://docs.stripe.com/reports/multiple-accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Reports for multiple accounts

Access consolidated reports for multiple accounts that belong to your organization.

You can review and download reports for your [organization](https://docs.stripe.com/get-started/account/orgs.md), including a consolidated report for all accounts in an organization. You can also get single reports for specific accounts. To get started, choose a report from the Reporting page of the [Dashboard](https://dashboard.stripe.com/org/reports/hub).

You must have a [role](https://docs.stripe.com/get-started/account/teams/roles.md) with the right permissions to access reports.

## View consolidated reports 

By default, the reports show consolidated data for all accounts in the organization. Use the filters to update the reports to show a different snapshot.

- **Organization**: Use the dropdown menu to choose between showing data for organization accounts or for connected accounts of a platform in the organization.
- **Accounts**: Click the accounts filter to open the selection pane, where you can choose any combination of enabled accounts to view in the report.
- **Time period**: Use the dropdown menu to choose a pre-configured time period, or use the date selector to set a custom time period.
- **Currency**: The reports display all data in the account’s settlement currency. If accounts settle in multiple currencies, use the currency filter to select one.

### Reporting categories

The [reporting categories](https://docs.stripe.com/reports/reporting-categories.md) are the same as those available for individual accounts. The reports sum the data using the selected settlement currency cumulatively across the accounts.

## Download consolidated reports 

You must have a [role](https://docs.stripe.com/get-started/account/teams/roles.md) with permission to download the given reports in each of the accounts, such as Analyst. You can download consolidated [Balance](https://docs.stripe.com/reports/balance.md), [Payout reconciliation](https://docs.stripe.com/reports/payout-reconciliation.md), and [Fees](https://docs.stripe.com/reports/all-fees.md) reports.

To download a consolidated report for multiple accounts in your organization:

1. From the Reports page of the Dashboard, select the report you want to download.
2. Find the section of the report you need and click **Download**.
3. In the dialog, choose which columns to include.
4. Choose [settlement currency](https://docs.stripe.com/reports/options.md#currency) if applicable.
5. Select the format for the report:
   - **Aggregated report**: Data of selected accounts summed at an organization level.
   - **Single report**: Data of selected accounts concatenated into a single report.
   - **Individual reports**: ZIP file containing separate reports of selected accounts.
6. Select whether to receive an email confirmation when the report is ready.
7. Click **Download**.

## File size limits 

When you download reports, there’s a 10 GB limit for each individual account report and a 15 GB limit for consolidated reports with multiple accounts. If you exceed the file download limit, reduce the size of a report by configuring [filters](https://docs.stripe.com/reports/options.md), such as **Date** and **Currency**.
