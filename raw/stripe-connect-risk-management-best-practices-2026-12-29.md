<!-- Source URL: https://docs.stripe.com/connect/risk-management/best-practices -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Best practices for risk management

Protect your integration by implementing best practices for preventing, mitigating, and responding to payments risk.

These best practices for protecting your Connect integration are based on what we’ve learned from thousands of platforms, extensions, and plug-ins.

## Decide your approach to negative balance liability

Because your choice of negative balance liability can significantly impact your platform and connected accounts, consider it carefully before onboarding any accounts. We advise that new platforms have Stripe take responsibility for negative balances on connected accounts. Only consider taking responsibility as the platform if you’re confident in your ability to manage merchant risk.

## Best practices for both approaches

### Prevent fraudulent transactions by enabling Radar

When you enable Radar, payment risk scoring is on by default at the user level, preventing transactions with high fraud risk. For information on using Radar with connected accounts, see [Using Radar with Connect](https://docs.stripe.com/connect/radar.md).

### Manage notifications and communications with Stripe

#### Webhook notifications 

Stripe uses *webhooks* (A configurable endpoint that executes when it receives certain event notifications from an event destination) to notify you of your connected accounts’ activities. Set up [Connect webhooks](https://docs.stripe.com/connect/webhooks.md) so you can avoid delays in fund transfers by promptly responding to connected account updates and Stripe requests.

Stripe requests additional information if the provided user information fails verification. An incorrect date of birth or last name might be the result of a data entry error. You can help your connected accounts respond to failed verifications by directing them to [Stripe-hosted onboarding](https://docs.stripe.com/connect/hosted-onboarding.md) or [Embedded onboarding](https://docs.stripe.com/connect/embedded-onboarding.md), or request the data yourself if you use [API onboarding](https://docs.stripe.com/connect/api-onboarding.md).

When a user updates their account information (for example, bank account), Stripe sends you a notification of the change.

#### Rejection reason webhooks 

When Stripe rejects a connected account, it emits an `account.updated` event. We also [notify your platform Admins and Risk Analysts by email](https://support.stripe.com/questions/emails-for-connected-account-onboarding-and-risk-requirements-faq).

You can determine the rejection reason by inspecting the following properties of the `Account` object in the event payload or by retrieving the `Account` directly:

- [requirements.disabled_reason](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-disabled_reason): A string indicating why capabilities are disabled. For rejections, this value can be any of the following:

  - `rejected.fraud`
  - `rejected.listed`
  - `rejected.terms_of_service`
  - `rejected.incomplete_verification`
  - `rejected.other`

- [requirements.errors](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-errors): An array of error hashes, each containing a `code`, a human-readable `reason` and the `requirement` that triggered the error. For rejections caused by [prohibited or restricted businesses](https://stripe.com/legal/restricted-businesses), `reason` contains the specific category.

- [requirements.currently_due](https://docs.stripe.com/api/accounts/object.md#account_object-requirements-currently_due): An array of fields that require resolution to keep the account enabled. For rejections caused by unacceptable credit risk, it includes the `interv_*.rejection_appeal.challenge` field.

> #### Accounts v2 API users
> 
> Rejecting a connected account emits only the v1 `account.updated` event, not a v2 event. If you use the Accounts v2 API, listen for the v1 event and inspect the properties of the v1 `Account` object in its payload.

#### Accounts to review

The [Connected accounts page](https://dashboard.stripe.com/connect/accounts-list) in your Dashboard helps you monitor the risk and onboarding status of all of your connected accounts. It flags the connected accounts that have restrictions due to risk and onboarding issues, as well as the accounts that Stripe expects to have restrictions in the near future.

#### Support transparency

A connected account’s details page [includes a list of support cases](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#view-and-unblock-support-cases) that the account has opened with Stripe. Select a case to review the conversation between the account and Stripe. If you have any additional context or information, you can also help resolve the case by sending private messages to Stripe support from the support case details page.

### Concerns about sanctions 

As a US company, Stripe complies with all sanctions programs administered by the US Office of Foreign Assets Control (OFAC), along with a number of other national and international sanctions regimes. That includes prohibitions against interactions with certain individuals and entities, as well as comprehensive bans on business dealings involving certain countries or regions targeted by sanctions regimes.

Stripe screens all accounts, including connected accounts, in compliance with our own obligations under sanctions regimes. If a connected account is flagged as a possible sanctions concern, Stripe pauses payouts from that account and emails the platform to request additional information. If you have a preferred email address for receiving sanctions-related requests, contact [Stripe support](https://support.stripe.com/contact).

Payouts from the connected account remain paused until the review has been cleared. Disregarding or violating sanctions can lead to fines, regulatory action, and loss of licensing for both Stripe and our users.

## Best practices for platform negative balance liability connected accounts

### Core considerations

Platforms can bring merchant risk management in-house and further tailor their connected accounts’ experiences using risk tooling that Stripe provides. For additional details on strategy and approach to risk management, see our [guide on risk management for software platforms](https://stripe.com/guides/introduction-to-risk-management). Starting a risk management solution involves several investments. Some of the core considerations include:

- Screening and detection: Risk screening infrastructure to understand the risk profile of connected accounts and prevent or reduce fraud and credit risk. This includes building detection mechanisms to identify risky connected accounts.
- Monitoring and mitigation: Systems to monitor risk signals and take action (such as pausing payouts, pay-ins, and so on) to mitigate exposure in response to changes in risk signals over time. Building workflows in your product to make sure that users have resolution paths in response to actions, such as uploading identity documents, verifying legal entity information or providing additional risk related information.
- Risk specialists: Risk operations teams can monitor risk exposure and intervene in response to signals. Make sure that your operations teams can support connected account owners with questions about risk actions taken on their account.

### Reduce the risk of fraudulent businesses using your platform 

Before going live, establish best practices for preventing fraud and managing risk. You don’t have a foolproof method to detect fraudulent actors. Mitigate [fraud risk](https://docs.stripe.com/risk/fraud/fraud-types.md) by following risk management best practices to assess an account’s holistic risk profile. The more you understand your connected account and their business, the better the risk assessment. Stripe recommends that you:

- Verify your connected accounts before they can do business through your platform.
- Examine an account’s online presence through social or professional profiles such as Facebook, X (formerly Twitter), or LinkedIn.
- Closely review the account’s website, including considering whether it’s appropriate for them to have one.
- Collect any appropriate licenses for their business.
- Confirm their email address if it’s linked to their business domain. For example, send an email to an address at that domain and require a response from it.
- Collect and verify platform-appropriate information such as a physical address, inventory list, or selling history.
- Monitor activity on your platform to get a sense of typical behavior, which you can use to identify future suspicious behavior.
- Pause payments or payouts when suspicious behavior is detected.
- Use the built-in fraud tools to identify and prevent fraud on individual charge attempts. For information on how Radar works with Connect, see [Using Radar with Connect](https://docs.stripe.com/connect/radar.md).
- Add additional verifications to Connect onboarding and disable payouts or payments until the checks pass.

If you suspect that a connected account is committing fraud, Stripe recommends rejecting that account. That reduces losses by preventing the account from receiving more funds and helps improve Stripe’s fraud detection systems.

### Prevent account take-overs

Bad actors can target your connected accounts and compromise them, an attack known as account takeover (ATO). Attackers commonly obtain account credentials using methods such as phishing, data breaches, and guessable passwords. They use the credentials to create unauthorized transactions and other fraudulent activities on the account. To help prevent account takeovers, it’s good practice to:

- Require two-factor authentication when your connected account users log in
- Educate your connected accounts about phishing and other vulnerabilities
- Enforce unique password policies
- Monitor anomalous login activity, especially when it involves new device identifiers or IP addresses
- Monitor changes to sensitive account data such as passwords, email addresses, and bank account information that originates from new devices
- Use identity checks to assist in two-factor authentication recovery or in response to suspicious activity

### Mitigate credit risks

Managing [disputes and chargebacks](https://docs.stripe.com/risk/fraud.md) are a normal part of doing business when accepting card payments. To build an effective strategy for preventing disputes, employ a number of different methods. The following subsections contain some recommendations to help you manage your exposure, protect your business, and support your accounts.

### Account monitoring

Monitor your accounts. The more you understand your connected account and their business, the better you can assess their risk.

- Examine connected account balances through [the API](https://docs.stripe.com/connect/account-balances.md#accounting-for-negative-balances) or [the Dashboard](https://docs.stripe.com/connect/dashboard/viewing-all-accounts.md). In the [Dashboard’s accounts overview](https://dashboard.stripe.com/test/connect/accounts/overview), use filters to investigate accounts that might require you to take action, such as accounts with negative balances.
- Review financial activity on an account. When viewing the account in the Dashboard, click **View financial reports** in the **Activity** card.
- Create alerts to monitor riskier accounts so you can quickly adjust your strategies. Riskier accounts have higher dispute rates (dispute activity above 0.75% is generally considered excessive), sharply reduced volume, or negative balances.

### Riskier accounts

For newer sellers or service providers that might be riskier, consider delaying or holding payouts until goods or services are delivered. Learn more about [account balances](https://docs.stripe.com/connect/account-balances.md) and [payout scheduling](https://docs.stripe.com/connect/manage-payout-schedule.md).

For platforms with users on manual payouts, you can update your payout creation logic to defer or slow down payouts for riskier accounts.

For connected accounts that receive automatic payouts, you can slow them by extending the payout schedule on a per-account basis.

- **API**: For Accounts v2, set [payments.payouts.schedule](https://docs.stripe.com/api/balance-settings/update.md#update_balance_settings-payments-payouts-schedule). For Accounts v1, set [settings.payouts.schedule](https://docs.stripe.com/api/accounts/update.md#update_account-settings-payouts-schedule).
- **Dashboard**: Open the connected account details page in the [Dashboard](https://dashboard.stripe.com/test/connect/accounts/overview), click the overflow menu (⋯) in the **Account balances** section, and select **Edit payout schedule**.

### Impact from chargebacks and negative balances

Consider product or service refunds instead of having to manage chargebacks and negative balances. It might be better for the customer and also less expensive for you. Your options include:

- Issue refunds. Check whether the connected account’s balance can cover the refund. Use the [Dashboard](https://docs.stripe.com/connect/dashboard/viewing-all-accounts.md) or [Retrieve a balance method](https://docs.stripe.com/api/balance/balance_retrieve.md). If their balance can’t cover the refund, you can [reverse the transfer](https://docs.stripe.com/connect/separate-charges-and-transfers.md#reverse-transfers) without issuing the refund, which results in a negative balance on the account.
- Issue refunds based on certain parameters. For example, you can wait until the account’s balance is no longer negative to issue refunds or immediately issue the refund knowing that future payments can cover the amount.
- Proactively cancel and refund charges that are likely to be disputed. The loss on the transaction might be better for the account than getting a chargeback. In addition, there are costs that come with chargebacks and the [potential scrutiny](https://docs.stripe.com/disputes/monitoring-programs.md) from card networks.
- Permit your team to handle refunds by [adding them to your platform account](https://docs.stripe.com/get-started/account/teams/roles.md).
- Pause collection of recurring payments for [subscriptions](https://docs.stripe.com/billing/subscriptions/pause-payment.md) that are at high risk for chargebacks. That gives you more control over when to resume the *subscription* (A Subscription represents the product details associated with the plan that your customer subscribes to. Allows you to charge the customer on a recurring basis). For example, if your platform offers classes that have been canceled for the next few months, you can pause collection of payments for those classes.
- Protect your platform from negative balances by [adding funds](https://docs.stripe.com/connect/top-ups.md) to your platform balance.
- If you have access to [Stripe Sigma](https://docs.stripe.com/data.md), use it to generate a report of each account’s [negative balance over time](https://dashboard.stripe.com/sigma/queries/templates/Account%20balances%20for%20each%20connected%20account).

### Negative balances on accounts  (Australia) (Canada) (Europe (SEPA, UK)) (New Zealand) (US)

If your connected accounts are in Australia, Canada, Europe (SEPA countries, including the UK), New Zealand, or the US, you can allow Stripe to cover negative balances by automatically debiting their external accounts. In New Zealand, automatic debiting is only supported for connected accounts where Stripe is responsible for collecting updated information when requirements are due or change (including Standard and Express accounts). Otherwise, connected accounts can cover negative balances with future payment volume.

By default, automatic debiting is set to false for connected accounts where the platform is responsible for collecting updated information when requirements are due or change (including Custom accounts). You can enable automatic debits using the API or Dashboard.

- **API**: For Accounts v2, set [payments.debit_negative_balances](https://docs.stripe.com/api/balance-settings/update.md#update_balance_settings-payments-debit_negative_balances). For Accounts v1, set [settings.payouts.debit_negative_balances](https://docs.stripe.com/api/accounts/object.md#account_object-settings-payouts-debit_negative_balances).
- **Dashboard**: On the [connected accounts page](https://dashboard.stripe.com/test/connect/accounts/overview) in the Dashboard, use the **Debit negative balances** filter to view the accounts that have automatic debits turned off. Open the details page of the account you want to update, click the overflow menu (⋯) in the **Account balances** section, and select **Turn on negative balance debits**.

### Use Stripe’s tools to manage merchant risks 

Stripe provides platforms with several tools to monitor and manage risk.

**Loss prevention tools**

- **[Debit Negative Balances](https://docs.stripe.com/connect/account-balances.md#automatically-debit-connected-accounts)**: For connected accounts in certain countries, you can allow Stripe to automatically debit their external accounts to cover negative balances. Otherwise, negative balances can be covered by future payment volume.

- **[Set payout timing](https://docs.stripe.com/connect/manage-payout-schedule.md)**: You can set default delay days for payouts to connected accounts that are considered risky or are located in countries with higher fraud rates.

**Additional risk signals**

- **[Identity](https://docs.stripe.com/identity.md)**: Streamline risk processes by providing ID verification during onboarding or prior to enabling payouts.
- **[Financial Connections](https://docs.stripe.com/financial-connections.md)**: Minimize fraud by matching bank account ownership with the identity of a connected account user before accepting payments or payouts. Fully underwrite accounts with a deep understanding of balance and transaction data.

**Actioning**

- **[Pause payouts](https://docs.stripe.com/connect/pausing-payments-or-payouts-on-connected-accounts.md)**: If you identify suspicious activity, pause payouts in the Dashboard as an initial safeguard. This prevents the connected account from sending payouts to its bank account.
- **[Pause payments](https://docs.stripe.com/connect/pausing-payments-or-payouts-on-connected-accounts.md)**: In the Dashboard, you can pause payments as a second line of defense. Pausing payments on a suspicious connected account limits your exposure by stopping it from collecting payments through your platform.
- **Reject account**: You can reject an `Account` using the API or the Dashboard to pause payouts and block fraudulent or risky connected accounts from your platform. Rejecting an `Account` is permanent.
- **Close or delete accounts**: You can [close an Account](https://docs.stripe.com/api/v2/core/accounts/close.md) (Accounts v2 API) or [delete an account](https://docs.stripe.com/api/accounts/delete.md) (Accounts v1 API) to remove fraudulent or risky connected accounts from your platform. Closing or deleting an `Account` is permanent, so use it only as your last line of defense. To close a v2 `Account`, you must pass all of its current configurations in the `applied_configurations` parameter. Learn more about [closing an Account](https://docs.stripe.com/connect/accounts-v2.md#close-account).
