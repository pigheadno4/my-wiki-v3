---
title: "Adyen Customer Area SSO login and email verification"
type: source
date_ingested: 2026-10-15
original_format: webpage
canonical_url: "https://docs.adyen.com/account/single-sign-on/log-in-with-sso"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/account/single-sign-on/log-in-with-sso/2026-12-27.md"
  - "adyen/docs/account/single-sign-on/log-in-with-sso/2026-09-15.md"
tags: [adyen, customer-area, sso, identity-provider, user-access]
---

## Overview

The 2026-12-27 Adyen guide explains how Customer Area users verify their email, sign in through an identity provider (IdP) and troubleshoot SSO access. Email verification and SSO migration are separate for test and live Customer Area (lines 19–26, 63–71).

## Key takeaways

When an administrator adds a user, the user receives a verification email. Select Verify email address and look for Email successfully verified. Entering first and last names is optional. Ask the administrator for a replacement if the link expires (lines 24–33).

Enter the verified email as Username and select Next. Users already signed in to the IdP go directly to Customer Area. Others sign in at the IdP first. Users can also select Adyen Customer Area from the IdP. Retry either route if prompted for a Customer Area password (lines 46–61, 65–69).

After migration, previous credentials no longer work. If only one environment works, verify the email in the other and contact the administrator if its email never arrived (lines 70–72).

SSO allows one company account per email. Contact the administrator about multiple accounts. The guide lists distinct emails or login without SSO, without explaining how the latter fits its SSO requirement (lines 44, 70, 73). Escalate unresolved issues to IT, then Adyen Support with error screenshots (line 75).

> [!warning] Contradiction
> Conflict within the 2026-12-27 guide qualifies the SSO-only instruction retained from 2026-09-15 line 44. The 2026-12-27 guide still requires SSO going forward (line 44) and rules out previous credentials after migration (line 70), yet lists login without SSO alongside different emails for multiple company accounts (line 73). It gives no procedure for switching back. Both captures retain separate test and live email verification, expired-link replacement and both IdP login routes (2026-09-15 lines 24–33, 35–61 and 2026-12-27 lines 24–33, 35–61). The revised links on line 44 do not change those routes. The new troubleshooting section adds separate migration by environment, remedies for password prompts and missing emails, the one-company-account-per-email SSO limit and escalation through IT to Support (2026-12-27 lines 63–75).

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This [[adyen]] account guide explains the user-facing email-verification and identity-provider (IdP) login path for Customer Area single sign-on. After an administrator adds a Customer Area user, that user verifies the email address, then enters it on the Customer Area login page or starts from the IdP. The guide names Okta, Azure and Microsoft AD FS as IdP examples. It is about an individual Customer Area user login, not an API credential, payment authorization, merchant-account hierarchy change, or proof that a particular user has access. See [[adyen-customer-area-iam]] for Customer Area user access and [[adyen-account-structure]] for broader account context.

### Key takeaways · 2026-09-15

- The administrator-added user receives an automated verification email. The user must complete the verification separately for **test** and **live** Customer Area. If the link expires, the page instructs the user to request a new one from the administrator; first and last name entry is optional after verification.
- After verification, the user enters the verified email as Username and selects Next. A user already signed in to the IdP is redirected to Customer Area; otherwise the user is sent to the IdP to sign in and then redirected back. The guide also permits starting from the IdP and choosing Adyen Customer Area.
- The page says that, from then on, the user must access Customer Area using SSO. It does not define a domain-verification or SSO migration procedure, IdP configuration, session expiry or refresh rules, account membership, or user-role permissions. Verification and the described redirects alone do not establish an actual successful session, live access, or a permission to operate on payments.

### Detail locators · 2026-09-15

- **Purpose, IdP role and examples:** raw lines 15–20, under `# Log in with single sign-on`.
- **Admin-added user, verification email, test/live separation and expired-link handling:** raw lines 22–33, under `## Verify your email address`.
- **Customer Area username/IdP redirect branch and SSO-only continuation:** raw lines 35–44.
- **Customer Area and IdP initiated entry routes:** raw lines 46–61, under `## Log in from Customer Area` and `## Log in from your identity provider`.

### Related · 2026-09-15

- [[adyen]]
- [[adyen-customer-area-iam]]
- [[adyen-account-structure]]

## Raw Sources

- [[raw/adyen/docs/account/single-sign-on/log-in-with-sso/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/account/single-sign-on/log-in-with-sso/2026-09-15|Adyen Customer Area SSO login guide — collected 2026-09-15]]
