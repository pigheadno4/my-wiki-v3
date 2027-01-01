<!-- Source URL: https://docs.stripe.com/customer-management/configure-portal -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Configure the customer portal

Configure settings for the self-serve customer portal in the Dashboard.

After setting up your customer portal, configure its settings [in your Dashboard](https://dashboard.stripe.com/test/settings/billing/portal). If you haven’t set up your customer portal, see the [customer portal guide](https://docs.stripe.com/customer-management.md).

## Configure subscription management

Configure how to manage subscriptions in your customer portal integration.

| Option | Description | Default |
| --- | --- | --- |
| **Switch plan** | Let your customer switch their subscription. This option is best when you have a good-better-best pricing model. | Off |
| **Update quantities** | Let your customer increase or decrease the quantity of a subscription. This functionality is best when you have a seat-based pricing model. | Off |
| **Prorate subscription updates** | If customers can change their plan or quantity, optionally credit back customers for time remaining in the billing period. You can apply a [proration](https://docs.stripe.com/billing/subscriptions/prorations.md) immediately or at the end of the billing period. | Off |
| **Manage downgrades** | If customers can change their plan or quantity, optionally schedule the change to occur at the end of the billing period. If enabled, the customer portal automatically creates and attaches a subscription schedule to the subscription. You can only downgrade at the end of a billing period between prices that have the same product. When using this feature, be sure to follow [best practices](https://docs.stripe.com/billing/subscriptions/subscription-schedules.md#subscription-schedule-sub-updates) to prevent unexpected subscription overwrites. | Update immediately |
| **Pause subscription** | Let your customer pause their subscription for a duration you choose, from up to five preset options. The pause starts at the end of the current billing period. Only available in the redesigned customer portal. [Learn how to let customers pause subscriptions](https://docs.stripe.com/customer-management/pause-subscriptions.md). | Off |
| **Use promotion codes** | If customers can change their plan or quantity, optionally allow customers to apply [promotion codes](https://docs.stripe.com/billing/subscriptions/coupons.md) when updating subscriptions. | Off |

## Cancellation management

Configure your portal to allow cancellations, collect cancellation reasons, and offer retention coupons.

| Option | Description | Default |
| --- | --- | --- |
| **Cancel subscription** | Let your customer cancel their subscription. After canceling, customers can still renew subscriptions until the billing period ends. | On |
| **Cancellation reason** | Enable the **Cancel subscription** option to capture a cancellation reason when your customer cancels their subscription on the customer portal. | On |
| **Retention coupons** | Offer coupons to customers before they cancel their subscriptions. You can use coupons as part of your churn reduction strategy. | Off |

## Customer billing configurations

Dictate what information your customers can manage.

| Option | Description | Default |
| --- | --- | --- |
| **Billing information** | Capture critical customer, shipping, and tax information from your customer for payment methods and to display on an invoice.

| Name                 | Description                                                                                                     | Default status |
| -------------------- | --------------------------------------------------------------------------------------------------------------- | -------------- |
| **Name**             | Let the customer change their name.                                                                             | On             |
| **Email address**    | Let the customer change their email address. This functionality isn’t available in the no-code customer portal. | On             |
| **Billing address**  | Let the customer update their billing address.                                                                  | On             |
| **Phone number**     | Let the customer update their phone number.                                                                     | On             |
| **Shipping address** | Let the customer update their shipping address.                                                                 | Off            |
| **Tax ID**           | Let the customer update their tax ID.                                                                           | Off            | | On |
| **Payment methods** | Let your customer update their payment method information. | On |
| **Promotion codes** | Let your customer enter promotion codes on your customer portal instance when upgrading their plan. Go to the [Coupons](https://docs.stripe.com/billing/subscriptions/coupons.md) documentation to learn more about coupons, promotion codes, and discounts. | Off |

## Customize the portal

Use these configuration settings to customize your customer portal instance.

| Name | Description | Required? |
| --- | --- | --- |
| **Headline** | Enter an introductory text that the customer portal displays to your customers. You can only add one headline for each customer portal configuration. If you don’t enter anything, the customer portal displays this default text: “{{YOUR_BUSINESS_NAME}} partners with Stripe for simplified billing.” | Yes |
| **Terms of service link** | Enter a link to your terms of service. The customer portal shows this to your customers whenever they change a subscription or add a payment method. If you don’t enter anything, the customer portal uses the terms of service set in [public account details](https://dashboard.stripe.com/settings/public) instead. | No |
| **Default redirect link** | Enter a link to redirect customers when they exit the customer portal. If you don’t enter anything, the customer portal doesn’t display “Return to {{YOUR_BUSINESS_NAME}}”. | No |
| **Custom domain** | Set a custom domain from which to serve the customer portal. To learn more, read the [Checkout guide](https://docs.stripe.com/payments/checkout/custom-domains.md) about custom domains. You can only set one custom domain per account. | No |
| **Business name** | Set the name of your business in the [**Public business information**](https://dashboard.stripe.com/settings/public) section of the Stripe Dashboard. The customer portal displays this name to your customer. | Yes |

## Invoice history configurations

| Name | Description | Default status |
| --- | --- | --- |
| **Invoice history visible** | Determine whether invoice history is visible to customers using your customer portal. | On |

## Email settings configurations

> Email settings are applied to all emails sent from Stripe to your customers. Make sure that any changes you make are appropriate for all your Stripe use cases.

Configure which emails Stripe sends to your customers. You can also configure a custom domain to use for the emails. You can configure all of this in the [email settings](https://dashboard.stripe.com/settings/emails) of the Dashboard.

## Customize branding 

To customize the look and feel of the customer portal, go to the [branding settings](https://dashboard.stripe.com/account/branding) of the Dashboard. You can customize the following items:

- Your logo and icon
- Background color
- Button color
- Font
- Shapes

### Branding with Connect

Connect platforms can configure a connected account’s branding using [configuration.merchant.branding](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-merchant-branding) (with the Accounts v2 API) or [settings.branding](https://docs.stripe.com/api/accounts/object.md#account_object-settings-branding) (with the Accounts v1 API). The branding of a given user interface depends on the integration:

- For integrations that use *direct charges* (A charge type where customers transact directly with a connected account, which is always the merchant of record. With each payment, the connected account pays fees to Stripe and, optionally, to your platform), where objects usually exist on connected accounts, most interfaces use the connected account’s branding. Connect-related emails sent to a connected account, such as risk or onboarding communications, are an exception. Those emails use the platform’s branding.
- For integrations that use *indirect charges* (A charge type where customers transact directly with your platform instead of with a connected account. Indirect charges include destination charges and separate charges and transfers) without setting `on_behalf_of`, interfaces use the platform’s branding settings unless explicitly overridden (such as when specifying a Checkout Session’s [branding_settings](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-branding_settings))
- For integrations that use indirect charges and set `on_behalf_of`, most interfaces use the connected account’s branding settings unless explicitly overridden. Connect-related emails sent to a connected account, such as risk or onboarding communications, are an exception. If you use the *customer portal* (The customer portal is a secure, Stripe-hosted page that lets your customers manage their subscriptions and billing details), you need to set [on_behalf_of](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-on_behalf_of) on the `CustomerPortalSession`. The customer portal only includes subscriptions and invoices whose `on_behalf_of` matches the value set on the session.

> #### Self-branding
> 
> Connect platforms and non-Connect users can’t configure their own branding using the Accounts API. They need to use the Dashboard.

## Preview invoicing management

To preview invoicing management in the portal:

1. Create a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) in the Dashboard. Nothing you do in a sandbox affects your live setup.
2. Go to the [Customers page](https://dashboard.stripe.com/customers) and select a customer.
3. Create a new invoice for the customer.
4. On the customer’s page, click the overflow menu ⋯. Under **Actions**, select **Open customer portal**.

For security reasons, the quick view option isn’t available for live mode customers.
