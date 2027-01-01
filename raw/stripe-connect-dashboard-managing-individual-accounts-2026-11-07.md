<!-- Source URL: https://docs.stripe.com/connect/dashboard/managing-individual-accounts -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Manage individual accounts

Use the Stripe Dashboard to manage connected accounts.

You can use the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page in your Dashboard to inspect, support, and better understand your platform’s [connected accounts](https://docs.stripe.com/connect/accounts.md).

## Create accounts 

> Platforms in France can’t create connected accounts in the Dashboard. Create them by using the [Create Account API](https://docs.stripe.com/api/accounts/create.md). To comply with French regulations, onboard them by using either Stripe-hosted onboarding or [API onboarding](https://docs.stripe.com/connect/api-onboarding.md) with [account tokens](https://docs.stripe.com/connect/account-tokens.md).

This feature allows you to onboard and test connected accounts without writing code. The user creating the account must be an [Administrator or Developer](https://docs.stripe.com/get-started/account/teams/roles.md), and the platform must have a completed [platform profile](https://dashboard.stripe.com/connect/settings/profile).

To create a new connected account, click the **+ Create** button on the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page. If needed, click **Edit** to configure the account details. The available details depend on the account type or configuration.

If **Stripe Dashboard access** is [Express](https://docs.stripe.com/connect/express-dashboard.md) or [full](https://docs.stripe.com/connect/stripe-dashboard.md), clicking **Continue** or **Create** generates a one-time link for you to send to the account holder to complete the onboarding flow. After the account successfully connects, Stripe notifies you by email. If **Stripe Dashboard access** is [None](https://docs.stripe.com/connect/get-started-connect-embedded-components.md), clicking **Create** creates the account immediately, after which you can [finish onboarding it](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#updating-accounts) on the Account details page.
![Create an account in the Dashboard](https://b.stripecdn.com/docs-statics-srv/assets/create-account-unified.450b8fb21ed13bcc165baa7db225e157.png)

Create an account in the Dashboard

## Find accounts 

To find a specific connected account, you can [search in the Dashboard](https://docs.stripe.com/dashboard/search.md) using criteria such as its name, email, or [metadata](https://docs.stripe.com/dashboard/search.md#metadata-searches). Alternatively, you can [view a list of accounts](https://docs.stripe.com/connect/dashboard/viewing-all-accounts.md) on the [Connected accounts](https://dashboard.stripe.com/connect/accounts) page and click an account to open its Account details page.

If the **Actions required** list appears at the top of the Account details page, then you or the connected account [must take action](https://docs.stripe.com/connect/dashboard/managing-individual-accounts.md#actions-required) to prevent or remove restrictions on the account’s capabilities. Such restrictions can result from open onboarding, verification, or risk requirements. If the **Actions required** list doesn’t appear, then the account’s capabilities don’t require any action.

> Stripe puts some verifications on hold for connected accounts that haven’t had activity in the last 540 days. [Learn more about reviewing inactive accounts](https://support.stripe.com/questions/2023-2024-us-verification-requirements-updates-for-custom-platforms-reviewing-connected-accounts#reviewing-inactive-accounts).

## View the Dashboard as a connected account 

To view the Stripe Dashboard from the perspective of the connected account, click the overflow menu (⋯) and select **View Dashboard As**. For connected accounts that don’t access the full Stripe Dashboard, such as Express and Custom accounts, you still see the full Stripe Dashboard. In those cases, what you see isn’t an exact representation of what the connected account sees. This feature works by passing the connected account ID as the `stripe-account-header` on requests made from the Stripe Dashboard, similar to [making API calls on behalf of connected accounts](https://docs.stripe.com/connect/authentication.md#stripe-account-header).

## View and unblock support cases 

A connected account’s details page contains a list of support cases raised by the connected account. You can help unblock those cases by providing additional context. To see the list, select the **Overview** tab and scroll down to the **Support cases** section.

You can view support cases from the last 90 days created by any connected account that has access to a Stripe-hosted Dashboard, with the following exceptions:

- Connected accounts that are, or have been, connected to multiple platforms
- Connected accounts that are also platform accounts
- Connected accounts that have opted out of sharing their cases

Click any conversation in the **Support Cases** section to open the support case details page containing the detailed conversation between the connected account and Stripe.

If you have additional context that could help Stripe resolve the issue, use the **Send Stripe Support an email** form on the right side of the page. The connected account doesn’t see emails that you send using this form.
![Support case details](https://b.stripecdn.com/docs-statics-srv/assets/support-case-example.c1ad8907acad01a930a9981aa61ace14.png)

Manage a support case

## Identify and remediate issues with required actions 

If the account requires any action to prevent or remove restrictions, the action appears in the **Actions required** list at the top of the Account details page. Each list entry corresponds to an outstanding [account requirement](https://docs.stripe.com/connect/required-verification-information.md) or Stripe information request, and displays its due date, status, and any capabilities it can affect.

When the list contains multiple actions, it orders them by status:

1. Information request from Stripe
2. `past_due` requirement
3. `currently_due` requirement
4. future requirement
5. `eventually_due` requirement

Clicking a requirement opens a requirement details page with more information, including any errors and possible remediation paths. To take action, click one of the paths.

Available paths depend on the requirement and the account type or configuration. They can include submitting information on behalf of the account, sending the account a link that they can use to submit information, or contacting Stripe Support.

### Submit the information

Depending on the issue type, this path opens a dialog or form where you can enter and submit the required information.

### Send a remediation link

This path generates an account-specific remediation link that you can copy and send to the account. The link takes them to a page where they can submit the required information.

For more information about remediation links, see the [remediation link process walkthrough](https://docs.stripe.com/connect/dashboard/remediation-links.md).

### Contact Support

To remediate some issues, you must contact Stripe. This path opens a pre-filled form that you can use to submit a ticket to Stripe Support.

## Update account information 

The capabilities of connected accounts change over time depending on their verification status. If your platform is responsible for [collecting updated information](https://docs.stripe.com/connect/handle-verification-updates.md) from your connected accounts (including Custom accounts) when requirements change, your responsibilities can include the following:

- Update the account information, contact information, and business details in the **Profile** section of the Account details page.
- Update the *payout* (A payout is the transfer of funds to an external account, usually a bank account, in the form of a deposit) schedule in the Money movement section of the Account details page.

### Managing business owners 

You can add, edit, and remove business owners in the Personal details section of the Account details page.

- To add a new owner, click **+ Add person**.
- To edit an existing owner, click the overflow menu (⋯) next to that person and select **Edit owner**. You can edit their personal details as well as their professional details, such as their ownership of the business or status as its representative.
- To remove an existing owner, click the overflow menu (⋯) next to that person and select **Remove owner**. You can’t undo this action.

### Update capabilities 

You can manage an account’s [capabilities](https://docs.stripe.com/connect/account-capabilities.md) by clicking **Edit** in the **Capabilities** section. If you use the Accounts v2 API, select a *configuration* (Account configurations represent role-based functionality that you can enable for accounts, such as merchant, customer, or recipient) or **Additional capabilities** to see the associated capabilities.

Unrequested capabilities display a **+ Request** button, and requested capabilities display a **Remove** button. Click the button to request or remove a capability.
![Manage connected account capabilities](https://b.stripecdn.com/docs-statics-srv/assets/edit-capabilities.7790e2e710e39ec9ef4a134c84b29276.png)

Manage connected account capabilities

## Send funds 

Funds sent to connected accounts come from your platform’s balance. You can add additional funds to your balance by clicking **Add to balance** in the **Balances** section.

To execute the transfer, go to your **Balances** section and click the **Transfers** tab. Click **New** to open the dialog for sending funds to connected accounts.

For accounts where [your platform is liable for negative balances](https://docs.stripe.com/connect/risk-management.md#identify-negative-balance-responsibility), you can send money directly to a connected account’s bank or debit card. To send funds, a user must have at least [Administrator privileges](https://docs.stripe.com/get-started/account/teams/roles.md).

## Pull funds 

For accounts where [your platform is liable for negative balances](https://docs.stripe.com/connect/risk-management.md#identify-negative-balance-responsibility), you can pull money from a connected account’s Stripe balance directly to your platform balance. To pull funds, a user must have at least [Administrator privileges](https://docs.stripe.com/get-started/account/teams/roles.md).

To pull funds from a connected account, click **Pull funds** on the **Account balances** page for the individual connected account.

Using [Account Debits](https://docs.stripe.com/connect/account-debits.md) to pull funds requires getting legally binding consent from your connected accounts. This feature is available in Canada, Europe, Hong Kong, Japan, New Zealand, and the US. Stripe supports Account Debits only when both your platform and the connected account are in the same region (for example, both are in Japan).

Using Account Debits incurs an [additional cost](https://stripe.com/connect/pricing).

## Remove accounts 

You can remove and disconnect from your platform any connected account that has access to the full Stripe Dashboard. A removed account no longer appears in your connected accounts list, and you can’t process payments or make API calls for it. You also permanently lose any platform-controlled settings on the removed account, even if the account reconnects later.

To remove a connected account, click the overflow menu (⋯) on the top right of the account details page, then select **Remove account**.

> Removing an account only disconnects it from your platform. It still functions as a normal Stripe account.
