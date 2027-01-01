<!-- Source URL: https://docs.stripe.com/sandboxes/dashboard/sandbox-settings -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Sandbox settings

Learn about how settings work in sandboxes.

When creating a sandbox, you must choose your starting configuration. Leave **Copy live account to sandbox** enabled to create a sandbox that copies settings and capabilities from your existing account, or disable it to create a sandbox where nothing is copied.

## Copy settings and capabilities

Starting with the same settings and capabilities as your existing account eliminates the need to spend time manually verifying that your sandboxes behave like your existing account. We don’t synchronize settings and capabilities. As a result, they can diverge from live settings and capabilities at any time. This allows for testing how settings and capabilities changes affect integration behavior. See the [settings](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md#payments-settings) and [capabilities](https://docs.stripe.com/sandboxes/dashboard/sandbox-settings.md#account-capabilities) copied when you enable **Copy live account to sandbox**.

To copy settings and capabilities from your existing account, click **Create sandbox** and leave **Copy live account to sandbox** enabled. Stripe provides placeholder business data to help you start testing most Stripe features. This sandbox includes placeholder data in the same country as your existing account.

### Create a blank sandbox

To create a blank sandbox where nothing is copied from your existing account, click **Create sandbox** and disable **Copy live account to sandbox**.

### Create a sandbox with a country different from your live account

To create a sandbox with a country different from your live account, disable **Copy live account to sandbox**. Then, set the country in the **Account details** tab of the **Business settings** for the sandbox.

## API version 

You can choose the default API version when you [create a sandbox](https://docs.stripe.com/sandboxes/dashboard/manage.md#create-a-sandbox).

If you don’t choose a version, the default depends on your starting configuration:

- **Copy live account to sandbox enabled**: The selector defaults to **Inherit from live account**. The sandbox inherits your live account’s default API version during setup.
- **Copy live account to sandbox disabled**: The blank sandbox uses the latest API version available at creation.

Choosing or changing a sandbox’s default API version doesn’t change your live account’s default. Requests that specify a version through an SDK or the `Stripe-Version` header use that version instead of the sandbox’s default.

### Change a sandbox’s default API version 

To change an existing sandbox’s default API version, you need permission to manage account settings in that sandbox, such as the Administrator or Developer [role](https://docs.stripe.com/get-started/account/teams/roles.md).

1. In the Dashboard, click the account picker > **Switch to sandbox**, then select the sandbox you want to update.
2. Go to **Settings** > **Developers** > **Preferences**.
3. Under **Default API version**, click **Change**.
4. Select an available API version under **Change to**. Review the compatibility guidance, then click **Change**.
5. If you select an older version, review the confirmation dialog and click **Downgrade version**.

The Dashboard refreshes after the change. Confirm that **Default API version** shows the version you selected.

## Sandbox settings management

Stripe copies some settings while excluding others when setting up a new sandbox with **Copy live account to sandbox** enabled.

### Account capabilities

Some capabilities are permanent. After you enable them, you can’t disable them. Stripe copies the following [account capabilities](https://docs.stripe.com/connect/account-capabilities.md?accounts-namespace=v2#creating) when you set up a new sandbox with **Copy live account to sandbox** enabled:

| Capability | Functionality |
| --- | --- |
| `payouts` | A sandbox is configured to perform [payouts](https://docs.stripe.com/treasury/connect/moving-money/fund-a-financial-account.md#payments-balance). |
| `link_payments` | A sandbox is configured to process [Link](https://docs.stripe.com/payments/link.md) payments. |
| `affirm_payments` | A sandbox is configured to process [Affirm](https://docs.stripe.com/payments/affirm.md) payments. |
| `us_bank_account_ach_payments` | A sandbox is configured to process [ACH Direct Debit](https://docs.stripe.com/payments/ach-direct-debit.md) payments. |
| `afterpay_clearpay_payments` | A sandbox is configured to process [Afterpay Clearpay](https://docs.stripe.com/payments/afterpay-clearpay.md) payments. |
| `p24_payments` | A sandbox is configured to process [P24](https://docs.stripe.com/payments/p24.md) payments. |
| `transfers` | A sandbox is configured to [transfer funds](https://docs.stripe.com/connect/account-capabilities.md#transfers) as a Connect platform to connected accounts. |

### Billing settings

To open your billing settings in the Dashboard, click **Settings** > **Billing**.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following billing settings:

| Billing settings page | Functionality |
| --- | --- |
| `Customer portal` | Stripe doesn’t copy domains from your live account. You must add a new domain to test it in a sandbox. |
| `Automations` | Stripe doesn’t copy automations or their states from your live account. |

### Business settings

To open your business settings in the Dashboard, click **Settings** > **Business**.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following business settings:

| Business settings page | Functionality |
| --- | --- |
| `Custom domains` | Stripe doesn’t copy domains from your live account. You must add a new domain to test it in a sandbox. |
| `Public details` | Stripe doesn’t copy domains from your live account. Instead, Stripe adds placeholder domains to enable payments in a sandbox. |

### Capital settings

Stripe copies all Capital settings when you set up a new sandbox with **Copy live account to sandbox** enabled.

### Connect settings

To open your Connect settings in the Dashboard, click **Settings** > **Connect**.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following Connect settings:

| Connect settings page | Functionality |
| --- | --- |
| `Onboarding options - OAuth` | Stripe doesn’t copy redirect URIs from your live platform. You must add a redirect URI to test it in a sandbox. |
| `Onboarding options - Tax` | Stripe only copies these settings if Tax is enabled on your live platform. |
| `Tax reporting` | Stripe only copies these settings if Tax is enabled on your live platform. |
| `Emails` | Stripe doesn’t copy email domains from your live platform. You must add a new email domain to test it in a sandbox. |

### Financial Connections settings

Stripe copies all Financial Connections settings when you set up a new sandbox with **Copy live account to sandbox** enabled.

### Issuing settings

Stripe only copies Issuing settings if Issuing is enabled on your live platform. To open your Issuing settings in the Dashboard, click **Settings** > **Issuing**.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following Issuing settings:

| Issuing settings page | Functionality |
| --- | --- |
| `Authorization webhooks` | Stripe doesn’t copy authorization webhooks from your live account. You must add new webhook endpoints to test them in a sandbox. |
| `Digital wallets` | Digital wallets aren’t available in sandboxes. |
| `Personalization designs` | Stripe doesn’t copy personalization designs from your live account. You must create a new personalization design to test it in a sandbox. |

### Payments settings

To open your payments settings in the Dashboard, click **Settings** > **Payments**.

Stripe copies all payment methods that are enabled or pending in your live account.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following payments settings:

| Payment settings page | Functionality |
| --- | --- |
| `Checkout and Payment Links` | Stripe doesn’t copy the `Conversion testing program` setting. To join this program, adjust this setting in your live account. |
| `Payment methods` | Stripe enables all payment methods that are enabled or pending in your live account. Stripe automatically enables some additional payment methods for testing purposes. |
| `Payment method domains` | Stripe doesn’t copy domains from your live account. You must add a new domain to test it in a sandbox. |

### Payouts settings

To open your payouts settings in the Dashboard, click **Settings** > **Business**.

Stripe copies the following settings:

| Payouts setting | Functionality |
| --- | --- |
| `Enabled currencies` | Stripe copies the list of enabled currencies from your live account. |
| `Minimum balances payouts settings` | Stripe copies the minimum balances settings from your live account. |
| `Payout schedule` | Stripe copies the payout schedule for your live account. |
| `Custom start of day` | Stripe copies the custom start of day for transaction availability from your live account. |
| `Instant payouts settings` | Stripe copies the instant payouts settings and thresholds from your live account. |

### Radar settings

Stripe doesn’t copy any Radar settings when you set up a new sandbox with **Copy live account to sandbox** enabled.

### Stripe Sigma settings 

Stripe doesn’t copy any Stripe Sigma settings when you set up a new sandbox with **Copy live account to sandbox** enabled. Stripe Sigma is free to use in sandboxes, with no usage limits, and does not require an active Stripe Sigma plan.

### Tax settings

To open your tax settings in the Dashboard, click **Settings** > **Tax**.

Setting up a new sandbox with **Copy live account to sandbox** enabled excludes the following tax setting:

| Tax settings page | Functionality |
| --- | --- |
| `Head office address` | Stripe doesn’t copy the original address from your live account. You must add a new head office address to test it in a sandbox. |
