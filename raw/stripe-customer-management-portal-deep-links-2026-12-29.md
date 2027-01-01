<!-- Source URL: https://docs.stripe.com/customer-management/portal-deep-links -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Deep links in the customer portal

Design streamlined customer flows with the customer portal API.

A customer portal [flow](https://docs.stripe.com/api/customer_portal/sessions/object.md#portal_session_object-flow) is a customizable deep link to a specific action in the [customer portal](https://docs.stripe.com/customer-management.md). Use flows to send customers from your app directly to tasks such as updating a payment method or canceling a subscription.

Portal flows let you:

- Keep customers focused on a single action, with navigation to the rest of the portal hidden.
- Choose what happens after completion: show a hosted confirmation page with an optional custom message, redirect to your site, or return to the portal homepage.
- Apply coupons or promotion codes when customers confirm a subscription update.

## Before you begin

If you haven’t already, [set up the customer portal using the Customer Portal API](https://docs.stripe.com/customer-management/integrate-customer-portal.md).

## Choose a flow

A flow’s [type](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-type) specifies the action your customer completes. Choose from the following flow types:

| Flow type | Description | Example |
| --- | --- | --- |
| `payment_method_update` | Let customers add a new payment method. | ![Example of payment method update flow](https://b.stripecdn.com/docs-statics-srv/assets/payment_method_update.52c55608d6e2451520378255bb8a2cf7.png) Payment method update flow |
| `subscription_cancel` | Let customers cancel a specific subscription. | ![Example of subscription cancel flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_cancel.17ecfe9951f2a7c648cd8d3aef6b33a3.png) Subscription cancel flow |
| `subscription_pause` | Let customers pause a specific subscription. | ![Example of subscription pause flow](https://b.stripecdn.com/docs-statics-srv/assets/pause-subscription.f6d48bde28fe01d040a8c4a9e6ca1dc6.png) Subscription pause flow |
| `subscription_update` | Let customers choose a plan or quantity change in the portal. | ![Example of subscription update flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_update.35821bb6e1b7c2dae6f6da55a0052700.png) Subscription plan update flow |
| `subscription_update_confirm` | Let customers confirm a subscription change specified by your app. | ![Example of subscription update confirm flow](https://b.stripecdn.com/docs-statics-srv/assets/subscription_update_confirm.cc6ed9111c89ca00ef6122d69fb1b5c1.png) Subscription update and confirm flow |
| `customer_update` | Let customers update their billing information. | ![Example of customer update flow](https://b.stripecdn.com/docs-statics-srv/assets/customer_update.19f65baac49ba79c7601c4db9e914886.png) Customer update flow |

## Create a flow

To create a flow, specify [flow_data](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data) when you create a portal session. Set its [type](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-type) and provide any additional data required by that type, such as a subscription ID.

Select a flow type to learn how to configure it.

> #### Use the Accounts v2 API to represent customers
> 
> The Accounts v2 API is generally available for Connect and Global Payouts, and in public preview for other Stripe users. If you’re part of the Accounts v2 preview, you need to specify a [preview version](https://docs.stripe.com/api-v2-overview.md#sdk-and-api-versioning) in your code.
> 
> To join the Accounts v2 preview, go to [Account previews and features](https://dashboard.stripe.com/settings/previews) in your Dashboard and enable **Reusable payment methods for Global Payouts**.
> 
> For most use cases, we recommend [modeling your customers as customer-configured Account objects](https://docs.stripe.com/accounts-v2/use-accounts-as-customers.md) instead of using [Customer](https://docs.stripe.com/api/customers.md) objects.

#### Accounts v2

#### Payment method update

The flow sets the new payment method as `customer.invoice_settings.default_payment_method`.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=payment_method_update"
```

#### Subscription cancel

Specify the subscription to cancel in `subscription_cancel[subscription]`.

Configure whether the subscription cancels immediately or at the end of the billing period using your portal configuration’s [features.subscription_cancel.mode](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_cancel-mode) or the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription pause

Specify the subscription to pause in `subscription_pause[subscription]`.

[Enable pausing](https://docs.stripe.com/customer-management/pause-subscriptions.md#enable) in your portal configuration and set the available pause durations using [features.subscription_pause](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_pause). Review which subscriptions [customers can pause](https://docs.stripe.com/customer-management/pause-subscriptions.md#eligibility).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_pause" \
  -d "flow_data[subscription_pause][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update

Specify the subscription to update in `subscription_update[subscription]`.

In your [portal configuration](https://docs.stripe.com/customer-management/integrate-customer-portal.md#configure), set the products and prices customers can choose using [features.subscription_update.products](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_update-products) or the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update" \
  -d "flow_data[subscription_update][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update confirm

Use this flow when you have your own pricing page and want Stripe to display update details, including the upcoming invoice and prorations, and handle payment failures and [3D Secure authentication](https://docs.stripe.com/payments/3d-secure.md).

Specify the subscription to update in `subscription_update_confirm[subscription]` and an array of item changes in `subscription_update_confirm[items]`.

To update an existing item, retrieve the subscription and find the item in [items.data](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-items-data). Include the item’s `id` and a new `price` or `quantity` in the `items` array.

You can specify only one item, and you can’t update subscriptions that have multiple items.

You can also apply a coupon or promotion code to the update, such as a discount for switching plans.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update_confirm" \
  -d "flow_data[subscription_update_confirm][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][id]={{SUBSCRIPTION_ITEM_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][quantity]=1" \
  -d "flow_data[subscription_update_confirm][items][0][price]={{PRICE_ID}}" \
  -d "flow_data[subscription_update_confirm][discounts][0][coupon]={{COUPON_ID}}"
```

#### Customer update

Customers can update billing information such as their billing address and tax ID.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=customer_update"
```

#### Customers v1

#### Payment method update

The flow sets the new payment method as `customer.invoice_settings.default_payment_method`.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=payment_method_update"
```

#### Subscription cancel

Specify the subscription to cancel in `subscription_cancel[subscription]`.

Configure whether the subscription cancels immediately or at the end of the billing period using your portal configuration’s [features.subscription_cancel.mode](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_cancel-mode) or the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_cancel" \
  -d "flow_data[subscription_cancel][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription pause

Specify the subscription to pause in `subscription_pause[subscription]`.

[Enable pausing](https://docs.stripe.com/customer-management/pause-subscriptions.md#enable) in your portal configuration and set the available pause durations using [features.subscription_pause](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_pause). Review which subscriptions [customers can pause](https://docs.stripe.com/customer-management/pause-subscriptions.md#eligibility).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_pause" \
  -d "flow_data[subscription_pause][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update

Specify the subscription to update in `subscription_update[subscription]`.

In your [portal configuration](https://docs.stripe.com/customer-management/integrate-customer-portal.md#configure), set the products and prices customers can choose using [features.subscription_update.products](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_update-products) or the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal).

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update" \
  -d "flow_data[subscription_update][subscription]={{SUBSCRIPTION_ID}}"
```

#### Subscription update confirm

Use this flow when you have your own pricing page and want Stripe to display update details, including the upcoming invoice and prorations, and handle payment failures and [3D Secure authentication](https://docs.stripe.com/payments/3d-secure.md).

Specify the subscription to update in `subscription_update_confirm[subscription]` and an array of item changes in `subscription_update_confirm[items]`.

To update an existing item, retrieve the subscription and find the item in [items.data](https://docs.stripe.com/api/subscriptions/object.md#subscription_object-items-data). Include the item’s `id` and a new `price` or `quantity` in the `items` array.

You can specify only one item, and you can’t update subscriptions that have multiple items.

You can also apply a coupon or promotion code to the update, such as a discount for switching plans.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=subscription_update_confirm" \
  -d "flow_data[subscription_update_confirm][subscription]={{SUBSCRIPTION_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][id]={{SUBSCRIPTION_ITEM_ID}}" \
  -d "flow_data[subscription_update_confirm][items][0][quantity]=1" \
  -d "flow_data[subscription_update_confirm][items][0][price]={{PRICE_ID}}" \
  -d "flow_data[subscription_update_confirm][discounts][0][coupon]={{COUPON_ID}}"
```

#### Customer update

Customers can update billing information such as their billing address and tax ID.

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer={{CUSTOMER_ID}}" \
  --data-urlencode "return_url=https://example.com/account/overview" \
  -d "flow_data[type]=customer_update"
```

Use the `url` returned in the portal session response to redirect customers from your site to the flow.

## Customize completion behavior

By default, customers see a localized confirmation page after they successfully complete a flow. You can customize the confirmation message or redirect customers to your own URL or the customer portal homepage.

To customize this behavior, set [after_completion](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-flow_data-after_completion) on `flow_data`.

The two return URLs serve different purposes:

- `return_url` provides a link customers can use to return to your site without completing the flow.
- `flow_data[after_completion][redirect][return_url]` specifies where Stripe redirects customers after they successfully complete the flow.

Create a subscription cancellation flow that redirects customers to your site after they cancel.

#### Accounts v2

```curl
curl https://api.stripe.com/v1/billing_portal/sessions \
  -u "<<YOUR_SECRET_KEY>>:" \
  -d "customer_account={{CUSTOMER_ACCOUNT_ID}}" \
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

## See also

- [Configure the customer portal](https://docs.stripe.com/customer-management/configure-portal.md)
- [Customize the cancellation page](https://docs.stripe.com/customer-management/cancellation-page.md)
- [Let customers pause subscriptions](https://docs.stripe.com/customer-management/pause-subscriptions.md)
