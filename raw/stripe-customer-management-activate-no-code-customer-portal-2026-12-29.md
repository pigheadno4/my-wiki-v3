<!-- Source URL: https://docs.stripe.com/customer-management/activate-no-code-customer-portal -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Set up the no-code customer portal

Let customers manage their payment details, invoices, and subscriptions through a Stripe-hosted portal.

Set up a Stripe-hosted customer portal without writing code. Customers use the portal to manage their payment details, invoices, and subscriptions. Share the portal link directly with customers or add it to your website.

We also add the portal link to your customer emails.

If your Connect platform uses *indirect charges* (A charge type where customers transact directly with your platform instead of with a connected account. Indirect charges include destination charges and separate charges and transfers) with `on_behalf_of` set, use the [API-based customer portal](https://docs.stripe.com/customer-management/integrate-customer-portal.md) instead.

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

## See also

- [Configure the customer portal](https://docs.stripe.com/customer-management/configure-portal.md)
- [Add a cancellation page](https://docs.stripe.com/customer-management/cancellation-page.md)
