<!-- Source URL: https://docs.stripe.com/get-started/account/sso -->
<!-- Fetched: 2026-11-07 -->
<!-- Discovery: reconciled llms.txt,sitemap.xml -->

# Single sign-on (SSO)

Configure authentication for access to the Stripe Dashboard with an identity provider.

Single sign-on (SSO) allows your team to sign in through an identity provider (IdP) using one set of credentials to access multiple applications, such as Stripe. Enabling SSO for your team increases security and centralizes how they sign in to Stripe. Stripe supports Security Assertion Markup Language (SAML) 2.0, so your IdP can manage the creation of user accounts (team members), as well as authentication and authorization during sign-in. Any identity provider that supports SAML 2.0 works with Stripe.

> #### Security incidents
> 
> If your identity provider (IdP) is compromised, unauthorized parties could access your Stripe account. You’re responsible for mitigating your exposure to security incidents by evaluating your security needs and implementing the necessary security protocols and controls.

## Set up SSO with an identity provider

[Okta](https://docs.stripe.com/get-started/account/sso/okta.md): Learn how to set up single sign-on in the Dashboard with Okta.

[Entra ID](https://docs.stripe.com/get-started/account/sso/entra-id.md): Learn how to set up single sign-on in the Dashboard with Entra ID (formerly known as Azure AD).

[Google Workspace](https://docs.stripe.com/get-started/account/sso/google-workspace.md): Learn how to set up single sign-on in the Dashboard with Google Workspace.

[OneLogin](https://docs.stripe.com/get-started/account/sso/onelogin.md): Learn how to set up single sign-on in the Dashboard with OneLogin.

[Other](https://docs.stripe.com/get-started/account/sso/other.md): Learn how to set up single sign-on in the Dashboard with a different identity provider.

## Additional resources

[Consolidate SSO](https://docs.stripe.com/get-started/account/orgs/sso-consolidation.md): Learn how to consolidate single sign-on (SSO) settings across multiple accounts.

[Troubleshoot SSO](https://docs.stripe.com/get-started/account/sso/troubleshooting.md): Learn how to resolve failed configuration checks when setting up SSO.

## Supported features 

Stripe supports the following SSO features:

- **SSO configuration options**: Configure Stripe accounts to either mandate SSO for all users or allow sign-in using SSO or email and password.
- **Just-in-time account creation**: Automatically create new Stripe accounts for users without existing access upon their first SSO sign-in.
- **Granular Dashboard roles**: Assign granular [user roles](https://docs.stripe.com/get-started/account/teams/roles.md) through your IdP or directly in the Stripe Dashboard.
- **IdP-initiated SSO**: Authenticate directly from an IdP’s website or browser extension.
- **Service provider-initiated SSO**: Initiate SSO sign-in directly from the Stripe [sign-in page](https://dashboard.stripe.com/login).
- **System for Cross-domain Identity Management (SCIM)**: [SCIM](https://docs.stripe.com/get-started/account/sso/scim.md) is a protocol that an IdP can use to synchronize user identity lifecycle processes (for example, provisioning and deprovisioning access, and populating user details) with the service provider, such as Stripe.

### Limitations

Stripe doesn’t support the following SSO features:

- **User deletion in SAML**: When users aren’t managed through SCIM, Stripe doesn’t receive immediate notifications if user access is revoked in the IdP. If users attempt to sign in through SSO after their session expires, Stripe revokes their access. To remove access immediately, you can delete users from your [Team settings](https://dashboard.stripe.com/settings/team) or enable SCIM user provisioning.
