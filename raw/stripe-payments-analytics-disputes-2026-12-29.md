<!-- Source URL: https://docs.stripe.com/payments/analytics/disputes -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Disputes analytics

Learn how dispute volume, rates, and outcomes affect your business.

Use the [Disputes](https://dashboard.stripe.com/disputes-analytics) page in the Stripe Dashboard to understand and analyze your dispute volume, dispute rate, and the outcomes to dispute submissions.

To view analytics, click **Payments** > **Analytics** > [Disputes](https://dashboard.stripe.com/disputes-analytics) in the Dashboard. To respond to disputes, use the main [Disputes](https://dashboard.stripe.com/disputes) page.

The Disputes analytics page includes the following for card disputes in **Card** mode:

- Subsequent disputes (multiple disputes on the same charge)
- Early fraud warnings (EFW)

The following aren’t included in the card Disputes analytics page:

- Inquiries
- Hidden disputes (disputes that Stripe handles automatically, so they don’t appear in your Dashboard, often because the transaction was protected by a liability shift)
- [RDR (Rapid Dispute Resolution) and prevented disputes](https://docs.stripe.com/disputes/get-started/prevention.md)

Disputes analytics helps you:

- Monitor your dispute rate, and in **Card** mode, your fraud rate
- Analyze disputes across various categories, such as by payment method and country
- Understand the reasons behind disputes
- Track and improve your dispute evidence submission performance

## How disputes affect you

Regular monitoring of your dispute activity can help you understand:

- The financial impact of disputes on your business.
- Whether your card dispute rate puts you at risk of entering [monitoring programs](https://docs.stripe.com/disputes/monitoring-programs.md) operated by card networks. If placed in such a program, you can incur additional monthly fines and fees until you reduce your disputes or fraud levels.
- Whether you want to change your fraud strategy. Tools such as [Radar](https://docs.stripe.com/radar.md) can help you protect your business against fraud, and allow you to customize your interventions based on your fraud rate. Consider the tradeoffs between preventing fraud while also making sure that your strategy minimizes the impact to legitimate customers attempting to purchase.

To learn more about disputes, see [How disputes work](https://docs.stripe.com/disputes/how-disputes-work.md).

## Configure your data set

Use filters to control all the metrics, charts, and tables on this page.
![Filters to configure your data](https://b.stripecdn.com/docs-statics-srv/assets/disputes-filters.6d5bff9b9702e49158e343f805668513.png)

Filters to configure your data

### Select payment method mode

Use the mode selector to switch between **Card** and **Local payment methods**.

Choose **Card** to analyze card disputes, including card-specific metrics such as early fraud warnings (EFWs). Choose **Local payment methods** to analyze disputes for supported local payment methods.

Some metrics and filters depend on the mode you select. For example, EFWs are only available in `Card` mode, and the **Smart disputes** tab in Monthly submission performance doesn’t appear in local payment methods mode.

### Specify currency

If you don’t apply a currency filter, all payments appear in your default settlement currency, regardless of the actual payment currency. If you apply a currency filter, only payments made using the applied currency appear.

To change the currency, click **+ More filters** > **Currency**, and select the currency you want from the list.

### Specify Connect

By default, metrics include charge activity for all of your connected accounts. Use the `Connected accounts` filter to exclude data from your connected accounts. Data from [standard connected accounts](https://docs.stripe.com/connect/accounts.md#standard-accounts) is only visible if you enable [platform controls](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md).

### Specify rate calculation

You can configure your metrics and rates based on either:

- **Dispute date**: The date when a customer created the dispute.
- **Payment date**: The date of the original payment.

By default, metrics are based on the dispute date. This date always falls on or after the payment date due to the time lag between a payment and the cardholder filing a dispute with their card issuing bank.

Analyzing by the dispute date shows your financial impact based on when we debit fees or disputed funds from your account. Analyzing by payment date can help you assess the effectiveness of your fraud strategies during the time those payments were originally made. Dispute rates based on payment date might seem lower for recent days or weeks because customers can wait weeks to file disputes.

### Specify early fraud warnings

Early fraud warnings (EFWs) are alerts that the card networks send when they suspect a payment might be fraudulent. These warnings come from card issuers who analyze payment reports. Keep in mind that not every EFW leads to an actual fraudulent dispute, and therefore not all EFWs lead to a financial impact to your business. However, EFWs  that are considered in [Visa’s VAMP program](https://docs.stripe.com/disputes/monitoring-programs.md#VAMP) for monitoring, can result in fines.

If a warning turns into a confirmed fraud case, it’s no longer counted as an EFW. Instead, it becomes an actual dispute.

By default, we track EFWs in your dispute metrics because they can help with awareness of potential issues, and make sure your fraud metrics accurately reflect confirmed cases.

EFWs are included in your calculations, by default, but you can choose to include or exclude them:

- To include them, select **Include early fraud warnings**.
- To exclude them, select **Don’t include early fraud warnings**.

EFWs are only available in **Card** mode. If you select **Local payment methods**, the EFW setting is unavailable.

## Download data

To download these analytics, click **Download** :download: at the top of each chart. The CSV file you download matches any filters you selected, or matches your defaults if you apply no filters.

## Key metrics

These metrics show how often your business faces payment disputes for the selected payment method mode. Common terms for disputes include the following:

| Term | Definition |
| --- | --- |
| Disputes | Total number of disputes for the selected payment method mode |
| Dispute volume | Total amount from disputes for the selected payment method mode (it defaults to your settlement currency) |
| Dispute rate | Percentage of payments that led to disputes, out of all accepted payments in the selected payment method mode |
| Fraud rate | Percentage of card payments identified as fraudulent, out of all accepted card payments. Fraudulent disputes are a subset of disputes. This metric applies to `Card` mode. |

## Disputes breakdown report

The Disputes breakdown report allows you to view dispute metrics across several categories, depending on the payment method mode you select.

1. Click the drop-down menu to select different categories:

   In `Card` mode:

   - **Dispute reason**
   - **Card country**
   - **Card brand**
   - **Card type**
   - **Input method**
   - **Currency**

   In `Local payment methods` mode:

   - **Dispute reason**
   - **Payment method**
   - **Disputes country**
   - **Currency**

2. Below the drop-down, click the tabs to compare:

   - **Dispute count breakdowns** (in absolute numbers or as a share of disputes)
   - **Total dispute volume**
   - **Dispute rate**

This report helps you understand where and how often disputes occur for your business, so you can identify trends to help you address issues.

### Disputes reasons

Viewing data by dispute reason helps you understand the top [five categories](https://docs.stripe.com/disputes/categories.md) associated with your disputes. To see all the dispute reasons in the Dashboard, click the **All reasons** drop down.

## Monthly submission performance

> The Monthly submission performance report isn’t influenced by any date or metric configuration selections. You always see metrics for a 12-month time period, aggregated monthly, and based on the dispute date rather than the payment date. However, any filters you selected still apply to the metrics in the Monthly submission performance report.

The submission performance chart has the following tabs:

- **Smart disputes**: Compares the total funds recovered from disputes you won using manual evidence submission versus those recovered through Stripe’s automated [Smart Disputes](https://docs.stripe.com/disputes/smart-disputes.md).
- **Win rate**: The frequency that you win disputes you’ve challenged by evidence submission (includes won disputes using Smart Disputes).
- **Evidence submission rate**: The frequency that you challenge disputes by submitting evidence to the card issuing bank or payment method managing scheme (it includes challenged disputes using Smart Disputes).

The **Smart disputes** tab is only available in **Card** mode.

### Smart disputes

This chart shows you how much revenue you recover from disputes you won using [Smart Disputes](https://docs.stripe.com/disputes/smart-disputes.md).

Smart Disputes uses an AI rules engine to analyze incoming disputes. It extracts relevant evidence from Stripe’s extensive internal data, your transaction data, and cardholder data. The system compiles evidence to submit based on the dispute reason code and Stripe’s knowledge of convincing evidence. Smart Disputes eligibility is determined by multiple factors, including the dispute reason code, payment method, evidence availability, evidence relevance, and cost.

When you receive a dispute that’s eligible for Smart Disputes, Stripe notifies you by email and in the Dashboard. If you don’t take any action, Smart Disputes automatically submits the prefilled evidence packet just before the dispute times out. This ensures you don’t miss any deadlines. If you don’t want to use Smart Disputes, you can respond to the dispute by countering manually, or accepting the dispute before the deadline.

### Win rate

A won dispute is a dispute from a customer you challenged that the card issuing bank or payment method managing scheme overturned in your favor. The win rate is always based on the [dispute date](https://docs.stripe.com/payments/analytics/disputes.md#specify-rate-calculation) (the date when the dispute was created). Additionally, when you win a dispute challenge, Stripe assigns a `won` dispute to the dispute creation date, rather than the evidence submission or challenge outcome dates.

The number of `won` disputes might appear lower for recent months, because of the time it takes for payment providers to process dispute challenges. After you challenge the dispute (by submitting evidence), the card issuer or payment method managing scheme then evaluates the evidence and decides the outcome, which might take 60–75 days, depending on the card network.

All disputes that you challenge are counted in the win rate metric as soon as you submit them to the relevant payment provider. Because outcomes can take time to be decided, the metric might appear lower while providers are still processing challenges. The win rate excludes disputes that were never challenged.

### Evidence submission rate

The evidence submission rate is the number of disputes with submitted evidence divided by the total number of disputes created in a given month. The rate is based on the date of the dispute, not the evidence submission date. For example, if you receive a dispute in April, and you submit evidence in May (within the 7-21 day challenge window), the submission affects your April rate, not May.

## Monthly disputes outcomes

> Your date and metric configuration selections don’t affect the Monthly disputes outcomes report. This report always shows metrics:
> 
> - Over a 12-month time period
> - Aggregated monthly
> - Based on the dispute date rather than the payment date
> - Based on the payment count, rather than the payment volume
> 
> However, any filters you selected still apply to the metrics in the Monthly disputes outcomes report.

The submission outcome chart has the following tabs:

| Tab | Definition |
| --- | --- |
| Disputes | Shows the total number of disputes you’ve received from customers by their latest evidence submission statuses (which includes `Needs response`, `Under review`, `Won`, and `Lost` disputes) |
| Share of disputes | Presents disputes by their latest evidence submission statuses as a percentage of total disputes |
| Dispute volume | Displays the total monetary value of disputes by their latest evidence submission statuses |

The following table shows example values for disputes during the challenge lifecycle:

| Value | Definition |
| --- | --- |
| `Needs response` | Dispute within the response window that you haven’t challenged or accepted |
| `Under review` | Dispute that you challenged with submitted evidence, but Stripe has yet to receive a response from the card issuing network or payment method managing scheme |
| `Won` | Dispute that the card issuing bank or payment method managing scheme overturned in your favor |
| `Protected` | Dispute Stripe might’ve challenged on your behalf and covered the loss for you as part of Stripe’s deprecated Chargeback Protection |
| `Lost` | Dispute you challenged where the card issuing bank or payment method managing scheme upheld the dispute in the cardholder’s favor. Or, a dispute you failed to challenge during the evidence submission window |

## See also

- [Acceptance analytics](https://docs.stripe.com/payments/analytics/acceptance.md)
- [Authentication analytics](https://docs.stripe.com/payments/analytics/authentication.md)
- [Payment methods analytics](https://docs.stripe.com/payments/analytics/payment-methods.md)
