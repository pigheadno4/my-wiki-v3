---
title: "Stripe Issuing Connect setup with Accounts v2"
type: source
date_ingested: 2026-12-17
original_format: webpage
canonical_url: "https://docs.stripe.com/issuing/connect-v2"
raw_files:
  - "stripe-issuing-connect-v2-2026-11-07.md"
tags: [stripe, issuing, connect, accounts-v2, onboarding]
---

## Overview

The November 2026 [[stripe|Stripe]] product guide describes Accounts v2 `card_creator` for connected businesses on a platform that collects requirements, bears loss liability and uses no Stripe-hosted Dashboard for connected accounts. Each business needs a connected account. Request the `recipient` configuration and its `stripe_balance.stripe_transfers` capability. The UK capability table separates commercial Charge Card and prepaid card. The guide restricts activation of the GB `commercial.stripe.charge_card` capability to `private_corporation`, `public_corporation` and `incorporated_non_profit`, excluding partnerships (raw lines 9–46). See [[stripe-issuing#Overview|Issuing]] and the [[source-stripe-api-v2-core-accounts#November 2026 Connect Accounts v2 guide|general Accounts v2 guide]] for separate legacy Issuing capability naming.

## Account, program and onboarding surfaces

Accounts v2 Create, Retrieve and Update examples use `2025-09-30.preview`. The Create prose calls its response a `storer` confirmation, but the fixture lists `card_creator`, `recipient` and `merchant` as applied and returns `merchant: null`. The GB individual in the non-live request is paired with restricted capabilities and does not prove eligibility under the company-structure rule (raw lines 44–164).

Create an Issuing Program with `platform_program` in connected-account context. The Programs example uses the v1 endpoint with `2026-10-28.preview; issuing_program_beta=v2`. Program creation requests the capability automatically; a direct capability request does not create a program, which is required to issue cards. This product guide separately illustrates v1 Account Links for hosted onboarding and v1 Account and Person requests for API onboarding and Issuing terms. It recommends distributing hosted links inside the authenticated platform application. Embedded onboarding is also documented (raw lines 166–321). See [[source-stripe-issuing-connect|the separate Accounts v1 Issuing guide]].

## Capability states, notices and events

Requesting a capability starts platform collection and Stripe verification. The overdue-requirements description uses `restricted` with `requirements_past_due`. The guide separately says a formerly active capability becomes `inactive` if new requirements are missed before the deadline. Retrieve guidance asks for `requirements` and assigned configurations via `include`; the adjacent example is a POST update including `configuration.card_creator` and `requirements` (raw lines 323–446).

For a completed application that remains unverified and inactive, the platform must email the account after 29 days from completion. Stripe separately generates an account notice and clears terms acceptance after 29 days live or one hour in sandbox. Reapply with updated business information and new acceptance (raw lines 448–461).

On a terms violation Stripe sets Issuing `inactive`, deactivates cards and notifies the account. The separate inactivity path sets `card_creator` to `restricted` after 395 days without completed card transactions. For accounts with additional capabilities, the same period must also have no payments or Treasury for platforms transactions, and the financial-account balance must be USD 9.99 or less. The account capability status webhook example is `v2.core.account[configuration.card_creator].capability_status_updated`; it shows an updated capability and a related Account retrieval URL (raw lines 463–495). See [[source-stripe-api-v2-core-accounts-event-types#Account events and follow-up retrieval|Accounts v2 event retrieval]].

## Funding and card operations

The guide associates Cardholders with their connected accounts and allows cards to use an Issuing balance or a Financial Account balance depending on configuration. For Issuing balance funding, prefund the separate issuing balance. The platform operates connected-account Dashboard tools and can set Card and Cardholder spending controls (raw lines 498–546).

## Raw Sources

- [[raw/stripe-issuing-connect-v2-2026-11-07|November 7, 2026 capture]]
