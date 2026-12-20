---
title: "Stripe — Retrieve a person"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/retrieve"
raw_files:
  - "stripe-api-persons-retrieve-2026-11-07.md"
tags: [stripe, api-v1, connect, persons]
---

## Overview

This [[stripe|Stripe]] reference was captured on 2026-11-07. `GET /v1/accounts/{account_id}/persons/{id}` retrieves an existing Person for the given account. Both path parameters are required strings. The endpoint returns a [[source-stripe-api-persons-object|Person object]] (lines 7–14, 79–87).

## Example and field visibility

The illustrated request uses `Stripe-Version: 2026-10-28.endive`. The response separately shows requirements, future requirements, relationship, submission indicators, and `verification.status: unverified` (lines 19–77). The illustrated Person IDs differ between the request and response.

The [[source-stripe-api-persons|Persons API overview]] documents limited access to Person data after Connect onboarding starts for accounts whose requirements Stripe collects. The [[source-stripe-api-accounts#Field visibility during onboarding|Accounts v1 overview]] describes visibility of Account fields.

## Raw Sources

- [[raw/stripe-api-persons-retrieve-2026-11-07|Retrieve a person, captured 2026-11-07]]
