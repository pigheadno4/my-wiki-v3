---
title: "Stripe — Delete a Person relationship"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/delete"
raw_files:
  - "stripe-api-persons-delete-2026-11-07.md"
tags: [stripe, api-v1, connect, persons]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `DELETE /v1/accounts/{account_id}/persons/{id}` to delete an existing Person's relationship to the account's legal entity. Both the Account and Person IDs are required (raw lines 5–7, 11–15 and 27–31).

You cannot delete the account's representative. If your integration uses the `executive` parameter, you also cannot delete the only verified executive on file (raw line 7).

The endpoint returns the deleted Person. The `2026-10-28.endive` example shows a Person response with `deleted=true`. The capture does not give errors for the two protected roles or describe effects on data retention (raw lines 11–25 and 33–35).

## Related

- [[source-stripe-api-persons]] — Persons API and onboarding scope.
- [[source-stripe-api-accounts-delete]] — Separate operation for deleting a Connect Account.

- [[source-stripe-api-v2-core-persons-delete]] — Separate Accounts v2 Persons delete API and its operation-specific scope.

## Raw Sources

- [[raw/stripe-api-persons-delete-2026-11-07|Delete a Person API, captured 2026-11-07]]
