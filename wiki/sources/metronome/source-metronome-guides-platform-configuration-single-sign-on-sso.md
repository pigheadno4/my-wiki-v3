---
title: "Metronome Single Sign-On (SSO)"
type: source
date_ingested: 2026-08-01
date_updated: 2026-12-29
canonical_url: "https://docs.metronome.com/guides/platform-configuration/single-sign-on-sso"
original_format: webpage
raw_files:
  - "metronome/guides/platform-configuration/single-sign-on-sso-2026-12-29.md"
  - "metronome/guides/platform-configuration/single-sign-on-sso-2026-07-13.md"
tags: [metronome, sso, saml, identity-provider, user-provisioning, access-control, platform-configuration]
---

## December 29, 2026 · Single sign-on (SSO)

At SSO cutover, Metronome registers your email domain and redirects anyone on that domain who tries a username and password to your identity provider. SAML 2.0 sign-in starts at the service provider by default.

- Request SSO through the Metronome support portal. Send Metronome your identity provider (IdP) URL and X509 signing certificate, provide name and email claim mappings, and verify sign-in with Metronome before cutover.
- To enable IdP-initiated SSO, specify it in your support request. An unsolicited SAML response prevents Metronome from verifying that the user initiated sign-in, creating a login CSRF risk. Metronome recommends an IdP tile that links to the service-provider-initiated flow.
- Enabling SSO disables manual user creation by default. For people outside your domain, ask support to keep manual creation enabled for your account.

On 2026-07-13, the guide documented both initiation paths, directed readers to a representative and said existing password logins ceased after verification (lines 13, 25, 41). On 2026-12-29, it directs readers to the support portal, identifies service-provider initiation as the default and IdP initiation as available on request, warns about login CSRF and explains domain redirection and the manual creation exception (lines 21, 35–45, 63–69). Both captures describe the same connection setup, claim mapping and joint testing (2026-07-13 lines 27–41, 2026-12-29 lines 47–63).

Evidence — [[raw/metronome/guides/platform-configuration/single-sign-on-sso-2026-12-29|Single sign-on (SSO), December 29]] · 2026-12-29 lines 19–21 cover SAML initiation. User management with SSO, lines 23–63, covers access removal, login CSRF and setup. Enforcing SSO, lines 65–69, covers domain routing and manual user creation.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

This Metronome guide describes SAML 2.0 single sign-on for team-member access, covering supported initiation paths, identity-provider-controlled login access, retained user metadata, setup handoff, attribute mapping, and password-login cutover. It is a platform-login guide, not a complete SAML profile, user-lifecycle specification, RBAC policy, or API-authentication reference.

## Key takeaways

- SSO lets team members use an organization's existing sign-in process instead of creating another Metronome username and password.
- Metronome supports SAML 2.0 with both service-provider-initiated and identity-provider-initiated authentication.
- Metronome says its SSO handles user provisioning between the identity provider and the Metronome instance, but this page does not define the provisioning lifecycle or protocol.
- The identity provider controls login eligibility. Removing a user's Metronome access on the customer side prevents that user from logging in, while Team Settings continues to show metadata for all users, including the role recorded at each user's last login.
- Setup exchanges Metronome service-provider values for an identity-provider URL and X509 signing certificate, maps name and email claims, and ends with joint verification. After the account switches to SSO, existing username-and-password logins stop working.

## SSO and user-management boundary

Metronome frames SSO as federated team-member login through an organization's existing identity system. It lists ADFS, Azure, Google, Okta, OneLogin, Ping Identity, and SecureAuth as supported examples and documents both directions of SAML 2.0 initiation. The page also says Metronome handles user provisioning, but it does not specify just-in-time account creation, SCIM, profile synchronization, reactivation, or deletion behavior.

Identity-provider configuration controls whether a user can log in. Removing Metronome access on the customer side prevents subsequent login, while Metronome retains user metadata on Team Settings, including the role each user had at the last login. This establishes a future-login and metadata-retention boundary; it does not establish deletion of the Metronome user record or termination of an already active session.

## Setup and cutover

A Metronome representative supplies the Assertion Consumer Service URL, Metronome Entity ID, and logo. The customer uses the setup values to generate an Identity Provider URL and X509 signing certificate, then provides both to Metronome so it can create the connection. The customer also provides equivalent claim attribute names for `name` or `firstName lastName`, and for `email`.

After Metronome and the customer complete final tests, the account is switched to SSO and its existing username-and-password logins cease to work. The page does not document SAML bindings, assertion-signing or encryption requirements, certificate expiry or rotation, metadata exchange, multi-IdP support, MFA policy, single logout, session lifetime, active-session revocation, fallback login, or recovery from IdP unavailability. It also does not define the separate RBAC role claim or API bearer-token authentication behavior.

## Related

- Company: [[metronome]]
- Concept: [[metronome-security-principles]]
- Related sources: [[source-metronome-guides-platform-configuration-role-based-access-rbac]], [[source-metronome-guides-platform-configuration-security-principles]], [[source-metronome-api-reference-authentication]]

## Raw Sources

- [[raw/metronome/guides/platform-configuration/single-sign-on-sso-2026-12-29|December 29, 2026 · Single sign-on (SSO)]]

- [[raw/metronome/guides/platform-configuration/single-sign-on-sso-2026-07-13|2026-07-13 snapshot - SAML SSO setup, access removal, and password-login cutover]]
