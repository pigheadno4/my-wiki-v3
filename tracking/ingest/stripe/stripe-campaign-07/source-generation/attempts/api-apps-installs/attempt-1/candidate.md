---
title: "Stripe — App Installs API overview"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs"
raw_files:
  - "stripe-api-apps-installs-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, authorization, webhooks, api-v1]
---

## Summary

The November 7, 2026 Stripe App Installs overview describes an install as an app installed on a Stripe account. It reports permissions, Content Security Policy (CSP) entries, and endpoints that the installing account has authorized, along with requests from the app's latest version that the account has yet to authorize. Use the API to install, reauthorize, uninstall and check existing install state (raw line 40).

## Operations and events

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/apps/installs` |
| Update | `POST /v1/apps/installs/{id}` |
| Retrieve | `GET /v1/apps/installs/{id}` |
| List | `GET /v1/apps/installs` |
| Uninstall | `POST /v1/apps/installs/{id}/uninstall` |

The operation map is at raw lines 7–27. The overview names `apps.install.created` for installation, `apps.install.deleted` for uninstallation, and `apps.install.updated` for update. It lists the app developer, embedding platform, and installing merchant as recipients for each event (raw lines 29–38).

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-github-stripe-apps]] — exact-commit manifest and UI-extension evidence

## Related raw API references

- [[raw/stripe-api-apps-installs-object-2026-11-07|App Install object]]
- [[raw/stripe-api-apps-installs-create-2026-11-07|Create an app install]]
- [[raw/stripe-api-apps-installs-update-2026-11-07|Update an app install]]
- [[raw/stripe-api-apps-installs-retrieve-2026-11-07|Retrieve an app install]]
- [[raw/stripe-api-apps-installs-list-2026-11-07|List app installs]]
- [[raw/stripe-api-apps-installs-uninstall-2026-11-07|Uninstall an app install]]

## Raw Sources

- [[raw/stripe-api-apps-installs-2026-11-07|App Installs API overview, captured 2026-11-07]]
