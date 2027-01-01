<!-- Source URL: https://docs.stripe.com/get-started/account/sso/onelogin -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Single sign-on with OneLogin

Learn how to set up single sign-on in the Dashboard with OneLogin.

Stripe supports single sign-on (SSO), so your team can authenticate to Stripe through your identity provider (IdP) instead of using separate Stripe passwords.

Your role assignment setting determines how you manage roles for your Stripe accounts or [organization](https://docs.stripe.com/get-started/account/orgs/sso.md):

- **Identity provider**: Manage team roles in your IdP. Stripe assigns roles from the SAML assertion your IdP sends at sign-in. Changes to roles in your IdP take effect in Stripe after the team member signs in to the Dashboard again using the updated SAML assertion.
- **Stripe Dashboard**: Manage team roles directly in Stripe. You can use this option even when SSO login is **Required**. See [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/onelogin.md#assign-roles-stripe-dashboard).

## Set up SSO 

To integrate your Stripe account with your IdP, complete three steps:

1. [Prove ownership of the domains](https://docs.stripe.com/get-started/account/sso/onelogin.md#proving-domain-verification) that your team uses to sign in to the Dashboard.
2. [Configure OneLogin](https://docs.stripe.com/get-started/account/sso/onelogin.md#configuring-your-identity-provider) to work with Stripe.
3. [Configure Stripe](https://docs.stripe.com/get-started/account/sso/onelogin.md#configure-stripe) to work with OneLogin.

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

## Configure OneLogin

> There isn’t an official Stripe SAML connector in OneLogin yet. The only available Stripe app is for password-based authentication. Don’t use the password-based authentication for SAML.

1. Create a new application to represent the relationship between OneLogin and the Stripe Dashboard. To do so, go to the **Applications** page, and select **Add App**.
2. Find the **SAML Test Connector (IdP w/ attr w/ sign response)** app.

1. Select **Save**, and go to the **Configuration** section. Then, enter the following values:
   - **Audience**: `https://dashboard.stripe.com/saml/metadata`
   - **Recipient**: `https://dashboard.stripe.com/login/saml/consume`
   - **Consumer URL Validator**: `https://dashboard.stripe.com/login/saml/consume`
   - **Consumer URL**: `https://dashboard.stripe.com/login/saml/consume`
2. Select **SSO** on the side panel, and set the **Signature Algorithm** to `SHA-256`.
3. Save your configuration changes by selecting **Save**.

### Assign roles to your team

You can assign Stripe roles to your users through OneLogin using SAML assertions, or directly in the Stripe Dashboard. The steps below cover the OneLogin approach. To use the Stripe Dashboard instead, see [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/onelogin.md#assign-roles-stripe-dashboard).

To authenticate a team member to Stripe and assign them roles, configure OneLogin to send the roles in the SAML assertions.

1. Go to the **Parameters** section, and create a new **Field**
   - Set the **Field name** to `Stripe-Role-`. This identifies which account you sign in to.
   - Select **Include in SAML assertion**.
2. In the next form, select the [Dashboard role](https://docs.stripe.com/get-started/account/teams/roles.md) you want your users to have by default. Select **Macro**, and input the desired default role in the field below
![](https://b.stripecdn.com/docs-statics-srv/assets/onelogin_new_parameter.0496199d3b37eca3ade10c4200adb7a2.png)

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

> #### Support for multiple Stripe accounts
> 
> Repeat the previous step and add a **parameter** for each additional Stripe account. Select **Add parameter**, use the current account’s token for the **Field name** and choose the role you want your users to have by default.
> 
> You can find the list of account tokens in the **Accounts** section of your [Personal details](https://dashboard.stripe.com/settings/user) settings.
> 
> ![](https://b.stripecdn.com/docs-statics-srv/assets/onelogin_multiple_accounts.881062c75df59f146f915201ac14cc0a.png)
> 
> 

1. Go to the **Users** tab. Here, you can assign team members to your application. You can also configure which roles a user obtains at sign-in.
2. Select the **User** you want to edit. Then, go to **Applications** on the side panel.
3. In the next modal that opens, you can configure the roles that a user obtains when they sign in. To use multiple roles, add a semicolon after each role. In the following example, the user obtains the `analyst` and the `developer` role when they sign in.
![](https://b.stripecdn.com/docs-statics-srv/assets/onelogin_user_parameters.1a0e52025623a3a6e194de3f0b37dffb.png)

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

Next, configure your Stripe account to connect to your identity provider from the [Single sign-on (SSO)](https://dashboard.stripe.com/settings/security/sso) page.

To configure Stripe to connect to your identity provider, you need:

- **Issuer ID**: An identifier of your identity provider.
- **Identity provider URL**: The URL of your identity provider that your team members are redirected to, so they can authenticate.
- **Identity provider certificate**: The X.509 certificate that your identity provider signs assertions with.

### Find these values in your identity provider

In OneLogin, you can find these values by navigating to the **SSO** tab of [your application](https://docs.stripe.com/get-started/account/sso/onelogin.md#configuring-your-identity-provider).

| Name of property in Stripe | Name of property in OneLogin |
| --- | --- |
| Issuer ID | Issuer URL |
| Identity provider URL | SAML 2.0 Endpoint (HTTP) |
| Identity provider certificate | X.509 certificate (click **View Details**) |
![](https://b.stripecdn.com/docs-statics-srv/assets/onelogin_sso_parameters.d0dce86d4dd82e95c9598f0dc922405e.png)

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
