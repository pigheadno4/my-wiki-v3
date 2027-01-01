<!-- Source URL: https://docs.stripe.com/customer-management/configure-portal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Configure the customer portal

Configure settings for the self-serve customer portal in the Dashboard.

After you [set up the customer portal](https://docs.stripe.com/customer-management.md), use the [Dashboard](https://dashboard.stripe.com/test/settings/billing/portal) to choose whether customers can change or cancel subscriptions, update payment methods and billing information, and view invoice history. You can also customize the headline, terms of service link, and return URL.

## Configure subscription management

Choose which subscription changes customers can make in the customer portal and how those changes affect billing.

| Option | Description | Default |
| --- | --- | --- |
| **Switch plan** | Let your customer switch their subscription. This option is best when you have a good-better-best pricing model. | Off |
| **Update quantities** | Let your customer increase or decrease the quantity of a subscription. This functionality is best when you have a seat-based pricing model. | Off |
| **Prorate subscription updates** | If customers can change their plan or quantity, optionally credit back customers for time remaining in the billing period. You can invoice [prorated](https://docs.stripe.com/billing/subscriptions/prorations.md) charges and credits immediately or add them to the next invoice. | Off |
| **Manage downgrades** | If customers can change their plan or quantity, optionally schedule downgrades to take effect at the end of the billing period. The customer portal schedules a change when it matches one of the [downgrade conditions](https://docs.stripe.com/api/customer_portal/configurations/object.md#portal_configuration_object-features-subscription_update-schedule_at_period_end-conditions-type), and it creates and attaches a subscription schedule to the subscription. Follow [best practices](https://docs.stripe.com/billing/subscriptions/subscription-schedules.md#subscription-schedule-sub-updates) to prevent unexpected subscription overwrites. | Update immediately |
| **Use promotion codes** | If customers can change their plan or quantity, optionally allow customers to apply [promotion codes](https://docs.stripe.com/billing/subscriptions/coupons.md) when updating subscriptions. | Off |

## Configure subscription cancellations 

Choose how customers can cancel subscriptions in the customer portal. For setup instructions and customization options, see [Add a cancellation page to the customer portal](https://docs.stripe.com/customer-management/cancellation-page.md).

| Option | Description | Default |
| --- | --- | --- |
| **Cancel subscription** | Let your customer cancel their subscription. After canceling, customers can still renew subscriptions until the billing period ends. | On |
| **Cancellation reason** | Enable the **Cancel subscription** option to capture a cancellation reason when your customer cancels their subscription on the customer portal. | On |
| **Lost benefits** | Show customers which benefits they lose when they cancel. Use your product marketing features or customize separate lost-benefit copy in the Dashboard. | On |
| **Retention coupons** | Offer coupons to customers before they cancel their subscriptions. You can use coupons as part of your churn reduction strategy. You can use either **Retention coupons** or **Retention rules**, but not both. | Off |
| **Retention rules** | Show targeted retention offers based on conditions such as cancellation reason, subscription duration, or total spend. Learn more about [retention rules](https://docs.stripe.com/billing/retention/rules.md). You can use either **Retention coupons** or **Retention rules**, but not both. | Off |

## Configure subscription pauses 

Choose whether customers can pause their subscriptions and which pause durations they can select. For setup instructions, eligibility requirements, and guidance on handling pause and resume events, see [Let customers pause subscriptions](https://docs.stripe.com/customer-management/pause-subscriptions.md).

| Option | Description | Default |
| --- | --- | --- |
| **Pause subscriptions** | Let customers pause eligible subscriptions at the end of the current billing period. | Off |
| **Pause durations** | Offer up to five unique durations for customers to choose from. Each duration can be up to three years long. | 1 month |

## Configure billing information and payment methods 

Choose which billing details customers can update in the customer portal and whether they can update their payment methods.

| Option | Description | Default |
| --- | --- | --- |
| **Billing information** | Let customers update the information used for payments and invoices. Choose which fields they can edit in the following table. | On |
| **Payment methods** | Let customers update their payment methods. | On |

### Billing information fields

When you enable **Billing information**, choose which fields customers can update:

| Field | Description | Default |
| --- | --- | --- |
| **Name** | Let customers update their name. | On |
| **Email address** | Let customers update their email address. Not available in the no-code customer portal. | On |
| **Billing address** | Let customers update their billing address. | On |
| **Phone number** | Let customers update their phone number. | On |
| **Shipping address** | Let customers update their shipping address. | Off |
| **Tax ID** | Let customers update their tax ID. | Off |

## Customize the portal

Customize the text, links, and domain customers see in your customer portal.

| Option | Description | Required |
| --- | --- | --- |
| **Business name** | Set the business name shown in the portal under [**Public business information**](https://dashboard.stripe.com/settings/public) in the Dashboard. | Yes |
| **Headline** | Set the introductory text customers see in the portal. Each portal configuration supports one headline. If you leave it blank, the portal displays “{{YOUR_BUSINESS_NAME}} partners with Stripe for simplified billing.” | No |
| **Terms of service link** | Add a link to your terms of service. Customers see this link when they change a subscription or add a payment method. If you leave it blank, the portal uses the terms of service link in your [**Public business information**](https://dashboard.stripe.com/settings/public) settings. | No |
| **Default redirect link** | Set the URL for the “Return to {{YOUR_BUSINESS_NAME}}” link. If you leave it blank, the portal doesn’t display this link. | No |
| **Custom domain** | Use your own domain for the customer portal. You can set one custom domain per account. Learn how to [set up a custom domain](https://docs.stripe.com/payments/checkout/custom-domains.md). | No |

## Configure invoice history 

The **Invoice history visible** setting controls whether customers can view their past invoices in the customer portal. It’s enabled by default.

## Configure customer emails 

Use the Dashboard’s [email settings](https://dashboard.stripe.com/settings/emails) to choose which emails Stripe sends to your customers and configure a custom sending domain.

> Email settings apply to all emails Stripe sends to your customers, not just those related to the customer portal. Consider the impact on your other Stripe use cases before making changes.

## Customize branding 

Use the Dashboard’s [branding settings](https://dashboard.stripe.com/account/branding) to update the logo, icon, and button color in your customer portal.

### Configure branding with Connect 

Connect platforms can configure a connected account’s branding using [configuration.merchant.branding](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-configuration-merchant-branding) (with the Accounts v2 API) or [settings.branding](https://docs.stripe.com/api/accounts/object.md#account_object-settings-branding) (with the Accounts v1 API). The branding of a given user interface depends on the integration:

- For integrations that use *direct charges* (A charge type where customers transact directly with a connected account, which is always the merchant of record. With each payment, the connected account pays fees to Stripe and, optionally, to your platform), where objects usually exist on connected accounts, most interfaces use the connected account’s branding. Connect-related emails sent to a connected account, such as risk or onboarding communications, are an exception. Those emails use the platform’s branding.
- For integrations that use *indirect charges* (A charge type where customers transact directly with your platform instead of with a connected account. Indirect charges include destination charges and separate charges and transfers) without setting `on_behalf_of`, interfaces use the platform’s branding settings unless explicitly overridden (such as when specifying a Checkout Session’s [branding_settings](https://docs.stripe.com/api/checkout/sessions/object.md#checkout_session_object-branding_settings))
- For integrations that use indirect charges and set `on_behalf_of`, most interfaces use the connected account’s branding settings unless explicitly overridden. Connect-related emails sent to a connected account, such as risk or onboarding communications, are an exception. If you use the *customer portal* (The customer portal is a secure, Stripe-hosted page that lets your customers manage their subscriptions and billing details), you need to set [on_behalf_of](https://docs.stripe.com/api/customer_portal/sessions/create.md#create_portal_session-on_behalf_of) on the `CustomerPortalSession`. The customer portal only includes subscriptions and invoices whose `on_behalf_of` matches the value set on the session.

> #### Self-branding
> 
> Connect platforms and non-Connect users can’t configure their own branding using the Accounts API. They need to use the Dashboard.

## Preview invoice management 

Create an invoice in a sandbox to preview how it appears in the customer portal:

1. Create a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) in the Dashboard and switch to it. Sandbox activity doesn’t affect your live setup.
2. Go to the [Customers page](https://dashboard.stripe.com/customers) and select a customer.
3. Create an invoice for the customer.
4. On the customer’s page, click the overflow menu ⋯. Under **Actions**, select **Open customer portal**.

For security reasons, this preview option isn’t available for customers in live mode.

## See also

- [Add a cancellation page to the customer portal](https://docs.stripe.com/customer-management/cancellation-page.md)
- [Let customers pause subscriptions in the customer portal](https://docs.stripe.com/customer-management/pause-subscriptions.md)
