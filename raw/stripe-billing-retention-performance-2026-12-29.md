<!-- Source URL: https://docs.stripe.com/billing/retention/performance -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Retention performance

Measure how your retention rules perform and understand why customers cancel.

See how your [retention rules](https://docs.stripe.com/billing/retention/rules.md) affect *voluntary churn* (Voluntary churn is any subscription that a customer cancels themselves through your customer portal. It doesn't include cancellations from failed payments or other channels) in the [Performance tab](https://dashboard.stripe.com/billing/retention/performance) of the Dashboard. This tab shows the revenue and subscriptions your retention rules have saved, where customers abandon the cancellation, and why they cancel. Use these insights to evaluate your existing rules and identify opportunities to create new rules.

## Voluntary churn

See the **Voluntary churn** section to view subscriptions that customers cancel through the customer portal. It excludes involuntary churn caused by failed payments and voluntary cancellations made through other channels. To view both voluntary and involuntary churn, go to the [Billing overview page](https://dashboard.stripe.com/billing) instead.

### Voluntary churn rate

The **Voluntary churn rate** chart shows the percentage of your active subscriptions that customers cancel through the customer portal in each period. The settings in **Configure metrics** determine when Stripe starts counting a subscription as active and whether it counts a cancellation immediately or at the end of the billing period.

Stripe calculates the rate as the number of these canceled subscriptions divided by the subscriptions active at the start of the period plus those activated during it.

Without a product or price filter, Stripe calculates the rate at the subscription level. When you apply a product or price filter, Stripe calculates the rate for individual subscription items instead. Each matching item counts separately in both the churned and active counts. As a result, a filtered rate isn’t a breakdown of the unfiltered subscription-level rate, and a subscription with multiple matching items can contribute more than once.

### MRR lost to voluntary churn

The **MRR lost to voluntary churn** chart shows the monthly recurring revenue, in USD, that you’ve lost when subscriptions become inactive after a customer cancels through the customer portal. Each bar is the MRR lost during that period, not a running total. The settings in **Configure metrics** determine which period contains the loss and how discounts affect the MRR amount.

Filter by product or price to attribute lost MRR to matching subscription items. If a canceled subscription includes multiple items, each item contributes its own MRR. A filter only includes the matching items.

### Cancellation reasons

View cancellation reasons to understand what reasons customers select when they cancel a subscription through the customer portal. Filter by product or price to see the cancellation reasons for specific subscriptions.

The unfiltered total counts each completed cancellation once. However, when you view cancellations by product or price, a single subscription can appear in multiple results if it includes multiple products or prices. As a result, the numbers in the breakdown can add up to more than the total number of cancellations.

Use the unfiltered total to see the overall number of cancellations. Use the product or price breakdown to identify which products or prices are associated with cancellations. Percentages in a filtered view are calculated from cancellations that match that filter, not from all cancellations.

Archived products and prices remain in this breakdown because archiving doesn’t delete historical data. For multi-item subscriptions, however, the breakdown uses the subscription’s current items rather than the items it included when the cancellation occurred. If a customer removes an item after canceling, that item is no longer included in the breakdown for that cancellation. For example, a subscription might include “Product xyz” with both a monthly price and an annual price. If the customer later removes the monthly-priced item, the breakdown no longer shows the price of Product xyz for the cancellation.

### Cancellation comments

`Cancellation comments` uses AI to group written cancellation feedback from customers into common themes. Customers write these comments in addition to selecting a cancellation reason. This lets you identify why customers are canceling without reading every individual response. For each theme, you can see a short label, a description, and the number of responses assigned to it. Select **View all** to see every theme together with its response count and share of responses.

This chart is available only in live mode. It always shows responses from the past 90 days, even if you select a different date range elsewhere on the tab. To view a different time period, select **View all**, then choose one of these date ranges: past month, past 3 months, past 6 months, past 12 months, or year to date. Unlike `Cancellation reasons`, you can’t filter `Cancellation comments` by product or price.

## Retention rule performance

See how your retention rules are performing, from offer acceptance to saved revenue.

### Save rate

*Save rate* (Save rate is the share of cancellation attempts that resulted in a save based on the subscriptions that tried to cancel while a retention offer was configured to show them, and the percentage that accepted the offer and were still subscribed after 7 days) is the share of cancellation attempts that resulted in a save. It’s the percentage of subscriptions that customers attempted to cancel while a retention offer was configured, accepted the offer, and remained subscribed for at least 7 days.

It excludes cancellation attempts made when no retention offer was configured, and also attempts where the customer left the cancellation flow without accepting the offer or canceling the subscription.

Each subscription counts only once, based on its first decision. If a customer cancels their subscription, reactivates it, and later accepts an offer, it still counts as a failed attempt. Only a new subscription can register a new attempt.

When you read the **Save rate** chart, understand that recent numbers can change. Stripe counts a save the moment a customer accepts an offer, then reverses it if they cancel within 7 days. This means the save rate for any date within the past 7 days can still drop before it locks in. Treat that trailing 7-day window as provisional.

### Saved MRR

*Saved MRR* (Saved MRR is the monthly recurring revenue of the subscriptions that retention rules saved during a selected date range) is the monthly recurring revenue, in USD, of the subscriptions your retention rules saved during the selected date range. Each save counts once, in the month it happens, and carries forward into later months within the range, so the chart shows a running total rather than an isolated figure for each month. For example, a subscription saved in July also contributes to August’s and September’s values, as long as the save hasn’t been reversed. Stripe recognizes this value as soon as a save is confirmed, rather than waiting for the subscription’s next invoice, so an annual subscription worth 1,200 USD counts as 100 USD of Saved MRR immediately.

Understand the following when you read the **Saved MRR chart**:

- **Configure metrics affects Saved MRR**: The settings in **Configure metrics** determine when MRR begins or stops contributing to the chart and how discounts affect the amount.
- **Recent numbers can change**: Stripe counts a save the moment a customer accepts an offer, then reverses it if they cancel within 7 days. This means last week’s `Saved MRR` can drop before it locks in. Treat the most recent week as provisional.
- **Saved MRR can decrease**: If a saved subscription later cancels or downgrades, it pulls the total back down. This is intended, `Saved MRR` reflects revenue you’re currently retaining, not a lifetime total of everything you’ve saved.
- **Saves outside the date range don’t carry in**: Only saves that happen within the selected date range count, even if the subscription is still active. For example, if you select August through October, a subscription saved in June contributes nothing, including its August MRR.

### Retention funnel

The retention funnel shows where customers drop off across four steps: they attempt to cancel, see an offer, accept the offer, and remain subscribed after 7 days. Each step tells you something different:

- The drop from **cancellation attempts** to **saw an offer** shows how often you had no offer ready to show.
- The drop from **saw an offer** to **accepted an offer** shows how persuasive your offer is.
- The drop from **accepted an offer** to **still subscribed after 7 days** shows whether your saves stick.

The funnel counts every visit to the cancellation flow, not every subscription. A customer who attempts to cancel three times contributes three entries to the top of the funnel. Because of this, funnel counts won’t match the **Save rate** chart, which counts each subscription only once. Both numbers are correct, but they answer different questions. Attempts with no offer configured still appear at the first step, then drop out at the second step.

## See also

- [Configure retention rules](https://docs.stripe.com/billing/retention/rules.md)
