<!-- Source URL: https://docs.stripe.com/get-started/account/checklist -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Account checklist

Complete this checklist before taking your Stripe account live.

As you complete each item and check it off, the state of each checkbox is stored within your browser’s cache. You can refer back to this page at any time to see what you’ve completed so far.

You can [log in](https://dashboard.stripe.com) to see some of your current settings.

This checklist covers account security and preparation for accepting payments. Complete the items that apply to your Stripe account. We also have checklists for [taking your integration live](https://docs.stripe.com/get-started/checklist/go-live.md) and adhering to [website payment best practices](https://docs.stripe.com/get-started/checklist/website.md).

> #### Accounts used only for Stripe Apps
> 
> If you use your account only to build [Stripe Apps](https://docs.stripe.com/stripe-apps.md) and don’t accept payments, you can skip the payment-specific items: statement descriptors, successful-payment and dispute notifications, fraud and dispute management, and bank details for payouts from payments.
> 
> Enable two-factor authentication, and if you collaborate with others, [set up team access to your account](https://docs.stripe.com/get-started/account/teams.md). Keep account health notifications enabled. Before you publish an app, review the [App Marketplace requirements and restrictions](https://docs.stripe.com/stripe-apps/publish-app.md#requirements-and-restrictions).

- [ ] Enable two-factor authentication
      Enable *two-factor authentication (2FA)* (Two-factor authentication (2FA) is a security process that requires users to provide two different authentication factors to verify their identity) on your Stripe account. Stripe supports passkeys, security keys, authenticator apps, and SMS. We recommend passkeys or security keys because they’re resistant to phishing. SMS-based 2FA is vulnerable to SIM-swapping and interception, so use it only as a last resort.

      To enable 2FA, open your [Personal details](https://dashboard.stripe.com/settings/user) in the Dashboard, click **Add authentication method**, and follow the prompts to add a supported method.

- [ ] Confirm your statement descriptor and public information
      The [statement descriptor](https://docs.stripe.com/get-started/account/set-up.md#public-business-information) appears on customer statements when you charge their card. Missing or incorrect information can result in confused customers creating disputes, so make sure to review your statement descriptor in the [Dashboard](https://dashboard.stripe.com/settings/public). Statement descriptors are limited to between 5 and 22 characters. They must contain at least one letter and can’t use the following special characters: `<`, `>`, `'`, or `"`. Stripe also recommends that you add text to your site that tells your users what they’ll see on their statements.

      The card issuer can automatically include other account information—for example, business name, address, email, or phone number—to show on your customer’s statements. Check that all of this information in your Stripe account is acceptable for your customers to see.

- [ ] Set up email notifications
      Stripe can notify you of account activity by email. You can choose events to be notified of in your [Communication preferences](https://dashboard.stripe.com/settings/communication-preferences). If multiple [team members](https://docs.stripe.com/get-started/account/teams.md) have access to your account, each one can set their own notification preferences. At a minimum, we recommend turning on emails for successful charges and disputes.

- [ ] Set up SMS from Stripe for critical account health updates
      Choose the events to receive notification of in your [Communication preferences](https://dashboard.stripe.com/settings/communication-preferences). Any [team member](https://docs.stripe.com/get-started/account/teams.md) with account access can set their own notification preferences.

- [ ] Prevent and manage fraud and disputes
      [Fraud and disputes](https://docs.stripe.com/risk/fraud.md) are unfortunate realities in all commerce. While Stripe is constantly improving its tools to help reduce these incidents, we recommend that you’re set up to:

      - Regularly review [payments in the Dashboard](https://dashboard.stripe.com/test/payments).
      - [Report charges](https://docs.stripe.com/radar/transaction-risk-prevention.md) that appear suspicious using the Dashboard or API.
      - Have [evidence](https://docs.stripe.com/disputes/responding.md) at the ready for disputes.
      - Prevent and mitigate [card testing](https://docs.stripe.com/risk/fraud/card-testing.md).

- [ ] Review your bank account information
      Incorrect bank information is a common cause of [payout delays](https://docs.stripe.com/payouts.md#payout-failures). Before accepting live charges, confirm [your bank details](https://dashboard.stripe.com/settings/money-management) are correct. If you process charges in [multiple currencies](https://docs.stripe.com/currencies.md) and have multiple bank accounts, also confirm you’ve established the correct default currency. Multiple bank accounts for additional currencies are optional because Stripe can convert any payments into your default currency.

      When reviewing your bank information, set your preferred [payout schedule](https://docs.stripe.com/payouts.md#payout-schedule). In most countries, the recommended and default option is daily—as funds become available—but you can change this to best suit your business and reporting needs. Some countries have different defaults or restrictions (for example, daily payouts aren’t available in Japan). See [country-specific payout restrictions](https://docs.stripe.com/payouts.md#payout-schedule).

- [ ] Give your team members access to your Stripe account
      You can give your [team members](https://docs.stripe.com/get-started/account/teams.md) access to your Stripe account. Stripe even lets you give different team members different permissions depending on their [roles](https://docs.stripe.com/get-started/account/teams/roles.md).

      Whenever you give a team member access to your Stripe account, don’t give them your login credentials. Require all team members to enable 2FA, ideally using passkeys or security keys. If you use [single sign-on (SSO)](https://docs.stripe.com/get-started/account/sso.md), you can enforce authentication policies centrally.

      If a team member no longer needs access to your Stripe account, remove them from your account.

- [ ] Understand industry-specific restrictions 
      Review our [Prohibited & Restricted businesses list](https://stripe.com/legal/restricted-businesses) to determine if your business operates in an industry that Stripe restricts or prohibits.

      If your business operates in a restricted industry, you might need to provide additional documentation before you can use Stripe as your payment processor. If your business operates in a prohibited industry, you won’t be able to use Stripe.

      If you have any questions about onboarding requirements or restrictions applicable to your business, [contact us](https://stripe.com/contact).

## See also

- [Multiple accounts](https://docs.stripe.com/get-started/account/multiple-accounts.md)
- [Start a team](https://docs.stripe.com/get-started/account/teams.md)
- [Custom email domain](https://docs.stripe.com/get-started/account/email-domain.md)
