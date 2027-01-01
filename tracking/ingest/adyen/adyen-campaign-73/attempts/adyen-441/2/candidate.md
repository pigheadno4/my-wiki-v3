---
title: "Adyen Issuing: Determine verification requirements"
type: source
date_ingested: 2026-10-19
original_format: webpage
canonical_url: "https://docs.adyen.com/issuing/verification-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/issuing/verification-requirements/2026-12-27.md"
  - "adyen/docs/issuing/verification-requirements/2026-09-15.md"
tags: [adyen, issuing, verification, kyc, onboarding]
---

## Overview

The 2026-12-27 Adyen Issuing and Adyen for Platforms guide tells platforms to collect and submit verification information based on the user’s operating country or region, legal entity type and requested capability levels. For card issuance, collect the user’s VAT number or, where there is no VAT system, tax ID. The sole-proprietorship list conditions VAT collection on registration, leaving the unregistered case in a VAT jurisdiction unresolved (lines 19–37, 186–196).

## Key takeaways

For US users across all financial products, include the Patriot Act / Customer Identification Program (CIP) disclosure in onboarding despite the general statement at line 31. Adyen checks the flow. Without hosted onboarding, present the disclosure before collecting any personal information, before the fields if shown together. Line 227 supplies the copy (lines 215–227).

Minor onboarding requires Legal Entity Management API v3 or v4. Under-13s cannot onboard. Residency determines age and representative requirements (lines 39–65).

Collect information on the main and associated entities. For private companies, create and link individual entities for each owner (lines 67–71). See lines 75–111 and 128–171 for country support and organization checks. Confirm account-holder-only verification for multiple card users sharing a balance account with Adyen (lines 198–202). Higher levels may entail additional checks and monitoring. Thresholds apply per card per day (lines 204–213).

> [!warning] Contradiction
> Conflict between the general integration statement and the specific US onboarding instructions. On 2026-09-15, line 31 said existing Platforms or Issuing integrations had no additional requirements, and lines 204–221 went directly from capability levels to next steps. On 2026-12-27, line 31 retains that statement, but lines 215–227 require US onboarding flows across all financial products to include the CIP disclosure. Adyen checks the flow. Without hosted onboarding, the platform must present the disclosure before collecting any personal information and before any fields shown alongside it. The general statement cannot justify skipping the US requirement. Neither capture establishes its effective date or a previous exemption.
>
> Three qualifications apply equally to the September and December guidance. On 2026-09-15 and 2026-12-27, line 41 requires Legal Entity Management API v3 or v4 for minors and directs platforms to contact Adyen for information. Contact is not stated as a prerequisite. In both captures, line 147 requires at least one control UBO if nobody qualifies through ownership or the organization operates in the United States, regardless of where it was formed. Line 140 ties possible additional due diligence or rejection to associated UBOs, signatories and directors residing outside Adyen’s supported countries and regions. Residence abroad alone does not establish that condition. Both captures retain the verification factors, unresolved VAT qualification, residency bands, shared-account example and capability thresholds (2026-09-15 and 2026-12-27, lines 19–25, 43–65, 186–213).

## Related

- [[adyen]] · [[adyen-issuing]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen guide (last modified 2021-02-24, captured 2026-09-15) explains how to determine verification information to collect for an Adyen Issuing or Adyen for Platforms user. Requirements vary by country/region of operation, legal-entity type and requested card-issuing capability level. It routes country/entity-specific minimum data to a separate reference and says card issuance also requires the user's VAT number, or tax ID where there is no VAT system. Its tables are dated documentation, not a current eligibility, legal or capability decision.

### Key takeaways · 2026-09-15

- Establish the **main legal entity** holding the contractual relationship, collect its information, and create/link individual legal entities for associated owners where applicable. The page describes organization, individual and sole-proprietorship categories and a country-by-entity support matrix (raw lines 67-113, 115-196). Consult the linked minimum-required-information reference for country-specific fields rather than treating the page's general lists as complete.
- Minor onboarding is described as possible only with Legal Entity Management API v3 or v4 and Adyen contact. Under 13 cannot be onboarded. The snapshot's residency table says EU (including Norway, Switzerland and UK) ages 16–18 and Australia/Canada/US ages 13–18 may be onboarded with a legal representative who is also onboarded as an authorized signatory; Hong Kong and Singapore under-18s cannot. The representative information, consent statement and possible ID request appear at raw lines 39-65. These are dated provider statements, not current legal advice.
- For organizations, the snapshot identifies ownership UBOs at 25% or more, control UBOs if ownership identifies none (and for US organizations), at least one signatory, and country-specific director requirements. All qualifying ownership UBOs must be identified; certain foreign-resident associated individuals may require extra due diligence or be unacceptable under Adyen's risk tolerance (raw lines 128-149). Confirm individual/entity acceptance with Adyen.
- A multiple-card-user/one-balance-account scenario may verify only the account holder; the page directs the platform to discuss and confirm that use case with Adyen, so it is not a blanket exemption for named card users (raw lines 198-202).
- Card-issuing `withdrawFromAtm`, `withdrawFromAtmInRestrictedCountries`, `useCardInRestrictedCountries` and `useCardInRestrictedIndustries` are mapped to low, medium or high levels. Amount thresholds are **per card, per day**; higher levels may require more checks and monitoring. Exact dated values and `0`/`>0` distinctions remain in the raw table (raw lines 204-213). A level does not prove that a particular card or authorization is active/allowed.

### Material qualification · 2026-09-15

The page's general Issuing statement says to collect a VAT number, or a tax ID where there is no VAT system (raw line 25), while its sole-proprietorship general list says VAT number **if the business has VAT registration** (raw lines 186-196). The page does not reconcile the two scopes; keep both conditions and confirm the relevant country/entity requirement in the referenced detailed guide and with Adyen. The source also contains an incomplete phrase about the main entity's contractual counterparty (raw line 71), so no missing party is inferred.

### Detail locators · 2026-09-15

- Country/region examples and linked detailed KYC reference: raw lines 33-37. Legal-entity support matrix: raw lines 75-111. General organization, individual and sole-proprietorship collection lists: raw lines 115-196. UBO ID-number country list: raw lines 151-171.

### Related · 2026-09-15

- [[adyen]] — provider.
- [[adyen-issuing]] — Issuing concept and source route.

## Raw Sources

- [[raw/adyen/docs/issuing/verification-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/issuing/verification-requirements/2026-09-15|2026-09-15 capture of Adyen Issuing verification requirements]]
