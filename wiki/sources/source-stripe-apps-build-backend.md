---
title: "Stripe — Add server-side logic to Stripe Apps"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/build-backend"
raw_files:
  - "stripe-stripe-apps-build-backend-2026-11-07.md"
tags: [stripe, apps]
---

## Overview

The November 7, 2026 guide described how a self-hosted Stripe Apps backend could authenticate Dashboard UI requests, make account-scoped API calls, integrate with external services and receive webhooks. It distinguished event delivery by app distribution and installation environment.

## Key takeaways and detail locators

- The guide described Accounts v2 as generally available to Connect users and in public preview for other Stripe users. Preview participants needed a preview version in their code. Enrollment required enabling **Reusable payment methods for Global Payouts** in Dashboard account previews. Stripe recommended customer-configured Account objects for most use cases (L9–15).
- The backend needed HTTP support. Running `stripe apps upload` at least once generated the signing secret needed for local preview without updating the live app. The UI obtained a signature through `fetchStripeSignature`, placed it in `Stripe-Signature` and included the signed-in user's `user_id` and `account_id` in the body. The backend verified the signature with the app secret, preserving those field names and that order. Users lacking API permission received a permission error (L27–61, L72–127).
- Additional data passed to `fetchStripeSignature` was signed alongside the IDs and included in the verification body. Optional `stripe_roles` verification returned an invalid request error (400) if any supplied role was unassigned to the user (L133–185).
- When rotating a compromised secret, the guide described immediate expiration or an update period of up to 24 hours. During the overlap, both secrets remained active and Stripe generated a signature for each until expiration (L209–219).
- Sandboxed UI extensions had a null origin. The backend needed to allow `OPTIONS` and set `Access-Control-Allow-Origin: *` for null-origin requests. The guide limited wildcard CORS to authenticated endpoints and endpoints the extension communicated with. It warned that unauthenticated endpoints were vulnerable to CSRF without other safeguards (L221–236).
- The UI passed the current user's `stripeAccountId` with a signed request. The guide described using an existing merchant account API key and illustrated server-side connected-account calls with the platform secret key and the user's `Stripe-Account` header. An account ID in the URL implied that scope. Server libraries also supported per-request account selection (L242–281, L294–317).
- Public Marketplace apps needed a backend webhook handler, a Dashboard endpoint listening to connected accounts, `event_read` and the corresponding permission for each subscribed event. For private apps, the guide specified a backend handler and Dashboard endpoint registration. The event's `account` identified the business that triggered it (L350–397).
- The guide mapped installation, update or reauthorization, and uninstallation to `apps.install.created`, `apps.install.updated` and `apps.install.deleted`, respectively. API versions before `2026-09-30` used `app.install.created`, `app.install.updated` and `app.install.deleted`. It also listed `account.application.authorized` for connection or installation and `account.application.deauthorized` for disconnection or uninstallation (L399–409).
- General sandbox installations sent private app events only to that sandbox and public app events to the developer's managed sandbox. Live instances sent events only to live endpoints. Test mode sandbox installations without a live installation sent events only to test mode sandbox endpoints (L413–420).
- With both live and test mode installations, a public app's test instance sent events to both environments, while its live instance sent only to live endpoints. Private app events stayed in their respective environments. `livemode=false` could not distinguish the two sandbox types (L421–425).
- Troubleshooting covered matching webhook keys to the environment and activating the installing account for live events. Test triggers did not reproduce live behavior without explicit app configuration. Local CLI examples used `--forward-to` for private apps and `--forward-connect-to` for public apps. The public trigger example showed `--stripe-account` followed by the event name without a separate account ID (L451–458, L479–505).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-build-backend-2026-11-07|stripe-apps/build-backend · 2026-11-07]]

## Related raw API references

The November 7, 2026 selectors below provide navigation only. Missing variants leave earlier implementation guidance unverified and establish no change or removal.

- [[raw/stripe-stripe-apps-back-end-app-example-2026-11-07|stripe-apps/back-end-app-example · 2026-11-07]] — Stripe Apps back-end processing example by authentication method
  - Platform key `?app-auth-type=platform` (uncollected)
  - OAuth 2.0 `?app-auth-type=oauth` (uncollected)
  - Restricted API key (RAK) `?app-auth-type=rak` (uncollected)
