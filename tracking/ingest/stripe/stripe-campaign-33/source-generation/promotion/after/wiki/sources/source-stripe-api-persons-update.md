---
title: "Stripe — Update a person"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/update"
raw_files:
  - "stripe-api-persons-update-2026-11-07.md"
tags: [stripe, api-v1, connect, persons]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `POST /v1/accounts/{account_id}/persons/{id}` updates an existing Person and returns a [[source-stripe-api-persons-object|Person object]]. Both path IDs are required strings (lines 7–15, 83–89 and 189–191).

## Identity fields and agreement acceptance

- Changing `id_number`, `id_number_secondary`, or `ssn_last_4` for the account’s representative requires the account to re-accept its terms of service. The first two fields can accept a Stripe.js PII token in place of the number, and `ssn_last_4` is U.S.-only (lines 129–137 and 178–181).
- Optional `additional_tos_acceptances` holds the legal guardian’s or authorizer’s acceptance of the required agreements. Optional `documents` can supply material for informational requests, and `person_token` can securely supply Person details (lines 91–107 and 157–158).
- For metadata, send an empty value for a key to unset that key or for `metadata` to unset every key. The illustrated request sets `metadata[order_id]=6735` under `2026-10-28.endive`, and the example response shows the stored string `"6735"` and separately shows `verification.status: unverified` (lines 12–15, 43–45, 63–78 and 151–152).

See the [[source-stripe-api-persons|Persons API overview]] for the Person field-access scope during Connect onboarding and [[source-stripe-api-accounts-update|Update an account]] for updates at the Account level.

- [[source-stripe-api-tokens-create-person]] — Create a one-use Person Token with the documented live and sandbox key constraints.

- [[source-stripe-api-tokens-create-pii]] — Separate PII Token creation and Social Security number handling.

- [[source-stripe-api-v2-core-persons-update]] — Accounts v2 Persons update has a separate endpoint and request scope.

- [[source-stripe-api-persons-object#April 2025 Basil Person US CFPB data]] — 2025-04-30.basil reference. Dated Person demographic fields and v1 Person Token Create branch.

- [[source-stripe-connect-update-verified-information#November 2026 Connect verified information updates]] — Dated updates to verified connected account identities and associated requirements.

## Raw Sources

- [[raw/stripe-api-persons-update-2026-11-07|Update a person, captured 2026-11-07]]
