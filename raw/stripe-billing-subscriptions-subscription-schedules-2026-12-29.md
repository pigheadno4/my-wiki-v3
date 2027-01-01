<!-- Source URL: https://docs.stripe.com/billing/subscriptions/subscription-schedules -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Subscription schedules

Learn about subscription schedules and how to use them.

Use [subscription schedules](https://docs.stripe.com/api/subscription_schedules.md) to automate changes to subscriptions over time. You can [create](https://docs.stripe.com/api/subscription_schedules/create.md) subscriptions directly through a schedule or you can add a schedule to an existing subscription. Use the [phases](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases) attribute to define the changes you want to make to the subscription. After a schedule completes all of its phases, it completes based on its [end_behavior](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-end_behavior).

Some changes you might want to schedule include:

- Starting a subscription on a future date
- Backdating a subscription to a past date
- Upgrading or downgrading a subscription

Subscription schedules are available in both the Stripe Billing Dashboard and the API.

For examples of how you can use subscription schedules, see [Use cases](https://docs.stripe.com/billing/subscriptions/subscription-schedules/use-cases.md).

## Phases 

When creating a subscription schedule, use the [phases](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases) attribute to define when changes occur and what properties of the subscription to change. For example, you might offer a coupon for 50% off for the first three months of a subscription. In this scenario, you’d create a subscription schedule where the first phase is three months long and contains the 50% off coupon. In the second phase, the subscription reverts to the normal cost and the coupon is removed. Phases must be sequential, meaning only one phase can be active at a given time. You can have up to 10 phases. 

### Set the length of a phase 

You can set the length of a phase using the API or the Dashboard.

#### API

Phases have a [duration](https://docs.stripe.com/api/subscription_schedules/update.md#update_subscription_schedule-phases-duration) attribute that you use to specify how long a phase should last. The `duration` parameter accepts the following values: `week`, `month` or `year`.

The `end_date` of one phase has to be the `start_date` for the next phase. Using `duration` automatically sets the `start_date` and `end_date` properly. You can set these values manually, but Stripe recommends using `duration` instead. Because manually setting the start and end dates is prone to errors, only use it for advanced use cases.

#### Dashboard

To set the length of a phase:

1. In the Dashboard, open the [subscription editor](https://dashboard.stripe.com/subscriptions?create=subscription).
2. Add a new customer, or find an existing one.
3. Add a new product, or find an existing one.
4. Click **+ Add phase**.
5. Select the phase duration. You can also select **Forever** to keep the subscription active indefinitely.

### Transition to the next phase 

Phase transitions happen automatically after the `end_date` on a phase is reached. When a phase starts, Stripe updates the subscription based on the attributes of the next phase. You can optionally enable [prorations](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-proration_behavior) to credit the user for unused items or time on the plan.

#### Proration behavior 

There are two different proration behavior settings that control how Stripe handles billing adjustments during subscription schedule changes:

1. **Schedule update proration behavior**: The top-level [proration_behavior](https://docs.stripe.com/api/subscription_schedules/update.md#update_subscription_schedule-proration_behavior) parameter controls how to handle prorations when updating a subscription schedule in a way that affects the current phase’s billing configuration (such as changing prices or quantities).

2. **Phase transition proration behavior**: Each phase has its own [proration_behavior](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-proration_behavior) attribute that controls how Stripe handles prorations when transitioning to that phase.

##### Schedule update proration behavior

When you update a subscription schedule and change the billing configuration of the `current_phase`, you can control how prorations are handled using the top-level `proration_behavior` parameter.

This parameter works similarly to the one in the [Update a subscription API](https://docs.stripe.com/api/subscriptions/update.md#update_subscription-proration_behavior), and accepts the following values:

- (default) `create_prorations`: Generate proration adjustments for billing changes.
- `none`: No prorations are created for the update.
- `always_invoice`: Generate prorations and immediately finalize an invoice.

Changes to non-billing fields (like metadata) won’t generate prorations regardless of this setting.

##### Phase transition proration behavior

Each phase can define its own `proration_behavior` to control what happens when the subscription enters that phase. This setting applies specifically to prorations generated during phase transitions and is saved as a field on the phase.

For example, if `phases[1]` increases the quantity from 1 to 3 when it starts, the `proration_behavior` on `phases[1]` determines how those prorations are handled when transitioning from `phases[0]` to `phases[1]`:

- (default) `create_prorations`: Generate pending invoice items for billing changes.
- `none`: No prorations are created when entering this phase.
- `always_invoice`: Generate prorations and immediately create an invoice when entering this phase.

If you need to change how a future phase transition handles prorations, update the `proration_behavior` setting on the future phase before it becomes active.

### Use trials 

You can add a trial period to the first phase of a subscription using the API or the Dashboard.

#### API

You can add trial periods by setting [trial end](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-trial_end) on a phase. If you want the entire phase to be a trial, set the value of `trial_end` to the same time as the `end_date` of the phase. You can also set `trial_end` to a time before the `end_date` if you want to make only part of the phase a trial. When scheduling updates, you must specify the new `trial_end` on each phase.

#### Dashboard

To add a trial period to the first phase of a new subscription:

1. In the Dashboard, open the [Subscription editor](https://dashboard.stripe.com/subscriptions?create=subscription).
2. Add a new customer, or find an existing one.
3. Add a new product, or find an existing one.
4. Under **Free trial days**, set the length of the free trial period.
   - If you want the entire phase to be a trial, set the length of the trial to be the same as the length of the phase.
   - If you want only part of the phase to be a trial, set the length of the trial to be shorter than the length of the phase.
5. Click **Create subscription**.

To add a trial period to the first phase of an existing subscription:

1. In the Dashboard, go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page, select an existing subscription, and click **Actions** > **Update subscription**.
2. In the subscription, click **Edit** for the first phase.
3. Under **Free trial days**, set the length of the free trial period.
   - If you want the entire phase to be a trial, set the length of the trial to be the same as the length of the phase.
   - If you want only part of the phase to be a trial, set the length of the trial to be shorter than the length of the phase.
4. Click **Update subscription**.

### Complete a schedule 

Subscription schedules end after the last phase is complete. At this point, the subscription is left in place and is no longer associated with the schedule. If you want to cancel a subscription after the last phase of a schedule completes, you can set [end_behavior](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-end_behavior) to `cancel`. The subscription’s [cancel_on_date](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-cancel_at) isn’t set until the subscription transitions into the final phase.

### Phase attribute inheritance 

When a phase becomes active, all attributes set on the phase are also set on the subscription. After the phase ends, attributes remain the same unless the next phase modifies them, or if the schedule has no default setting. You can set some attributes on both schedules and phases. This includes:

| Schedule attribute | Phase attribute |
| --- | --- |
| [default_settings.automatic_tax](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-default_settings-automatic_tax) | [phases.automatic_tax](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-automatic_tax) |
| [default_settings.billing_thresholds](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-default_settings-billing_thresholds) | [phases.billing_thresholds](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-billing_thresholds) |
| [default_settings.collection_method](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-default_settings-collection_method) | [phases.collection_method](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-collection_method) |
| [default_settings.default_payment_method](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-default_settings-default_payment_method) | [phases.default_payment_method](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-default_payment_method) |
| [default_settings.invoice_settings](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-default_settings-invoice_settings) | [phases.invoice_settings](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-invoice_settings) |

If one of these attributes is defined on the schedule, it becomes the default for all phases. When the same property is defined on both the schedule and the phase, the phase attribute overrides the schedule attribute. This behavior is explained more below:

| Schedule attribute present | Phase attribute present | Outcome |
| --- | --- | --- |
| No | No | Defaults to the customer or account settings |
| Yes | No | Schedule attribute set |
| Yes | Yes | Phase attribute set |
| No | Yes | Phase attribute set |

### Configure taxes for each phase 

A phase’s [automatic_tax](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-automatic_tax) setting overrides the schedule’s [default_settings.automatic_tax](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-default_settings-automatic_tax). If you omit `automatic_tax` on a phase, it inherits the schedule’s default setting.

To use manual [default_tax_rates](https://docs.stripe.com/api/subscription_schedules/create.md#create_subscription_schedule-phases-default_tax_rates) for a phase, set that phase’s `automatic_tax.enabled` to `false`. This prevents the phase from inheriting enabled automatic tax if the schedule’s default changes later. You can’t configure manual tax rates and enable automatic tax for the same phase, whether or not you’ve enabled automatic tax on the phase or when inherited from the schedule. To use automatic tax, remove the phase’s manual tax rates when enabling it.

If you enable automatic tax directly on a subscription with an attached schedule, Stripe updates the current phase and the schedule’s default automatic tax setting. Future phases retain their configuration, but phases without an explicit `automatic_tax` setting inherit the updated default. For example, if a future phase retains `default_tax_rates` and inherits enabled automatic tax, automatic tax takes precedence and Stripe doesn’t use those manual rates to calculate tax. The retained rates aren’t a fallback if automatic tax calculation fails.

### Use phase metadata 

You can use subscription schedule phases to set metadata on the underlying subscription. This allows you to control the metadata on a subscription with scheduled updates.

#### API

To use phase metadata with the API, set [metadata](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-metadata) on the phases of a subscription schedule. When the underlying subscription enters a phase:

- Metadata from the phase with non-empty values are *added* to the metadata on the subscription if the keys *aren’t* already present in the latter.
- Metadata from the phase with non-empty values are used to *update* the metadata on the subscription if the keys *are* already present in the latter.
- Metadata from the phase with *empty values* are used to *unset* the corresponding keys in the metadata on the subscription.

To unset all keys in the subscription’s metadata, update the subscription directly or unset every key individually from the phase’s metadata. Updating the underlying subscription’s metadata directly doesn’t affect the current phase’s metadata.

The following example illustrates a subscription schedule with two phases, where each phase has its own metadata:

```json
{
  ...
  "object": "subscription_schedule",
  "phases": [
    { // Phase 1
      ...
      "metadata": {
        "channel": "self-serve",
        "region": "apac",
        "upsell-products": "alpha"
      }
    },
    { // Phase 2
      ...
      "metadata": {
        "channel": "sales",
        "churn-risk": "high",
        "upsell-products": ""
      }
    }
  ]
}
```

When this schedule creates a new subscription and the subscription enters `Phase 1`, the three keys in `Phase 1` metadata are added to the subscription’s metadata. Hence, the subscription in `Phase 1` has the following metadata:

```json
{
  ...
  "object": "subscription",
  "metadata": {
    "channel": "self-serve",
    "region": "apac",
    "upsell-products": "alpha"
  }
}
```

When the subscription enters `Phase 2`, the subscription’s metadata is updated:

- The value of `channel` is updated because a value is specified on the phase’s metadata and the subscription already has metadata with that key.
- The value of `region` is unchanged because it’s not specified on the phase.
- `churn-risk` is added because this is a new key.
- `upsell-products` is unset because an empty value is specified on the phase.

Hence, the subscription in `Phase 2` has the following metadata:

```json
{
  ...
  "object": "subscription",
  "metadata": {
    "channel": "sales",
    "region": "apac",
    "churn-risk": "high"
  }
}
```

#### Dashboard

You can add, edit, and remove metadata entries in each phase of a subscription schedule using the [Billing Dashboard subscription editor](https://dashboard.stripe.com/subscriptions?create=subscription). When a new phase activates, the metadata of the subscription object updates to match that phase’s metadata.

1. In the Dashboard, open the [subscription editor](https://dashboard.stripe.com/subscriptions?create=subscription).
2. Add a new customer, or find an existing one.
3. Add a new product, or find an existing one.
4. In a new or existing phase, click **+ Add metadata**.
5. Enter a **Key** and a **Value**, then click **Save**.

Learn how to [copy subscription metadata onto subscription invoices](https://docs.stripe.com/billing/invoices/subscription.md#subscription-metadata).

## Create subscription schedules 

This example demonstrates how to create a subscription schedule using a customer. Creating a schedule this way automatically creates the subscription as well.

> Unlike when you create a subscription directly, the first invoice of a subscription schedule with `collection_method` set to `charge_automatically` behaves like a recurring invoice and *isn’t* immediately finalized at the time the schedule’s subscription is created. The invoice begins in a `draft` status and is finalized by Stripe [approximately 1 hour after creation](https://docs.stripe.com/billing/subscriptions/webhooks.md#understand).
> 
> For example, when you create a subscription schedule with the collection method set to charge automatically and with `start_date=now`, this also creates a subscription and an invoice in the `draft` status. You have 1 hour to [edit the invoice](https://docs.stripe.com/api/invoices/update.md). Later, the invoice auto-advances to `open` or `paid` status, depending on the outcome of the asynchronous payment attempt at finalization time.

#### API

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/subscription_schedules \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  -d start_date=now \
  -d end_behavior=release \
  -d "phases[0][items][0][price]=price_1GqNdGAJVYItwOKqEHb" \
  -d "phases[0][items][0][quantity]=1" \
  -d "phases[0][duration][interval]=month" \
  -d "phases[0][duration][interval_count]=12"
```

#### Customers v1

```curl
curl https://api.stripe.com/v1/subscription_schedules \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  -d start_date=now \
  -d end_behavior=release \
  -d "phases[0][items][0][price]=price_1GqNdGAJVYItwOKqEHb" \
  -d "phases[0][items][0][quantity]=1" \
  -d "phases[0][duration][interval]=month" \
  -d "phases[0][duration][interval_count]=12"
```

This schedule:

- Starts as soon as it’s created.
- Sets the subscription to one instance of the product at `price_1GqNdGAJVYItwOKqEHb`.
- Lasts for 12 months and then releases the subscription from the schedule.

You can also create subscription schedules by passing a subscription ID:

```curl
curl https://api.stripe.com/v1/subscription_schedules \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "from_subscription={{SUBSCRIPTION_ID}}"
```

Creating a schedule this way uses attributes on the subscription to set attributes on the schedule.

Similar to other Stripe APIs, you can retrieve and update [subscription schedules](https://docs.stripe.com/api/subscription_schedules.md). You can also cancel and release them. Canceling a subscription schedule cancels the subscription as well. If you only want to remove a schedule from a subscription, use the [release](https://docs.stripe.com/api/subscription_schedules/release.md) call.

#### Dashboard

To create multi-phase subscription schedules:

1. In the Dashboard, open the [subscription editor](https://dashboard.stripe.com/subscriptions?create=subscription).
2. Add a new customer, or find an existing one.
3. Add a new product, or find an existing one.
4. Set a duration for the first phase of the subscription schedule.
5. Click **+ Add phase**.
6. Select the phase duration. You can also select **Forever** to keep the subscription active indefinitely.
7. Make the required changes to your new phase. You can change the quantity, change the price, add or remove coupons, reset the billing period date, change proration behavior, or update metadata. If you change the metadata in a phase, it updates the subscription’s metadata when that phase activates.
8. Save the new phase.
9. Add any additional phases as needed.
10. Click **Schedule subscription**.

## Update subscription schedules 

You can only update the current and future phases on subscription schedules.

An upgrade or downgrade is a subscription update that changes a subscription’s tier by replacing its price. Other schedule updates can change quantities, discounts, or phase dates without changing tiers. For price replacement and subscription update API details, see [Change the price of existing subscriptions](https://docs.stripe.com/billing/subscriptions/change-price.md).

#### API

You need to pass in all current and future phases when you update a subscription schedule. You also need to pass in any previously set parameters that you want to keep. Any parameters that were previously set are unset for the existing phase unless you pass those in the update request. You still receive information in the response about past phases.

You can include up to 10 current or future phases. Updating the active phase updates the underlying subscription as well. For example, this call updates the `quantity` to two:

```curl
curl https://api.stripe.com/v1/subscription_schedules/{{SUBSCRIPTION_SCHEDULE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "phases[0][items][0][price]={{PRICE_ID}}" \
  -d "phases[0][items][0][quantity]=2" \
  -d "phases[0][start_date]=1577865600" \
  -d "phases[0][end_date]=1580544000"
```

You can also end the current phase immediately and start a new phase. This moves the active phase to the past and immediately applies the new phase to the subscription. The example below ends the current phase and starts a new phase:

```curl
curl https://api.stripe.com/v1/subscription_schedules/{{SUBSCRIPTION_SCHEDULE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "phases[0][items][0][price]={{PRICE_ID}}" \
  -d "phases[0][items][0][quantity]=1" \
  -d "phases[0][start_date]=1577865600" \
  -d "phases[0][end_date]=now" \
  -d "phases[1][items][0][price]={{PRICE_ID}}" \
  -d "phases[1][items][0][quantity]=2" \
  -d "phases[1][start_date]=now" \
  -d "phases[1][end_date]=1580544000"
```

To add additional phases to a subscription schedule, pass in the current phase, and then define your new phases:

```curl
curl https://api.stripe.com/v1/subscription_schedules/{{SUBSCRIPTION_SCHEDULE_ID}} \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "phases[0][items][0][price]={{PRICE_ID}}" \
  -d "phases[0][items][0][quantity]=1" \
  -d "phases[0][start_date]=1577865600" \
  -d "phases[0][end_date]=1580544000" \
  -d "phases[1][items][0][price]={{PRICE_ID}}" \
  -d "phases[1][items][0][quantity]=2" \
  -d "phases[1][duration][interval]=month" \
  -d "phases[1][duration][interval_count]=1"
```

#### Dashboard

To update existing subscriptions to have future subscription schedule phases:

1. In the Dashboard, go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page, select an existing subscription, and click **Actions** > **Update subscription**.

2. Set a duration for the current phase of the subscription schedule by selecting an end date. To schedule an upgrade or downgrade, keep the current phase’s existing price in place until that date.

3. Click **+Add phase**.

4. Select your next phase duration. You can also select **Forever** to keep the subscription active indefinitely.

5. Make the required changes to your new phase. You can change the quantity, change the price, add or remove coupons, reset the billing period date, change proration behavior, or update metadata. If you change the metadata in a phase, it updates the subscription’s metadata when that phase activates.

   For an upgrade or downgrade, replace the old tier’s price with the desired tier’s price in this future phase. Keep any unrelated subscription items and set the appropriate quantities. Don’t leave both tier prices in the phase unless you intend to bill for both.

6. Save the new phase.

7. Add any additional phases as needed.

8. Click **Schedule subscription**.

## Preview an invoice

You can preview the next invoice for a subscription schedule using the API or the Dashboard.

#### API

Use the [schedule](https://docs.stripe.com/api/invoices/create_preview.md#create_invoice-schedule) parameter in the [create preview](https://docs.stripe.com/api/invoices/create_preview.md) to preview the next invoice for a subscription schedule.

```curl
curl https://api.stripe.com/v1/invoices/create_preview \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "schedule={{SUBSCRIPTION_SCHEDULE_ID}}"
```

### Preview schedule creation and updates 

Use the parameters in [schedule_details](https://docs.stripe.com/api/invoices/create_preview.md#create_invoice-schedule_details) to preview creating or updating a subscription schedule. Pass an existing [schedule](https://docs.stripe.com/api/invoices/create_preview.md#create_invoice-schedule) to tell Stripe whether it’s a creation or an update.

Pass all of the current and future [phases](https://docs.stripe.com/api/invoices/create_preview.md#create_invoice-schedule_details-phases) you’re previewing.

For example, the following code previews the first invoice for a subscription schedule with `1` phase that lasts for `12` months.

```curl
curl https://api.stripe.com/v1/invoices/create_preview \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_details[address][line1]=920 5th Ave" \
  -d "customer_details[address][city]=Seattle" \
  -d "customer_details[address][state]=WA" \
  -d "customer_details[address][postal_code]=98104" \
  -d "customer_details[address][country]=US" \
  -d "schedule_details[phases][0][start_date]=now" \
  -d "schedule_details[phases][0][items][0][price]={{PRICE_ID}}" \
  -d "schedule_details[phases][0][items][0][quantity]=1" \
  -d "schedule_details[phases][0][duration][interval]=month" \
  -d "schedule_details[phases][0][duration][interval_count]=12"
```

#### Dashboard

After the subscription schedule starts, you can preview its next invoice on the subscription page:

1. In the Dashboard, go to the [Subscriptions](https://dashboard.stripe.com/subscriptions) page and select the subscription associated with the schedule.
2. Review the **Upcoming invoice** section.

## Additional considerations 

Subscription schedules generally follow the same restrictions as subscriptions, but also introduce some of their own restrictions. Additionally, the interaction between subscription schedules and subscriptions can produce unexpected behavior. Review the following sections to understand limitations, product behavior, and general best practices when using subscription schedules.

### Limitations 

- You can only define up to 10 current or future phases at a time on a subscription schedule. Past phases don’t count against this limit.
- Subscription schedule phases also follow [the same restrictions as subscriptions](https://docs.stripe.com/billing/subscriptions/quantities.md#billing-periods-with-multiple-prices) when creating subscription schedule phases with multiple items.

### Dashboard limitations 

You can create and update subscription schedules without code in the [Dashboard](https://dashboard.stripe.com/test/subscriptions).

In the Dashboard, you can set the following settings globally across all phases, but not on an individual phase:

- Billing thresholds
- Payment methods
- Invoice settings
- Subscription description
- Trial days (only works with the first phase)

The following parameters aren’t supported in the Dashboard:

- Subscription schedule-level metadata ([metadata](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-metadata)): Key-value pairs that you can attach to the Subscription Schedule object.
- Phase item metadata ([phases.items.metadata](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-items-metadata)): Key-value pairs that you can attach to a configuration item.
- Currency ([phases.currency](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-currency)): The currency used for a phase.
- All Connect parameters: The Dashboard doesn’t support Connect-only parameters such as [phases.on_behalf_of](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-on_behalf_of) or [phases.application_fee_percent](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-phases-application_fee_percent).

### Subscription updates when a schedule is attached 

Use [subscription schedules](https://docs.stripe.com/api/subscription_schedules.md) to modify subscriptions automatically when time passes and the schedule’s next phase is entered. Some changes that you make directly to the subscription propagate to the subscription schedule’s phases, but some don’t. This means that any modifications you make directly to the subscription might be overwritten by the subscription schedule when the next phase is entered.

When scheduling changes to a subscription, follow these best practices:

- If a subscription has a subscription schedule attached, use the [Subscription Schedule](https://docs.stripe.com/api/subscription_schedules.md) API to modify the subscription, instead of the [Subscriptions](https://docs.stripe.com/api/subscriptions.md#subscriptions) API.
- Store the subscription schedule IDs alongside the subscription ID for future API updates. The subscription schedule ID returns when you [use the API to create it](https://docs.stripe.com/api/subscription_schedules/create.md). It also returns through the [subscription_schedule.created](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.created) webhook when Stripe creates the schedule automatically, such as when a customer scheduled a downgrade in the [Customer Portal](https://docs.stripe.com/customer-management/configure-portal.md#configure-subscription-management).
- Discard the subscription schedule IDs when a subscription schedule is released. You can make changes to the subscriptions directly or create a new subscription schedule. The subscription schedule ID is returned when [released with the API](https://docs.stripe.com/api/subscription_schedules/release.md) or through the [subscription_schedule.released](https://docs.stripe.com/api/events/types.md#event_types-subscription_schedule.released) webhook event when the subscription schedule releases.
- Use the Dashboard to modify subscriptions, if possible, which automatically updates any attached subscription schedule.

Specifically, when you change any of the following subscription attributes directly on a subscription, this action might automatically create a new subscription schedule phase:

- `discounts`
- `tax_rates`
- `items`
- `trial_end`, `trial_settings`, `trial_start`
- `application_fee_percent`
- `add_invoice_items`
- `automatic_tax`

For example, consider a subscription with two items. The subscription has a subscription schedule attached with a single phase, mirroring the current status of the subscription. If you [use the API to delete](https://docs.stripe.com/api/subscription_items/delete.md) one of the items, this automatically splits the attached subscription schedule’s phase into two phases:

1. The phase that just ended and had two subscription items
2. The new phase that has just one item on the subscription

When subscription schedule phases automatically split, the following properties are copied from the current phase to the new phase:

- `proration_behavior`
- `billing_cycle_anchor`
- `cancel_at_period_end`
- `description`
- `metadata`
- `pause_collection`

Additionally, Stripe might copy the following top-level subscription attributes to the subscription schedule or its [default_settings](https://docs.stripe.com/api/subscription_schedules/object.md#subscription_schedule_object-default_settings):

| Subscription attribute | Copied to new subscription schedule phase | Copied to subscription schedule `default_settings` |
| --- | --- | --- |
| `coupon` | ✓ Supported | - Unsupported |
| `trial_end` | ✓ Supported | - Unsupported |
| `tax_rates` | ✓ Supported | - Unsupported |
| `application_fee_percent` | ✓ Supported | ✓ Supported |
| `discounts` | ✓ Supported | - Unsupported |
| `collection_method` | ✓ Supported | ✓ Supported |
| `invoice_settings` | ✓ Supported | ✓ Supported |
| `default_payment_method` | ✓ Supported | ✓ Supported |
| `default_source` | ✓ Supported | ✓ Supported |
| `transfer_data` | ✓ Supported | ✓ Supported |
| `on_behalf_of` | ✓ Supported | ✓ Supported |
| `currency` | ✓ Supported | - Unsupported |
| `add_invoice_items` | ✓ Supported | - Unsupported |
| `automatic_tax` | ✓ Supported | ✓ Supported |
| `items.prices` | ✓ Supported | - Unsupported |
| `billing_thresholds` | ✓ Supported | ✓ Supported |

Updates to subscription `metadata` aren’t propagated to an attached subscription schedule.
