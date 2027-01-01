---
title: "Stripe — How Stripe Apps work"
type: source
date_ingested: 2026-12-22
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/how-stripe-apps-work"
raw_files:
  - "stripe-stripe-apps-how-stripe-apps-work-2026-12-29.md"
  - "stripe-stripe-apps-how-stripe-apps-work-2026-11-07.md"
tags: [stripe, apps]
---

## December 29, 2026 · How Stripe Apps work

Choose a full-stack, back-end-only or front-end-only Stripe App based on where the code needs to run. For apps with UI extensions, assign each view a viewport to control where it appears in the Dashboard.

- A drawer view needs permission to access the current details page’s Stripe object. Use `stripe.dashboard.fullpage` for a dedicated Dashboard page or `settings` for configuration. An app can use multiple placements (L80–86).
- A Connect platform installation gives no access to connected-account data or authority to act for those accounts. Direct installation requires an eligible connected account. Installation in the developer’s creating account produces no `Connection` or Connect webhooks. Developers must configure their own account’s webhooks to reproduce connected-account delivery (L92–100).

All app types need explicit data permissions. List potential third-party recipients’ URLs in the manifest or UI extension `fetch` calls to them fail. Use `stripe apps grant` before upload for a specific Stripe object or backend service (L104–113, L125–131).

> [!warning] Contradiction
> How Stripe Apps work requires an app to have object-read permission to listen for that object’s webhook events (December 29, 2026 L117). The Permissions reference says webhook endpoints and event destinations can subscribe across the account and deliver notification payloads even when the key lacks read access to the triggering resource. It describes `webhook_write` as allowing receipt of payloads, including object snapshots in snapshot events (December 29, 2026 L155). The guides leave the interaction between these rules unresolved. They do not establish that `webhook_write` alone satisfies every app subscription requirement.
>
> The guide requires both app and user permission for UI extension API calls, then says an authorized app can perform an action the user cannot and assigns the user permission check to the backend. It leaves unclear whether that exception applies only to backend actions (L119–121).

On November 7, 2026, Stripe described UI placement generally and directed developers to run `stripe app grant` when uploading (L65, L121). On December 29, 2026, it explained drawer, full-page and settings viewports and directed developers to run `stripe apps grant` before upload (L78–86, L131). Installation limits, the app-level object-read requirement for webhook subscriptions and the unresolved user-permission distinction remained unchanged (November 7 L80–90, L107–111, December 29 L90–100, L117–121).

Evidence — [[raw/stripe-stripe-apps-how-stripe-apps-work-2026-12-29|How Stripe Apps work, December 29]] · December 29, 2026 L34–76 for architecture, L78–86 for Dashboard placement, L88–100 for installation limits and L102–131 for permissions and upload timing. Compare the December 29, 2026 Permissions reference L155 for destination payload delivery.

Related December 29 guidance — [[source-stripe-apps-reference-permissions#December 29, 2026 · Permissions reference|Permissions reference]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Overview

The November 7, 2026 guide described full-stack, back-end-only and front-end-only Stripe Apps, how the installing account affected data access and webhook delivery, and how permissions governed Stripe API calls and third-party data sharing.

## Key takeaways and detail locators

- Full-stack apps paired a TypeScript and React Dashboard UI extension with a backend that saved state and performed background operations. The UI authenticated to its backend using OAuth or a shared secret. Back-end-only apps could receive events and push data to Stripe without a UI. Front-end-only apps could consist solely of a Dashboard UI extension, including for API calls on behalf of a signed-in user (L34–76).
- A Connect platform installation gave the app access to platform data but no access to connected-account data or authority to make API calls on those accounts’ behalf. The guide described full functionality when a connected account installed the app directly. Only certain accounts could install apps, including those with full Dashboard access, such as Standard accounts, or those installing through Embedded Stripe Apps (L80–84).
- When developers installed an app in the account that created it, Stripe created no `Connection` object, sent no Connect webhooks for the installation and applied no `Connection` permission grants because the developer already had the requested permissions. Developers had to configure webhooks on their own account to reproduce connected-account webhook behavior. For restricted API key authentication, Stripe still created an installation key limited to the permissions the app requested (L86–90).
- All app types required explicit data access permissions. Listening for webhook events required read permission on the object. API calls required permission for the relevant API. A signed-in user’s additional permissions did not give the app access it had not requested (L94–111).

> [!warning] Contradiction
> The guide required both the app and the signed-in user to have permission for UI extension API calls (L109). It then said an authorized app could perform an action the user lacked permission for and assigned the user permission check to the backend (L111). It did not clarify whether that exception applied only to backend actions.

- Apps had to list URLs for non-Stripe services that could receive Stripe data. In UI extensions, Content Security Policy blocked `fetch` calls to destinations absent from the manifest. The guide directed developers to use `stripe app grant` at upload to grant permissions for a specific Stripe object or backend service (L113–121).

## Related

- [[stripe]]
- [[stripe-apps]]

## Raw Sources

- [[raw/stripe-stripe-apps-how-stripe-apps-work-2026-12-29|December 29, 2026 · How Stripe Apps work]]

- [[raw/stripe-stripe-apps-how-stripe-apps-work-2026-11-07|stripe-apps/how-stripe-apps-work · 2026-11-07]]
