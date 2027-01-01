---
title: "User application and interface compliance guidelines | Adyen"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/business-accounts/compliance-guidelines/user-interface"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/business-accounts/compliance-guidelines/user-interface/2026-12-27.md"
  - "adyen/docs/business-accounts/compliance-guidelines/user-interface/2026-09-15.md"
tags: [adyen, business-accounts, compliance, user-interface, consent]
---

## Overview

Adyen’s 2026-12-27 guide covers platform interfaces for financial products, including Business Accounts. It expressly disclaims legal advice. Platforms must support requests for agreed services, provide required KYC information, present agreements, disclosures and fees, obtain acceptance and maintain access to accepted agreements and free access to account information supplied through Adyen’s APIs. Adyen hosts KYC fields, agreements and terms during hosted onboarding. Components may embed some requirements (lines 19–35).

## Key takeaways

Platforms must not preselect options confirming that users have read or understood financial-services information or present themselves as banks. They should identify Adyen as provider. Ireland requires prescribed wording for all products (lines 37–43).

For all US financial products, platforms using non-hosted onboarding must show the prescribed Customer Identification Program disclosure before collecting personal information and before any colocated fields (line 59).

Business Accounts requirements cover terms, balances, transactions, references and regional identifiers (lines 45–51, 60–68). EU users need the Depositor Information Sheet before offer and annually, with acceptance confirmation. EU and UK payee checks require outcome-specific notices (lines 70–79). UK BACS-enabled accounts have mandate, debit and refund requirements (lines 81–112). US Business Accounts have separate FDIC and gambling certification requirements (lines 114–119).

Only a natural-person Authorized Signatory can consent to Adyen. All consent evidence must be retained. The procedure excludes some contractual disclosures and consents (lines 121–155).

> [!info] Documentation changes
> On 2026-09-15, the interface table went directly from UK payment processing to Business Accounts (lines 57–59). On 2026-12-27, a new US row between them covers all financial products (lines 57–60). Platforms using non-hosted onboarding must present the prescribed Patriot Act Customer Identification Program disclosure before collecting any personal information and place it first when it shares a location with the collection fields. The hosted-onboarding provision remains unchanged (both captures, line 27). Business Accounts requirements remain substantively unchanged, including the separate US FDIC and Regulation GG triggers (2026-09-15, lines 59–118, especially 113–118, and 2026-12-27, lines 60–119, especially 114–119). Both captures report the same last-modified timestamp (line 11). The addition establishes neither an effective date nor a hosted-flow exemption from identification obligations.

## Related

- [[adyen]] · [[adyen-business-accounts]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen financial-products and Adyen for Platforms UI compliance-guidelines page was last modified 2023-12-12 and captured 2026-09-15. It expressly says it is not legal advice. It combines general platform UI duties with product- and jurisdiction-specific rows; the Business Accounts row is only part of its scope. Use it as a dated design/disclosure source and confirm current obligations with the applicable Adyen and legal review. [[adyen-business-accounts]]

### Key takeaways · 2026-09-15

- The general list calls for a route to request agreed financial services, required KYC information, agreements/terms including disclosures and fees, affirmative user consent, continuing access to accepted terms and free continuing product/account access for transaction and fee information provided through Adyen APIs. Hosted onboarding puts KYC fields, agreements and terms on Adyen's hosted surface; Adyen UI components may embed some requirements. See raw lines 21-35.
- Do not preselect a confirmation that the user read or understood financial-service information. The platform must not present itself as a bank and should identify Adyen as financial-services provider. An Ireland-only all-products disclosure gives prescribed wording. See raw lines 37-43.
- The Business Accounts terms row names the Adyen Business Bank Account Agreement - User Terms (regional versions where applicable) and Adyen Privacy Statement. Its UI row names balance overview, individual transaction information, sender/receiver reference and region-specific account identifiers (IBAN/BIC for EU, bank account number for US). See raw lines 45-67.
- Conditional Business Accounts rows: EU users receive a Depositor Information Sheet before offer and annually as a same-language PDF, with user confirmation; EU/UK payee verification or confirmation requires distinct match, partial-match, no-match and unsupported-service notices; UK BACS Direct Debit functionality is specified only if the platform offers enabled Business Accounts; US rows call for FDIC wording at first UI introduction and a pre-terms internet-gambling certification with a `Yes` response unable to proceed. See raw lines 69-118. These dated statements do not establish current regional eligibility or legal sufficiency.
- The embedded Customer Disclosure and Consent Procedure distinguishes disclosure from freely given, informed, specific consent; it says only a natural-person Authorized Signatory can consent to Adyen and all remotely obtained consent evidence must be retained. It says the procedure does not encompass every disclosure or consent Adyen may require under agreements. See raw lines 120-154.

### Detail locators · 2026-09-15

- General platform UI and Ireland-only disclosure: raw lines 19-43. Product-specific terms and Business Accounts UI fields: raw lines 45-67.
- EU Depositor Information Sheet and EU/UK verification-of-payee notices: raw lines 69-78. Conditional UK BACS mandate management, debit view and refund-claim timing/details: raw lines 80-111. US FDIC and Regulation GG rows: raw lines 113-118.
- Consent-procedure scope, exclusions, authorized signatory and evidence retention: raw lines 120-154. The page is guidance, not proof that a user accepted terms, passed KYC, opened an account or completed a payment.

### Related · 2026-09-15

- [[adyen]] — provider context.
- [[adyen-business-accounts]] — Business Accounts product scope and source map.
- [[source-adyen-docs-business-accounts-onboard-users-terms-of-service]] — separate onboarding terms-acceptance workflow.

## Raw Sources

- [[raw/adyen/docs/business-accounts/compliance-guidelines/user-interface/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/business-accounts/compliance-guidelines/user-interface/2026-09-15|2026-09-15 captured UI compliance guideline]]
