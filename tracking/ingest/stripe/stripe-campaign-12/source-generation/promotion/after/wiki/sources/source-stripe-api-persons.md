---
title: "Stripe — Persons API"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons"
raw_files:
  - "stripe-api-persons-2026-11-07.md"
tags: [stripe, api-v1, connect, persons, onboarding]
---

## Overview

The November 7, 2026 [[stripe|Stripe]] reference defines a Person as associated with a Stripe account. For `account.controller.requirement_collection=stripe`, including Standard and Express accounts, a platform can access only a subset of Person data after creating an Account Link or Account Session to start Connect onboarding. The overview does not enumerate the accessible fields. See the [[source-stripe-api-persons-object|Person object]] for its field-level descriptions and the [[source-stripe-api-accounts-object#Requirements and field visibility|Account object]] for separate Account-level visibility (raw lines 40–44).

## Endpoint map

| Operation | Request |
| --- | --- |
| [[source-stripe-api-persons-create\|Create]] | `POST /v1/accounts/{account_id}/persons` |
| [[source-stripe-api-persons-update\|Update]] | `POST /v1/accounts/{account_id}/persons/{person_id}` |
| [[source-stripe-api-persons-retrieve\|Retrieve]] | `GET /v1/accounts/{account_id}/persons/{person_id}` |
| [[source-stripe-api-persons-list\|List]] | `GET /v1/accounts/{account_id}/persons` |
| [[source-stripe-api-persons-delete\|Delete]] | `DELETE /v1/accounts/{account_id}/persons/{person_id}` |

The map routes to each operation's own prerequisites, errors and response (raw lines 7–27). The family describes `person.created`, `person.updated` and `person.deleted` when an account-associated Person is created, updated or deleted. See the [[source-stripe-api-events-types|event catalog]] and [[source-stripe-api-accounts#Field visibility during onboarding|Accounts v1 overview]] for related event and onboarding context (raw lines 29–44).

## Raw Sources

- [[raw/stripe-api-persons-2026-11-07|Persons API family, captured 2026-11-07]]
