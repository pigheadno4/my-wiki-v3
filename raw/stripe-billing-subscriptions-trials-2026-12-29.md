<!-- Source URL: https://docs.stripe.com/billing/subscriptions/trials -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Configure trial offers on subscriptions

Offer free or paid trials for items in a subscription.
![](https://b.stripecdn.com/docs-statics-srv/assets/trial-offer.2128af954f90482fce40e29d1604a01b.png)

Use the [Dashboard](https://dashboard.stripe.com/products) or the [Trial Offer API](https://docs.stripe.com/api/product-catalog/trial-offer.md?api-version=2026-09-30.endive) to manage both free and paid introductory periods for your [subscriptions](https://docs.stripe.com/subscriptions.md). Trial offers enable you to qualify high-intent leads, reduce trial abuse, and provide discounted rates to your customers for a limited duration (for example, 1 USD for the first week of an offer).

## Use cases

Discounted and free trials describe pricing, while upgrade trials describe temporary access to premium features. Common use cases include:

| Use case | Description |
| --- | --- |
| **Discounted trials** | Offer a paid introductory period with a trial price greater than 0 USD and lower than the regular price, without requiring a coupon. For example, offer 4 USD for the first 4 weeks, then automatically transition to the regular price. |
| **Free trials** | Set a subscription item’s trial price to 0 USD for a limited duration. For example, offer a free 7-day trial, then automatically transition the item to the post-trial price you configure. |
| **Upgrade trials** | Give an existing basic-plan customer temporary access to premium features at the basic rate, then automatically transition to the premium rate. For example, offer a 7-day upgrade trial. |
| **Item-level trials** | To sell add-ons, AI packs, and other feature bundles, you can set up item-level trials. You can offer customers a trial for a single line item in a subscription while billing other items at their regular price. |

## Before you begin

- Your integration must use [2026-09-30.endive](https://docs.stripe.com/changelog.md#2026-09-30.endive) or later. Specify this [Stripe version](https://docs.stripe.com/api/versioning.md) in your request header.
- To use trial offers, you must create new subscriptions with the billing mode set to [flexible](https://docs.stripe.com/billing/subscriptions/billing-mode.md#create-a-new-subscription-with-flexible-billing-mode), or update existing subscriptions that use `classic` billing mode to use `flexible` instead.

## How trial offers work

A trial offer applies a free or discounted recurring price to a subscription item for a limited time. When you create a trial offer, specify the trial price, trial duration, and price to use after the trial. When the trial ends, the subscription item automatically switches to the post-trial price.

> You need two recurring Price objects to create a trial offer: one for the trial period and one for the post-trial period.

Trial offers don’t replace [products or prices](https://docs.stripe.com/products-prices/how-products-and-prices-work.md). A `Trial Offer` is a separate object that temporarily applies a free or discounted price to a [Subscription item](https://docs.stripe.com/api/subscription_items.md). The item’s [price](https://docs.stripe.com/api/subscription_items/object.md#subscription_item_object-price) is the trial price while the offer is active and the post-trial price after it ends.

### Limitations

**Integration restrictions**

- Trial offers are supported when creating or updating subscriptions in the Dashboard or with the Subscriptions API. The following UI integrations don’t support trial offers:

  - [Checkout Sessions](https://docs.stripe.com/payments/subscriptions.md) integrations outside of [private preview](https://docs.stripe.com/payments/checkout/trial-offers.md). Invited accounts can use trial offers with Stripe-hosted Checkout with flexible billing mode.
  - [Pricing tables](https://docs.stripe.com/payments/checkout/pricing-table.md)
  - [Payment Links](https://docs.stripe.com/payment-links.md)
  - [Elements with Checkout Sessions](https://docs.stripe.com/payments/quickstart.md)

- You can’t use trial offers and the legacy `trial_end` parameter together. We recommend using the Trial Offer API to configure discounted trials and free trials. To choose between a trial offer and a subscription free trial period, [compare free trial periods and trial offers](https://docs.stripe.com/billing/subscriptions/trials/compare.md).

**Dashboard limitations**

- Trial offers with subscription schedules are in public preview and aren’t supported in the Dashboard. Use the API to manage them.

**Customer portal limitations**

- While a trial offer is active on a subscription, customers can’t update, pause, or resume the subscription in the [customer portal](https://docs.stripe.com/customer-management.md). Customers can view and cancel subscriptions with trial offers, and reactivate subscriptions scheduled to cancel.

**Billing and analytics limitations**

- Trial offers apply to recurring subscription items only. Non-recurring items aren’t eligible for paid trials or discounted trial pricing.
- You can’t modify the trial length after you create the subscription or schedule trial extensions and reductions.
- You must make the post-trial price different from any price already on the subscription.
- When a trial offer ends, Stripe removes the offer, not the subscription item. The item uses its configured post-trial price. Removing the offer doesn’t cancel the subscription.
- Trial offers don’t schedule item deletion. To remove an item at trial end, use [subscription schedules](https://docs.stripe.com/billing/subscriptions/trials.md#add-a-trial-offer-to-a-subscription-schedule) to start a phase that omits it and retains the other items. Trial offers with schedules are API-only, in public preview, and require timestamp trial offers.
- In [Billing Analytics](https://docs.stripe.com/billing/subscriptions/analytics.md), trial offer items don’t contribute to MRR while they’re in a trial period. Other items on the same subscription continue to contribute to MRR.

## Create a trial offer

#### Dashboard

To create a trial offer in the Dashboard:

1. Go to the [Product catalog](https://dashboard.stripe.com/products) page.
2. Click a product to open the product details page.
3. In the **Trials** section, click the plus symbol (+).
4. Fill in the **Create trial** dialog with the trial price, duration, and end behavior.
5. Click **Create**.

You can also create a trial offer from the subscription editor:

1. Go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page.
2. Click **+ Create subscription**, or click an existing subscription and select **Actions** > **Update subscription**.
3. Click **Add trial**.
4. In the dialog, select **+ Trial** to create a new trial offer.
5. Add the trial details, including the trial price, duration, and end behavior.
6. Click **Create**.

#### API

To [create a trial offer](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.endive), pass a [price](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.endive#create_product_catalog_trial_offer-price) using the [price.id](https://docs.stripe.com/api/prices/object.md#price_object-id) to define the cost during the trial period. You can set this to 0 USD for free trials or any positive amount for paid trials.

Set the trial [duration.type](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.endive#create_product_catalog_trial_offer-duration-type) to `relative`, and use [duration.relative.iterations](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.endive#create_product_catalog_trial_offer-duration-relative-iterations) to define the number of billing intervals.

Then, use [end_behavior.transition.price](https://docs.stripe.com/api/product-catalog/trial-offer/create.md?api-version=2026-09-30.endive#create_product_catalog_trial_offer-end_behavior-transition-price) to specify the price that the subscription uses when the trial ends. Optionally, set `nickname` to add an internal label for the trial offer.

### Create a trial offer with a relative duration

```curl
curl https://api.stripe.com/v1/product_catalog/trial_offers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "price={{TRIAL_PRICE_ID}}" \
  -d "duration[relative][iterations]=1" \
  -d "duration[type]=relative" \
  -d "end_behavior[transition][price]={{REGULAR_PRICE_ID}}"
```

### Create a trial offer with a timestamp duration

> Timestamp trial offer durations are in [public preview](https://docs.stripe.com/release-phases.md). Functionality might change during development.

```curl
curl https://api.stripe.com/v1/product_catalog/trial_offers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-03-25.preview" \
  -d "price={{TRIAL_PRICE_ID}}" \
  -d "duration[type]=timestamp" \
  -d "end_behavior[transition][price]={{REGULAR_PRICE_ID}}"
```

To archive a trial offer and prevent it from being used on new subscriptions, set [active](https://docs.stripe.com/api/product-catalog/trial-offer/update.md?api-version=2026-09-30.endive) to `false`. Set it to `true` to unarchive it.

## Attach a trial offer to a new subscription

#### Dashboard

To attach a trial offer to a new subscription in the Dashboard:

1. Go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page.
2. Click **+ Create subscription**.
3. Click **Add trial**.
4. In the dialog, select an existing trial offer, or select **New Trial** to create a new trial offer to add to the subscription.

#### API

To attach a trial offer to a [subscription](https://docs.stripe.com/api/subscriptions/object.md), specify the [trial_offer.id](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.endive#product_catalog_trial_offer_object-id) in the [items.current_trial.trial_offer](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-current_trial) parameter:

#### Accounts v2

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d "billing_mode[type]=flexible" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "items[0][quantity]=1"
```

#### Customer v1

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "billing_mode[type]=flexible" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "items[0][quantity]=1"
```

## Update subscriptions with a trial offer

### Add a trial offer to an existing subscription

#### Dashboard

To add a trial offer to an existing subscription in the Dashboard:

1. Go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page.
2. Click the subscription to update, then select **Actions** > **Update subscription**.
3. Click **Add trial**.
4. In the dialog, select an existing trial offer, or select **+ Trial** to create a new trial offer to add to the subscription.

#### API

To add a trial offer to an existing subscription, specify the [trial_offer.id](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.endive#product_catalog_trial_offer_object-id) in the [items.current_trial.trial_offer](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-current_trial) parameter:

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}"
```

### Add a trial offer to a subscription with existing items

#### Dashboard

To add a trial offer as another item to a subscription that has existing items in the Dashboard:

1. Go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page.
2. Click the subscription to update, then select **Actions** > **Update subscription**.
3. Click **Add trial**.
4. In the dialog, select an existing trial offer, or select **+ Trial** to create a new trial offer to add to the subscription.

#### API

To add a trial offer as another item to a subscription that has existing items, add an item to the [items](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items) array and specify the [trial_offer.id](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.endive#product_catalog_trial_offer_object-id) in the [items.current_trial.trial_offer](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-current_trial) parameter:

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "items[0][id]={{SUBSCRIPTION_ITEM_ID}}" \
  -d "items[1][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "items[1][quantity]=1"
```

### Convert a subscription item to a trial offer

To convert an existing subscription item to a trial offer, include the [items.id](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-id) and specify the [trial_offer.id](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-09-30.endive#product_catalog_trial_offer_object-id) in the [items.current_trial.trial_offer](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-current_trial) parameter:

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "items[0][id]={{SUBSCRIPTION_ITEM_ID}}" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}"
```

### Change the item quantity for a trial offer

#### Dashboard

To change the item quantity for a trial offer in the Dashboard:

1. Go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page.
2. Click the subscription to update, then select **Actions** > **Update subscription**.
3. Edit the quantity field after adding the trial offer item.
4. Click **Update subscription**.

#### API

To change the item [quantity](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-items-quantity) for a trial offer, update the subscription:

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "items[0][id]={{SUBSCRIPTION_ITEM_ID}}" \
  -d "items[0][quantity]=2"
```

## Add a trial offer to a subscription schedule

> Trial offers with subscription schedules are in [public preview](https://docs.stripe.com/release-phases.md). Functionality might change during development.

You can only use timestamp trial offers with [subscription schedules](https://docs.stripe.com/api/subscription_schedules.md?api-version=2026-03-25.preview). Unlike relative duration trials, which end after a set number of billing intervals, timestamp trials end on an absolute date. To create one, set the trial offer’s [duration.type](https://docs.stripe.com/api/product-catalog/trial-offer/object.md?api-version=2026-03-25.preview#product_catalog_trial_offer_object-duration-type) to `timestamp`:

```curl
curl https://api.stripe.com/v1/product_catalog/trial_offers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-03-25.preview" \
  -d "price={{TRIAL_PRICE_ID}}" \
  -d "duration[type]=timestamp" \
  -d "end_behavior[transition][price]={{REGULAR_PRICE_ID}}"
```

Next, use [phases.items.trial_offer](https://docs.stripe.com/api/subscription_schedules/create.md?api-version=2026-03-25.preview#create_subscription_schedule-phases-items-trial_offer) to attach the trial offer to the schedule [phase](https://docs.stripe.com/api/subscription_schedules/create.md?api-version=2026-03-25.preview#create_subscription_schedule-phases) of the subscription schedule:

#### Accounts v2

```curl
curl https://api.stripe.com/v1/subscription_schedules \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-03-25.preview" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d start_date=1610403705 \
  -d "phases[0][items][0][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "phases[0][end_date]=1610403706"
```

#### Customer v1

```curl
curl https://api.stripe.com/v1/subscription_schedules \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-03-25.preview" \
  -d "customer={{CUSTOMER_ID}}" \
  -d start_date=1610403705 \
  -d "phases[0][items][0][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "phases[0][end_date]=1610403706"
```

## View subscriptions with trial offers

When you [retrieve a subscription](https://docs.stripe.com/api/subscriptions/retrieve.md), the response includes the configuration for each item, including trial offers:

```curl
curl https://api.stripe.com/v1/subscriptions/{{SUBSCRIPTION_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive"
```

## Cancel a subscription at the end of a paid trial

To cancel the subscription when the paid trial ends:

1. Create a subscription with a trial offer.
2. Set the cancellation date to the end of the trial period.

This flow supports opt-in renewals, so customers aren’t automatically converted to a recurring subscription by default.

#### Dashboard

To cancel a subscription at the end of a paid trial in the Dashboard:

1. On the [Subscriptions](https://dashboard.stripe.com/subscriptions) page, find the applicable subscription, click the overflow menu (⋯), and select **Cancel subscription**.
2. Select **On a custom day** and set the date to end the trial and the subscription.
3. Click **Cancel subscription**.

For more information, see [Cancel subscriptions](https://docs.stripe.com/billing/subscriptions/cancel.md#canceling).

#### API

To cancel a subscription at the end of a paid trial, set the [cancel_at](https://docs.stripe.com/api/subscriptions/update.md?#update_subscription-cancel_at) parameter to the end of the trial period:

#### Accounts v2

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "items[0][quantity]=1" \
  -d cancel_at=1610403706
```

#### Customer v1

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "items[0][quantity]=1" \
  -d cancel_at=1610403706
```

## Use trial offers with other features

### Trial offers with usage-based billing

When creating a [Price](https://docs.stripe.com/api/prices/object.md) object, you can specify a metered price instead of a recurring price and attach it to a trial offer. This lets you offer the same [usage-based billing](https://docs.stripe.com/billing/subscriptions/usage-based.md) functionality at a discounted price.

To use a metered price, set the [usage_type](https://docs.stripe.com/api/prices/object.md?#price_object-recurring-usage_type) to `metered` and add an existing [meter](https://docs.stripe.com/api/prices/object.md?#price_object-recurring-meter) to track usage.

```curl
curl https://api.stripe.com/v1/prices \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d currency=usd \
  -d billing_scheme=per_unit \
  -d unit_amount=1 \
  -d "recurring[interval]=week" \
  -d "recurring[usage_type]=metered" \
  -d "recurring[meter]={{METER_ID}}" \
  -d "product_data[name]=Trial Period Price"
```

Next, attach the price to a trial offer as you would with any other recurring price:

```curl
curl https://api.stripe.com/v1/product_catalog/trial_offers \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "price={{TRIAL_PRICE_ID}}" \
  -d "duration[relative][iterations]=1" \
  -d "duration[type]=relative" \
  -d "end_behavior[transition][price]={{REGULAR_PRICE_ID}}"
```

## Additional considerations

### Subscription trialing status and trial offer

When using trial offers, a subscription’s `status` is determined by the price of the trial:

- **Free Trials (0 USD)**: If a subscription only contains trial offers, and all trial offer prices are set to 0 USD, the subscription status is `trialing`. This matches the legacy `trial_end` behavior and is ideal for “no-card-required” or standard free trial flows.
- **Paid Trials (>0 USD)**: If the subscription has a regular price item, or the trial offers have a non-zero price, the subscription status will be `active`, `incomplete`, or `past_due`. This behavior mimics other subscriptions without trial offers. Because a paid trial requires an immediate successful payment to begin, the subscription follows the standard `PaymentIntent` lifecycle. This ensures that your existing billing logic—such as webhooks for successful payments—remains consistent, whether the customer is paying a promotional price or the full recurring amount.

### Events

Every time a trial changes, it triggers [Events](https://docs.stripe.com/api.md#event_types). Make sure that your integration handles them. For example, you might want to email a customer before a trial ends. Learn more about [handling subscription events](https://docs.stripe.com/billing/subscriptions/webhooks.md#events).

The following table describes the events that trigger before a trial ends, when a trial subscription pauses or cancels, and when a subscription resumes and becomes active.

| Event | Description | Use case |
| --- | --- | --- |
| `customer.subscription.deleted` | Sent when a subscription ends. | Stop providing access to your product in response to this event. The subscription moves to the `canceled` status and sends this event after a trial ends without a payment method, if the subscription’s `missing_payment_method` end behavior is set to `cancel`. |
| `customer.subscription.resumed` | Sent when a subscription is no longer paused. When you receive this event, grant the customer access to the product if they lost access while the subscription was paused. | Paused subscriptions are converted into active subscriptions when they resume. Resuming a subscription might generate an invoice and corresponding Payment Intent that must be paid before the subscription moves out of the `paused` status. |
| `customer.subscription.paused` | Sent when a subscription is fully paused. Invoicing won’t occur until the subscription resumes. When you receive this event, you can revoke the customer’s access to the product until they add a payment method and the subscription resumes. | Stop providing access to your product in response to this event. The subscription moves to the `paused` status and sends this event after a trial ends without a payment method, if the subscription’s `missing_payment_method` end behavior is set to `pause`. The subscription remains `paused` until explicitly resumed. |
| `customer.subscription.updated` | Sent when a subscription or its items change, including when a trial offer transitions to its post-trial price. | Update your access and billing state based on subscription item changes. |
| `customer.subscription.trial_will_end` | Sent according to the **Trial ending events** setting in the Dashboard, which defaults to 3 days before the trial ends. If the trial is shorter than the configured interval, it triggers immediately. | Use this event to send your own reminder email. Stripe-hosted reminder emails are sent 7 days before the trial ends. For more information, see [Manage compliance requirements for trials and promotions](https://docs.stripe.com/billing/subscriptions/trials/manage-trial-compliance.md). |

### Billing cycle anchor behavior

Adding a trial offer to an existing subscription doesn’t reset the subscription’s [billing cycle anchor](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-trial_settings). When you add a trial offer to a subscription, the trial offer item’s billing cycle is initially anchored at `trial_start`, independently of the subscription’s [billing cycle anchor](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-trial_settings). Adding the trial offer doesn’t change the subscription’s billing cycle anchor. For example, a two-month trial that starts on February 28 ends on April 28, regardless if the subscription’s billing cycle anchor falls on the 29th or 30th of the month.

If you reset the subscription’s [billing cycle anchor](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-billing_cycle_anchor) to `now` while a trial offer is active, Stripe also aligns the trial offer item’s billing periods with the subscription’s new billing cycle anchor. This item’s `trial_start` or `trial_end` remain unchanged. Stripe handles any resulting [prorations](https://docs.stripe.com/billing/subscriptions/prorations.md) according to the subscription update’s `proration_behavior`.

When the trial offer ends and transitions to the regular recurring price, you can configure whether the subscription’s billing cycle anchor resets using `trial_settings.end_behavior.billing_cycle_anchor`:

- `now` (default): Resets the subscription’s `billing_cycle_anchor` to the exact time the trial offer completes. This creates a new billing cycle for the regular price and generates a full-amount invoice with no proration.
- `unchanged`: Maintains the original anchor from when the subscription was first created. The period between the trial end and the next natural anchor date is billed as a prorated amount.

For example, if you offer a 7-day trial for 1 USD and want the first 20 USD monthly charge to cover a full month starting on day 8:

1. Jan 1: Subscription created with a 7-day trial offer.
2. Jan 8: Trial ends. The `billing_cycle_anchor` automatically resets to Jan 8.
3. Invoice: Stripe generates an invoice for the full 20 USD recurring price for the period of Jan 8–Feb 8. No proration is applied.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "trial_settings[end_behavior][billing_cycle_anchor]=now"
```

#### Customer v1

```curl
curl https://api.stripe.com/v1/subscriptions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -H "Stripe-Version: 2026-09-30.endive" \
  -d "customer={{CUSTOMER_ID}}" \
  -d "items[0][current_trial][trial_offer]={{TRIAL_OFFER_ID}}" \
  -d "trial_settings[end_behavior][billing_cycle_anchor]=now"
```

### Missing payment method behavior

When a trial offer ends, you can configure how Stripe acts if the customer doesn’t have a payment method attached using `trial_settings.end_behavior.missing_payment_method`. Stripe applies this behavior at the end of each trial offer. The options are:

- `create_invoice` (default): Creates an invoice. If the invoice can’t be paid, the subscription moves to `past_due`.
- `cancel`: Cancels the subscription.
- `pause`: Pauses the subscription until you resume it.

Trial offers have the same limitations as legacy free trials with no payment method, including the limitation that metered items aren’t supported. For configuration examples and additional details, see [Create free trials without collecting payment method](https://docs.stripe.com/billing/subscriptions/trials/free-trials.md#create-free-trials-without-payment).

> #### Prebilling overrides trial end behavior
> 
> Prebilling overrides `trial_settings.end_behavior.missing_payment_method` when it extends past the end of a trial, even if `missing_payment_method` is set to `pause` or `cancel`. The subscription continues its normal billing cycle after the trial ends. See [Prebilling](https://docs.stripe.com/billing/subscriptions/prebilling.md) for more information.

## See also

- [Products and prices](https://docs.stripe.com/products-prices.md)
- [Prices](https://docs.stripe.com/api.md#prices)
- [Subscriptions](https://docs.stripe.com/api.md#subscriptions)
- [Managing subscription billing periods](https://docs.stripe.com/billing/subscriptions/billing-cycle.md)
