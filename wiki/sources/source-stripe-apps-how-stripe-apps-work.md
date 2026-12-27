---
title: "Stripe — How Stripe Apps work"
type: source
date_ingested: 2026-12-22
original_format: webpage
canonical_url: "https://docs.stripe.com/stripe-apps/how-stripe-apps-work"
raw_files:
  - "stripe-stripe-apps-how-stripe-apps-work-2026-11-07.md"
tags: [stripe, apps]
---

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

- [[raw/stripe-stripe-apps-how-stripe-apps-work-2026-11-07|stripe-apps/how-stripe-apps-work · 2026-11-07]]
