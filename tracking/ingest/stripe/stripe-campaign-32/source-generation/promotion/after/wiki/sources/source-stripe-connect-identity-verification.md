---
title: "November 2026 Connect identity verification"
type: source
date_ingested: 2026-12-03
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/identity-verification"
raw_files:
  - "stripe-connect-identity-verification-2026-11-07.md"
tags: [stripe, connect, verification]
---

## November 2026 Connect identity verification

This [[stripe|Stripe]] Connect guide describes Stripe’s identity verification for connected accounts. Information can cover the entity, representative and people who own or control the business. Requirements vary with country, requested capabilities, business type and structure, service agreement and risk level. Thresholds based on time or charge volume can trigger additional requirements and temporary interruptions to charges or payouts if information is missing or unverified. The guide assigns platforms ongoing fraud monitoring and independent applicable KYC and verification obligations.

### Decide what and when to collect

The guide recommends hosted Connect Onboarding for basic KYC collection. With Account Link `collection_options.fields`, collect `eventually_due` up front or `currently_due` incrementally. Where the platform collects requirements, `collection_options.future_requirements=include` adds future requirements. Dashboard onboarding settings can display additional public fields, such as a statement descriptor or support contact details. The connected account can skip additional fields that Stripe does not require.

- [[source-stripe-connect-required-verification-information#November 2026 required Connect verification information]] — Connect verification fields, document restrictions and separate eligibility scopes.

### Set business type and structure

Use the entity’s `business_type` and, for non-individuals, optionally refine it with `company.structure`. The guide says an omitted structure for a company defaults to private and requires owner information. Country tables use different structures and restrictions. For example, Australia labels `trust` restricted, the US distinguishes single- and multi-member LLCs, and the US table directs a single-member LLC electing corporate tax treatment to `private_corporation`.

> [!warning] Government entity coverage in the November capture
> The introductory business-type list describes `government_entity` as US-only. The Canada table separately describes a restricted opt-in for qualifying Canadian government entities with structure omitted or null. The Singapore table separately describes a restricted `nil` structure for government entities or organizations at least 75% government-owned. The guide directs readers to Stripe support for these restricted entries. The difference leaves platform and country eligibility unresolved.

The guide recommends localizing labels when collecting information. Its examples include EIN in the US, Business Number in Canada and Company Number in the UK.

## Related Pages

- [[source-stripe-connect-api-onboarding#November 2026 Connect API onboarding]]
- [[source-stripe-api-accounts-object#Requirements and field visibility]]
- [[source-stripe-connect-handling-api-verification#November 2026 Connect API verification handling]]
- [[source-stripe-connect-hosted-onboarding#November 2026 Stripe-hosted Connect onboarding]]

## Raw Sources

- [[raw/stripe-connect-identity-verification-2026-11-07|Identity verification for connected accounts]]
