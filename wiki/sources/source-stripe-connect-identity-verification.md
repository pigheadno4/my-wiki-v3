---
title: "November 2026 Connect identity verification"
type: source
date_ingested: 2026-12-03
date_updated: 2026-12-29
original_format: webpage
canonical_url: "https://docs.stripe.com/connect/identity-verification"
raw_files:
  - "stripe-connect-identity-verification-2026-12-29.md"
  - "stripe-connect-identity-verification-2026-11-07.md"
tags: [stripe, connect, verification]
---

## December 29, 2026 · Identity verification for connected accounts

For connected accounts where the platform collects and submits KYC information, Stripe attempts verification and may request additional documents. Stripe temporarily pauses charges or payouts if required information is missing or unverified at applicable thresholds.

Even after Stripe verifies a connected account, platforms must continue monitoring for and preventing fraud. They must not rely on Stripe’s verification to satisfy independent legal KYC or verification requirements.

- Choose `collection_options.fields` based on the account’s location and requested capabilities. Collect `eventually_due` up front or `currently_due` incrementally. Set `collection_options.future_requirements` to `include` to collect future requirements.
- Use `identity.entity_type` and, for non-individuals, optional `identity.business_details.structure` in Accounts v2. Accounts v1 uses `business_type` and `company[structure]`. Omitting a company’s structure defaults it to private and requires owner information.

> [!warning] Contradiction
> The business-type list limits `government_entity` to US connected accounts. Canada lists a restricted opt-in with structure omitted or null for specified government entities. Singapore lists restricted `nil` for government entities or organizations at least 75% government-owned. Both tables direct readers to Stripe Support. The guide leaves eligibility outside the US unresolved.

On 2026-11-07, the guide described platform collection, presented up-front and incremental collection in one unversioned section and linked to Accounts v1 business fields (lines 14, 43–56, 83, 96). On 2026-12-29, it explicitly limits scope to platform collection and submission, presents both choices separately for Accounts v2 and v1 and adds the v2 entity and structure paths (lines 9, 45–58, 83–94, 121, 134). Both retain the same collection timing, future-requirements setting and private-company default (2026-11-07 lines 45, 56, 98 and 2026-12-29 lines 49, 58, 85, 94, 136).

Evidence — [[raw/stripe-connect-identity-verification-2026-12-29|Identity verification for connected accounts, December 29]] · 2026-12-29 lines 9–24 and 26–43 cover responsibility, continuing obligations and verification thresholds. Lines 47–58 and 83–94 cover Accounts v2 and v1 onboarding. Lines 119–136, 182–188 and 233–239 cover classification and government restrictions.

Related — [[stripe]] · [[stripe-connect-onboarding]]

## Earlier documentation

The following notes reflect earlier captures. Use the dated update above for changed guidance.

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

- [[raw/stripe-connect-identity-verification-2026-12-29|December 29, 2026 · Identity verification for connected accounts]]

- [[raw/stripe-connect-identity-verification-2026-11-07|Identity verification for connected accounts]]
