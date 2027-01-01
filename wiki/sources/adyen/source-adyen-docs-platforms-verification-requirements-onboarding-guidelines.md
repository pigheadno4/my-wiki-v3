---
title: "Adyen for Platforms onboarding guidelines"
type: source
date_ingested: 2026-10-16
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/2026-12-27.md"
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/2026-09-15.md"
tags: [adyen, platforms, onboarding, verification, kyc, country-requirements]
---

## Overview

The 2026-12-27 Adyen for Platforms guide describes general onboarding and Know Your Customer checks. Adyen must verify users before the platform can process their payments, pay out their funds or offer them financial products. Incorrect or incomplete business information can delay onboarding while Adyen requests supporting documents (lines 19–25).

## Key takeaways

When automatic checks fail, Adyen asks for photo ID for identity, residential address proof for residency, a registration document for an organization, a constitutional document for a sole proprietorship or a bank document for payout details (lines 29, 39, 43, 47, 51).

If the ID shows a married name, users can enter one or both surnames but must omit markers such as Epouse or Geb. If the married name is absent, a supporting marriage certificate must postdate the ID. Shortened names and initials must appear on the ID (lines 31–35).

Organizations must enter the exact registered legal name. A trading-name bank account requires both correct names. Sole proprietorships can use the owner's individual account or a trading-name account without a legal form indicating company ownership. Users must submit the correct trading name (lines 43–55).

The developing guide links to six country pages for local guidance (lines 57–85).

> [!warning] Contradiction
> Conflict between the earlier wiki summary and its evidence concerns the organization registration number. The wiki's 2026-09-15 summary (line 18) applied the document or registry matching instruction to both the legal name and registration number. The 2026-09-15 guide (lines 45–47) and 2026-12-27 guide (lines 43–45) use both for automatic verification but expressly require an exact match only for the organization's legal name in the general guidance.
>
> On 2026-09-15 Adyen said it may request documents after automatic checks fail (lines 31, 41, 45, 49, 55). On 2026-12-27 it says it asks for them (lines 29, 39, 43, 47, 51). The earlier advice to omit married-name markers became an explicit prohibition. Both versions require a marriage certificate to postdate the ID when the married name is absent from it. September specified the Legal Entity Management API for that supporting document, while December leaves the channel unspecified (2026-09-15 lines 33–37, 2026-12-27 lines 31–35).
>
> The KYC prerequisite and bank-account naming conditions remain (2026-09-15 lines 27, 57–59, 2026-12-27 lines 23, 53–55). September's inline country and entity instructions became links for the same six countries. The guide remains in development and now also links to country data formats (2026-09-15 lines 19–23, 61–306, 2026-12-27 lines 19, 57–85). The links establish neither continuation nor withdrawal of individual local rules.

## Related

- [[adyen]] · [[adyen-platforms]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2026-09-15 [[adyen]] for Platforms page gives onboarding best practices and selected country/region examples for identity, residency, organization/sole-proprietor and payout-bank verification. It explicitly says the page is **in development** and more countries/regions will be added. It is a dated provider guide for preparing user information, not a complete global requirements matrix, current legal advice, proof of verification, or evidence that account-holder capabilities are granted. [[adyen-platforms]]

### Key takeaways · 2026-09-15

- Adyen says it must verify a platform's users before processing their payments, paying out funds, or offering financial products. Incorrect or incomplete business information can delay onboarding and trigger requests for supporting documents. Identity and address checks may be automatic, with photo ID or residential-address proof requested if they fail. Organization legal name and registration number should match the official document/registry; a trading name is not a substitute. A bank document may be requested if automatic payout-bank verification fails. These are different user, legal-entity and bank-detail checks, not proof of a payout.
- Name/document conditions are specific: shortened names or initials may be submitted only when they appear on the ID; a marriage certificate for a married name absent from an ID is accepted only if issued after that ID. Organizations with a trading-name bank account must provide both correct trading and legal names. Sole proprietors may use an owner account or a trading-name account, subject to the stated ownership-form/name limits.
- **Australia:** the snapshot's Individuals tab calls for a bank document, while its Organizations and Sole proprietorships tabs specify registered-name and legal/registration-data rules. It says trusts are supported only in Australia and New Zealand in this snapshot, can use API or hosted onboarding, and require a trust deed plus at least settlor, trustee and beneficiary members, among other trust information. This is a dated platform-onboarding statement, not current trust-product availability.
- **Canada, France, Germany and UK:** the page gives entity-specific examples rather than one uniform rule. Canada requires a registration or constitutional document for organizations and describes hosted instant bank verification for individuals and organizations. France requires an ID for hosted-onboarded individuals, gives a limited extension for certain older French IDs (not those issued to under-18 cardholders), and requires full organization legal names rather than trading names. Germany describes hosted instant bank verification and exact organization legal names, while registered sole proprietors need correctly formatted registration numbers. The UK allows a CitizenCard for individual ID in this guide and requires a constitutional document for sole proprietorship verification. Refer to raw country sections for document examples and conditions.
- **United States:** the guide requires the last four SSN digits for individual users and presents full SSN, personal-data correction or SSN proof if verification with four digits fails. Hosted instant bank verification is described for individuals and companies, with bank-document review as an alternative; bank forms and checks have specific acceptance conditions. US organizations must use the full registered legal name; the page says EIN is the only accepted organization registration/tax number. Do not generalize these US rules to other countries or entity types.

### Detail locators · 2026-09-15

- **In-development scope and general KYC, name and bank-data guidance:** raw lines 15–59.
- **Australia individuals, organizations, sole proprietors and trust/member/deed conditions:** raw lines 61–122.
- **Canada document/instant-bank routes:** raw lines 124–150.
- **France ID, bank, organization and sole-proprietor conditions:** raw lines 152–200.
- **Germany and UK entity-specific conditions:** raw lines 202–260.
- **US individual SSN, bank and organization EIN conditions:** raw lines 262–306.

### Related · 2026-09-15

- [[adyen-platforms]]
- [[adyen-payouts]] — financial outcome remains a separate question

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/2026-09-15|Adyen Platforms onboarding guidelines — collected 2026-09-15]]
