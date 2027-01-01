---
title: "November 2026 Retrieve an Accounts v2 Account API"
type: source
date_ingested: 2026-12-01
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/api/v2/core/accounts/retrieve"
raw_files:
  - "stripe-api-v2-core-accounts-retrieve-2026-12-29.md"
  - "stripe-changelog-clover-2025-12-15-accounts-v2-responsibilities-2026-11-07.md"
  - "stripe-api-v2-core-accounts-retrieve-2026-11-07.md"
tags: [stripe, accounts-v2, connect, api-reference]
---

## December 29, 2026 · Retrieve an account

Stripe’s `GET /v2/core/accounts/{id}` retrieves an Accounts v2 Account. The reference now distinguishes three HTTP 400 errors for reading a connected account’s KYC data.

For KYC read, distinguish an account that cannot accept the full service agreement (`kyc_access_full_service_agreement_not_supported`) from one that has not accepted it (`kyc_access_not_allowed_service_agreement`). Check separately for a country that does not support KYC sharing (`kyc_access_not_allowed_for_country`).

The 2026-11-07 error table omitted all three KYC read errors (lines 123–133). The 2026-12-29 table lists them (lines 123–136). Both captures retain the same optional `include` selectors and Account return type (lines 93–121 in each). The request example moves from `2026-10-28.endive` to `2026-12-16.endive`, and the response example changes `configuration.merchant.applied` from a timestamp to `true` and both country values from `us` to `US` (lines 14, 32, 61 and 70 in each). These examples alone establish no contract change or rollout date.

Evidence — [[raw/stripe-api-v2-core-accounts-retrieve-2026-12-29|Retrieve an account, December 29]] · 2026-12-29 Request and Response lines 12–17, 30–32, 58–71, Parameters and Returns lines 93–121, Error Codes lines 123–136.

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

## Retrieve an Account and select response fields

`GET /v2/core/accounts/{id}` returns an Account. Its optional `include` array can expose `configuration.customer`, `configuration.merchant`, `configuration.recipient`, `defaults`, `future_requirements`, `identity`, and `requirements`. The Endive example uses indexed query fields to include defaults, identity and the merchant configuration. The response illustrates applied customer and merchant configurations while only the merchant configuration details appear. Its card capability is `restricted` with `requirements_past_due` and resolution `provide_info`. Those fields describe the fixture. (Raw lines 5–91 and 93–121.)

- [[source-stripe-api-v2-core-accounts-object#November 2025 preview Accounts v2 future requirements]] — 2025-11-17.preview reference. Dated future requirements and include-dependent access.

- [[source-stripe-api-authentication#November 2026 Connect authentication]] — Dated Connect authentication guide with connected-account context.

### December 2025 preview Accounts v2 included responsibilities

In the December 15, 2025 preview, the response always includes `defaults.responsibilities` when `defaults` is selected in `include`. The object is present even when `fees_collector` and `losses_collector` are null, including when neither was set during Account Create or Update. Previously, the release says `requirements_collector` was not returned unless both other collector fields were present. Stripe directs existing preview integrations to accept the new response shape and handle null collector values. The note gives no full payload fixture, validation code, or presence rule when `defaults` is omitted from `include`. (December changelog lines 9–19.)

The REST row compresses one optional-to-required and two required-to-optional changes under `V2.Core.Account.defaults.responsibilities` without separately labeling the transitions. The prose supplies the named null-handling rules. Ruby, Python, PHP and Node.js list the transitions. Java, Go and .NET are marked unaffected in the change tables. The schema links and direct REST upgrade use `2025-12-15.preview`. The introduction separately dates Accounts v2 GA-channel availability to `2025-12-15.clover`. See [[source-stripe-api-v2-core-accounts-object#Identity, configurations, and access|Account configuration and defaults]], [[source-stripe-api-includable-response-values#Summary|include-dependent response values]], and [[stripe-index#Stripe API changelog navigation|Stripe API changelog navigation]]. (Lines 9, 23–74.)

- [[source-stripe-api-v2-core-accounts-object#December 2025 preview Accounts v2 capability requested field removal]] — Related preview change removing the returned requested field from capability hashes.

## Identifier and access errors

The reference lists HTTP 400 for v2 incompatibility and access, including the case that calls for a newer API version or Connect onboarding. It lists distinct errors for supplying a v1 Account ID or v1 Customer ID to Accounts v2, plus 404 `not_found`. The 429 account rate-limit description refers to update concurrency and gives no separate Retrieve threshold. (Raw lines 123–133.)

## Related Pages

- [[stripe|Stripe]]
- [[stripe-accounts-v2#Accounts and configurations|Accounts v2 account operations]]
- [[source-stripe-api-v2-core-accounts-object|Accounts v2 Account Object]]
- [[source-stripe-api-includable-response-values|API v2 response shaping]]
- [[source-stripe-accounts-v2-use-accounts-as-customers#Interoperability and events|Accounts v2 customer interoperability]]

## Raw Sources

- [[raw/stripe-api-v2-core-accounts-retrieve-2026-12-29|December 29, 2026 · Retrieve an account]]

- [[raw/stripe-changelog-clover-2025-12-15-accounts-v2-responsibilities-2026-11-07|December 15, 2025 preview Accounts v2 included responsibilities changelog]]
- [[raw/stripe-api-v2-core-accounts-retrieve-2026-11-07|November 2026 Accounts v2 Retrieve Account reference]]
