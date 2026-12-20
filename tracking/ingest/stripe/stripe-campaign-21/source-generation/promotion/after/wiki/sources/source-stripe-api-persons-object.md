---
title: "Stripe — The Person object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/object"
raw_files:
  - "stripe-api-persons-object-2026-11-07.md"
tags: [stripe, api-v1, connect, persons]
---

## Overview

This [[stripe|Stripe]] API v1 reference was captured on 2026-11-07 and describes fields for a Person associated with a Stripe account, including the account relationship, identity details, requirements, and verification status (lines 15–25, 30–76, and 102–115). Its object example is an empty `{}` (lines 9–11).

## Identity and scoped fields

- The `account` field identifies the associated account. `additional_tos_acceptances` describes the legal guardian’s acceptance of required Stripe service agreements.
- The Kana and Kanji address variants are Japan-only. The source explicitly marks selected identity fields, such as `email`, name fields, and `relationship`, as also available for accounts where `controller.requirement_collection` is `stripe`. The [[source-stripe-api-persons|Persons API overview]] separately describes the subset of Person data available after Connect onboarding starts through an Account Link or Account Session.
- `id_number_provided` can be true when the full number or the required part has been provided. `id_number_secondary_provided` is a separate nullable indicator. `ssn_last_4_provided` is US-only. These indicators report submission. The `verification` field separately reports the Person’s verification status.

- [[raw/stripe-changelog-2019-10-08-renames-person-object-relationship-attribute-2026-11-07]] — 2019-10-08 archived Stripe API reference. Person relationship field rename.

## Requirements and verification

The nullable `requirements` and `future_requirements` fields describe information to collect and its timing. For visibility rules about the parent Account itself, see [[source-stripe-api-accounts#Field visibility during onboarding]] and [[source-stripe-api-accounts-object#Requirements and field visibility]].

- [[raw/stripe-changelog-2019-02-19-verification-accounts-persons-supports-front-back-2026-11-07]] — 2019-02-19 archived Stripe API reference. Historical verification document hash, front/back slots and error codes.

- [[raw/stripe-changelog-2019-09-09-adds-detail-code-person-document-verification-2026-11-07]] — 2019-09-09 archived Stripe API reference. Historical Person document detail code.

## Raw Sources

- [[raw/stripe-api-persons-object-2026-11-07|The Person object, captured 2026-11-07]]
