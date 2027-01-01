<!-- Source URL: https://docs.stripe.com/reports/options -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# How report configuration works

Learn about common report configuration settings and controls.

This page describes the set of options available on each financial report. These include filters to select the data to view, including [date range](https://docs.stripe.com/reports/options.md#date-range), [currency](https://docs.stripe.com/reports/options.md#currency), and [connect accounts](https://docs.stripe.com/reports/options.md#connect-accounts).

## Date range

When loading the page, the reports default to displaying data for the prior month. You can select previous months, current month-to-date, or customize the date range to specific dates. Selected dates are inclusive. For example, if you choose a date range of November 29, 2026–December 6, 2026, it includes data from the beginning of the day on November 29, 2026 (12:00am) through the end of the day on December 6, 2026 (11:59pm) in the selected time zone.

### Time zone customization 

You can view financial reports based on either your Stripe account’s time zone or Coordinated Universal time (UTC). This selection affects both how the date range setting filters the report, and how dates and times contained within the report are presented.

### Data availability

| Financial reports tab | Processing time |
| --- | --- |
| Balance | Within 12 hours |
| Payout reconciliation | Within 12 hours |

> SLAs indicate when the reports are available for download. Webhook notifications might take additional time.

#### Balance summary and payout reconciliation

Stripe computes all your data on a daily basis beginning at 12:00 am. The data for each day is defined as account activity that takes place between 12:00 am and 11:59 pm. A day’s report is normally available by 12:00 pm on the following day.

For example, all account activity from 12:00 am to 11:59 pm on 16 September 2025 is available in the Reports tab by 17 September 2025 at 12:00 pm.

Payout reconciliation reports for automatic payouts can take longer to prepare, so the 12-hour SLA doesn’t apply in the following cases:

- First-time automatic payouts for users previously on the manual payout plan
- Automatic payouts that are more than 180 days since the previous automatic payout

## Currency

Financial reports are based on your account’s [settlement currency](https://docs.stripe.com/connect/manage-connected-account-payouts.md#supported-settlement), which is the currency Stripe uses to send *payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit) to your bank.

If your account has multiple settlement currencies, you can view reports for each currency separately using the currency selector.

## Connect accounts

*Connect* (Connect is Stripe's solution for multi-party businesses, such as marketplace or software platforms, to route payments between sellers, customers, and other recipients) platforms often need visibility into funds and transactions within their connected accounts in addition to their platform activity. When viewing a report as the platform account, you can view data:

- For the platform account only
- For all of the platform’s connected accounts
- For a specific set of connected accounts
- For a single connected account

To view reporting for all connected accounts or a subset of them, select **Connected accounts** from the filter dropdown. By default, it includes all connected accounts. To select a subset, click **All accounts** to open the **Select connected accounts** drawer, which lets you search for and select the desired accounts.

To view reporting for a single connected account:

1. Go to the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page and search for the account.
2. Click the account’s name to go to the account details page.
3. Click the **View financial reports** link under the Reports section.

> Connect platforms can’t view the financial reports for connected accounts that can access the full Stripe Dashboard and aren’t [controlled by the platform](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md). Holders of such accounts can independently control them if they were created with Stripe directly. Those accounts can contain transactions that originate outside of your platform. Because they have access to the full Stripe Dashboard, they can generate their own financial reports.

## Scheduled reports 

If you frequently download the same report, you can schedule report downloads to occur on a daily, weekly, or monthly basis:

1. In the Dashboard, go to the [Reports page](https://dashboard.stripe.com/reports/hub) and select a report.
2. Click **Schedule…**.
3. Select the schedule (frequency), columns, and currency for each report.
4. Download the report after you receive an email notification that it’s ready.

To stop running a scheduled report, set its schedule to `None`.
