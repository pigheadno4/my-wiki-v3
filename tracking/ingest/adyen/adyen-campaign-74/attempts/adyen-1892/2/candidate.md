---
title: "User application and interface | Adyen Docs"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/compliance-financial-products/user-interface"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/compliance-financial-products/user-interface/2026-12-27.md"
  - "adyen/docs/platforms/compliance-financial-products/user-interface/2026-09-15.md"
tags: [adyen, platforms, financial-products, user-interface, compliance]
---

## Overview

Adyen’s December 27, 2026 guide covers platform interfaces for requesting agreed financial services, providing KYC information, accepting agreements and accessing account information. It gives compliance guidance and disclaims legal advice (lines 19–35).

## Key takeaways

Platforms must let users request any financial service agreed with Adyen. Adyen hosts KYC fields, agreements and terms during hosted onboarding. Components may cover some requirements. Platforms must keep accepted agreements accessible, provide free ongoing access to applicable account information and never preselect confirmation of reading or understanding financial services information (lines 23–37). Only an Authorized Signatory who is a natural person can consent to Adyen. Retain all consent evidence (lines 176–191).

For all US financial products without hosted onboarding, show the prescribed Customer Identification Program disclosure before collecting personal information, placing it first if it shares a location with the fields (line 63).

For UK business accounts enabled for BACS Direct Debits, cancellations take effect immediately. Confirm them to account holders and call the cancellation API immediately after cancellation. Send refund claim details to Adyen the same business day the claim is made (lines 85–116).

For UK Capital merchant cash advances, replace balance, term and repayment details with sales-based figures. Show the prescribed highlighted disclosure before the user is bound and the signing statement directly above the Terms of Service acceptance button (lines 139–143).

> [!info] Documentation changes
> The summary of the 2026-09-15 capture incorrectly described requests as limited to agreed financial services. Both 2026-09-15 line 23 and 2026-12-27 line 23 require platforms to let users request any financial service they have agreed with Adyen to provide. Neither establishes a general prohibition on requests for other services.
>
> The 2026-09-15 summary also understated and broadened the rule on preselected acknowledgements. Both 2026-09-15 line 37 and 2026-12-27 line 37 prohibit preselecting confirmation that the user has read or understood financial services information. Both captures prohibit presenting the platform as a bank and recommend identifying Adyen as provider. Ireland requires prescribed wording for every product identifying De Nederlandsche Bank as authorising Adyen and the Central Bank of Ireland as regulating it for consumer protection rules (2026-09-15 and 2026-12-27, lines 39–43 in each).
>
> On 2026-09-15, the interface table went directly from UK payment processing to business accounts (lines 61–63). On 2026-12-27, line 63 adds a disclosure for all US financial products in non-hosted onboarding. Platforms must present it before collecting personal information and first if it shares a location with the fields. Adyen still hosts KYC fields, agreements and terms in hosted onboarding (line 27 in both captures).
>
> The 2026-09-15 Capital row described financing and repayment information without a UK merchant cash advance exception (lines 130–140). The 2026-12-27 row refers to alternative ways of repaying a loan and requires different figures and two disclosures for UK merchant cash advances in the Capital interface (lines 131–145). It establishes no reporting requirement. The Charge Card repayment-method display remains unchanged (2026-09-15 line 125, 2026-12-27 line 126).
>
> For UK BACS-enabled business accounts, cancellation itself still triggers the immediate API call. Confirmation to the holder is a separate duty. Refund requests remain possible at any time, with entitlement for direct debit errors and claim details due to Adyen the same business day (2026-09-15 lines 84–115, 2026-12-27 lines 85–116). Neither capture establishes when the added guidance took effect.

## Related

- [[adyen]] · [[adyen-financial-products]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Adyen for Platforms financial-products compliance-guideline page, last modified 2023-12-12 and captured 2026-09-15, describes user-application and interface disclosures, consent, account access and product/country-specific display requirements. It expressly disclaims legal advice. These are dated Adyen guideline statements, not proof of current law, product availability, configuration, user consent, or an executed financial operation. See [[adyen]], [[adyen-platforms]], and [[adyen-financial-products]].

### Key takeaways · 2026-09-15

- The page calls for a UI where users request only financial services agreed between the platform and Adyen, supply required KYC information, see agreements/terms and fees, give consent, retain access to accepted agreements, and access applicable account/transaction/fee information free of charge. Hosted onboarding hosts KYC fields, agreements and terms at Adyen; some requirements may be embedded in Adyen UI components. The platform should not present itself as a bank, should identify Adyen as financial service provider, and should not preselect acknowledgement options (raw lines 19–43).
- Product-specific terms and UI content differ for UK-only payment processing, business accounts, Issuing and Capital. The dated table further limits EU business-account depositor information sheets; EU/UK verification/confirmation-of-payee notices; UK BACS Direct Debit mandate, transaction and refund-claim UI; US business-account FDIC and internet-gambling wording; US Issuing/Capital decline and credit disclosures; Canada Capital fee display; and Ireland Capital contract-stage disclosures/consent (raw lines 45–150). An interface prompt or refund-request path is not a completed bank, loan, mandate, refund or transfer operation.
- The attached disclosure/consent procedure distinguishes making information known from freely given, informed, specific agreement. It says only an Authorized Signatory natural person can give consent to Adyen, service-line rules determine required disclosures, and evidence of consent through onboarding forms or APIs must be retained (raw lines 152–186). The source does not establish that any particular signatory was verified or agreed.

### Detail locators · 2026-09-15

- General UI obligations, hosted onboarding/components allocation, no preselection and Adyen disclosure including Ireland-only wording: raw lines 19–43.
- Product terms matrix: raw lines 45–55. UK processing and business account features, EU/UK payee notices, UK BACS, US business-account wording: raw lines 57–122.
- Issuing, US decline notification, Capital, Canada fee and Ireland precontract disclosures/consent: raw lines 123–150.
- Customer disclosure/consent procedure scope, authorized signatory, methodology and retained evidence: raw lines 152–186.

### Related · 2026-09-15

- [[adyen-financial-products]]
- [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/compliance-financial-products/user-interface/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/compliance-financial-products/user-interface/2026-09-15|Pinned Adyen user application and interface guidelines]]
