---
title: "Stripe — The Person object"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-02
original_format: webpage
canonical_url: "https://docs.stripe.com/api/persons/object"
raw_files:
  - "stripe-changelog-basil-2025-03-31-political-exposure-persons-api-2026-11-07.md"
  - "stripe-changelog-basil-2025-04-30-add-us-cfpb-data-to-person-2026-11-07.md"
  - "stripe-changelog-acacia-2024-11-20-authorizer-person-api-2026-11-07.md"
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

- [[source-stripe-api-accounts-object#March 2025 Basil read-only KYC fields]] — 2025-03-31.basil reference. Listed Account and Person read-only KYC fields across requirement collection modes.

- [[source-stripe-api-accounts-object#October 2025 Clover Accounts v1 representative declaration]] — 2025-10-29.clover reference. Dated Accounts v1 representative declaration and exact REST scope.

### November 2024 Acacia Person authorizer relationship

The `2024-11-20.acacia` changelog adds an authorizer role for connected-account representative authority verification. Where authority transfer is available, a person who is usually a registered business representative can authorize the separate Stripe account representative. An account can have one authorizer, and that person cannot be its Stripe account representative. Stripe may request a company authorization document (changelog raw lines 5–17, 27–29, 79–86).

The changelog illustrates [[source-stripe-api-persons-create#Identity and representative details|Person Create]] with `relationship[authorizer]=true`. Its REST table separately lists `Account#persons.relationship`, linked to [[source-stripe-api-persons-list|List Persons]], and Person Token Create `person.relationship`. The Python binding row also names the Person object and Create, List and Modify bindings. These are the published example, REST and SDK scopes (changelog raw lines 19–24, 33–47).

### March 2025 Basil Person political exposure enum

The March 31 release pins `Stripe-Version: 2025-03-31.basil`. Its prose says Person `political_exposure` becomes an enum rather than a free-form string. It directs integrations to update Person creation, updates and code expecting values outside the enum. The REST table’s only explicit field row is Person Token Create `person.political_exposure`, changing from string to the values `existing` or `none` (changelog raw lines 9–25, 63–70).

The Python table lists Account CreatePerson, Account ModifyPerson and Token Create Person inputs. Java and Node.js list the token field. Ruby, PHP, Go and .NET change sections are marked unaffected (changelog raw lines 27–59). The capture leaves the exact rejection and treatment of previously stored values unspecified. See [[source-stripe-api-tokens-create-person#Purpose and key scope|Person Token Create]] and [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

### April 2025 Basil Person US CFPB data

The April 30 release pins `Stripe-Version: 2025-04-30.basil` and adds `us_cfpb_data` to the Persons API. Its `ethnicity_details` and `race_details` sub-hashes allow multiple enum values and free text. `self_identified_gender` is a free-text field. The Person Create example shows selected values and gives no complete enum or validation rules (changelog raw lines 9–18, 77–84).

The REST table lists the Person object, [[source-stripe-api-persons-create|Person Create]], [[source-stripe-api-persons-update|Person Update]] and the `person` branch of [[source-stripe-api-tokens-create-person#Purpose and key scope|v1 Person Token Create]]. Core Person Tokens v2 are outside this REST row. SDK changes have their own binding scope (changelog raw lines 27–73).

Stripe describes the change in the context of US small-business financing and says data its financial partners share with the CFPB is anonymized. The note does not define account-specific obligations, general field requiredness, permission or retention rules, or a Person state transition (changelog raw lines 11, 21–23). See [[source-stripe-api-changelog#Named release families and preview companions|Basil release navigation]].

## Requirements and verification

The nullable `requirements` and `future_requirements` fields describe information to collect and its timing. For visibility rules about the parent Account itself, see [[source-stripe-api-accounts#Field visibility during onboarding]] and [[source-stripe-api-accounts-object#Requirements and field visibility]].

- [[raw/stripe-changelog-2019-02-19-verification-accounts-persons-supports-front-back-2026-11-07]] — 2019-02-19 archived Stripe API reference. Historical verification document hash, front/back slots and error codes.

- [[raw/stripe-changelog-2019-09-09-adds-detail-code-person-document-verification-2026-11-07]] — 2019-09-09 archived Stripe API reference. Historical Person document detail code.

- [[source-stripe-api-accounts-object#March 2025 Basil requirement error codes]] — 2025-03-31.basil reference. Accounts v1, Capability, Person and external bank account requirement error codes.

- [[source-stripe-api-accounts-object#September 2025 Clover business type verification error]] — 2025-09-30.clover reference. Dated business type verification error and REST and SDK coverage.

- [[source-stripe-api-accounts-object#July 2026 preview eventually due requirement errors]] — 2026-07-29.preview reference. Dated eventually due validation and verification errors in object and webhook payloads.

- [[source-stripe-api-accounts-object#September 2026 Endive eventually due requirement errors]] — 2026-09-30.endive reference. Dated Account, Person and Capability requirement errors.

- [[source-stripe-connect-additional-verifications-identity-document#November 2026 Connect identity document verification]] — Dated Connect guide to identity document collection and verification.

## Raw Sources

- [[raw/stripe-changelog-basil-2025-03-31-political-exposure-persons-api-2026-11-07|March 31, 2025 Basil Person political exposure changelog]]
- [[raw/stripe-changelog-basil-2025-04-30-add-us-cfpb-data-to-person-2026-11-07|April 30, 2025 Basil Person US CFPB data changelog]]
- [[raw/stripe-changelog-acacia-2024-11-20-authorizer-person-api-2026-11-07|Person authorizer relationship, 2024-11-20.acacia]]
- [[raw/stripe-api-persons-object-2026-11-07|The Person object, captured 2026-11-07]]
