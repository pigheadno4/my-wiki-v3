<!-- Source URL: https://docs.stripe.com/issuing/credit/test-credit -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Test your integration

Validate your automated platform funding in sandboxes.

You can test your credit integration in a *sandbox* (A sandbox is an isolated test environment that allows you to test Stripe functionality in your account without affecting your live integration. Use sandboxes to safely experiment with new features and changes) environment using the Credit API and following the [same steps as live mode](https://docs.stripe.com/issuing/credit/connect-credit-setup.md):

1. Create a connected account.
2. Request the `funding_credit` capability.
3. Update and activate the connected account’s `CreditPolicy`.
4. Pay off the connected account’s `FundingObligation`.

## Test the Credit API 

As you test the Credit API on connected accounts, consider the following:

- **Minute interval support:** In sandboxes, you can set the `credit_period_interval` of the platform or connected account `CreditPolicy` to `minute` to generate a new `FundingObligation` as often as once every minute and streamline your testing cycle.
- **Simulate Issuing transactions:** Use the Dashboard or Issuing API in sandboxes to [simulate issuing spend](https://docs.stripe.com/issuing/testing.md) and [disputes](https://docs.stripe.com/issuing/purchases/disputes/how-to-submit.md#testing). The applicable `FundingObligation` updates asynchronously in a few seconds to reflect the activity, allowing you to test the webhook event and your handling of it.
- **Deactivate after testing:** Stripe continues to generate new `FundingObligations` for as long as the `CreditPolicy` status for an account remains active, so deactivate the account’s `CreditPolicy` when you complete your testing.
- **Test retention:** Stripe deletes prior test `FundingObligations` after 7 days.

## Test post-funding your platform 

You can also simulate your platform’s daily payment of your `FundingObligation` using the following test capabilities (not applicable in live mode):

- **Update Stripe-controlled fields:** Update the `status` and `credit_period_interval_count` fields of your platform’s `CreditPolicy` to simulate updates that are normally set by Stripe.
- **Deactivate your CreditPolicy:** Set your `CreditPolicy`’s `status` to `inactive` to stop generating new `FundingObligations` on your platform’s test account.
- **Test Post-Funding:** Use the `/v1/test_helpers/issuing/fund_balance` endpoint or add funds using the Dashboard in sandboxes to simulate a `FundingObligation` payment.
