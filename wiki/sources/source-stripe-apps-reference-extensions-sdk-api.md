---
title: "Stripe — UI Extension SDK API reference"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/reference/extensions-sdk-api"
raw_files:
  - "stripe-stripe-apps-reference-extensions-sdk-api-2026-11-07.md"
tags: [stripe, apps-ui]
---

## Overview

The November 7, 2026 reference documented the context props and utility functions available to Stripe Apps UI extensions in the Dashboard, including authenticated API access, permission checks, navigation, user feedback and shared session state.

## Key takeaways and detail locators

- Views could receive `ExtensionContextValue` props describing the user, account, roles, Dashboard environment, active OAuth workflow and app installation. Role IDs were stable for comparisons, and custom roles were limited to private apps. The environment distinguished live and test API modes, supplied object details in `ObjectView` and removed the `app_` prefix from incoming query parameters (L11–80).
- `createHttpClient` supplied an authenticated client for the installed user’s account. The reference required the SDK’s `STRIPE_API_KEY` to apply manifest permissions. The `stripe-node` example used API version `2022-11-15` (L139–158).
- `createOAuthState` supplied `state` and `challenge` for an OAuth authorization link. `fetchStripeSignature` obtained a signature from Stripe’s servers for requests from the extension to the app’s backend. In preview, it errored until the first app upload was complete. Reading the Dashboard user’s email required `user_email_read` in the manifest (L160–201).
- `isPermissionAuthorized` checked the app’s authorized permissions and threw an error for a permission absent from the manifest. `getUserAuthorizedPermissions` returned the intersection with the current Dashboard user’s permissions. In the example, a view-only user retained `event_read` but lacked `charge_write` even though the app had both (L235–265).
- `isSourceInAuthorizedCSP` checked a URL against authorized connection or image sources. The installation context listed permitted third-party API URLs and sources for `Img`. A listed URL ending in a slash also permitted its children (L72–80, L284–296).
- `navigateToDashboardRoute` required SDK 9.2.0 or later and took a route descriptor. Examples targeted a customer’s details and the app’s own full-page view (L298–358).
- `showToast` logged a console error for empty messages or messages exceeding 30 characters. Non-pending toasts dismissed after four seconds without an action or six seconds with one. Pending toasts had no timeout. Clicking an action dismissed the toast, and callers could update or dismiss it programmatically (L383–425).
- `useRefreshDashboardData` returned a callback to invoke after Stripe data changed so the Dashboard could reflect the new values (L450–476).
- `useStorage` was limited to SDK 9.x. It synchronized string values across active viewports of the same app in the same browser while the app ran. State did not persist across app sessions or synchronize across browsers or devices. The reference suggested trying multiple tabs but included no example code for that scenario (L478–503).

## Related

- [[stripe]]
- [[stripe-apps-ui]]

## Raw Sources

- [[raw/stripe-stripe-apps-reference-extensions-sdk-api-2026-11-07|stripe-apps/reference/extensions-sdk-api · 2026-11-07]]
