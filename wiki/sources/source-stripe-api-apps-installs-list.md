---
title: "Stripe — List Stripe App installs"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs/list"
raw_files:
  - "stripe-api-apps-installs-list-2026-12-29.md"
  - "stripe-api-apps-installs-list-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, connect, authorization, pagination]
---

## December 29, 2026 · List all app installs

`GET /v1/apps/installs` lists app installs visible to the caller. With the app’s managed-sandbox key and an `app` filter, results span every sandbox and also include that app’s legacy test mode installs when the developer has no legacy test mode.

- An app developer using its own key and filtering by its own app can list installs across installing accounts and narrow them with `account`. Other lists accept only the authenticated account for `account`.
- A developer using `Stripe-Account` and filtering by its app sees that connected account’s installs of the app. An embedding platform acting on a connected account sees only installs it created there. Other callers see their own account’s installs. Live keys list live installs and test keys list test installs.

On 2026-11-07, line 7 documented all sandboxes for the app’s managed-sandbox key with an `app` filter. On 2026-12-29, line 7 also includes that app’s legacy test mode installs when the developer has no legacy test mode. The example changed from `2026-10-28.endive` to `2026-12-16.endive` and added a trailing colon to the curl username argument (both captures, lines 13–14). The parameters and return contract are unchanged (both captures, lines 65–117).

Evidence — [[raw/stripe-api-apps-installs-list-2026-12-29|List all app installs, December 29]] · Lines 7–16 cover caller scope and the example request. Parameters, lines 67–71, covers `account` and `app`. Returns, line 117, describes the `data` array.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Summary

The November 7, 2026 reference documents `GET /v1/apps/installs`. Its example filters by app ID and uses `Stripe-Version: 2026-10-28.endive`. Visibility depends on the caller, the key's mode, and the account context (raw lines 5–16).

## Caller and environment scope

| Caller or key | Visible installs documented for that scope |
| --- | --- |
| App developer using its own key and filtering by its own app | Installs of that app across installing accounts. |
| App developer acting on a connected account via `Stripe-Account` and filtering by its app | That connected account's installs of that app. |
| Embedding platform acting on a connected account | Only installs the platform created there. |
| Other callers | Installs on their own account. |
| App's managed-sandbox key with an `app` filter | That app's installs across every sandbox. |

A live key lists live installs and a test key lists test installs. The `account` filter can narrow the app developer's cross-account list. Other lists accept only the authenticated account for that filter (raw lines 7 and 67–71).

## Filters and pagination

The reference also lists `approval_required` for pending permissions, Content Security Policy entries or endpoints, plus filters for distribution `channel`, creation interval, `created_by` embedding platform, and install `status`. Use object ID cursors `starting_after` and `ending_before` for the next and previous pages. The limit ranges from 1 to 100 and defaults to 10 (raw lines 73–113).

The result includes a `data` array of up to `limit` install objects and the sample envelope shows `has_more`. The guide says the array is empty if no more app installs are available (raw lines 19–63 and 115–117).

- [[source-stripe-api-apps-installs#September 2026 Endive Apps Install API]] — 2026-09-30.endive reference. Dated App Install operations, filters and events.

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-stripe-api-apps-installs]] — lifecycle overview
- [[source-stripe-api-apps-installs-create]] — installation actors and channels

## Raw Sources

- [[raw/stripe-api-apps-installs-list-2026-12-29|December 29, 2026 · List all app installs]]

- [[raw/stripe-api-apps-installs-list-2026-11-07|List app installs API reference, captured 2026-11-07]]
