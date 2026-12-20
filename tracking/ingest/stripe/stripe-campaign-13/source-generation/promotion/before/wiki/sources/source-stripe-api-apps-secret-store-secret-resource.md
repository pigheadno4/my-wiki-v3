---
title: "Stripe — The Stripe Apps Secret Store object"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/secret_store/secret_resource"
raw_files:
  - "stripe-api-apps-secret-store-secret-resource-2026-11-07.md"
tags: [stripe, stripe-apps, secret-store, access-control, api-v1]
---

## Summary

The November 7, 2026 Stripe reference defines the `apps.secret` object. Its `name` is unique within its scope. The sample is an account-scoped test-mode object with null `expires_at` and no `payload` field (raw lines 9–21 and 25–44).

## Scope, payload, and deletion

The reference describes `payload` as the nullable plaintext secret value. It is omitted by default and available through the documented `expand` request parameter. Requests from UI extensions can access only account-scoped secrets or secrets scoped to the extension user's own identity (raw lines 46–50).

`expires_at` is the nullable Unix timestamp after which the secret is deleted. `deleted: true` indicates deletion. `livemode` distinguishes live and test objects (raw lines 34–41). The object reference is the source for these field semantics. Consult the endpoint references for operation-specific requests.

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

- [[raw/stripe-api-apps-secret-store-secret-resource-2026-11-07|Stripe Apps Secret object reference, captured 2026-11-07]]
