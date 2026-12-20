---
title: "Stripe — Create a Person"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/create"
raw_files:
  - "stripe-api-persons-create-2026-11-07.md"
tags: [stripe, api-v1, connect, persons, verification]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference documents `POST /v1/accounts/{account_id}/persons`. Supply the required Account path ID. The response is a [[source-stripe-api-persons-object|Person object]] associated with the account. See the [[source-stripe-api-persons|Persons API]] for the separate onboarding visibility restriction (raw lines 5–17, 81–84 and 184–186).

- [[raw/stripe-api-v2-core-persons-2026-11-07]] — Separate Accounts v2 Persons family map and operation paths.

## Identity and representative details

The top-level parameters list optional relationship, contact, address, agreement acceptance, document and verification details. Kana and Kanji address and name variants are Japan-only. Primary and secondary identity numbers can be supplied as Stripe.js PII tokens. The separate `person_token` securely supplies person details (raw lines 86–132, 134–153 and 167–182).

Changing the account representative's `id_number`, `id_number_secondary` or US-only `ssn_last_4` requires the account to reaccept the terms of service. The raw links to further details for individual inputs. See [[source-stripe-acceptable-verification-documents]] for separate document requirements by country (raw lines 124–132 and 170–182).

The `2026-10-28.endive` request example supplies first and last names. Its response fixture shows an account-linked Person, empty displayed requirement lists and `verification.status=unverified`. This does not establish the minimum details for a particular account or successful verification (raw lines 11–79).

- [[source-stripe-api-tokens-create-person]] — Create a one-use Person Token with the documented live and sandbox key constraints.

- [[source-stripe-api-v2-core-persons-create]] — Accounts v2 Persons create has a separate endpoint and request scope.

- [[source-stripe-api-v2-core-persons-object]] — Accounts v2 Persons object has a separate endpoint and request scope.

- [[source-stripe-api-v2-core-person-tokens-create]] — Separate Accounts v2 Person Token creation and scope.

- [[raw/stripe-changelog-2019-08-14-accounts-many-countries-require-specifying-capabilities-2026-11-07]] — 2019-08-14 archived Stripe API reference. Person account-opener and executive flags. The captured body concerns Person despite a capability-themed URL.

- [[source-stripe-api-persons-object#November 2024 Acacia Person authorizer relationship]] — 2024-11-20.acacia reference. Person authorizer eligibility and operation-specific evidence.

- [[source-stripe-api-persons-object#April 2025 Basil Person US CFPB data]] — 2025-04-30.basil reference. Dated Person demographic fields and v1 Person Token Create branch.

## Raw Sources

- [[raw/stripe-api-persons-create-2026-11-07|Create a Person API, captured 2026-11-07]]
