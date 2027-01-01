<!-- Source URL: https://docs.stripe.com/get-started/account/sso/other -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Single sign-on with a SAML identity provider

Learn how to set up single sign-on in the Dashboard with a SAML identity provider.

Stripe supports single sign-on (SSO), so your team can authenticate to Stripe through your identity provider (IdP) instead of using separate Stripe passwords.

Your role assignment setting determines how you manage roles for your Stripe accounts or [organization](https://docs.stripe.com/get-started/account/orgs/sso.md):

- **Identity provider**: Manage team roles in your IdP. Stripe assigns roles from the SAML assertion your IdP sends at sign-in. Changes to roles in your IdP take effect in Stripe after the team member signs in to the Dashboard again using the updated SAML assertion.
- **Stripe Dashboard**: Manage team roles directly in Stripe. You can use this option even when SSO login is **Required**. See [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/other.md#assign-roles-stripe-dashboard).

## Set up SSO 

To integrate your Stripe account with your IdP, complete three steps:

1. [Prove ownership of the domains](https://docs.stripe.com/get-started/account/sso/other.md#proving-domain-verification) that your team uses to sign in to the Dashboard.
2. [Configure your SAML identity provider](https://docs.stripe.com/get-started/account/sso/other.md#configuring-your-identity-provider) to work with Stripe.
3. [Configure Stripe](https://docs.stripe.com/get-started/account/sso/other.md#configure-stripe) to work with your SAML identity provider.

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

## Configure your SAML identity provider

> Stripe supports SSO with the SAML 2.0 protocol. Any identity provider that supports SAML 2.0 should work with Stripe.

To configure your identity provider, create an application (wording might vary by identity provider) to represent the relationship between your identity provider and Stripe.

Within this application, set the following values.

- **Security settings**: Configure your signature algorithm to `RSA-SHA256`, and your digest algorithm to `SHA256`. We enforce this for security reasons because *SHA-256* is the industry-standard hashing algorithm.

- **SSO URL** or **Assertion Consumer Service URL**: This value represents which URL your identity provider redirects your team back to after they authenticate. Set this to `https://dashboard.stripe.com/login/saml/consume`.

- **Audience URI** or **Entity ID**: This value represents an ID for the Stripe Dashboard within your identity provider. Set this to `https://dashboard.stripe.com/saml/metadata`.

- **RelayState**: This value represents where to redirect the team member after they authenticate. The URL must be relative (for example, `/payments`) and is only set in IdP-initiated login.

- **Name ID**: This value represents the team member that’s authenticating (that is, the subject of the SAML assertion), and it must be the team member’s email address.

```xml
<saml2:NameID Format="urn:oasis:names:tc:SAML:1.1:nameid-format:emailAddress">{{ USER_EMAIL }}</saml2:NameID>
```

You can assign Stripe roles to your users through your identity provider using SAML attribute statements, or directly in the Stripe Dashboard. The steps below cover the identity provider approach. To use the Stripe Dashboard instead, see [Assign roles in the Stripe Dashboard](https://docs.stripe.com/get-started/account/sso/other.md#assign-roles-stripe-dashboard).

- **Attribute statements for team roles**: You can send multiple roles in the SAML assertion as either a semicolon-separated list in a single SAML attribute or as a multi-value SAML attribute.

```xml
<saml2:AttributeStatement>
  <saml2:Attribute Name="Stripe-Role-" NameFormat="urn:oasis:names:tc:SAML:2.0:attrname-format:basic">
    <saml2:AttributeValue>role_id_1; role_id_2</saml2:AttributeValue>
  </saml2:Attribute>
</saml2:AttributeStatement>
```

```xml
<saml2:AttributeStatement>
  <saml2:Attribute Name="Stripe-Role-" NameFormat="urn:oasis:names:tc:SAML:2.0:attrname-format:basic">
    <saml2:AttributeValue>role_id_1</saml2:AttributeValue>
    <saml2:AttributeValue>role_id_2</saml2:AttributeValue>
  </saml2:Attribute>
</saml2:AttributeStatement>
```

The `Name` attribute of the `saml2:Attribute` element identifies which Stripe account to authenticate your team member to.

The value of `role_id` represents the [Dashboard role](https://docs.stripe.com/get-started/account/teams/roles.md) of the team member. The team member’s role per account must be included as an attribute statement in any assertion that you send to Stripe.

Include a `saml2:Attribute` element per Stripe account to authenticate a team member for multiple Stripe accounts.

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

To support multiple Stripe accounts, add a `saml2:Attribute` element per account.

```xml
<saml2:AttributeStatement>
  <saml2:Attribute Name="Stripe-Role-account-token-1" NameFormat="urn:oasis:names:tc:SAML:2.0:attrname-format:basic">
    <saml2:AttributeValue>view_only
    </saml2:AttributeValue>
  </saml2:Attribute>
  <saml2:Attribute Name="Stripe-Role-account-token-2" NameFormat="urn:oasis:names:tc:SAML:2.0:attrname-format:basic">
    <saml2:AttributeValue>view_only
    </saml2:AttributeValue>
  </saml2:Attribute>
</saml2:AttributeStatement>
```

You can find the list of account tokens in the *Accounts* section of your [Personal details](https://dashboard.stripe.com/settings/user) settings.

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
- **Identity provider certificate**: The X.509 certificate that your identity provider uses to sign assertions.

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
