---
title: "November 2026 Accounts v2 Person Object"
type: source
date_ingested: 2026-12-01
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/persons/object"
raw_files:
  - "stripe-api-v2-core-persons-object-2026-11-07.md"
tags: [stripe, connect, accounts, api-v2]
---

## Account association and fields

A v2 Person has a unique ID, `object=v2.core.account_person` and the owning `account` ID. `created` and `updated` are UTC RFC 3339 timestamps with millisecond precision. The attribute table defines `livemode` as the live/test boolean (raw lines 44–53, 67–68, 94–95, 127–128).

Nullable fields describe personal identity and contacts, addresses and script variants, agreement attestations, documents, typed identification numbers, metadata, political exposure and the Person's relationship to the Account's business or legal entity. `nationalities` uses two-letter ISO 3166-1 alpha-2 country codes (raw lines 55–93, 97–125).

- [[raw/stripe-changelog-clover-2025-11-17-argentine-id-types-2026-11-07]] — 2025-11-17.preview reference. Dated Accounts v2 preview identifier values for Argentina.

## Illustrated identifier entry

The fixture uses a `person_test_…` Person ID, omits `livemode`, and displays only an identification type inside `id_numbers`. The schema documents the identifier collection and the live/test attribute separately. General ID-value disclosure and verification behavior are unspecified in this capture (raw lines 9–42, 82–95).

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Account Persons]]
- [[source-stripe-api-v2-core-accounts]]
- [[source-stripe-api-v2-core-persons-create]]
- [[source-stripe-api-persons-object]] for the v1 object contract.

- [[raw/stripe-api-v2-core-persons-2026-11-07]] — Persons API family and operation map.

- [[raw/stripe-api-v2-core-persons-event-types-2026-11-07]] — Persons event identifiers and trigger descriptions.

- [[raw/stripe-api-v2-core-persons-retrieve-2026-11-07]] — Persons Retrieve reference.

## Raw Sources

- [[raw/stripe-api-v2-core-persons-object-2026-11-07|Person object API reference]]
