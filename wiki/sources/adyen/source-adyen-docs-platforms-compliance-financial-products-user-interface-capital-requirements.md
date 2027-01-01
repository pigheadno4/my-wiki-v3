---
title: "Additional user interface requirements for Capital | Adyen for Platforms"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/compliance-financial-products/user-interface/capital-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/platforms/compliance-financial-products/user-interface/capital-requirements/2026-12-27.md"
  - "adyen/docs/platforms/compliance-financial-products/user-interface/capital-requirements/2026-09-15.md"
tags: [adyen, platforms, capital, financial-products, compliance, user-interface]
---

## Overview

The 2026-12-27 Adyen for Platforms guide supplements the mandatory general financial-products user interface requirements and disclaims legal advice. Platforms must enable Capital requests and explain that users must request Capital before receiving any offer. Use contractType to distinguish business loans from merchant cash advances (lines 19–32).

## Key takeaways

Show Adyen’s offer fields and explain the fixed maximum loan repayment period. For advances, omit repayment.term.maximumDays and repayment.threshold, show estimated fulfillment and display the prescribed prominent first-offer notice (lines 27–32, 94).

Enable KYC submission for Adyen review. Show all relevant terms, up front for advances. Users must accept terms after each loan or advance is configured. Capture all acceptance information and communicate updates (lines 49–63).

Present advances as sales of future receivables to Adyen. Acceptance acknowledges the absence of loan or credit status and consumer credit protections. Use no separate acknowledgement checkbox. Apply sales language outside Adyen’s uneditable component. Obtain Adyen’s approval for customer-facing advance materials before launch and submit material changes before they take effect. Prohibit direct and indirect extra advance fees to users. Discounts require Adyen’s prior written approval. Buy-backs are optional (lines 65–97).

Inform users in real time about payouts, manual loan repayments and advance buy-back transfers, including returns. Omit loan repayment lines from advance payout reports and statements (lines 122–131). Grant retrieval and webhook examples appear at lines 137–140.

Protect access and follow Ireland’s precontract disclosure and tick-box consent requirements (lines 144–163).

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide required users to accept Capital user terms once (line 57). The 2026-12-27 guide requires users to accept terms separately for each loan or advance after the platform configures it. Adyen determines the required terms type only after configuration (lines 61–63).
>
> The earlier wiki summary of the 2026-09-15 capture overstated the offer terms examples as mandatory in full. The guide required all relevant terms and expressly required the Canadian fee disclosure (lines 49–55). The 2026-12-27 guide retains that distinction, separates examples by product and requires advance terms up front before acceptance (lines 51–59).
>
> The 2026-09-15 guide required all supplied offer fields and illustrated the distinction between loans and cash advances (lines 27–41). The 2026-12-27 guide specifies contractType, excludes repayment.term.maximumDays and repayment.threshold for advances and requires estimated fulfillment and a prominent first-offer notice for advances. Loans retain their fixed maximum repayment period (lines 27–32, 94). December adds advance agreement, sales language, materials approval, pricing, optional buy-back and disclosure requirements (lines 65–97).
>
> The 2026-09-15 guide required platforms to inform users in real time about funds paid out and repayments (lines 84–91). The 2026-12-27 guide expressly requires platforms to inform users in real time about payouts, manual loan repayments and merchant cash advance buy-back transfers, including any such transfer Adyen returns. It also distinguishes loan repayment from advance fulfillment in reporting (lines 122–131). Neither capture establishes transaction execution speed. December’s wording does not establish that other notifications ended.
>
> Both captures require compliance with general financial-products UI requirements, a request facility and an explanation that users must request Capital before receiving any offer. KYC submission, communication of terms updates, access protection and Ireland’s precontract disclosures and consent prompt continue (2026-09-15, lines 21, 30, 47–59, 104–123 and 2026-12-27, lines 21, 32, 49–63, 144–163). Neither capture establishes when the revisions took effect.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This 2023-modified, 2026-09-15-captured [[adyen]] for Platforms compliance-guideline page adds Capital-specific user-interface requirements on top of the general financial-products UI requirements. It covers offer presentation, KYC and terms, funded-grant insights, security and Ireland-specific precontract disclosures. The page expressly disclaims legal advice. Use [[adyen-capital]] for the product route and [[adyen-financial-products]] for the umbrella context; this dated guidance is not approval, current legal advice, a financing offer or evidence of grant funding.

### Key takeaways · 2026-09-15

- The platform must also meet the general financial-products UI requirements. For an eligible user's financing offer, the Capital UI must identify the contract type (such as business loan), display the financing-offer fields Adyen supplies for dynamic and static offers, explain that a business loan has a maximum fixed repayment period, and provide a user request action before an offer is received. The example screen distinguishes loan from cash advance, available offers and validity period; it is an illustration, not a universal offer or country-eligibility promise. [Raw: lines 19–41]
- The interface must collect KYC data for Adyen review and show relevant offer terms, including financing amount, total repayment amount, repayment percentage, product fee and applicable alternative repayment methods. The captured page says that in Canada the fee must be shown as an annual interest rate. It separately requires Capital user terms to be available and accepted once, with updates communicated, and enables viewing/acceptance of Capital Terms of Service with all acceptance information captured. Its example says UI acceptance is equivalent to signing a contract; acceptance evidence must not be conflated with Adyen approval or successful disbursement. [Raw: lines 43–78]
- The UI must inform users in real time about Capital funds paid out and repayments and let them monitor balance, repayment requirements, repaid funds and term. The example points to Capital API `GET /grants/{grantId}` plus Capital and Transfer webhooks for grant details; a displayed state or API route description alone is not proof a particular grant was funded, repaid or legally discharged. [Raw: lines 80–100]
- The Capital UI must be protected against unauthorized access and security breaches with reasonable measures such as personal login credentials, safe transmission and validation at access. These are examples of the captured page's security guidance, not a security certification. [Raw: lines 102–108]
- For Ireland, before the user becomes bound by a Capital contract, the page prescribes two Credit Reporting Act/Central Credit Register statements, with a bold boxed notice of at least the size of other text for credit applications/agreements of €500 and above. It also calls for display of Capital Balance and offer-validity length and a tick-box consent statement. Use the raw wording and formatting requirements, and verify current Irish law and applicable product terms before operational use. [Raw: lines 110–123]

### Detail locators · 2026-09-15

- Disclaimer, general-UI prerequisite, offer fields and illustrative screen: raw lines 19–41.
- KYC, term fields, Canada fee expression, user terms, ToS acceptance and example contract-signing text: raw lines 43–78.
- Disbursement/repayment insight fields, GET grant path, webhook routes and security examples: raw lines 80–108.
- Ireland-specific precontract statements, visual notice, balance/validity fields and tick-box wording: raw lines 110–123.

### Related · 2026-09-15

- [[adyen-capital]] — Capital product and grant lifecycle boundary
- [[adyen-financial-products]] — umbrella product family
- [General requirements for user interfaces](https://docs.adyen.com/platforms/compliance-financial-products/user-interface) — prerequisite guide
- [Overview of compliance guidelines](https://docs.adyen.com/platforms/compliance-financial-products) — parent guide
- [Keeping records](https://docs.adyen.com/platforms/compliance-financial-products/keeping-records) — linked recordkeeping guidance

## Raw Sources

- [[raw/adyen/docs/platforms/compliance-financial-products/user-interface/capital-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/platforms/compliance-financial-products/user-interface/capital-requirements/2026-09-15|Adyen Capital UI requirements — collected 2026-09-15]]
