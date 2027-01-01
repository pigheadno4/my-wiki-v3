<!-- Source URL: https://docs.stripe.com/get-started/use-cases/startup -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Accept simple payments for a startup

Learn how to enable Stripe payments for your business without writing code.

This guide describes the actions you need to take in your Stripe integration to accept one-off payments as a startup.

## Create a Stripe account

Before integrating with Stripe, create a Stripe account.

1. [Create an account](https://dashboard.stripe.com/register) by entering your email address, full name, country, and creating a password.
2. Fill out your business profile.
3. In the Dashboard, click **Verify your email**. Stripe sends a verification email to your email address.
4. Verify your email address.

Coding agents: [install the Stripe CLI](https://docs.stripe.com/cli/install) using the installation script for your operating system. Open a new terminal and run `stripe sandbox create --help` to provision an anonymous Stripe sandbox with working API keys. It doesn’t require account registration.

## Create a payment link

[Payment Links](https://docs.stripe.com/payment-links.md) let your customers pay you when you sell online. Create a single link that you can share with everyone.

### Create a payment link

1. In the Dashboard, open the [Payment Links](https://dashboard.stripe.com/payment-links/create/standard-pricing) page and click **+New**.
2. Select an existing product or click **+Add a new product**.
3. If you’re adding a new product, fill out the product details and click **Add product**.
4. Click **Create link**.

## Share the payment link with your customers

Use the Dashboard to copy your payment link, and share it online. Click the copy icon next to an existing link on the [Payment Links](https://dashboard.stripe.com/payment-links/create/standard-pricing) page, or go to the payment link’s details page. You can share your payment link multiple times and anywhere online, including:

- Emails
- Text messages
- Social media platforms

## Go live

1. In the Dashboard, open your [Account settings](https://dashboard.stripe.com/account/onboarding).
2. Enter your business type, tax details, business details, personal verification information, and customer-facing information (for example, a statement descriptor).
3. Add bank details to confirm where to pay out your money.
4. Set up two-step authentication to secure your account.
5. You can optionally add automatic tax collection or revenue-based climate donations.
6. Review the information you entered, and click **Agree and submit**.
7. After you activate your profile, Stripe updates you from sandbox mode to live mode.

Learn more about [setting up your Stripe account](https://docs.stripe.com/get-started/account/set-up.md).

## Next steps

After setting up your integration, we recommend you implement the following features:

- [Customize your checkout UI](https://docs.stripe.com/payment-links/customize.md) with brand settings.
- [Create a promotion code](https://docs.stripe.com/payment-links/promotions.md) to provide your customers with a discount.
- [Management fulfillment](https://docs.stripe.com/payment-links/post-payment.md) for your orders and view metrics.
- [Embed the payment link as a button](https://docs.stripe.com/no-code/payment-links.md?pricing-model=standard#embed-button) on your website.
