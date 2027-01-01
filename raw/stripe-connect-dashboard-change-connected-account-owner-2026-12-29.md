<!-- Source URL: https://docs.stripe.com/connect/dashboard/change-connected-account-owner -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Change the owner of a connected account

Learn how to change the owner of a connected account when the current owner is unreachable or no longer has access.

Before changing a connected account’s owner, determine whether your platform can manage the transfer or needs help from the current owner or [Stripe support](https://support.stripe.com/contact).

## Account eligibility

Who can transfer ownership depends on the connected account’s Dashboard access:

| Dashboard access | Who can transfer ownership |
| --- | --- |
| Full Stripe Dashboard | Only the current account owner can transfer ownership to someone else. If the current owner is unreachable or no longer has Dashboard access, contact [Stripe support](https://support.stripe.com/contact). |
| Express Dashboard | The current account owner can transfer ownership to someone else. If the current owner is unreachable or no longer has Dashboard access, your platform administrator can transfer ownership if your platform owns the loss liability. If Stripe owns the loss liability (for example, platforms using Managed Risk), contact [Stripe support](https://support.stripe.com/contact) for assistance. |
| No Stripe-hosted Dashboard | Your platform administrator manages ownership of the connected account. |

## Ownership transfer requirements 

Your platform administrator can transfer ownership on behalf of a connected account if the following conditions are true:

- **Supported accounts**: The connected account must have Express Dashboard access with your platform owning the loss liability, or no Stripe-hosted Dashboard access.
- **Ownership verification**: Your platform must verify the legitimacy of the ownership transfer. Check the account’s business information and the identities and email addresses of the current and new owners. Contact the connected account to confirm the ownership transfer. Collect documentation of the new owner’s business affiliation and authorization to take over the account.
- **New owner’s email address**: The email address can’t be associated with a Stripe account created with [single sign-on (SSO)](https://docs.stripe.com/get-started/account/sso.md). If it is, the new owner must provide a different email address.

## Initiate an ownership transfer 

Use your platform’s Dashboard to start the ownership transfer:

1. Open the [Connected accounts page](https://dashboard.stripe.com/connect/accounts) in your Dashboard, and click the connected account to open its details page.
2. Click the overflow menu (⋯) and select **Transfer account owner**.
3. Enter the new owner’s email address.
4. Accept the terms and conditions. Your platform is responsible for any risk associated with the ownership transfer.
5. Click **Transfer ownership**.
6. Complete a two-factor authentication (2FA) challenge.

The outcome depends on the new owner’s email address:

- **Immediate ownership change**: If the email address is associated with a Stripe account that already has access to the connected account, the new owner immediately becomes the account owner.
- **Invitation pending**: Otherwise, the new owner receives an email inviting them to take ownership of the connected account. If the email address isn’t associated with a Stripe account, the invitation also asks the new owner to create one. Your Dashboard displays a **Transfer pending** badge on the connected account’s email address until the new owner accepts the invitation.

## Cancel a pending ownership transfer 

You can cancel a pending ownership transfer invitation in your platform’s Dashboard.

Open the connected account’s details page in your Dashboard and choose either option:

- Click the overflow menu (⋯) and select **Cancel ownership transfer**.
- In the account profile section, click the **Transfer pending** badge next to the owner’s email address and select **Cancel transfer**.
