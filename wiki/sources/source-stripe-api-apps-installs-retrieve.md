---
title: "Stripe — Retrieve a Stripe App install"
type: source
date_ingested: 2026-11-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/apps/installs/retrieve"
raw_files:
  - "stripe-api-apps-installs-retrieve-2026-11-07.md"
tags: [stripe, stripe-apps, app-installs, connect, authorization, api-v1]
---

## Summary

Stripe's November 7, 2026 reference documents `GET /v1/apps/installs/{id}` for retrieving one App Install. The install ID is required, and the response is the app install. The example uses `Stripe-Version: 2026-10-28.endive` and shows an installed test-mode resource in the public distribution channel (raw lines 9–54 and 56–63).

## Who can retrieve the install

The reference names the installing account, the app's developer using keys from the account that owns the app or from the app's managed sandbox, and the embedding platform that created that install (raw line 7). This scope applies to retrieving a specific install. See the List and Create references for their distinct caller and request boundaries.

## Related Pages

- [[stripe]]
- [[stripe-apps]]
- [[source-stripe-api-apps-installs]] — lifecycle overview
- [[source-stripe-api-apps-installs-object]] — object response fields
- [[source-stripe-api-apps-installs-list]] and [[source-stripe-api-apps-installs-create]] — list and create operations

## Raw Sources

- [[raw/stripe-api-apps-installs-retrieve-2026-11-07|Retrieve an app install API reference, captured 2026-11-07]]
