<!-- Source URL: https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Onboard sellers

Set up your sellers as Stripe connected accounts.

You can use [Express](https://docs.stripe.com/connect/express-accounts.md) or [Custom](https://docs.stripe.com/connect/custom-accounts.md) accounts with the [transfers](https://docs.stripe.com/connect/account-capabilities.md#transfers) capability to onboard your sellers.

[Standard accounts](https://docs.stripe.com/connect/standard-accounts.md) aren’t supported.

## Seller account initiation

The workflow starts when you create a new shop. If you invite the seller through email, the workflow starts when they submit the initial Mirakl form.

1. The [onboarding job](https://docs.stripe.com/use-stripe-apps/mirakl/reference.md#onboarding) fetches newly created Mirakl shops.
2. The plugin adds an onboarding link to each shop.
3. The seller finds the link in their Mirakl back office under **My Account**.
4. They complete their KYC/KYB on Stripe.
5. The seller is redirected to the `REDIRECT_ONBOARDING` URL.

Stripe then performs verification, asking for more information when needed. To handle this, see the [communication](https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers.md#communication) guidelines.

### Initiate the onboarding outside of Mirakl

You can build your own onboarding flow and then use the following API request to map the Stripe account with the Mirakl shop:

```bash
curl \
	-X POST "https://connector-url/api/mappings" \
	-H "accept: application/json" \
	-H "X-AUTH-TOKEN: $OPERATOR_PASSWORD" \ # Generated during the configuration.
	-H "Content-Type: application/json" \
	-d "{ \"miraklShopId\": 123, \"stripeUserId\": \"acct_1032D82eZvKYlo2C\"}"
```

## Seller account update

The workflow starts with the seller intending to update their information on Stripe.

1. The seller finds the link in their Mirakl back office under **My Account**.
2. They update their information on Stripe.
3. The shop custom field is updated with a fresh login link to their [Express Dashboard](https://docs.stripe.com/connect/express-dashboard.md).
4. The KYC status is updated on Mirakl.

The last two steps are also performed when accounts are updated by the plugin during the [account initiation workflow](https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers.md#seller-account-initiation) or when accounts are updated by Stripe, for example, a new document needs to be provided. You can receive a notification when that happens, see the [Account updated](https://docs.stripe.com/use-stripe-apps/mirakl/reference.md#account-updated) notification.

Stripe then performs verification, asking for more information when needed. To handle this, see the [communication](https://docs.stripe.com/use-stripe-apps/mirakl/onboarding-sellers.md#communication) guidelines.
![](https://b.stripecdn.com/docs-statics-srv/assets/seller-account-update.952e89cdf275dc5c34146b87cd06b603.svg)

## Communication

You can customize the visual appearance of the Stripe form with your brand’s name, color, and icon in your [Connect settings page](https://dashboard.stripe.com/account/applications/settings).

Be sure to tell your sellers about the link available in their Mirakl account settings and the need to complete the onboarding on Stripe to receive their payouts. For example, you could customize some of the email templates sent to your sellers by Mirakl under **Settings** > **Notifications**.

If we require more information from your sellers, we’ll email them directly for Express accounts. You must inform the sellers yourself if you decided to use Custom accounts.

> In test environments, no emails are sent.
