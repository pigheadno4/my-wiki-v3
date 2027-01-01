<!-- Source URL: https://docs.stripe.com/no-code/customer-portal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up the customer portal

Let your customers manage their own billing accounts with a portal that Stripe hosts.

- **Stripe compatibility:** Payment Links, Checkout, pricing table, customer portal
- **Requires:** Stripe account
- **Good for:** SaaS businesses, individual creators, e-commerce businesses
- **Pricing:** [Stripe Billing pricing](https://stripe.com/billing/pricing) for recurring payments, [Invoicing pricing](https://stripe.com/invoicing/pricing) for invoice-only setup

When you’re ready to offer your customers a way to self-serve their billing accounts, you can set up the customer portal. Use it to let your customers manage their billing information, subscriptions, and invoices as your business scales.

Stripe hosts the customer portal, which means you can use it even if you don’t have a website. You can also link users to it from an existing site or Stripe integration.

If your Connect platform uses *indirect charges* (A charge type where customers transact directly with your platform instead of with a connected account. Indirect charges include destination charges and separate charges and transfers) with `on_behalf_of` set, use the [API-based customer portal](https://docs.stripe.com/customer-management/integrate-customer-portal.md) instead.

First, you need a Stripe account. [Register now](https://dashboard.stripe.com/register/).

## Create a product

To create a product in the Dashboard:

1. Go to **More** > **Product catalog**.
2. Click **+Add product**.
3. Enter the **Name** of your product.

The following fields are optional:

- **Description**: Appears at checkout, on the [customer portal](https://docs.stripe.com/customer-management.md), and in [quotes](https://docs.stripe.com/quotes.md).
- **Image**: Use a JPEG, PNG, or WEBP file smaller than 2MB. The image appears at checkout.
- **Tax code**: Select a code from the dropdown if you’re using [Stripe Tax](https://docs.stripe.com/tax.md) and you don’t want to use the preset tax code. See [tax codes](https://docs.stripe.com/tax/tax-codes.md) to determine the appropriate category for your product.
- **Statement descriptor**: Overrides the default statement descriptor for the charge type, but ignored when you set the statement descriptor on an invoice. Choose something that your customers would recognize on a bank statement.
- **Unit label**: This describes how you sell your product. For example, if you charge by the seat, enter “seat” so the line item includes “per seat” for the price. Unit labels appear at checkout, and in invoices, receipts, and the customer portal.

## Set up the customer portal

1. On the [Customer portal settings page](https://dashboard.stripe.com/settings/billing/portal), click **Activate link**.
2. On the same page, [configure the portal](https://docs.stripe.com/customer-management/configure-portal.md) to choose whether customers can update payment methods, change plans, or cancel subscriptions.
3. Add the portal login link to your site or share it directly with customers. Customers enter their email address, and Stripe emails them a link to their portal session.

### Customer login details

Customers log in with the email address saved in their profile. To check the address, open [Customers](https://dashboard.stripe.com/customers) in the Dashboard and select the customer. If needed, [edit your customer’s email address](https://docs.stripe.com/invoicing/customer.md#edit-a-customer).

- The portal matches the entered email address against [contact_email](https://docs.stripe.com/api/v2/core/accounts/object.md#v2_account_object-contact_email) (Accounts v2) or [email](https://docs.stripe.com/api/customers/object.md#customer_object-email) (Customers v1).
- If multiple customers share an email address, Stripe selects the most recently created customer with that email and an active subscription.
- Customers can’t update their saved email address through the portal login link.
- If a login email doesn’t arrive, confirm that the entered address matches the email address saved in the customer’s profile.

## Optional: Customize branding

1. Upload your icon or logo, and customize colors in the [Branding settings page](https://dashboard.stripe.com/settings/branding) in the Dashboard.
2. Review your public business name and information in the [Public account settings page](https://dashboard.stripe.com/settings/public) in the Dashboard.

## Optional: Prefill customer email

Add the `prefilled_email` query parameter to your portal login link to prefill the email field. Customers can still edit the field before signing in. For example: `https://billing.stripe.com/p/login/test_4gw6oJchs69w47e7ss?prefilled_email=jenny%40example.com`

Use a valid email address. Stripe ignores invalid values without affecting the login link. We recommend [URL-encoding](https://en.wikipedia.org/wiki/Percent-encoding) the address.
