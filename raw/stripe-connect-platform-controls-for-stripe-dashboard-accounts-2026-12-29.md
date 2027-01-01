<!-- Source URL: https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Platform controls in the Stripe Dashboard

Manage more features on behalf of your connected accounts that use the full Stripe Dashboard.

[Stripe Connect](https://stripe.com/connect) allows platforms and marketplaces to facilitate payments and pay out recipients. Connected accounts with Stripe Dashboard access can enable customers to accept payments directly, while relying on Stripe to manage onboarding, reporting, and loss liability. With platform controls, you can manage more features on behalf of your connected accounts.

> As of June 2021, [platforms using OAuth with read_write scope](https://docs.stripe.com/connect/oauth-changes-for-standard-platforms.md) can’t connect to accounts that are controlled by another platform.

## Configure third-party extensions 

Third-party extensions allow your connected accounts to operate the Stripe API on their behalf in a particular workflow. Navigate to the [third-party extensions](https://dashboard.stripe.com/settings/connect/stripe-dashboard/extensions) page to select the options for your connected accounts. These options apply to all of your new connected accounts moving forward. Visit the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page to change settings for individual connected accounts.

You have three extension access options:

- Full access, allowing read and write operations. [Learn about revoking](https://docs.stripe.com/connect/platform-controls-for-stripe-dashboard-accounts.md#revoke-full-access-extensions) before enabling.
- Read-only
- None, blocking all extension installations

When your platform owns loss liability, you can’t enable full access extensions, because they could allow connected accounts to initiate transactions that you don’t control.

> When your platform collects fees and enables full access extensions, your platform might pay more in fees for off-platform usage. [Contact Support](https://support.stripe.com/) to learn more.

### Revoke full access extensions

You can revoke access to install new full access extensions. This doesn’t prevent a connected account from using a previously installed extension. Stripe doesn’t support revoking extensions from your connected accounts.

## Control payout timing

As the platform, you can now update your connected accounts’ *payouts* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit) programmatically [using the Stripe API](https://docs.stripe.com/connect/manage-payout-schedule.md) or [in the Dashboard](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#updating-accounts). You can also initiate payouts on behalf of your connected accounts programmatically [using the Stripe API](https://docs.stripe.com/connect/manual-payouts.md) or [in the Dashboard](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#sending-funds).

Navigate to the [payout schedules](https://dashboard.stripe.com/settings/connect/payouts/schedules) page to determine whether connected accounts can manage their own payout schedules. Connected accounts can still make manual payouts after you, as the platform, choose to restrict connected accounts from updating their own payout schedule.

> If you need full control over your connected accounts’ payouts and want to restrict your connected accounts from being able to make their own payouts, [contact us](https://support.stripe.com/contact) with a detailed description of your use case.

## Access consolidated reporting

You can access reporting across all connected accounts that you control using the built in-Dashboard reporting and within Stripe Sigma, a custom reporting solution that makes all of your data available as an interactive SQL environment in the Dashboard. To learn more, see [Financial reports](https://docs.stripe.com/stripe-reports.md) and [Stripe Sigma for Connect platforms](https://docs.stripe.com/data/query-connect-data.md).

## Co-brand your connected accounts

As the platform, you can go to **Connect Settings** > **Stripe Dashboard** to manage your brand settings. All new accounts onboarding to your platform see your icon and branding color in their Dashboard. To understand changes for connected accounts, see the [Stripe Support article on platform controls](https://support.stripe.com/questions/platform-controls-for-connected-accounts).

## Control available Terminal hardware for purchase

By default, your connected accounts can purchase any Terminal reader available for their country. As the platform, you can restrict which hardware SKUs appear in their Terminal hardware shop.

To limit available hardware:

1. Go to **Settings** > **Connect** > [Terminal hardware](https://dashboard.stripe.com/settings/connect/terminal-hardware-orders) in your platform Dashboard.
2. Select which readers you want to make available to your connected accounts.

Your connected accounts only see the readers you’ve selected when they visit the Terminal hardware shop in their Dashboard or when you use the [Terminal Hardware Shop embedded component](https://docs.stripe.com/connect/supported-embedded-components/terminal-hardware-shop.md).

Filtering Terminal hardware is useful if you only support specific reader types in your integration or want to standardize hardware across connected accounts.

## Remove accounts

You can disconnect a connected account from its account details page in your Dashboard. Click the overflow menu (⋯) on the top right of the page, then select **Remove account**.

This action disconnects the account from your platform and revokes access in the same way as the OAuth de-authorize endpoint. Removing an account from your platform also permanently resets all platform controls on the account, such as payout timing, even if the account reconnects later. It doesn’t otherwise affect the account, which still functions as a normal Stripe account.
