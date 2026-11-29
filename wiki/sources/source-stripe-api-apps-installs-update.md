---
title: "Stripe — Reauthorize a Stripe App install"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs/update"
raw_files:
  - "stripe-api-apps-installs-update-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, connect, reauthorization, permissions]
---

## Summary

The November 7, 2026 Stripe API reference documents `POST /v1/apps/installs/{id}` to reauthorize an existing app install. Reauthorization concerns the permissions, Content Security Policy entries, and endpoints requested by the version being installed. For private apps this is the newest completed upload (raw lines 5–7 and 57–64).

## Who can grant access

- The installing account can use its own key to reauthorize its own installs on any channel, granting all requested access. Stripe advises the account's API key administrator to give `app_install_write` only to keys allowed to approve app access.
- App developers can reauthorize on connected accounts through `Stripe-Account`. This route cannot grant new access when used by the developer.
- Embedding platforms can reauthorize on connected accounts through `Stripe-Account` and can grant new access only after the app's developer approves their request to embed the app.

These actor-specific limits appear at raw line 7.

## Request and response

The required `id` is the install ID. The connected-account request example uses `Stripe-Account` and `Stripe-Version: 2026-10-28.endive`. The operation returns an app install. The sample response shows `status: installing` and `approval_required: false` (raw lines 9–64). See the object reference for lifecycle states and the meaning of the granted and pending fields.

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-stripe-api-apps-installs]] — install lifecycle overview
- [[source-stripe-api-apps-installs-object]] — response fields and statuses
- [[source-github-stripe-apps]] — exact-commit manifest and schema evidence

## Raw Sources

- [[raw/stripe-api-apps-installs-update-2026-11-07|Update an app install API reference, captured 2026-11-07]]
