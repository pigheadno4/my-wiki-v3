<!-- Source URL: https://docs.stripe.com/revenue-recognition/revenue-settings -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Revenue Recognition settings

Learn how to adjust the behavior of Stripe Revenue Recognition with settings.

Access the Stripe Revenue Recognition [settings](https://dashboard.stripe.com/settings/revenue-recognition) in the Dashboard to customize how revenue is recognized specifically for your business.

When completed, all revenue recognition charts and reports reflect the settings within 24 hours.

## Accounting period

Use accounting period control to configure how to close accounting periods. You can either manually close the books with all checks and adjustments finished each month, or you can let Stripe automate closing the books.

You can also reopen past accounting periods using accounting period control. Use this feature when you first start using revenue recognition because it allows you to make adjustments to past data without creating corrections in the current period. For example, when you apply [rules](https://docs.stripe.com/revenue-recognition/rules.md) to fit revenue recognition with your own business model, it changes the history of closed accounting periods. You can decide to reopen closed accounting periods or make adjustments in the current period.

## Amortization granularity  

Amortization refers to the process of gradually recognizing revenue over the duration of a service period. By default, Stripe Revenue Recognition recognizes revenue by the day. We also support recognizing revenue by the second, or by the month with different treatment options for handling the first and last months of the service period.

| Amortization | Descriptions |
| --- | --- |
| By second | Recognize revenue down to the second. |
| By day (default) | Recognize revenue down to the day. Cut off the last day. |
| By month evenly | Recognize revenue down to the month. Cut off the last month. |
| By month evenly, first and last month prorated | Recognize revenue down to the month. Prorate the amounts in the first and last months by second. |

Adjusting this configuration affects all of your journal entries within Stripe Revenue Recognition. If you want to avoid creating corrections in the current period, we recommend that you [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) before the adjustment.

## Catch-up revenue  

Stripe Revenue Recognition primarily recognizes revenue based on the service period attached to transactions. However, when the service period begins before the booked date (the finalization date for an invoice, the creation date or imported booked date for a standalone charge), the revenue from the previous periods is instead recognized entirely in the month of the booked date to avoid making changes to the past. We refer to this type of revenue as *catch-up* revenue.

To disable or enable this behavior, toggle **Apply catch-up revenue**.

Toggling this configuration affects any applicable journal entries you have within Stripe Revenue Recognition. If you want to avoid creating corrections in the current period, we recommend that you [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) before the adjustment.

## Record recovered revenue as gains  

By default, Stripe Revenue Recognition recognizes recovered revenue from unpaid invoices, refund failures, and resolved disputes as gains.

We also support the treatment of recovered revenue as a resumption of the previous revenue recognition schedule. If the recovery occurs before the service period ends, Stripe Revenue Recognition reverses any recorded bad debt, immediately recognizes revenue for past periods in the current month, and resumes revenue recognition of deferred revenue for the remainder of the service period. If the recovery occurs after the service period ends, Stripe Revenue Recognition reserves any recorded bad debt and immediately recognizes revenue for all the past periods in the current month. Adjusting this configuration affects all your recovered revenue related to unpaid invoices, refund failures, and resolved disputes.

If you want to avoid creating corrections in the current period, we recommend that you [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) prior to the adjustment.

## Functional currency  

Enabling multi-settlement currencies separates Revenue Recognition reports and charts by currency. Set a functional currency to translate all transactions into a single currency starting on a date you choose. The start date applies to transactions on or after that date. Revenue Recognition doesn’t translate during a transaction’s amortization schedule.

> #### Manual journal entries
> 
> Manual journal entries override existing journal entries. Revenue Recognition doesn’t translate these manual entries into your functional currency.

When you enable functional currency translation, Stripe applies the mid‑market rate using pricing data from third‑party providers. For example, if an invoice is billed and paid at different times, we use the rate at billing to compute the functional amount for revenue. When the invoice is paid, we apply the rate at payment to the original settlement amount. We book the difference as a foreign exchange loss.

To avoid corrections after the start date, [open any closed accounting periods occurring](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) after that date.

## Long-term deferred revenue  

Stripe Revenue Recognition can separate deferred revenue into current and noncurrent classifications for service periods extending beyond 12 accounting periods. This improves balance sheet clarity and aligns with ASC 606 and IAS 1 accounting standards for current versus noncurrent liability presentation.

This setting is enabled by default, you can turn it off in your [Revenue Recognition settings](https://dashboard.stripe.com/settings/revenue-recognition). If you want to disable this setting or adjust historical periods, [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) before making the change to avoid creating corrections in the current period.

### How it works

**When long-term deferred revenue is enabled:**

Invoices or contracts with service periods longer than 12 accounting periods automatically split the deferred revenue booking:

- **Deferred Revenue** (current liability): The portion expected to be recognized within the next 12 accounting periods
- **Long-Term Deferred Revenue** (noncurrent liability): The portion expected to be recognized after 12 accounting periods

As each accounting period progresses, amounts automatically reclassify from Long-Term Deferred Revenue to Deferred Revenue as they enter the 12-period horizon. Revenue continues to be recognized from Deferred Revenue to Revenue as the service is delivered.

At invoice finalization, the system amortizes the invoice across service periods and splits amounts based on a 12-accounting-period threshold:

- Amounts expected within 12 periods book to Deferred Revenue
- Amounts expected after 12 periods book to Long-Term Deferred Revenue
- Each period, amounts automatically reclassify from Long-Term Deferred Revenue to Deferred Revenue as they enter the 12-period window
- Revenue continues to be recognized from Deferred Revenue as normal

**When long-term deferred revenue is disabled:**

All deferred revenue, regardless of service period length, books to the single **Deferred Revenue** account and no **Long-Term Deferred Revenue** account is used.

### Settings and applicability

Long-term deferred revenue classification is enabled by default and applies to:

- Invoices with service periods exceeding 12 accounting periods
- Revenue contracts with performance obligations extending beyond 12 accounting periods
- Subscription line items with annual or multi-year periods

This setting doesn’t apply to:

- Usage-based billing credits allocated through credit grants (typically expected to be consumed within 12 accounting periods)
- Fulfillment performance obligations with indefinite periods
- Transactions with service periods of 12 accounting periods or less

## Record discounts as contra revenue 

By default, Stripe Revenue Recognition incorporates discounts directly into your Revenue accounts. In this setup, the amount reported in your revenue account is the original price with the discounts already subtracted.

When you enable **Record discounts as contra revenue**, discounts are booked to a separate account. This allows you to see the gross revenue amount with the total value of discounts as distinct line items in your reports. Under this configuration, discounts are categorized as a Contra Revenue account type.

You can enable this configuration by toggling **Record discounts as contra revenue** on the settings page. The configuration applies to all of your historical and current records, by default. Impacted transactions in previously closed accounting periods are reflected as corrections in the current period. To avoid creating corrections in the current period, we recommend that you [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) before the adjustment.

## Record refunds separately 

By default, a refund offsets revenue in the accounting period when the refund occurs. You can opt in to separate reporting by turning on **Record refunds separately** on the settings page. When separate reporting is enabled, Stripe Revenue Recognition recognizes revenue through the accounting period when the refund occurs, records the corresponding refund in a separate contra-revenue account instead of offsetting revenue, and clears deferred revenue for later periods.

Changing this setting affects all accounting periods. Transactions in previously closed accounting periods appear as corrections in the current period. To avoid corrections in the current period, [open all accounting periods](https://docs.stripe.com/revenue-recognition/revenue-settings/accounting-period-control.md) before changing the setting.

## Review settings changes 

Revenue Recognition records changes to your settings in [activity logs](https://docs.stripe.com/revenue-recognition/activity-logs.md). When investigating a reporting difference, use these logs to check who changed a setting and when.

Go to the [Revenue Recognition settings page](https://dashboard.stripe.com/settings/revenue-recognition) in the Dashboard, and select **View activity** next to the date of when the settings were last updated.

## See also

- [Examples](https://docs.stripe.com/revenue-recognition/revenue-settings/examples.md)
