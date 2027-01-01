<!-- Source URL: https://docs.stripe.com/billing/subscriptions/usage-based/manage-billing-setup -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage your usage-based billing setup

Learn how to handle billing-related tasks for your usage-based billing model.

After you create your usage-based billing model, you can modify different parts of your billing setup. For example, you can update a subscription item’s price during a billing period, backdate a subscription to include usage in the next invoice, or cancel usage-based subscriptions.

## Transform quantities

You can use the [transform_quantity](https://docs.stripe.com/api/prices/create.md#create_price-transform_quantity) option to transform usage before applying the price, which you can use when you want pricing on packages of a product instead of individual units. This allows you to divide the reported usage by a specific number and round the result up or down.

> Quantity transformation isn’t compatible with [tiered pricing](https://docs.stripe.com/billing/subscriptions/usage-based/thresholds.md#tiered-pricing-threshold).

For example, say you have a car rental service and you want to charge customers for each hour they rent a car. In this case, you report usage as a number of minutes.

```curl
curl https://api.stripe.com/v1/products \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "name=Car Rental Service"
```

Create a price for the car rental service product. Charge 10 USD per hour, and round up to charge for a full hour, even if the customer uses only part of the hour.

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "nickname=Car Rental Per Hour Rate" \
  -d unit_amount=1000 \
  -d currency=usd \
  -d "recurring[interval]=month" \
  -d "recurring[usage_type]=metered" \
  -d "product={{CAR_RENTAL_SERVICE_PRODUCT_ID}}" \
  -d "transform_quantity[divide_by]=60" \
  -d "transform_quantity[round]=up"
```

If a customer rents the car for 150 minutes, that customer is charged 30 USD for 3 hours of rental (2 hours and 30 minutes, rounded up).

## Update prices mid-cycle 

You can update a subscription item’s price during a billing period.

### Flexible billing

When you swap a metered price mid-cycle, we preserve the rate that was active when the usage occurred:

- **Pre-swap usage** is rated at the old price (for example, 50 events at 1 USD = 50 USD).
- **Post-swap usage** is rated at the new price (for example, 10 events at 5 USD = 50 USD).

How the pre-swap charge is applied depends on the [proration_behavior](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-proration_behavior) you specify when updating the subscription item:

- `none`: No line item is created; the pre-swap amount isn’t charged.
- `create_prorations`: A line item for the pre-swap amount is added to the next or period-end invoice.
- `always_invoice`: A line item for the pre-swap amount is generated and an invoice is issued immediately at swap time.

### Classic billing

With `billing_mode=classic` subscriptions, pre-swap usage is ignored entirely on future invoices. Only usage reported after the price change is billed, rated at the new price.

For example, say you switch from price A (1 USD per event) to price B (5 USD per event) on January 16. If your customer reported 50 events before the switch and no events after, the end-of-month invoice charges 0 USD—the pre-swap usage isn’t carried forward.

An exception exists if you use [billing thresholds](https://docs.stripe.com/billing/subscriptions/usage-based/thresholds.md) and a threshold invoice was already generated at the old price before the swap. That threshold invoice is still charged to the customer. The period-end invoice then includes only usage from January 16 to January 31 at price B, and the threshold invoice doesn’t offset any usage on it.

Similar restrictions apply if you add a new subscription item with a meter price mid-cycle. At the end of the period, the invoice includes only usage from the date you added the item onward, at the new price.

To capture pre-swap usage when changing prices on classic billing, choose one of these options:

- Report the aggregated usage again to capture it in the cycle on the new price.
- Reset the [billing_cycle_anchor](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-billing_cycle_anchor) to `now`, which closes the current period and bills the old price against usage reported so far.

To update the price for a subscription item:

```curl
curl https://api.stripe.com/v1/subscription_items/{{SUBSCRIPTION_ITEM_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "price={{NEW_PRICE_ID}}"
```

To delete a subscription item:

```curl
curl -X DELETE https://api.stripe.com/v1/subscription_items/{{SUBSCRIPTION_ITEM_ID}} \
  -u "<<YOUR_SECRET_KEY>>:"
```

After deletion, the invoice doesn’t reflect any usage from that item.

## Create a backdated subscription 

You can record usage for a customer even before creating a subscription for them. After recording usage for a customer, use the [backdate_start_date](https://docs.stripe.com/api/subscriptions/create.md#create_subscription-backdate_start_date) to create a subscription before the first report.

With `billing_mode=flexible` subscriptions, the subscription’s first invoice includes this backdated usage.

With `billing_mode=classic` subscriptions, the subscription’s next invoice, generated when it cycles, includes this backdated usage.

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "items[0][price]={{PRICE_ID}}" \
  -d backdate_start_date=1710000000
```

## Cancel usage-based subscriptions 

With usage-based billing, the bill the customer pays varies based on consumption during the billing period. When changing the billing period results in a service period ending early, you charge the customer for the usage accrued during the shortened billing period.

> We don’t support [proration](https://docs.stripe.com/billing/subscriptions/prorations.md) with usage-based billing.

You can’t reactivate canceled subscriptions. Instead, you can collect updated billing information from your customer, update their default payment method, and create a new subscription with their existing customer record.

If you use [cancel_at_period_end](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-cancel_at_period_end) to schedule the cancellation of a subscription, you can reactivate the subscription at any time up to the end of the period. To do so, update `cancel_at_period_end` to `false`.

For subscriptions that cancel at the end of the period, the final invoice at the end of the period includes metered usage from the last billing period.
