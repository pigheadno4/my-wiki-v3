<!-- Source URL: https://docs.stripe.com/customer-management/portal-deep-links -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Deep links in the customer portal

Design streamlined customer flows with the customer portal API.

With the [customer portal](https://docs.stripe.com/customer-management.md), you can provide subscription and payment method management to your customers without building it yourself. If you want to streamline customer actions and further customize workflows between your own app and Stripe, you can create a customer portal [flow](https://docs.stripe.com/api/customer_portal/sessions/object.md#portal_session_object-flow).

## Customer portal flows 

A *flow* is a customizable deep link into the customer portal. Portal flows allow you to:

1. Deep link directly to the page with the specified action for your customer to complete. Navigational components to access the rest of the customer portal are hidden so the customer can focus on the single action.
2. Customize the redirect behavior after the customer completes the action—redirect them immediately to your own URL, to a hosted confirmation page, or back to the portal homepage.
3. Personalize the flow with unique options like prefilled promotion codes or custom messages.

### Flow types

A flow’s [type](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-type) defines what single flow or action your customer will complete. Below are the currently available flow types:

| Flow type | Description | Example |
| --- | --- | --- |
| `payment_method_update` | Use `payment_method_update` to let your customer add a new payment method. The payment method is set as the `customer.invoice_settings.default_payment_method`. | ![Example of payment method update flow](https://b.stripecdn.com/docs-statics-srv/assets/payment_method_update.6f92b4642ce28020952f263360c83014.png)

Payment method update flow |
| `subscription_cancel` | Use `subscription_cancel` to let your customer cancel a specific subscription.

You can customize whether the subscription cancels immediately or at the end of the period by updating your portal configuration’s [features.subscription_cancel.mode](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_cancel-mode) or using the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal). | ![Example of subscription cancel flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_cancel.6943958d0358b97241a1f4d2703d3bfb.png)

Subscription cancel flow |
| `subscription_pause` | Use `subscription_pause` to let your customer pause a specific subscription. The customer chooses from the pause durations in your portal configuration’s [features.subscription_pause](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_pause).

Only available in the redesigned customer portal. Learn which subscriptions [customers can pause](https://docs.stripe.com/customer-management/pause-subscriptions.md#eligibility). | ![Example of subscription pause flow](https://b.stripecdn.com/docs-statics-srv/assets/pause-subscription.c77b1ebb435f876895614152f1628dce.png)

Subscription pause flow |
| `subscription_update` | Use `subscription_update` to let your customer select different update options such as upgrading or downgrading to another plan or updating the current plan quantity.

You can customize the available plans by updating your portal configuration’s [features.subscription_update.products](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_update-products) or using the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal). | ![Example of subscription update flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_update.8426206cdf98ba10d04680b782644b67.png)

Subscription plan update flow |
| `subscription_update_confirm` | Use `subscription_update_confirm` to let your customer confirm a specific update to their subscription.

You can use this option when you have your own pricing page but want to offload the work of displaying update details such as upcoming invoice and prorations, handling payment failures, or handling [3D Secure authentication](https://docs.stripe.com/payments/3d-secure.md).

You can also specify a coupon or promotion code to apply on the subscription update. You could use this for promotional campaigns when you offer a discount for switching to another plan. | ![Example of subscription update confirm flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_update_confirm.5a06b658cc8a15971fdfae54fc7708da.png)

Subscription update and confirm flow |
| `customer_update` | Use `customer_update` to let your customer update their billing information, such as their billing address and tax ID. | ![Example of customer update flow](https://b.stripecdn.com/docs-statics-srv/assets/customer_update.8054b16520ab6e1052b23c6c2d4d8508.png)

Customer update flow |

## Create a flow

Customer portal flows are an extension to the [Customer Portal API](https://docs.stripe.com/api/customer_portal/sessions/create.md). Follow the general guide to [integrate the customer portal with the API](https://docs.stripe.com/customer-management/integrate-customer-portal.md) before using this guide.

To create a flow, specify [flow_data](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data) when you create a portal session.

Set the [type](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-type) of flow you want your customer to complete. Depending on the flow `type`, you might need to pass in additional data such as a subscription ID.

Below are examples on how to set up each flow type.

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect users, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

#### Accounts v2

#### Payment method update

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=payment_method_update"
```

#### Subscription cancel

Pass in the `subscription` to cancel in `subscription_cancel[subscription]`.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription pause

Pass in the `subscription` to pause in `subscription_pause[subscription]`. [Enable pausing](https://docs.stripe.com/customer-management/pause-subscriptions.md#enable) in your portal configuration to set the pause durations shown on the page.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_pause" \
  -d "flow_data[subscription_pause][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update

Pass in the `subscription` to update in `subscription_update[subscription]`. [Set up your portal configuration](https://docs.stripe.com/customer-management/integrate-customer-portal.md#configure) to configure what products and prices are shown on the page as possible update options.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update" \
  -d "flow_data[subscription_update][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update confirm

Pass in the `subscription` to update in `subscription_update_confirm[subscription]`. You must also specify what to update on the subscription’s items by passing in an array of `items` to `subscription_update_confirm[items]`.

First, retrieve the current subscription’s `items` by fetching the `subscription` object and checking [items.data](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-items-data). Then, get the `id` of the subscription item to update and pass it into the `subscription_update_confirm[items]` array. You can then specify a new `price` or `quantity` on the item for your customer to confirm.

Currently, only one item can be specified and subscriptions with multiple items can’t be updated.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update_confirm" \
  -d "flow_data[subscription_update_confirm][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][id]={{SUBSCRIPTIONITEM_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][quantity]=1" \
  -d "flow_data[subscription_update_confirm][items][0][price]={{PRICE_ID}}" \
  -d "flow_data[subscription_update_confirm][discounts][0][coupon]={{COUPON_ID}}"
```

#### Customer update

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=customer_update"
```

#### Customers v1

#### Payment method update

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=payment_method_update"
```

#### Subscription cancel

Pass in the `subscription` to cancel in `subscription_cancel[subscription]`.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription pause

Pass in the `subscription` to pause in `subscription_pause[subscription]`. [Enable pausing](https://docs.stripe.com/customer-management/pause-subscriptions.md#enable) in your portal configuration to set the pause durations shown on the page.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_pause" \
  -d "flow_data[subscription_pause][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update

Pass in the `subscription` to update in `subscription_update[subscription]`. [Set up your portal configuration](https://docs.stripe.com/customer-management/integrate-customer-portal.md#configure) to configure what products and prices are shown on the page as possible update options.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update" \
  -d "flow_data[subscription_update][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update confirm

Pass in the `subscription` to update in `subscription_update_confirm[subscription]`. You must also specify what to update on the subscription’s items by passing in an array of `items` to `subscription_update_confirm[items]`.

First, retrieve the current subscription’s `items` by fetching the `subscription` object and checking [items.data](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-items-data). Then, get the `id` of the subscription item to update and pass it into the `subscription_update_confirm[items]` array. You can then specify a new `price` or `quantity` on the item for your customer to confirm.

Currently, only one item can be specified and subscriptions with multiple items can’t be updated.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update_confirm" \
  -d "flow_data[subscription_update_confirm][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][id]={{SUBSCRIPTIONITEM_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][quantity]=1" \
  -d "flow_data[subscription_update_confirm][items][0][price]={{PRICE_ID}}" \
  -d "flow_data[subscription_update_confirm][discounts][0][coupon]={{COUPON_ID}}"
```

#### Customer update

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=customer_update"
```

The portal session `url` for the response now deep links into the flow you created. Use that URL to redirect customers to the portal flow from your site.

## Customize after completion behavior

After your customer successfully completes the flow, they see a localized confirmation page that shows the details of their completed update. You can customize the confirmation message on this page, redirect to a URL of your choice, or redirect them back to the customer portal homepage where their full account details are visible.

To customize this behavior, set [after_completion](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-after_completion) on `flow_data`.

The following example lets your customer cancel their subscription, and redirects them back to your site afterward.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMERACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[after_completion][type]=redirect" \
  --data-urlencode "flow_data[after_completion][redirect][return_url]=https://example.com/account/subscription_canceled"
```

#### Customers v1

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[after_completion][type]=redirect" \
  --data-urlencode "flow_data[after_completion][redirect][return_url]=https://example.com/account/subscription_canceled"
```

The top level `return_url` is a link back to your website that the customer can click at any time (if they decide not to cancel, for example). The `flow_data[after_completion][redirect][return_url]` is a link back to your website after a customer successfully cancels their subscription.
