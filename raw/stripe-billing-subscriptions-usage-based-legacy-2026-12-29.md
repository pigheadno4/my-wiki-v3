<!-- Source URL: https://docs.stripe.com/billing/subscriptions/usage-based-legacy -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Usage records

Charge customers based on how much they use your product or service.

This page documents legacy usage-based billing. We’ve updated the way usage records billing works—use [Metronome](https://docs.stripe.com/billing/usage-based.md) instead for new integrations.

> #### Upgrade your SDK
> 
> If you’re on a Stripe SDK version that deprecated UsageRecords and need to upgrade for unrelated features, you can continue using the legacy UsageRecords and metered Price APIs. To do so, pin to a pre-Basil API version using RawRequest. This lets you upgrade your SDK without disrupting your metered billing integration. See [Upgrade your SDK without migrating from usage records](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/sdk-upgrade.md).

## Get started

If you use usage records and haven’t adopted billing meters, Stripe recommends migrating to [Metronome](https://docs.stripe.com/billing/usage-based.md). If you already use billing meters, you can continue using them. Review the [comparison with basic usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based/compare-metronome.md) to evaluate features and product compatibility.

[Usage records pricing model](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/pricing-models.md): Learn how to model usage records pricing on Stripe.

[Record usage](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/recording-usage.md): Record the usage of your users and report it to Stripe.

[How usage records billing works](https://docs.stripe.com/billing/subscriptions/usage-based-legacy.md#sample-integration): Understand the major pieces of a usage records integration.

[Migrate to basic usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/migration-guide.md): Use this guide if you choose billing meters after reviewing product compatibility.

[Upgrade your SDK without migrating](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/sdk-upgrade.md): Use RawRequest with a pinned pre-Basil API version if you upgraded your Stripe SDK but still rely on legacy UsageRecords.

## Usage records lifecycle

Here’s what the lifecycle of a usage records integration looks like. This diagram illustrates what happens after you’ve implemented a customer experience.

Usage-based billing (See full diagram at https://docs.stripe.com/billing/subscriptions/usage-based-legacy)

```text
[Customer] -- Select plan --> [Typographic]
[Typographic] -- Create subscription with payment_behavior set to default_incomplete --> [Stripe]
[Stripe] -- Return subscription object --> [Typographic]
[Typographic] -- Present new subscription --> [Customer]
[Typographic] -- Provision access --> [Typographic]
[Typographic] -- Notify customer that they have access --> [Customer]
[Customer] -- Use service --> [Typographic]
[Typographic] -- Create usage records --> [Typographic]
[Typographic] -- Report usage to Stripe --> [Stripe]
[Stripe] -- Send invoice for amount of service used --> [Customer]
```

## Sample integration

This example walks through the implementation of a fictional font service called Typographic.

## Create a product and pricing 

Model your business on Stripe with products and prices.

Create your *products* (Products represent items your customer can subscribe to with a Subscription. An associated Price object describes the pricing and other terms of the subscription) and their pricing options with the Stripe API or Dashboard. Typographic has three products, each with two tiers:

- Standard
  - Tier one: 10 USD per month for 10,000 requests
  - Tier two: An additional 0.10 USD for each request after 10,000
- Growth
  - Tier one: 25 USD per month for 10,000 requests
  - Tier two: An additional 0.10 USD for each request after 10,000
- Enterprise
  - Tier one: 75 USD per month for 10,000 requests
  - Tier two: An additional 0.0075 USD for each request after 10,000

To achieve this kind of pricing, you charge a flat rate and an additional amount based on how much customers use. With [graduated tiers](https://docs.stripe.com/subscriptions/pricing-models/tiered-pricing.md#graduated-pricing), customers initially pay the flat rate for the first 10,000 requests. If they make more requests than that, they reach tier two and start paying for each additional request. You could also charge solely based on usage without the flat rate.

During each billing period, you create [usage records](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/recording-usage.md) for each customer and then Stripe adds them up to determine how much to bill for. This process is explained in a subsequent step but understanding the default behavior might impact how you create prices.

#### Dashboard

To create a metered usage pricing model on Stripe through the Dashboard:

First, create the `Standard` product. To learn about all the options for creating a product, see the [prices guide](https://docs.stripe.com/products-prices/manage-prices.md#create-product).

1. Go to the **Products** [tab](https://dashboard.stripe.com/products).
2. Click **+ Add product**.
3. Enter the **Name** of the product: `Standard`, in this case.
4. (Optional) Add a **Description**. The description appears at checkout, on the [customer portal](https://docs.stripe.com/customer-management.md), and in [quotes](https://docs.stripe.com/quotes.md).

Next, create the monthly price for the `Standard` product. Select **Graduated pricing** for the **Pricing model**, then select **Recurring**.

Create two graduated pricing tiers:

|  | First unit | Last unit | Per unit | Flat rate |
| --- | --- | --- | --- | --- |
| For the first | 0 | 10,000 | 0.00 USD | 10.00 USD |
| For the next | 10,001 | ∞ | 0.10 USD | 0.00 USD |

Then, select **Monthly** for the **Billing period** and check **Usage is metered**.

#### API

To create a metered usage pricing model on Stripe through the [Products](https://docs.stripe.com/api/products.md) and [Prices](https://docs.stripe.com/api/prices.md) APIs:

1. Create the `Standard` product.

```curl
curl https://api.stripe.com/v1/products \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d name=Standard
```

1. Create a price.

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d nickname=Standard \
  -d "tiers[0][unit_amount]=10" \
  -d "tiers[0][flat_amount]=1000" \
  -d "tiers[0][up_to]=10000" \
  -d "tiers[1][unit_amount]=10" \
  -d "tiers[1][flat_amount]=0" \
  -d "tiers[1][up_to]=inf" \
  -d currency=usd \
  -d "recurring[interval]=month" \
  -d "recurring[usage_type]=metered" \
  -d "product={{PRODUCT_ID}}" \
  -d tiers_mode=graduated \
  -d billing_scheme=tiered \
  -d "expand[0]=tiers"
```

When you create subscriptions, use the ID of the graduated tiered price:

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "items[0][price]={{STANDARD_PRICE_ID}}" \
  -d "items[0][quantity]=1"
```

Repeat the steps for the `Growth` and `Enterprise` products, filling in the appropriate values as necessary.

Read the docs to learn more about different [pricing models](https://docs.stripe.com/products-prices/pricing-models.md).

## Sign up customers 

To let your customers sign up for your services, you need to present a payment form on your website. Use [Stripe Checkout](https://docs.stripe.com/checkout/quickstart.md) to embed the form on your site or redirect customers to a Stripe-hosted form. When a customer selects a recurring product and enters their billing information in the Payment Link, Stripe creates two records:

- [Customer](https://docs.stripe.com/api/customers/object.md)
- [Subscription](https://docs.stripe.com/api/subscriptions/object.md) These records are both stored within Stripe.

Stripe offers other options for setting up your payment form:

- [Pricing tables](https://docs.stripe.com/payments/checkout/pricing-table.md): Create a pricing table from the Stripe Dashboard and embed it on your site. When a customer selects a plan, they’re taken to your payment page. Pricing tables don’t support sub-cent pricing.
- [Elements](https://docs.stripe.com/payments/elements.md): Build custom checkout flows to integrate with your site.

## Create a usage record 

Throughout each billing period, you need to report usage to Stripe so that customers are billed the correct amounts. You can maintain your own system for recording customer usage and provide usage information for subscriptions to Stripe.

Learn how to [record and report usage](https://docs.stripe.com/billing/subscriptions/usage-based-legacy/recording-usage.md).

## Test your integration 

Test your integration to make sure it behaves as you expect. Learn more about [testing subscriptions integrations](https://docs.stripe.com/billing/testing.md).

You can use test clocks to test different scenarios, including mock usage records. When you make a usage reporting call, you need to sync the timestamp of the test clock with the usage records. Make a note of the test clock timestamp so that your usage records fall within the same time window. Learn more about [test clocks](https://docs.stripe.com/billing/testing.md#test-clocks).

## Optional: Free trials

You can use trial periods for subscriptions with [usage-based billing](https://docs.stripe.com/products-prices/pricing-models.md#usage-based-pricing). During the trial period, any usage accrued doesn’t count toward the total charged to the customer at the end of the billing cycle. After the trial period ends, usage accrues and is billed at the end of the next billing cycle.

Learn more about [trial periods and subscriptions](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md).

### Webhooks and trials

Make sure that your integration properly monitors and handles web events related to changes in trial status.

A few days before a trial ends and the subscription moves from `trialing` to `active`, you receive a `customer.subscription.trial_will_end` event. When you receive this event, verify that you have a payment method on the customer so you can bill them. Optionally, notify the customer that they will be charged.

| Status | Description |
| --- | --- |
| `trialing` | The subscription is currently in a trial period and you can safely provision your product for your customer. The subscription transitions automatically to `active` when a customer makes the first payment. |
| `active` | The subscription is in good standing. Your [subscription settings](https://dashboard.stripe.com/settings/billing/subscriptions#manage-failed-payments) determine which invoices must be settled to transition a `past_due` subscription to `active`. When status resolution uses the most recent invoice, Stripe uses the most recent non-voided invoice to determine the subscription’s status. Paying that invoice or manually marking it as uncollectible transitions the subscription to `active`. When status resolution uses all invoices, settle all applicable outstanding invoices to transition the subscription to `active`.  `active` doesn’t necessarily indicate that all outstanding invoices associated with the subscription have been paid. When status resolution uses the most recent invoice, you can leave other outstanding invoices open for payment, mark them as uncollectible, or void them as you see fit. |
| `incomplete` | The customer must make a successful payment within 23 hours to activate the subscription. If the Payment Intent status is `requires_payment_method`, [collect a new payment method](https://docs.stripe.com/billing/subscriptions/overview.md#requires-payment-method) from the customer. If the payment [requires action](https://docs.stripe.com/billing/subscriptions/overview.md#requires-action), such as customer authentication, request the customer to complete it. Subscriptions can also be `incomplete` if there’s a pending payment and the Payment Intent status is `processing`. |
| `incomplete_expired` | The initial payment on the subscription failed and the customer didn’t make a successful payment within 23 hours of subscription creation. These subscriptions don’t bill customers. This status exists so you can track customers that failed to activate their subscriptions. |
| `past_due` | Payment on the latest finalized invoice either failed or wasn’t attempted. When status resolution uses all invoices, `past_due` can also indicate that an earlier applicable invoice remains outstanding. The subscription continues to create invoices. Stripe might retry payment while the subscription is `past_due`, but this status doesn’t guarantee another payment attempt. Your Dashboard [subscription settings](https://dashboard.stripe.com/settings/billing/subscriptions#manage-failed-payments) determine the subscription’s next status. If an invoice is still unpaid after all [payment retries](https://docs.stripe.com/billing/revenue-recovery/smart-retries.md), you can configure the subscription to move to `canceled` or `unpaid`, or to remain `past_due`.  To reactivate the subscription, pay the most recent non-voided invoice or manually mark it as uncollectible when status resolution uses the most recent invoice, or settle applicable outstanding invoices when status resolution uses all invoices. The subscription becomes `active` regardless of whether you settle the required invoices before or after their due dates. |
| `canceled` | The subscription was canceled. During cancellation, automatic collection for all unpaid invoices is disabled (`auto_advance=false`). This is a terminal state that can’t be updated. |
| `unpaid` | Stripe sets a subscription’s status to `unpaid` only when your Dashboard [subscription settings](https://dashboard.stripe.com/settings/billing/subscriptions#manage-failed-payments) select this outcome. The invoice or invoices governing subscription status haven’t been settled, but the subscription remains in place. The subscription continues to generate invoices but doesn’t attempt payment. Revoke access to your product when the subscription is `unpaid` because Stripe already attempted and retried payment while the subscription was `past_due`. To move the subscription to `active`, pay the most recent non-voided invoice or manually mark it as uncollectible when status resolution uses the most recent invoice, or settle applicable outstanding invoices when status resolution uses all invoices. |
| `paused` | The subscription has ended its trial period without a default payment method and the [trial_settings.end_behavior.missing_payment_method](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md#create-free-trials-without-payment) is set to `pause`. Invoices are no longer created for the subscription. After attaching a default payment method to the customer, you can [resume the subscription](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md#resume-a-paused-subscription). |

Learn more about [subscriptions and webhooks](https://docs.stripe.com/billing/subscriptions/webhooks.md).

## Optional: Cancellations

With usage-based billing, the price paid by the customer varies based on consumption during the billing period. When changing the billing period results in ending a subscription’s service period early, you charge the customer for the usage accrued during the shortened billing period.

When a subscription is canceled, it can’t be reactivated. Instead, collect updated billing information from your customer, update their default payment method, and create a new subscription with their existing customer record.

When a subscription has been scheduled for cancellation using [cancel_at_period_end](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-cancel_at_period_end), you can reactivate it at any point up to the end of the period by updating `cancel_at_period_end` to false. The final invoice includes any metered usage when the subscription cancels at the end of the billing period.

### Prorations

When your customer changes their subscription, there’s often an adjustment to the amount they owe. This adjustment is known as a [proration](https://docs.stripe.com/billing/subscriptions/prorations.md). You can use the [create preview invoice endpoint](https://docs.stripe.com/api/invoices/create_preview.md) to display the adjusted amount to your customers.

On the front end, pass the preview invoice details to a backend endpoint.

```javascript
function createPreviewInvoice(
  customerId,
  subscriptionId,
  newPriceId,
  trialEndDate
) {
  return fetch('/create-preview-invoice', {
    method: 'post',
    headers: {
      'Content-type': 'application/json',
    },
    body: JSON.stringify({
      customerId: customerId,
      subscriptionId: subscriptionId,
      newPriceId: newPriceId,
    }),
  })
    .then(response => {
      return response.json();
    })
    .then(invoice => {
      return invoice;
    });
}
```

On the backend, define the endpoint for your front end to call. [Create a preview invoice](https://docs.stripe.com/api/invoices/create_preview.md) and pass in the changes you want to preview. For this example, you need to delete the subscription item for the old price ID, clear the usage, and then add the new price ID. These changes aren’t actually applied, they just define what the preview looks like.

#### Ruby

```ruby

# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')

post '/create-preview-invoice' do
  content_type 'application/json'
  data = JSON.parse request.body.read

  subscription = client.v1.subscriptions.retrieve(data['subscriptionId'])

  invoice =
    client.v1.invoices.create_preview(
      customer: data['customerId'],
      subscription: data['subscriptionId'],
      subscription_details: {
        items: [
          { id: subscription.items.data[0].id, deleted: true, clear_usage: true },
          { price: ENV[data['newPriceId']], deleted: false }
        ]
      }
    )

  invoice.to_json
end
```

## Optional: Billing thresholds

### Billing cycle anchor 

When a threshold is reached, your code controls whether to reset the [billing cycle anchor](https://docs.stripe.com/billing/subscriptions/usage-based-legacy.md#bca), prorating all potential licensed subscriptions accordingly.

Billing thresholds allow you to issue an *invoice* (Invoices are statements of amounts owed by a customer. They track the status of payments from draft through paid or otherwise finalized. Subscriptions automatically generate invoices, or you can manually create a one-off invoice), and to (optionally) reset a subscription’s [billing cycle anchor](https://docs.stripe.com/api/subscriptions/create.md#create_subscription-billing_thresholds-reset_billing_cycle_anchor), when a customer’s accrued usage in a subscription service period reaches a specified monetary or usage threshold. Consider using billing thresholds if you want to add precautions to limit the amount owed, or to limit the products consumed, between invoices or charges.

#### Add a monetary threshold to a subscription 

You commonly set the amount of a threshold’s value to a multiple of the cost of one unit of the product being sold.

Setting a lower amount threshold causes your customers to receive an invoice for every unit of usage, which can cause confusion.

The value is a positive integer in the [smallest currency unit](https://docs.stripe.com/currencies.md#zero-decimal) (for example, 100 cents to charge 1 USD; or 100 to charge 100 JPY, a zero-decimal currency). It must be at least 50 currency units.

You can also set monetary thresholds in the [Dashboard](https://dashboard.stripe.com/test/subscriptions), when you create or update a subscription.

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "billing_thresholds[amount_gte]=10000" \
  -d "billing_thresholds[reset_billing_cycle_anchor]=false"
```

#### Add a usage threshold to a subscription item 

As with monetary thresholds, usage thresholds should ideally be greater than one unit of usage, to avoid frequent invoicing. Stripe doesn’t currently support setting usage thresholds through the Dashboard.

```curl
curl https://api.stripe.com/v1/subscription_items/{{SUBSCRIPTION_ITEM_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "billing_thresholds[usage_gte]=2000"
```

#### Thresholds and billing cycle anchor 

When a customer’s usage reaches a threshold, the subscription’s [billing cycle anchor](https://docs.stripe.com/billing/subscriptions/billing-cycle.md) won’t change (by default). For example, if a threshold is reached in the middle of a month-long subscription, the subscription resets at the end of the month like a subscription without thresholds.

You can change this behavior so that reaching a threshold resets the billing cycle anchor. Doing this effectively treats reaching a threshold as if the subscription had reached its natural rollover point at the end of the month.

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "billing_thresholds[reset_billing_cycle_anchor]=true"
```

Be aware that `reset_billing_cycle_anchor=true` isn’t allowed if a metered subscription has `aggregate_usage=last_ever`.

#### Thresholds and tiered pricing 

Tiers are maintained across threshold invoices. As with a subscription without thresholds, tiers reset only at the end of the billing period, or if you configure the subscription to reset the billing cycle anchor when it reaches a threshold.

For example, let’s say you run an ad platform that has a `graduated` tiering structure for ad impressions:

| Tier | Amount (unit cost) |
| --- | --- |
| 1-10000 (up_to=10000) | 0.50 USD (`unit_amount=50`) |
| 10000+ (`up_to=inf`) | 0.40 USD (`unit_amount=40`) |

Because usage is billed after the fact, you set a threshold of 100 USD as a stopgap for new customers. Under this scheme, your customer is effectively billed every 200 impressions for the first 10,000 impressions (200 * 0.50 USD = 100 USD). When the customer exceeds 10,000 impressions, they’re effectively billed every 250 impressions (250 * 0.40 USD = 100 USD). This continues until the end of the billing period, at which point all un-invoiced usage are invoiced, and the subscription and tiers reset.

If you prefer that tiers reset upon reaching a threshold, you must configure the subscription to reset the billing cycle anchor when usage reaches the thresholds that you set.

##### Volume tiers 

[Volume tiers](https://docs.stripe.com/subscriptions/pricing-models/tiered-pricing.md#volume-based-pricing) define the pricing for all units of usage, as opposed to [graduated tiers](https://docs.stripe.com/subscriptions/pricing-models/tiered-pricing.md#graduated-pricing), which define pricing for a specific amount of usage. Some pricing models use volume tiers that decrease the unit cost at each successive tier. You can use such models to incentivize customers to use more of a product (for example, ad impressions, or GB of storage).

When combined with thresholds, these pricing models can lead to invoices with line items for negative amounts, under the following conditions:

1. A threshold invoice has already been issued.
2. Subsequent usage bills at a lower unit cost.

For example, with these tiers:

| Tier | Amount (unit cost) |
| --- | --- |
| 1-10000 (`up_to=10000`) | 0.50 USD (`unit_amount=50`) |
| 10000+ (`up_to=inf`) | 0.40 USD (`unit_amount=40`) |

If a customer uses 10,000 units, the invoice total is 5,000 USD (10,000 * 0.50 USD = 5,000 USD). Any additional usage causes *all* usage to bill at the lower unit cost of 0.40 USD. So, if the customer uses just one more unit, the invoice total *drops* to 4,000.40 USD (10,001 * 0.40 USD = 4,000.40 USD).

If the subscription didn’t have thresholds, Stripe would issue an invoice for 4,000.40 USD at the end of the billing period.

However, to see how negative invoicing can happen, assume that we have a 5,000 USD monetary threshold in place. In this scenario, Stripe issues an invoice when the customer reaches 10,000 units of usage.

If the customer uses just one more unit, the invoice total drops to 4,000.40 USD (10,001 * 0.40 USD = 4,000.40 USD). However, if the customer consumes no more units, then they’re *owed* 999.60 USD (5,000 USD - 4,000.40 USD = 999.60 USD). At the end of the billing period, Stripe  credits this amount to the customer’s balance, which is used to pay down future invoices.

Let’s say the customer continues to accrue usage. The cost of this usage reaches 5,000 USD again when the customer has used 12,500 units (5,000 USD / 0.40 USD = 12,500). However, the previous payment of 5,000 USD covers all of this usage, so no invoice is issued.

Stripe won’t issue an invoice until either the total usage reaches 25,000 units (for a total cost of 10,000 USD), or the end of the billing period arrives—whichever occurs first. The tables below show the line items you should expect to see for the two invoices issued in the case where usage reaches 25,000 units.

Invoice 1

| Line Item | Quantity | Amount |
| --- | --- | --- |
| Usage (0.50 USD per unit) | 10,000 | 5,000 USD |
| **Total** |  | **5,000 USD** |

Invoice 2

| Line Item | Quantity | Amount |
| --- | --- | --- |
| Usage (0.40 USD per unit) | 25,000 | 10,000 USD |
| Amount previously billed (at 0.50 USD per unit) |  | -5,000 USD |
| **Total** |  | **5,000 USD** |

#### Limitations and caveats 

- Thresholds don’t apply to [trial subscriptions](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md).
- Monetary thresholds must be greater than the sum of any flat rates on usage-based subscription items.
- Billing thresholds aren’t evaluated during the 24 hours leading up to the end of a subscription. This helps limit confusion for a customer who receives multiple invoices on the same date.
- Subscriptions are only allowed a single monetary threshold.
- Subscription items are only allowed a single usage threshold.
- Given the real-time nature of usage reporting, invoices might not be issued at the exact moment a specified threshold is reached. Invoiced amounts or usage might be slightly higher than the specified thresholds.
- The value used to determine whether a monetary threshold has been reached excludes taxes, but includes discounts and applicable prorations.
- If a subscription uses the `last_ever` aggregation mode, you can’t enable the `reset_billing_anchor` option.

## Optional: Aggregate usage

You can apply the usage-based pricing model in situations where the unit you’re measuring isn’t strictly based on a sum.

For example, Typographic offers a copywriting service where they charge based on how many words are written. Typographic bills their customers at the end of the month based on their usage of the copywriting service, in addition to the flat monthly fee. Typographic wants to charge for the maximum number of words used per customer per month. They can configure this with the [aggregate_usage](https://docs.stripe.com/api/prices/create.md#create_price-recurring-aggregate_usage) parameter:

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "nickname=Copywriting service" \
  -d "product={{PRODUCT_ID}}" \
  -d unit_amount=10000 \
  -d currency=usd \
  -d "recurring[interval]=month" \
  -d "recurring[usage_type]=metered" \
  -d "recurring[aggregate_usage]=max"
```

Imagine that a customer has 2,000 words written on June 1, then has another 1,000 words written on June 15. Later, they’re credited for 1,000 of the first 2,000 words on June 20. The billed amount at the end of the month is 2.00 USD (2,000 words maximum usage during the month, charging .10 USD per word).

The `aggregate_usage` parameter determines how subscriptions handle usage records. Here are the options for that parameter:

- `sum`—The default value (passed if you don’t specify the parameter). The total billed is based on the sum of all usage records for the billing period.
- `last_during_period`—The total billed is based on the most recent usage record for the billing period. If no usage is reported for the billing period, the total billed is based on a usage quantity of `0`.
- `last_ever`—The total billed is based on the most recently provided usage record. If no usage is reported during the current billing period, Stripe looks for a previous usage record. If no usage record is found, the total billed is based on a usage quantity of `0`.
- `max`—The total billed is based on the usage record with the largest usage quantity for the billing period. If no usage is reported for the billing period, the total billed is based on a usage quantity of `0`.

Which option you choose depends on how you handle usage on your end. You also set the value of the `action` parameter of the [usage records API](https://docs.stripe.com/api/usage_records/create.md#usage_record_create-action) to reflect how you record usage.

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d currency=usd \
  -d "recurring[interval]=month" \
  -d "recurring[usage_type]=metered" \
  -d "product_data[name]=Gold special" \
  -d "nickname=Gold special price" \
  -d unit_amount=3000
```

When you create the subscription:

- Don’t pass `quantity`.
- Make sure to record the [subscription item](https://docs.stripe.com/api.md#subscription_items) ID. You pass this value to the [Usage Records API](https://docs.stripe.com/api.md#usage_record_create) to report usage.

## Optional: Transform quantities

Use the [transform_quantity](https://docs.stripe.com/api/prices/create.md#create_price-transform_quantity) option to aggregate usage before multiplying by unit cost. This is useful if you want to report a different quantity or usage before totaling price.

Typographic decides to expand their offerings with a custom font design service. Custom designs can be labor-intensive, so they charge an extra fee (another `Product`) based on the level of customization. Designers report the exact length of time it took to perform the customization, but Typographic doesn’t want to charge customers by the minute. Instead, Typographic charges for each hour spent customizing-even a partial hour.

First, create the font customization product:

```curl
curl https://api.stripe.com/v1/products \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "name=Font Customization Service" \
  -d unit_label=Hours
```

Next, create a price for the font customization service product, charging 150 USD an hour and rounding up (to charge for a full hour even if only part of the hour is used):

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "nickname=Customization Per Hour Rate" \
  -d unit_amount=15000 \
  -d currency=usd \
  -d "recurring[interval]=month" \
  -d "recurring[usage_type]=metered" \
  -d "product={{FONT_CUSTOMIZATION_SERVICE_PRODUCT_ID}}" \
  -d "transform_quantity[divide_by]=60" \
  -d "transform_quantity[round]=up"
```

If a designer spends 150 minutes customizing, that customer would be charged 450 USD for 3 hours of customization (2 hours and 30 minutes, rounded up).

## See also

- [Sample implementation repository](https://github.com/stripe-samples/subscription-use-cases/tree/main/usage-based-subscriptions)
- [Usage-based billing video tutorial](https://www.youtube.com/watch?v=v8cN4pEofy8)
