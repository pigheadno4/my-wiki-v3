---
title: "Stripe — App Installs API overview"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs"
raw_files:
  - "stripe-changelog-endive-2026-09-30-install-api-2026-11-07.md"
  - "stripe-api-apps-installs-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, authorization, webhooks, api-v1]
---

## Summary

The November 7, 2026 Stripe App Installs overview describes an install as an app installed on a Stripe account. It reports permissions, Content Security Policy (CSP) entries, and endpoints that the installing account has authorized, along with requests from the app's latest version that the account has yet to authorize. Use the API to install, reauthorize, uninstall and check existing install state (raw line 40).

## Operations and events

> [!warning] Contradiction
> The settings guide called the Dashboard settings page the only uninstall location, while the App Installs API reference documented programmatic uninstall. See [[source-stripe-apps-app-settings]] for the November 7, 2026 evidence.

| Operation | Endpoint |
| --- | --- |
| Create | `POST /v1/apps/installs` |
| Update | `POST /v1/apps/installs/{id}` |
| Retrieve | `GET /v1/apps/installs/{id}` |
| List | `GET /v1/apps/installs` |
| Uninstall | `POST /v1/apps/installs/{id}/uninstall` |

The operation map is at raw lines 7–27. The overview names `apps.install.created` for installation, `apps.install.deleted` for uninstallation, and `apps.install.updated` for update. It lists the app developer, embedding platform, and installing merchant as recipients for each event (raw lines 29–38).

- [[source-stripe-connect-supported-embedded-components-app-install#November 2026 Connect embedded app install]] — Embedded app-install surface, permissions and app lifecycle scope.

### September 2026 Endive Apps Install API

The September 30, 2026 Endive release introduces programmatic Create, List, Retrieve, Update (reauthorize) and Uninstall. App developers can list the accounts that installed their app. Embedding platforms can install an app on managed connected accounts after the developer approves embedding. `created_by` identifies the platform that created the install, if any (changelog raw lines 9–22 and 37–43).

The Install object distinguishes granted and pending permissions, content security policy settings and endpoints. `approval_required=true` when any pending list is nonempty. For private apps it stays `false`: API Create or reauthorization installs the newest completed upload and grants its permissions. After a permission error, compare `permissions_granted` and `permissions_pending`. Show all three pending lists when prompting the installer to reauthorize (raw lines 11–22 and 39–43).

To check whether the app is usable on the account in the expected channel, use [[source-stripe-api-apps-installs-list#Filters and pagination|List]] with `app`, `account`, `channel`, `status=installed` and `limit=1`. Empty `data` means there is no matching usable install. `installing`, `install_failed`, `uninstalling` and `uninstall_failed` are separate states. List also supports `created`, `created_by`, `approval_required`, `starting_after` and `ending_before` (raw lines 20–41).

The REST rows add `apps.install.created`, `apps.install.deleted` and `apps.install.updated` to `Event.type` and Webhook Endpoint Create and Update `enabled_events`. The non-SDK REST upgrade instructions specify `Stripe-Version: 2026-09-30.endive`. The release gives no state-transition timing, error payload, event delivery order or observed installation (raw lines 45–63 and 181–188).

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

- [[raw/stripe-changelog-endive-2026-09-30-install-api-2026-11-07|September 2026 Endive Apps Install API]]
- [[raw/stripe-api-apps-installs-2026-11-07|App Installs API overview, captured 2026-11-07]]
