<!-- Source URL: https://docs.stripe.com/get-started/account/sso/google-workspace -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Single sign-on with Google Workspace

Learn how to set up single sign-on in the Dashboard with Google Workspace.

Stripe supports single sign-on (SSO), so your team can authenticate to Stripe through your identity provider (IdP) instead of using separate Stripe passwords.

Your role assignment setting determines how you manage roles for your Stripe accounts or [organization](https://docs.stripe.com/get-started/account/orgs/sso.md):

- **Identity provider**: Manage team roles in your IdP. Stripe assigns roles from the SAML assertion your IdP sends at sign-in. Changes to roles in your IdP take effect in Stripe after the team member signs in to the Dashboard again using the updated SAML assertion.
- **Stripe Dashboard**: Manage team roles directly in Stripe. You can use this option even when SSO login is **Required**. See [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/google-workspace.md#assign-roles-stripe-dashboard).

## Set up SSO 

To integrate your Stripe account with your IdP, complete three steps:

1. [Prove ownership of the domains](https://docs.stripe.com/get-started/account/sso/google-workspace.md#proving-domain-verification) that your team uses to sign in to the Dashboard.
2. [Configure Google Workspace](https://docs.stripe.com/get-started/account/sso/google-workspace.md#configuring-your-identity-provider) to work with Stripe.
3. [Configure Stripe](https://docs.stripe.com/get-started/account/sso/google-workspace.md#configure-stripe) to work with Google Workspace.

## Prove domain ownership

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

## Configure Google Workspace

> These instructions require changes in the [Google Workspace Admin console](https://admin.google.com/).

- To configure Google Workspace, create a new SAML application to represent the relationship between Google Workspace and the Stripe Dashboard. In the menu accessible at the top left, select **Apps**, and click **Web and mobile apps**.

![Create a new SAML application in Google Workspace](https://b.stripecdn.com/docs-statics-srv/assets/google_workspace_saml_apps.db133edbd1c04d8f0190a738ae5631b6.png)


- Click the **Add app** menu and select **Add custom SAML app**. On the **App details** screen, set the **App name** and any other parameters you need. Click **Continue**.

![Custom SAML app details](https://b.stripecdn.com/docs-statics-srv/assets/step-1.439c06d6540fd6ed1b4dd4fbdcd6aee9.png)


- Save the **SSO URL**, **Entity ID**, and download the certificate. You need these in [step 3](https://docs.stripe.com/get-started/account/sso/google-workspace.md#configure-stripe). Next, click **Continue**.

![Custom SAML Google Identity Provider detail](https://b.stripecdn.com/docs-statics-srv/assets/step-2.df4f42226695ba60fcad0b2edc588163.png)


- On the **Service Provider Details** screen, configure the following:

| Setting        | Value                                             |
| -------------- | ------------------------------------------------- |
| ACS URL        | `https://dashboard.stripe.com/login/saml/consume` |
| Entity ID      | `https://dashboard.stripe.com/saml/metadata`      |
| Name ID        | `Basic Information` and `Primary Email`           |
| Name ID Format | `EMAIL`                                           |

![Custom SAML service provider details](https://b.stripecdn.com/docs-statics-srv/assets/step-3.a57d2f453981a3eef89a5e611da90f69.png)


- Click **Continue** and then click **Finish** on the next screen to complete the SAML application setup.

You can assign Stripe roles to your users through Google Workspace using SAML attribute mappings, or directly in the Stripe Dashboard. The steps below cover the Google Workspace approach. To use the Dashboard instead, see [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/google-workspace.md#assign-roles-stripe-dashboard).

### Create a Google Workspace custom user attribute 

To authenticate a team member to Stripe, configure Google Workspace with the role they have in the Stripe Dashboard per Stripe account. To do this, create an **Attribute Mapping** from a Google Workspace user property to your SAML application, then create a custom user property in Google Workspace to store this information.

- In the admin console main menu at the top left, select **Directory**, and click **Users**.

![Manage custom attributes](https://b.stripecdn.com/docs-statics-srv/assets/custom-attributes.d0bf966eca081bddeb7b6b8b75def633.png)


- In the menu of the user list, click **More options** and select the **Manage custom attributes** item. In the top right, click **Add custom attribute**.

![Add custom attribute](https://b.stripecdn.com/docs-statics-srv/assets/add-attribute.83d3279f110085b942ede4a900a47429.png)


- Enter a **Category**, **Description**, and **Name** as needed. Select an **Info type** of `Text`, a **Visibility** of your choice, set **No. of values** to `Single Value`, then click **Add**.

![Add custom fields](https://b.stripecdn.com/docs-statics-srv/assets/custom-attribute.b318a94afeb67ce894a3db855ae9d436.png)


### Map user attributes to the Stripe Dashboard 

- After you create your custom user property, map that property to an attribute in the SAML assertions your application sends. To navigate back to your SAML application in the main menu, click the menu icon in the top left, select **Apps**, then **Web and mobile apps**.

- Choose your new application from the list, then click **Configure SAML attribute mapping** in the **SAML attribute mapping** section.

![Configure SAML attribute mapping](https://b.stripecdn.com/docs-statics-srv/assets/configure-attribute-mapping.04f876bd5c94c52b23d1109624398ccb.png)


- Add a row for each Stripe account you want to authenticate your team to, and click **Save**.
  - **Google Directory attributes** is the [custom field you configured](https://docs.stripe.com/get-started/account/sso/google-workspace.md#google-workspace-custom-attribute).
  - **App attribute** is the Stripe account to connect to. The format is `Stripe-Role-`. The account ID value is your currently signed-in account, such as: ****.

![Configure SAML attribute mapping details](https://b.stripecdn.com/docs-statics-srv/assets/configure-attribute-add-attributes.242476cdf7fba4a2ac77c0d70d8d6d88.png)


> #### Multiple Stripe accounts support
> 
> Add one **Attribute Mapping** per account.
> 
> ![Configure SAML multi attributes mapping](https://b.stripecdn.com/docs-statics-srv/assets/configure-attribute-multi-attributes.e186b3dfffe6f5511eef0544edde4d9b.png)
> 
> You can find the list of account tokens in the *Accounts* section of your [Personal details](https://dashboard.stripe.com/settings/user) settings.

### Assign roles to your team 

- After you set up your SAML application, enable it for your users. Click **Edit service** at the top right of the application details.

![Edit user access](https://b.stripecdn.com/docs-statics-srv/assets/edit-user-access.5892c2e5c3633e0fcd7e14bda98c4093.png)


- Select `ON for everyone`, and click **Save**.

![Enable Stripe app for everyone](https://b.stripecdn.com/docs-statics-srv/assets/enble-app-for-everyone.f4c155e872f2d49c644e5ae4af809d5a.png)


- For each team member, set a Stripe role on their User Information page in the Directory. Navigate there in the main menu by clicking **Directory**, then **Users**. Select the user you want to set a role for from the list, click **User Information**, and scroll down to your new attribute.

![Assign a Stripe role to users](https://b.stripecdn.com/docs-statics-srv/assets/users-assign-stripe-role.814b761e530f97eb5d234f7949323a9c.png)


- To assign **multiple roles** to a user at sign-in, you can add a semicolon after each role. For example, you can set the attribute as `analyst; developer`. In this case, the user obtains the `analyst` and the `developer` role when they sign in.

Stripe supports distinct Dashboard roles for each Stripe account. This allows team members to have the appropriate permissions for each account they have access to.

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

### Enter values from your identity provider

Configure your Stripe account to connect to your identity provider from the [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso) page.

To configure Stripe to connect to your identity provider, you need:

- **Issuer ID**: An identifier of your identity provider.
- **Identity provider URL**: The URL of your identity provider that your team members are redirected to, so they can authenticate.
- **Identity provider certificate**: The X.509 certificate that your identity provider uses to sign assertions.

### Find these values in your identity provider

If you don’t have these values from step 1, go to the [SAML application](https://docs.stripe.com/get-started/account/sso/google-workspace.md#configuring-your-identity-provider) you created earlier, select **Service Provider Details**, and click **Manage certificates**.

![Manage SAML app certificates](https://b.stripecdn.com/docs-statics-srv/assets/service-provider-details.198a2158954fa219c95834bbffc901de.png)


This opens a new window with the following information:

| Name of property in Stripe | Name of property in Google Workspace |
| --- | --- |
| Identity provider URL | SSO URL |
| Issuer ID | Entity ID |
| Identity provider certificate | Certificate 1 |

Download a copy of Certificate 1 to allow you to copy the certificate to Stripe.

#### Test your configuration

Before saving your settings, a test runs to validate your SSO integration. After you click **Test**, a window opens in your browser that redirects to your identity provider to sign in. After you sign in, the window automatically closes and test results display on the original page.

If the test succeeds, you can save the settings and select an enforcement mode. If the test fails, modify your configuration to address the issues reported and test the integration again.

#### Select an enforcement mode for SSO

When using SSO, you can choose from three enforcement modes. These affect which methods of authentication your team members can use.

| Mode | SSO authentication allowed | Regular authentication allowed |
| --- | --- | --- |
| Off | No | Yes |
| Optional | Yes | Yes |
| Required | Yes | No |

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

Follow these steps to rotate the primary signing certificate for your SSO domain in Google Workspace. This process ensures that you can test the new certificate before you make it the primary.

### Generate a new certificate 

Create a new certificate to replace your existing primary certificate:

1. Open your Stripe application in Google Workspace.
2. Go to **Service provider details**.
3. Click **Manage certificates** and select **Add certificate**.
4. Download the new certificate.

### Add the new certificate in Stripe 

Add the new certificate as a secondary certificate in Stripe:

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > **Single sign-on (SSO)**.
2. Select the domain from the list for which you want to rotate the certificate.
3. Click **Add** in the certificate section.
4. Copy and paste the downloaded certificate.
5. Click **Continue** to add the new certificate.

### Activate the new certificate 

Make the new certificate active in your IdP:

1. Open your Stripe application in Google Workspace.
2. Go to **Service provider details**.
3. In the certificate section, select the dropdown and choose the new certificate.
4. Click **Save**.
5. Verify that the new certificate is displayed as the selected one in the dropdown.

### Test the new certificate 

Make sure that users can sign in by using SSO with the new certificate:

1. Sign out of both Stripe and Google Workspace.
2. Use SSO to sign in again and check for errors.

### Set the new certificate as primary 

Make the new certificate primary in Stripe:

1. In the Stripe Dashboard, go to **Settings** > **Team and security** > **Single sign-on (SSO)**.
2. Select the domain from the list for which you want to rotate the certificate.
3. Click the overflow menu of the secondary certificate and select **Set as primary**.
4. Verify that the new certificate displays the primary label.

After completing these steps, you can optionally delete the old certificate by clicking the overflow menu and selecting **Delete**.
