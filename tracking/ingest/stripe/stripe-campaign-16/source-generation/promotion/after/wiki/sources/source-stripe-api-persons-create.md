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

## Identity and representative details

The top-level parameters list optional relationship, contact, address, agreement acceptance, document and verification details. Kana and Kanji address and name variants are Japan-only. Primary and secondary identity numbers can be supplied as Stripe.js PII tokens. The separate `person_token` securely supplies person details (raw lines 86–132, 134–153 and 167–182).

Changing the account representative's `id_number`, `id_number_secondary` or US-only `ssn_last_4` requires the account to reaccept the terms of service. The raw links to further details for individual inputs. See [[source-stripe-acceptable-verification-documents]] for separate document requirements by country (raw lines 124–132 and 170–182).

The `2026-10-28.endive` request example supplies first and last names. Its response fixture shows an account-linked Person, empty displayed requirement lists and `verification.status=unverified`. This does not establish the minimum details for a particular account or successful verification (raw lines 11–79).

- [[source-stripe-api-tokens-create-person]] — Create a one-use Person Token with the documented live and sandbox key constraints.

## Raw Sources

- [[raw/stripe-api-persons-create-2026-11-07|Create a Person API, captured 2026-11-07]]
