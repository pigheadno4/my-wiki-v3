---
title: "Stripe — Using roles in UI extensions"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/using-roles-in-ui-extensions"
raw_files:
  - "stripe-stripe-apps-using-roles-in-ui-extensions-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 Stripe Apps guide described how Dashboard UI extensions could tailor content and restrict views using the active user’s roles. It distinguished UI visibility from API authorization and required server-side role enforcement for apps making backend API calls.

## Key takeaways and detail locators

- The SDK exposed the active user’s role definitions through `userContext.roles`. The guide recommended comparing stable `id` values because display names could change. It directed developers to check `appContext.authorizedPermissions` separately for the app’s permissions in the current context. (L9–27)
- Built-in roles were available to all accounts in public and private apps. Public apps silently filtered out custom roles. Private apps could use account-specific custom roles created by account administrators in the Dashboard. App developers could not define them and needed to coordinate with administrators on roles and IDs. The SDK exposed custom role IDs without the `role_` token prefix. (L29–39, L148)
- The guide required optional chaining because `userContext.roles` could be `undefined`, including in embedded apps. Each protected view needed a component-level check because `stripe-app.json` had no `allowed_roles` field. A shared wrapper could reuse the check across views. (L115–141, L144–147)
- UI checks controlled visibility only. The app sandbox loaded regardless of role, and the checks did not restrict API actions. Apps making backend API calls also had to enforce role restrictions on the server. (L76–80)
- The examples gave administrator messages precedence over developer messages and illustrated blocked states for a full-page view and a reusable wrapper. These were example implementation choices. (L49–65, L82–141)

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-using-roles-in-ui-extensions-2026-11-07|stripe-apps/using-roles-in-ui-extensions · 2026-11-07]]
