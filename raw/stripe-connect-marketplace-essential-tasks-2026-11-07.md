<!-- Source URL: https://docs.stripe.com/connect/marketplace/essential-tasks -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Marketplace essential integration tasks

Complete the essential tasks to set up your marketplace and enable your connected accounts.

See our [Quickstart](https://docs.stripe.com/connect/marketplace/quickstart.md) for a complete, annotated code sample of this integration.

Connect supports many methods of integration to define the interactions between you, your connected accounts, and Stripe. You get to decide:

- How funds from purchases move through your platform account and Stripe.
- Which accounts Stripe uses to cover losses from refunds and disputes.
- Whether connected accounts interact with Stripe directly or through your own site.
- How to charge connected accounts for using your platform.

If you’re building a [marketplace](https://docs.stripe.com/connect/marketplace.md) where you connect sellers and customers, collect payment for a transaction, and then pay the seller their share of each transaction, this guide might help simplify some of your decisions by providing a best practice set of integration steps.

## Before you begin

1. [Register your platform](https://dashboard.stripe.com/connect).
2. [Verify and add business details in Dashboard](https://dashboard.stripe.com/account/onboarding).
3. [Complete your platform profile](https://dashboard.stripe.com/connect/settings/profile).
4. [Customize your brand settings](https://dashboard.stripe.com/settings/connect/stripe-dashboard/branding). Add a business name, icon, and brand color.

## Essential task summary

Each essential task represents a step in the process of building your marketplace.

1. [Create a connected account](https://docs.stripe.com/connect/marketplace/tasks/create.md)

   Create a connected account for each seller or vendor on your marketplace and prefill it with relevant information.

2. [Set up Dashboard access](https://docs.stripe.com/connect/marketplace/tasks/dashboard.md)

   Set up access to the Stripe Dashboard to enable your connected accounts to view transactions.

3. [Onboard a connected account](https://docs.stripe.com/connect/marketplace/tasks/onboard.md)

   Send an Account Link to your connected accounts so they can complete the process of onboarding to Stripe.

4. [Enable payment methods](https://docs.stripe.com/connect/marketplace/tasks/enable-payment-methods.md)

   Enable the payment methods you want to support on your marketplace.

5. [Accept a payment](https://docs.stripe.com/connect/marketplace/tasks/accept-payment.md)

   Process payments using either *destination charges* (A charge type where customers transact with your platform for products or services provided by a connected account. Your platform pays Stripe fees and immediately transfers funds to the connected account with each payment) or *separate charges and transfers* (A charge type where customers transact with your platform for products or services provided by one or more connected accounts. With each payment, your platform pays Stripe fees and transfers funds to connected accounts as separate transactions).

6. [Collect application fees](https://docs.stripe.com/connect/marketplace/tasks/app-fees.md)

   Collect application fees from your connected accounts for each transaction in your marketplace.

7. [Pay out to connected accounts](https://docs.stripe.com/connect/marketplace/tasks/payout.md)

   Manage how and when to make payouts to your connected accounts.

8. [Handle refunds and disputes](https://docs.stripe.com/connect/marketplace/tasks/refunds-disputes.md)

   Manage the funds flow of activity that reverses completed payments.
