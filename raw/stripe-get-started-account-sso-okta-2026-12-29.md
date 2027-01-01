<!-- Source URL: https://docs.stripe.com/get-started/account/sso/okta -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Single sign-on with Okta

Learn how to set up single sign-on in the Dashboard with Okta.

Stripe supports single sign-on (SSO), so your team can authenticate to Stripe through your identity provider (IdP) instead of using separate Stripe passwords.

Your role assignment setting determines how you manage roles for your Stripe accounts or [organization](https://docs.stripe.com/get-started/account/orgs/sso.md):

- **Identity provider**: Manage team roles in your IdP. Stripe assigns roles from the SAML assertion your IdP sends at sign-in. Changes to roles in your IdP take effect in Stripe after the team member signs in to the Dashboard again using the updated SAML assertion.
- **Stripe Dashboard**: Manage team roles directly in Stripe. You can use this option even when SSO login is **Required**. See [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/okta.md#assign-roles-stripe-dashboard).

## Verify domain ownership

A domain is the portion of an email address after the `@` symbol (such as `kavholm.com`). You must configure SSO for each of your business’s email domains. To verify domain ownership:

1. Go to [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso) in the Stripe Dashboard, and click **+ Add domain** to view your account’s unique verification code. 
   ```
       stripe-verification=4242424242424242424242
   ```
2. Add the verification code as a `TXT` record to your Domain Name System (DNS) provider.
3. Return to the Stripe Dashboard, and click **Save and verify**. Depending on your DNS provider, it can take 24 hours or more to verify your domain.
4. After successful verification, don’t delete the `TXT` record from your DNS provider. If you delete it, you might lose access to the Dashboard because Stripe frequently checks the DNS records of your domain.

> #### Multiple Stripe accounts support
> 
> If you’re configuring SSO for multiple Stripe accounts, we recommend creating an [organization](https://docs.stripe.com/get-started/account/orgs.md) to centrally configure SSO across all of your accounts.

## Supported features

The Stripe Dashboard SAML integration with Okta supports the following features:

- **SP-initiated SSO**: Users sign in from the Stripe Dashboard sign-in page, which redirects them to Okta for authentication.
- **IdP-initiated SSO**: Users click the Stripe tile in the Okta dashboard and are signed in to the Stripe Dashboard.
- **Just-in-time (JIT) provisioning**: Stripe automatically creates a user account the first time a user signs in through SSO.
- **Role assignment**: Assign Stripe roles to users through Okta using SAML attribute statements, or directly in the Stripe Dashboard. See [Assign Stripe roles](https://docs.stripe.com/get-started/account/sso/okta.md#assign-stripe-roles).

## Configure Okta

#### Okta catalog app

The Okta Integration Network (OIN) includes a prebuilt Stripe app with SAML settings configured for the Stripe Dashboard.

### Find and add the app

1. Open and sign in to the Okta Admin Console.
2. In the left navigation pane, go to **Applications** > **Applications**.
3. Click **Browse App Integration Catalog**.
4. Search for **Stripe** and select the **Stripe** app from the results.
5. Click **Add Integration**.
6. Enter a **Label** for the app (for example, `Stripe`), then click **Done**.

#### Custom SAML app

Create a custom SAML app integration in Okta to represent the relationship between the Stripe Dashboard and Okta:

1. Open and sign in to the Okta Admin Console.
2. In the left navigation pane, go to **Applications** > **Applications**.
3. Click **Create App Integration** > **SAML 2.0** > **Next**.
4. Enter an **App name** (for example, `Stripe Integration`), then click **Next**.
5. Configure your SAML settings in Okta:
   - For **Single sign-on URL**, add the value: `https://dashboard.stripe.com/login/saml/consume`.
   - For **Audience URI**, add the value: `https://dashboard.stripe.com/saml/metadata`.
   - For **Name ID format**, select `EmailAddress`.
   - For **Application username**, select `Email`.
6. Next, click **Show Advanced Settings**:
   - For **Signature Algorithm**, select `RSA-SHA256`.
   - For **Digest Algorithm**, select `SHA256`.
7. Click **Next**, then select **This is an internal app that we created** for **App type**.
8. Click **Finish**.

## Assign Stripe roles

You can assign Stripe roles to your users through Okta using SAML attribute statements, or directly in the Stripe Dashboard. The steps below cover the Okta approach. To use the Dashboard instead, see [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/okta.md#assign-roles-stripe-dashboard).

### Assign roles through Okta 

Assign roles by creating attribute statements in your Stripe app in Okta. Stripe roles give users different degrees of access to the Stripe Dashboard. An attribute statement consists of two components. The `name` represents the Stripe account where you want to assign roles. The `value` represents the roles you want to assign to the Stripe account. You can have different roles in a single account or across multiple accounts in an [organization](https://docs.stripe.com/get-started/account/orgs/sso.md).

Stripe supports the following roles. Some of these roles are only available if your account uses the applicable Stripe product. For more information, see [User roles supported by Stripe](https://docs.stripe.com/get-started/account/teams/roles.md).

| Role | Value |
| --- | --- |
| Administrator | `admin` |
| Analyst | `analyst` |
| Cardholder | `cardholder` |
| Connect Onboarding Analyst | `connect_onboarding_analyst` |
| Connect Risk Analyst | `connect_risk_analyst` |
| Data Migration Specialist | `data_migration_specialist` |
| Developer | `developer` |
| Dispute Analyst | `dispute_analyst` |
| Financial Connections Specialist | `financial_connections_specialist` |
| IAM Admin | `iam_admin` |
| Identity Analyst | `identity_analyst` |
| Identity View only | `identity_view_only` |
| Issuing Support Agent | `issuing_support_agent` |
| Opal View only | `opal_view_only` |
| Refund Analyst | `refund_analyst` |
| Sandbox Administrator | `sandbox_admin` |
| Sandbox User | `sandbox_user` |
| Super Administrator | `super_admin` |
| Support Associate | `support_associate` |
| Support Communications | `support_communications` |
| Support Specialist | `support_specialist` |
| Tax Analyst | `tax_analyst` |
| Terminal Specialist | `terminal_specialist` |
| Top-up Specialist | `topup_specialist` |
| Transfer Analyst | `transfer_analyst` |
| View only | `view_only` |

#### Create a custom role attribute

1. In the left navigation pane, go to **Directory** > **Profile Editor**.
2. Click the name of your Stripe app, then click **Add Attribute**.
3. Set **Data type** to `String Array`.
4. For **Display name**, enter `Stripe Roles`.
5. For **Variable name**, enter `stripe_roles`.
6. Select **Define enumerated list of values**, then add an attribute member for each Stripe role you want to assign to your users. For example, Display name: `Administrator`, Value: `admin`.
   > Make sure to assign at least one user or group the `super_admin` role. This ensures your organization receives important notifications about your account health. Only users with the Super Admin role can make changes to your account structure, close the account, or change the default bank account.
7. For **Attribute required**, select **Yes**.
8. For **Attribute type**, select **Group**.
9. For **Group Priority**, select **Combine values across groups**. Select this if you want to assign a user multiple roles across multiple Stripe accounts.
10. Click **Save**, and copy the variable name of the attribute you created for later use.
![](https://b.stripecdn.com/docs-statics-srv/assets/okta_profile_editor_add_attribute_enum.54a4493a2d8c5f344b6efd7eeeea7d1f.png)

#### Create a group of users

1. In the left navigation pane, go to **Directory** > **Groups**.
2. Click **Add group**, enter a group name (such as Super Admins in Stripe), then click **Save**.
3. In the group list, click the name of your group, then click **Assign people**.
4. Add users by searching for their first name, primary email address, or username.

#### Grant the group access to the Stripe app

1. Click the **Applications** tab > **Assign applications**.

2. Next to the name of your Stripe app, click **Assign**.

3. Select any Stripe roles you want to give to the group, then click **Save and go back** > **Done**. This assigns the roles to all the users in this group. All the users in this group can sign in to Stripe, and their role is automatically set to the value you set.
![](https://b.stripecdn.com/docs-statics-srv/assets/okta_group_assign_role.b5ea106d2ac34805328b0cc6b0139707.png)
   
   If a user belongs to multiple groups, Okta combines the roles assigned across all the groups. For example, if a user belongs to the following groups:

   - `IAM Group`
   - `Stripe Admin Group`
   - `Stripe Developer Group`

   Then, they’re assigned the roles from all of the groups:
![](https://b.stripecdn.com/docs-statics-srv/assets/okta_application_role_groups_combination.cfacba3c3b8508cea17b4715e48ebc43.png)

#### Update the value of your attribute statement

1. In the left navigation pane, go to **Applications**, then click your Stripe app.
2. Click the **Sign On** tab > **Attribute statements** > **Show legacy configuration** > **Edit**.
3. In the **Profile attribute statements** section, assign a dynamic role to a user:
   - For **Name**, enter the Stripe account ID. Use the format `Stripe-Role-<account-id>`. For example, if the account ID is `acct_1JgxGwHIzIlFIyZf`, enter the name `Stripe-Role-acct_1JgxGwHIzIlFIyZf`. For a list of account IDs, go to the **Accounts** section in your [Personal details](https://dashboard.stripe.com/settings/user) settings in the Stripe Dashboard.
   - For **Name format**, select `Basic`.
   - For **Value**, enter `appuser.<variable-name>`. If you didn’t save the variable name, go to **Directory** > **Profile Editor**, click your Stripe app, and use the variable name next to the applicable attribute. For example, `appuser.stripe_roles`.
4. Click **Save**. This tells Okta to send an attribute statement with each assertion for the account and role.

#### (Optional) Assign roles in multiple Stripe accounts

To assign roles across multiple Stripe accounts, create a separate attribute statement in your app for each of your accounts.
![](https://b.stripecdn.com/docs-statics-srv/assets/okta_attribute_statements.a47d2038dac4ba22095679d46d3e2639.png)

#### (Optional) Assign roles in your organization

If you use [Organizations](https://docs.stripe.com/get-started/account/orgs.md), grant team members access to your organization by assigning roles in your organization. [Organization-level roles](https://docs.stripe.com/get-started/account/orgs/team.md#organization-account-roles) grant access to the Organization, as well as all of the accounts within it.

1. Find your `organization-id` in Stripe by account switching to your organizations and navigating to **Settings > Organizations management**.
2. In Okta, in your app’s list of **Attribute Statements**, create an attribute statement using the format `Stripe-Role-<organization-id>`.

### Assign roles in the Stripe Dashboard 

You can manage Dashboard roles directly in Stripe instead of through your identity provider. Existing role assignments carry over when you switch. No users lose access.

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso).
2. Click **Configure role assignment**.
3. Change the role assignment preference from **Identity provider** to **Stripe Dashboard**.

After switching, manage team roles from **Settings** > **Team and security** > [Team](https://dashboard.stripe.com/settings/team).

If you use SCIM, you can also sync groups from your identity provider to Stripe and assign Dashboard roles to those groups. When group membership changes in your IdP, Stripe access updates automatically. See [Set up group-based role assignment](https://docs.stripe.com/get-started/account/sso/group-role-assignments.md).

> #### Switching back to IdP-managed roles can lock out your team
> 
> If you revert role assignment from **Stripe Dashboard** back to **Identity provider** while SSO login is **Required**, team members with missing or incorrect SAML role attributes can be locked out, including administrators. They can’t sign in through SSO, and **Required** mode prevents them from signing in with email and password. For help restoring access, see [Troubleshoot SSO lockouts](https://docs.stripe.com/get-started/account/sso/troubleshooting.md#locked-out-of-the-dashboard).

## Configure Stripe

To configure Stripe with SSO:

### Retrieve the following values from Okta

1. Open the Okta admin portal.
2. In the left navigation pane, go to **Applications**, then select your Stripe app.
3. Click the **Sign On** tab > **View SAML Setup Instructions** to open a page that displays the following values:
   - **Identity provider Issuer**: An identifier of your identity provider.
   - **Identity provider single Sign-On URL**: The URL of your identity provider that your users are redirected to, so they can authenticate.
   - **X.509 Certificate**: The X.509 certificate that your identity provider uses to sign assertions.

### Configure your Stripe account to connect with Okta

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso).

2. Next to the domain name, click **Edit Configuration**.

3. Provide info for your identity provider:

   - For **Identity provider URL**, enter the value for **Identity provider single Sign-On URL** in Okta.
   - For **Issuer ID**, enter the value for **Identity provider Issuer** in Okta.
   - For **Identity provider certificate**, enter the value for **X.509 Certificate** in Okta.

4. Click **Continue**.

5. Enter an email address to use for testing and click **Continue** again to open a new window to test your configuration.

6. Exit this window, and return to the original window.

7. If you pass the test, click **Continue**.

   If the test fails, refer to [Troubleshoot SSO](https://docs.stripe.com/get-started/account/sso/troubleshooting.md), and address the reported issues in your Stripe app in Okta.

8. Select SSO enforcement. You can choose between **Off**, **Optional**, or **Required**. You can change the enforcement type later.

9. Click **Save**.

## Authenticate with SSO

After you finish configuring SSO, inform your users that they can sign in with any of these methods:

### Stripe sign-in page 

Users can go to the [Stripe sign-in page](https://dashboard.stripe.com/login), enter their email, then select **Sign in with SSO**.

If a user has access to multiple accounts, Stripe authenticates them with the default account connected to the user. If a user only has access to SAML accounts, or doesn’t have access to any accounts, Stripe redirects them to the IdP, regardless of the contents in the password field.

### IdP-initiated login 

To use IdP-initiated login, your [IdP needs to support service provider-initiated login](https://docs.stripe.com/get-started/account/sso/troubleshooting.md). Verify whether this is possible in your IdP’s documentation.

### SSO URL 

Use the following login URL with your domain to directly sign in to your account with SSO. This URL includes the domain and account you want to use for SSO authentication. If you change the account token at the end of the URL, it authenticates you against a different account.

```
https://dashboard.stripe.com/login/saml_direct/domain/{{YOUR_DOMAIN}}/merchant/{{ACCOUNT_ID}}
```

> #### Support for multiple Stripe accounts
> 
> If you’re configuring SSO for multiple Stripe accounts, first create an [organization](https://docs.stripe.com/get-started/account/orgs.md) to centrally configure SSO across all of your accounts. You can change the account token at the end of the SSO URL to authenticate against another account. You can find the list of account tokens in the **Accounts** section of your [Personal details](https://dashboard.stripe.com/settings/user) settings.
> 
> **Multiple IdP connections:** If you have multiple Stripe businesses with multiple IdP settings (for example, different SAML endpoints or issuer IDs) but share the same domain, we recommend using login URLs.

## Revoke team member access 

You can revoke a team member’s access using either active or passive methods.

### Actively revoke access with an assertion

Send Stripe an assertion from your identity provider to grant a team member access to specific Stripe accounts. This also lets you revoke a team member’s access. To revoke access for a team member, assign them a role of `none` for the Stripe account whose access you want to revoke. For example:

```xml
<saml2:Attribute Name="Stripe-Role-STRIPE-ACCOUNT-ID" NameFormat="urn:oasis:names:tc:SAML:2.0:attrname-format:basic">
  <saml2:AttributeValue>none
  </saml2:AttributeValue>
</saml2:Attribute>
```

> You can’t revoke access for the owner of a Stripe account.

### Passively revoke access with enforcement mode

When **enforcement mode** is set to **Required**, only team members who can authenticate with your identity provider can access your Stripe account. In **Required** mode, you can revoke a team member’s access to a Stripe account by preventing your identity provider from authenticating them. In the Stripe Dashboard, set SSO to **Required** in [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso).

## Rotate identity provider certificate 

Follow these steps to rotate the primary signing certificate for your SSO domain in Okta. This process ensures that you can test the new certificate before you make it the primary.

### Generate a new certificate 

Create a new certificate to replace your existing primary certificate:

1. Open your Stripe application in Okta.
2. Go to **Sign On** tab.
3. Under **SAML Signing Certificates**, click **Generate new certificate**.
4. For the newly created certificate, click the **Actions** menu and select **Download certificate**.

### Add the new certificate in Stripe 

Add the new certificate as a secondary certificate in Stripe:

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > **Single sign-on (SSO)**.
2. Select the domain from the list for which you want to rotate the certificate.
3. Click **Add** in the certificate section.
4. Copy and paste the downloaded certificate.
5. Click **Continue** to add the new certificate.

### Activate the new certificate 

Make the new certificate active in Okta:

1. Open your Stripe application in Okta.
2. Go to **Sign On** tab.
3. Under **SAML Signing Certificates**, click the **Actions** menu for the new certificate and select **Active**.
4. Verify that the certificate status changes to active.

### Test the new certificate 

Make sure that users can sign in by using SSO with the new certificate:

1. Sign out of both the Stripe Dashboard and Okta.
2. Use SSO to sign in again and check for errors.

### Set the new certificate as primary 

Make the new certificate primary in Stripe:

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > **Single sign-on (SSO)**.
2. Select the domain from the list for which you want to rotate the certificate.
3. Click the overflow menu of the secondary certificate and select **Set as primary**.
4. Verify that the new certificate displays the primary label.

After completing these steps, you can optionally delete the old certificate by clicking the overflow menu and selecting **Delete**.

## See also

- [Troubleshoot SSO](https://docs.stripe.com/get-started/account/sso/troubleshooting.md)
