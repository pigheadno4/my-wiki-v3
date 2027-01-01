---
title: "Marketplace Capital-specific user interface requirements"
type: source
date_ingested: 2026-10-21
original_format: webpage
canonical_url: "https://docs.adyen.com/marketplaces/compliance-financial-products/user-interface/capital-requirements"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/marketplaces/compliance-financial-products/user-interface/capital-requirements/2026-12-27.md"
  - "adyen/docs/marketplaces/compliance-financial-products/user-interface/capital-requirements/2026-09-15.md"
tags: [adyen, marketplaces, capital, financial-products, compliance, user-interface]
---

## Overview

Adyen’s December 27, 2026 marketplace guide supplements the general financial-product interface requirements. It distinguishes business loans from merchant cash advances throughout offer presentation, acceptance and monitoring. It provides compliance guidance and disclaims legal advice (lines 19–32, 45–65, 118–131).

## Key takeaways

Users must request Capital before receiving an offer. Use contractType to identify loan or cashAdvance. Show all applicable dynamic and static offer fields. Loans require full repayment before the fixed maximum period ends. For advances, omit repayment.term.maximumDays and repayment.threshold, show an estimated fulfillment period and prominently display the prescribed notice at first offer (lines 27–32).

Collect KYC information for Adyen review. Users must accept terms after each grant is configured. Capture all acceptance information. For advances, disclose the sale of future receivables to Adyen and place the confirmation directly above acceptance without a separate acknowledgement checkbox (lines 49–65).

Advance materials require sales language and Adyen approval before launch. Extra fees are prohibited and discounts require prior written approval. Buy-backs are optional. Use the prescribed disclosures and terminology, including for renewals (lines 69–97).

Provide real-time payout, manual loan repayment and advance buy-back information, including returned buy-back transfers. Keep loan repayment lines off advance payout reports and statements (lines 122–131). Access security and Ireland’s precontract disclosures and consent appear at lines 142–163.

> [!warning] Contradiction
> Conflict. The 2026-09-15 guide required users to accept Capital terms only once (lines 57–59). The 2026-12-27 guide requires acceptance for each loan or advance after configuration, when Adyen determines the required terms type (lines 61–63). The earlier offer example distinguished loans and cash advances, but the instructions described all offer fields and generic repayment terms (2026-09-15, lines 27–41, 49–55). The revised guide excludes two loan-only fields from advances and adds sales terminology, advance disclosures, material approval and pricing restrictions (2026-12-27, lines 27–32, 51–59, 65–97). The earlier general real-time repayment instruction now explicitly covers manual loan repayments and advance buy-back transfers, including returns, with separate monitoring and reporting rules (2026-09-15, lines 84–91, 2026-12-27, lines 122–131). Both retain the request prerequisite, maximum loan term, KYC review, Canadian annual-rate display, security measures and Irish precontract requirements (2026-09-15, lines 27–30, 47–59, 104–123, 2026-12-27, lines 27–32, 49–63, 144–163). The earlier summary overstated the sequence in Ireland. Both captures require disclosures and tick-box consent before the contract binds the user, without specifying their order.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Marketplace Capital-specific UI guideline, last modified 2023-12-12 and captured 2026-09-15, supplements the general Marketplace financial-products UI requirements. It expressly disclaims legal advice. Its offer, terms, information-access and Ireland disclosure guidance is historical source evidence, not current legal advice, user eligibility, accepted terms, funded grant or repayment proof. See [[adyen]], [[adyen-capital]] and [[adyen-financial-products]] (raw lines 5–21).

### Key takeaways · 2026-09-15

- For **eligible users**, the interface must show the financing contract type, all fields Adyen provides for dynamic/static offers, a business loan's **maximum/fixed repayment period** with full repayment before that period ends, and how to request Capital. The page says users must request the product before receiving any financing offer. The displayed example illustrates loan-versus-cash-advance labeling, offer options, a Request button and validity period; it is not evidence of a particular offer or grant (raw lines 23–43).
- The interface must collect KYC information for Adyen review and present offer-specific terms: financing amount, total repayment, repayment percentage, fee, and any Adyen alternative repayment methods. **Canada** requires displaying that fee as an annual interest rate. Capital user terms are to be available and accepted once, with updates communicated to users; the UI must let users view and accept relevant Terms of Service and capture all acceptance information. If required Terms of Service cannot be generated, the page directs the marketplace to its Adyen contact (raw lines 45–79).
- The interface must provide real-time information about paid-out Capital funds and repayments and let users monitor balance, repayment requirements, repaid funds and term. The page points to Capital GET grant details plus Capital and Transfer webhooks as data paths; an example insight screen or API route alone does not prove disbursement, repayment or current balances. It also calls for reasonable access controls, including unique personal login credentials, secure transmission and validation at access (raw lines 81–108).
- **Ireland only:** before the user becomes bound by the Capital contract, the interface must display the specified credit-reporting statements, including a styled Central Credit Register notice for applications/agreements of **€500 and above**, the total amount lent and offer-validity length, then prompt tick-box consent to the specified Capital understanding statement. Exact wording and formatting remain in the pinned raw (raw lines 110–123).

### Detail locators · 2026-09-15

- General UI prerequisite and offer presentation/example: raw lines 19–43.
- KYC, offer terms, Canada fee, Capital terms and acceptance: raw lines 45–79.
- Fund/repayment insights, API/webhook pointers and access security: raw lines 81–108.
- Ireland precontract disclosure, amount/validity and tick-box consent: raw lines 110–123.

### Related · 2026-09-15

- [[source-adyen-docs-marketplaces-compliance-financial-products-user-interface]]
- [[source-adyen-docs-capital-user-interface]]
- [[source-adyen-docs-platforms-compliance-financial-products-user-interface-capital-requirements]]

## Raw Sources

- [[raw/adyen/docs/marketplaces/compliance-financial-products/user-interface/capital-requirements/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/marketplaces/compliance-financial-products/user-interface/capital-requirements/2026-09-15|Pinned Marketplace Capital UI requirements]]
