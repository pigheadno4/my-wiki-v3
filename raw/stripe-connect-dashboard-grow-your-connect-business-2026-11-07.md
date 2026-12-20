<!-- Source URL: https://docs.stripe.com/connect/dashboard/grow-your-connect-business -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Platform growth studio

Identify and act on opportunities to grow revenue and margins for your Connect business.

The [Platform growth page](https://dashboard.stripe.com/connect) in your Dashboard offers the following tools for growing your Connect business:

- [Recommendations](https://docs.stripe.com/connect/dashboard/grow-your-connect-business.md#recommendations): View specific margin-growth opportunities that Stripe has identified for your business. You can take action on a recommendation from its details page.
- [Campaigns](https://docs.stripe.com/connect/dashboard/grow-your-connect-business.md#campaigns): Offer limited-time promotional pricing for selected payment methods or Instant Payouts to connected accounts. You can apply a campaign to payment methods currently in use, or use it as an incentive for your connected accounts to use new payment methods.

### Request to join the preview for Growth Studio.

Enter your email to request access.

```bash
curl https://docs.stripe.com/preview/register \
  -X POST \
  -H "Content-Type: application/json" \
  -H "Referer: https://docs.stripe.com/connect/dashboard/grow-your-connect-business" \
  -d '{"email": "EMAIL", "preview": "growth_studio_private_preview"}'
```

## Prerequisites 

- Your Connect platform pays Stripe fees:
  - If you use the Accounts v2 API, [defaults.responsibilities.fees_collector](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-defaults-responsibilities-fees_collector) is `application`.
  - If you use the Accounts v1 API, [controller.fees.payer](https://docs.stripe.com/api/accounts/object.md#account_object-controller-fees-payer) is `application`.
- You have access to the platform growth private preview.
- You enable the [Platform pricing tool](https://docs.stripe.com/connect/platform-pricing-tools.md) (required for campaigns).

## Recommendations 

In the first week of each calendar month, Stripe analyzes your payments activity over the previous month and generates recommendations for increasing your margins. You can see them on the [Recommendations tab](https://dashboard.stripe.com/connect/growth/recommendations) of the Platform growth page. You can see the recommendations with the greatest potential improvements in the **Highest impact** section at the top of the page.

To view more information about a recommendation and take action on it, click it to open its details page.

### Types of recommendations 

Stripe provides recommendations in the following categories:

- **Expansion**: Recommendations for introducing the use of payment methods among connected accounts.
- **Pricing**: Recommendations for pricing changes on specific segments.
- **Integration:** Recommendations for integration changes.

### Expansion recommendations

Expansion recommendations show the expected impact of payment method adoption per connected account country.

They provide supporting information for each country:

- Number of eligible connected accounts that haven’t adopted the payment method
- Predicted volume uplift across all eligible connected accounts that haven’t adopted the payment method
- Incremental margin increase based on volume uplift and benchmark take rate

You can take action on an expansion recommendation from its details page by creating a [campaign](https://docs.stripe.com/connect/dashboard/grow-your-connect-business.md#campaigns) to promote payment methods or by updating your platform payment method settings.

### Pricing recommendations

Pricing recommendations include the following types:

- Identify payment methods with a negative margin
- Identify connected account countries where charges have a negative margin
- Identify combinations of connected account country and customer country where charges (including domestic charges) have a negative margin
- Identify specific segments with negative margins, defined by various combinations of attributes, such as payment method, card network, and card category
- Identify charges where the platform earns no margin

They provide supporting information such as the following:

- Margin loss for a segment
- Take rate (percentage of each payment that your platform retains as revenue) for a segment
- A historical segment benchmark based on the median take rate of peer platforms, defined according to your vertical (such as practice management or auto shop software), region, and processing
- Historical volume trend for a payment method
- Top accounts contributing to margin loss

When we display benchmark take rates for peer platforms, we provide the definition of the peer group. If we don’t find enough peers for a specific group, we attempt to provide a more generally defined group. (For example, if we don’t find enough peer platforms for the “manually entered credit cards in the US” segment, we might try to use a segment defined as “credit cards in the US.”)

You can take action on a pricing recommendation by clicking **Update pricing** to open the [platform pricing tool](https://docs.stripe.com/connect/platform-pricing-tools.md). If you don’t use the platform pricing tool, make the pricing change in your internal pricing engine. Use the [Connect margin reports](https://docs.stripe.com/connect/margin-reports.md) or your internal data warehouse to determine an appropriate pricing structure.

Some pricing recommendations let you simulate pricing changes for a segment. Start a simulation by clicking **Edit simulation**.

- Simulations show the margin and take rate impact of a pricing change based on historical payment method volume.
- You can simulate the impact of a custom price, margin-neutral break-even price, or price that matches the median take rate of similar platforms.
- Simulations don’t affect active pricing schemes.

### Integration recommendations

Integration recommendations include the following types:

- Identify opportunities to retain application fees when charges are refunded
- Identify opportunities to retain application fees when charges are disputed
- Identify disputed charges where transfers to connected accounts weren’t reversed

They provide supporting information such as the following:

- Margin loss for a segment
- Take rate for a segment
- Historical take rate for a segment
- Historical volume for a segment
- Top accounts contributing to margin loss

Some of the actions you can take on an integration recommendation include the following:

- Update your refund policy and process to retain application fees
- Update your dispute policy and process to retain application fees or reverse transfers

## Campaigns 

Campaigns are time-bound promotional pricing rules for selected groups of connected accounts and payment methods. You can create and manage them on the [Campaigns tab](https://dashboard.stripe.com/connect/growth/campaigns) of the Platform growth page.

A campaign can offer promotional pricing for either a set of currently active payment methods or a set of newly offered payment methods.

### Connected account eligibility

Connected accounts must meet the following criteria to be eligible for inclusion in a campaign:

- The account is a valid connected account.
- Your platform manages the account.
- Your platform pays Stripe fees for the account.
- The account isn’t scheduled for an overlapping campaign.
- Stripe can [enable the payment method for the account](https://docs.stripe.com/connect/manage-payment-methods.md#payment-method-eligibility) in the campaign country without introducing new requirements.

### Configure a campaign 

To create a campaign, select the **Campaigns** tab and click **+ Create campaign**.

1. **Product**: Select whether to create a campaign for payment methods or Instant Payouts.
2. **Objective**: (payment methods only) Select whether to enable new payment methods for the campaign or to apply the campaign to current payment methods.
3. **Payment method configuration**: (new payment methods only) Specify the target [payment method configuration](https://docs.stripe.com/payments/payment-method-configurations.md). Stripe enables the new payment methods only for the selected configuration.
4. **Duration**: Select start and end times for the campaign. The start time must be at least 4 hours from the current time. If the campaign applies to new payment methods, Stripe enables them at the start time. However, Stripe doesn’t disable them at the end time.
5. **Campaign name**: Provide a name for the campaign.
6. **Internal notes**: Optionally, add a note. Only platform users can see the note (connected accounts can’t).
7. **Location**: Select the country for this campaign. The campaign applies only to connected accounts in the selected country.
8. **Payment methods**: (payment methods only) Select the payment methods for promotional pricing.
   - If the campaign applies to current payment methods, you can only select payment methods that are currently enabled in the selected payment method configuration.
   - If the campaign enables new payment methods, then you can only select payment methods that are `off_by_default` in the selected payment method configuration. You can’t select payment methods that are `blocked` or payment methods that are already enabled.
9. **Account selection**: Select a group of connected accounts to receive the campaign’s promotional pricing. You can select a Stripe-defined recommendation or upload a CSV file of account IDs. The accounts can use the v1 or v2 API. To download a CSV containing the accounts in one of the Stripe recommendations, click the number of accounts link.
10. **Set up promotional pricing**: Create one or more promotional pricing rules for the campaign. Each included payment method must have at least one promotional rule apply to it. This promotional pricing overrides any conditional or fallback rules for the selected accounts. However, fee [modifiers](https://docs.stripe.com/connect/platform-pricing-tools/pricing-schemes.md#fee-modifier) and additional fees still apply.
11. **Review and schedule**: Review the campaign summary and make any edits, if needed. Then click **Schedule campaign**.

When you schedule a campaign, Stripe validates the set of target accounts to confirm that they’re eligible for the campaign, which can take a few minutes. After it completes, you can download a CSV of validation results from the campaign details page. Each account listed in the CSV has a `status` of either `enrolled` or the reason it isn’t eligible.

After you schedule a campaign, you can’t change its configuration.

### Cancel a campaign 

You can cancel a scheduled or active campaign. Canceling an active campaign immediately removes all of its promotional pricing. However, canceling an active campaign doesn’t disable the payment methods that it enabled.

### View applied promotional pricing 

You can see active campaign promotional pricing on the [Platform pricing](https://dashboard.stripe.com/settings/connect/platform_pricing) page, and promotional pricing applied to a connected account in the **Monetization** section of its [details page](https://dashboard.stripe.com/connect/accounts).

### Campaign statuses 

Each campaign displays one of the following status badges next to its name:

| Status | Description |
| --- | --- |
| (Draft) | The campaign is created, but not finalized. |
| (Scheduling) | You’ve requested that Stripe schedule the campaign. This can take a few minutes. |
| (Scheduled) | The campaign is scheduled, but not yet started. |
| (Active) | Promotional pricing is active and, if the campaign enables payment methods, they’re enabled. |
| (Completed) | The campaign has ended and its promotional pricing no longer applies. If it enabled payment methods, they remain enabled. |
| (Canceled) | If the campaign was canceled before its start time, then it had no effect. If the campaign was canceled while it was active, then Stripe removed its promotional pricing at that time but didn’t disable any payment methods that it enabled. |
