---
title: "Stripe Team Access"
type: concept
category: technology
tags: [stripe, stripe-team-access]
---

## Overview

Stripe account team access is the set of permissions a team member receives from all assigned account roles. See [[source-stripe-get-started-account-teams-roles#December 29, 2026 · User roles|User roles]].

Stripe team access through SAML 2.0 SSO lets team members authenticate through an identity provider while roles are managed in the Stripe Dashboard or through the identity provider. See [[source-stripe-get-started-account-sso-other#December 29, 2026 · Single sign-on with a SAML identity provider|Single sign-on with a SAML identity provider]].

## December 2026 documentation

- [[source-stripe-get-started-account-sso-google-workspace#December 29, 2026 · Single sign-on with Google Workspace|Single sign-on with Google Workspace]] — Stripe Google Workspace SSO guide for choosing who manages team roles when SSO is **Required** and checking SAML attributes before switching back to Google.
- [[source-stripe-get-started-account-sso-okta#December 29, 2026 · Single sign-on with Okta|Single sign-on with Okta]] — Stripe Dashboard SSO with Okta explains how to choose who manages roles under **Required** SSO and when switching back to Okta risks lockout.
- [[source-stripe-get-started-account-sso-onelogin#December 29, 2026 · Single sign-on with OneLogin|Single sign-on with OneLogin]] — Stripe’s OneLogin SAML guide explains how to choose who manages Dashboard roles when SSO is Required and avoid lockouts when switching back to OneLogin.
- [[source-stripe-get-started-account-sso-other#December 29, 2026 · Single sign-on with a SAML identity provider|Single sign-on with a SAML identity provider]] — Stripe SAML 2.0 SSO guide for choosing Dashboard or IdP role assignment under Required login and checking role claims before switching back to the IdP.
- [[source-stripe-get-started-account-teams#December 29, 2026 · Start a team|Start a team]] — Stripe account team guide for inviting members, editing roles after acceptance and reviewing security events in the Dashboard or through the `Activity Logs API`.
- [[source-stripe-get-started-account-teams-custom-roles#December 29, 2026 · Custom roles|Custom roles]] — Stripe custom roles private preview guide for choosing supported permissions and determining who can create roles and where they can be assigned.
- [[source-stripe-get-started-account-teams-roles#December 29, 2026 · User roles|User roles]] — Stripe account user roles guide for checking combined permissions, Connect payout destinations, identity data visibility and Terminal mobile app access before assigning roles.

- [[source-stripe-get-started-account-sso-entra-id#December 29, 2026 · Single sign-on with Entra ID|Single sign-on with Entra ID]] — Stripe SSO with Microsoft Entra ID lets you manage roles in the Dashboard even when SSO is required. Request private preview access for single logout.
