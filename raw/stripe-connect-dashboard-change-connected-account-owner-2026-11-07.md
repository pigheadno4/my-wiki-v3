<!-- Source URL: https://docs.stripe.com/connect/dashboard/change-connected-account-owner -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Change the owner of a connected account

Learn how to change the owner of a connected account when the current owner is unreachable or no longer has access.

The ability to change a connected account’s owner depends on the account’s Dashboard access:

- **Full Stripe Dashboard**: Only the current account owner can transfer ownership to someone else. If the current owner is unreachable, or no longer has access to the Dashboard, contact Stripe Support.
- **Express Dashboard**: The current account owner can transfer ownership to someone else. If the current owner is unreachable, or no longer has access to the Dashboard, your platform administrator can change the owner only if your platform owns the loss liability. If Stripe owns the loss liability (for example, platforms using Stripe-Managed Risk), platform-managed ownership transfers aren’t supported. Contact [Stripe Support](https://support.stripe.com/contact) for assistance.
- **No Stripe-hosted Dashboard**: Your platform administrator is responsible for managing ownership of the connected account.

## Ownership change verification

You must verify the legitimacy of connected account ownership changes that your platform administrators make. Before changing the owner of a connected account, verify the account’s business information, as well as the identities and email addresses of the current and new owners. Contact the connected account to confirm the change, and collect documentation of the new owner’s business affiliation and authorization for them to take over the account.

The new owner’s email address can’t be associated with a Stripe account that was created with [Single Sign-On (SSO)](https://docs.stripe.com/get-started/account/sso.md). If the address they provide is associated with a Stripe SSO account, they must provide a different one.

## Initiate an account ownership transfer

These steps only apply for connected accounts with Express Dashboard access where the platform owns the loss liability, or for connected accounts without Dashboard access:

1. Open the [Connected accounts page](https://dashboard.stripe.com/connect/accounts) in your Dashboard, and click the connected account to open its details page.
2. Click the overflow menu (⋯) and select **Transfer account owner**.
3. Enter the new account owner’s email address.
4. Accept the terms and conditions. Your platform is responsible for any risk associated with the transfer.
5. Click **Transfer ownership**.
6. Complete a two-factor authentication (2FA) challenge.

If the new owner’s email address is associated with a Stripe account that has access to the connected account, they immediately become the account owner. Otherwise, they receive an email inviting them to take ownership of the connected account. If their email address isn’t associated with a Stripe account, the email also invites them to create a Stripe account.

If ownership doesn’t change immediately, your Dashboard displays a **Pending transfer** badge on the connected account’s email address until the new owner accepts the invitation.

## Cancel an account ownership transfer

To cancel a pending account transfer invitation, open the connected account details page in your Dashboard and do one of the following:

- Click the overflow menu (⋯) and select **Cancel ownership transfer**.

- In the account profile section, click the **Transfer pending** badge next to the owner email address and select **Cancel transfer**.
