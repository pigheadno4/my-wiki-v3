---
title: "Adyen · Troubleshoot issues with login and access"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/account/users/troubleshoot-login-and-access"
raw_files:
  - "adyen/docs/account/users/troubleshoot-login-and-access/2026-12-27.md"
tags: [adyen, customer-area-iam, docs]
---

## Overview

Adyen’s troubleshooting guide helps users and administrators resolve login and access problems in the live or test Customer Area. It distinguishes self-service recovery, administrator actions, identity provider issues and escalation to Adyen Support.

## Key takeaways

For an Adyen integration, troubleshooting your own login requires no specific role. Resetting another user’s access requires Merchant admin or Merchant user management. Only Merchant admin can remove another user’s MFA device. Work in the affected environment because test and live have separate users, passwords and email verification (lines 24–32, 56).

If you log in with email and password, you can reset your password unless your admin disables self-service. If the email is missing, wait 15 minutes, check spam and ask your admin to verify the registered address. For a failed reset link, select Send new reset link on the reset page. If the email directs you to your admin, ask them to send a reset email. Password reset links work once and expire after one hour. A new user’s verification link lasts two weeks and a resent verification link lasts 24 hours (lines 38, 49–53, 72–73).

For a lost or replaced MFA device, you can log in with a second device registered before November 2026. Otherwise, ask a Merchant admin to remove the registered device. You register the replacement at your next login. An admin without a second device should seek help from another authorized admin or contact Adyen if nobody can help (lines 29–30, 41, 54, 74–75, 86).

Username login also requires the case-sensitive company account name. If trusted IP restrictions block login, use the trusted network or ask your admin to update the addresses. A deactivated user needs admin reactivation. If you can log in but cannot see a page or perform a task, check your roles and ask your admin to review permissions. SSO users have no Customer Area password. Their IT department manages the identity provider account (lines 32, 40, 55–60, 80).

Admins make changes in the affected Customer Area under Settings > Users > User details. Check and correct the registered email address if necessary before sending a password reset. For expired verification, select Resend email verification. To remove another user’s MFA device as Merchant admin, select the delete icon beside the device under Multifactor authentication and confirm Delete (lines 29–30, 64–74).

Admins can add up to 45 trusted IP addresses for a user, reactivate a returning user and assign only roles and accounts they have themselves. Contact Support if you need a role you lack. If a duplicate email address blocks migration to email login or SSO, change the duplicate address. For an SSO login failure, ask IT to check the user in the identity provider (lines 76–80).

For an unlisted or unresolved issue, an admin who can log in can contact Support from the Customer Area. A locked-out admin who has no other admin able to help can submit a request for help. Include the company account name, test or live environment and screenshots of any errors (lines 82–89).

> [!info] Scope and limitations
> The December 27 guide limits its second-device MFA recovery advice to devices registered before November 2026. It does not establish whether users can register a second device after that cutoff. Removing another user’s device requires Merchant admin, and the affected user registers the replacement at the next login (lines 29–30, 54, 74–75).

## Related

- [[adyen]] · [[adyen-customer-area-iam]]

## Raw Sources

- [[raw/adyen/docs/account/users/troubleshoot-login-and-access/2026-12-27|December 27, 2026 snapshot]]
