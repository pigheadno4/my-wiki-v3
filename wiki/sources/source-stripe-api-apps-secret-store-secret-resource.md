---
title: "Stripe — The Stripe Apps Secret Store object"
type: source
date_ingested: 2026-11-29
date_updated: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/secret_store/secret_resource"
raw_files:
  - "stripe-api-secret-management-2026-11-07.md"
  - "stripe-api-apps-secret-store-secret-resource-2026-11-07.md"
tags: [stripe, stripe-apps, secret-store, access-control, api-v1]
---

## Summary

The November 7, 2026 Stripe reference defines the `apps.secret` object. Its `name` is unique within its scope. The sample is an account-scoped test-mode object with null `expires_at` and no `payload` field (raw lines 9–21 and 25–44).

## Scope, payload, and deletion

> [!warning] Contradiction
> The guide’s uploaded-app access statement at L23 conflicts with its own access restriction at L9 and the Secret Store family reference’s statement that other apps cannot view an app’s secrets. See [[source-stripe-apps-store-secrets]] for the November 7, 2026 evidence. The isolation statement appears in the Secret Store family reference at line 27, cited below under Secret Store scope and app isolation.

The reference describes `payload` as the nullable plaintext secret value. It is omitted by default and available through the documented `expand` request parameter. Requests from UI extensions can access only account-scoped secrets or secrets scoped to the extension user's own identity (raw lines 46–50).

`expires_at` is the nullable Unix timestamp after which the secret is deleted. `deleted: true` indicates deletion. `livemode` distinguishes live and test objects (raw lines 34–41). The object reference is the source for these field semantics. Consult the endpoint references for operation-specific requests.

### Secret Store scope and app isolation

The [2026-11-07 Secret Store family reference](https://docs.stripe.com/api/secret_management) describes persistence for Stripe App UI Extensions and app backends. Other apps cannot view secrets created by an app (lines 25–27).

Within the app’s Dashboard account, `account`-scoped secrets are shared by Dashboard users and the app backend. A `user`-scoped secret is accessible to the app backend and one specific Dashboard user. The family gives a third-party API key and a per-user OAuth token as examples of the respective scopes (lines 29–31). The object reference above describes the UI Extension request boundary.

The family maps List, Find, Set, and Delete at lines 7–23. See the exact operation references below for request details.

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-github-stripe-apps]] — app manifest and UI-extension repository evidence

## Related raw API references

- [[raw/stripe-api-apps-secret-store-set-2026-11-07|Set a secret]]
- [[raw/stripe-api-apps-secret-store-find-2026-11-07|Find a secret]]
- [[raw/stripe-api-apps-secret-store-list-2026-11-07|List secrets]]
- [[raw/stripe-api-apps-secret-store-delete-2026-11-07|Delete a secret]]

## Raw Sources

- [[raw/stripe-api-secret-management-2026-11-07|November Secret Store family, 2026-11-07]]
- [[raw/stripe-api-apps-secret-store-secret-resource-2026-11-07|Stripe Apps Secret object reference, captured 2026-11-07]]
