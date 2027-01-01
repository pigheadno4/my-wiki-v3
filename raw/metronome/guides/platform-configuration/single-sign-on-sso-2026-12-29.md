<!-- Source URL: https://docs.metronome.com/guides/platform-configuration/single-sign-on-sso.md -->
<!-- Fetched: 2026-12-29 -->
<!-- Discovery: llms.txt,sitemap.xml -->

---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://docs.metronome.com/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://docs.metronome.com/llms.txt
> Use this file to discover all available pages before exploring further.

# Single sign-on (SSO)

Single sign-on (SSO) allows team members to access Metronome with the same identity or service providers they use to authenticate within their own organization or external services. This means that your team can log into Metronome using your corporate sign-in process (for example, using a corporate Gmail account), instead of needing to create a new username and password.

Metronome supports SSO with the [SAML 2.0](https://en.wikipedia.org/wiki/SAML_2.0) protocol, both for service provider initiated authentication (default) and identity provider initiated authentication (enabled on request). This is supported by most common service provider and identity management services, including ADFS, Azure, Google, Okta, OneLogin, Ping Identity, and SecureAuth. Metronome SSO also handles user provisioning between your Identity Provider (IdP) and your Metronome instance.

## User management with SSO

> [!NOTE]
>
> **REMOVE USERS**
>
> With SSO, access to Metronome is controlled by your identity provider. If a user is removed from Metronome access on your end, that user can no longer log in. Metronome still shows metadata about all users on the [Team Settings](https://app.metronome.com/settings/team) page, including the role each user had during their last log in.

> [!WARNING]
>
> **IDP INITIATED SSO**
>
> By default, Metronome does not enable Identity Provider–initiated Single Sign-on (IdP-Initiated SSO).
>
> In this flow, Metronome receives a SAML response from your IdP without a corresponding sign-in request, so it cannot verify that the user initiated the sign-in. This creates a risk of login cross-site request forgery (CSRF), in which an attacker could cause Metronome to establish a session in the user’s browser under the attacker’s identity without the user’s knowledge.
>
> Instead, we recommend adding a hyperlink tile to your IdP (using the Metronome logo below, and the link we'll provide you) to kick off an SP-initiated login; this has the same UX as the IdP-initiated login, without the security risk.
>
> If you prefer to use IdP-Initiated SSO, please indicate this in your support request and Metronome will enable this flow.

To set up SSO:

1. Request SSO via the [Metronome support portal](https://app.metronome.com/support). Metronome will provide you with these values:

   * Assertion Consumer Service (ACS) URL
   * Metronome Entity ID
   * Metronome logo (used for the tile within your identity provider)

   ![Metronome logo for identity provider tile](https://mintcdn.com/metronome-b35a6a36/6if9PTT3bhq2Y_oJ/images/docs/guides/platform-configuration/metronome-sso-logo.jpg?fit=max\&auto=format\&n=6if9PTT3bhq2Y_oJ\&q=85\&s=0e8e3f9bffb15e57c17e2a93a12620e7)

2. Use these values to generate an Identity Provider URL (Single Sign-On Service URL) and an X509 signing certificate (in PEM or CER format).

3. Provide Metronome with the Identity Provider URL and X509 signing certificate. Metronome then creates a connection between your Identity Provider and the Metronome environment.

4. For the following attributes, provide Metronome with the equivalent attribute name in your claims:

   * `name` or `firstName lastName`

   * `email`

5. Once Metronome has the correct attribute mapping above, we conduct a few final tests with you to ensure SSO works. Once this has been verified your account will be switched over to SSO and your email domain is registered so that all logins route through your identity provider.

## Enforcing SSO

Once you have SSO enabled, it is the only way to log in for anyone with an email address on your domain. Metronome registers your email domain as part of the cutover, so a user who tries to log in with a username and password is automatically redirected to your identity provider instead.

Metronome also disables the manual creation of users when SSO is enabled, so every user is provisioned through your identity provider. If you need to grant access to people outside your domain—contractors, for example—submit a request via the [Metronome support portal](https://app.metronome.com/support) and we can leave manual user creation enabled for your account.
