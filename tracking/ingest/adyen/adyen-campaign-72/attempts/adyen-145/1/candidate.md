---
title: "Adyen Capital user application and interface guidelines"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/user-interface"
date_updated: 2026-12-28
raw_files:
  - "adyen/docs/capital/user-interface/2026-12-27.md"
  - "adyen/docs/capital/user-interface/2026-09-15.md"
tags: [adyen, capital, platforms, user-interface, consent, compliance]
---

## Overview

Adyen’s December 27 Capital guide covers platform interfaces for business loans and merchant cash advances. Users must request Capital before receiving an offer. Platforms must support KYC, present agreements, retain consent evidence and provide secure, free ongoing access to product information. Only an Authorized Signatory who is a natural person can consent to Adyen. The guide disclaims legal advice (lines 19–39, 95, 205–211, 233–247).

## Key takeaways

Use contractType to distinguish loan from cashAdvance. Show the fixed maximum repayment period for loans. For advances, omit repayment.term.maximumDays and repayment.threshold. Show the advance, fee, total fulfillment amount, daily earnings deduction and estimated fulfillment period. Identify Adyen as the purchaser of future sales receivables and prominently display the prescribed notice at first offer (lines 60–72, 90–94, 114–128).

After configuration, obtain and record acceptance for each loan or advance. For advances, put the confirmation directly above acceptance without a separate acknowledgement checkbox. Adyen controls component disclosures and must approve customer-facing advance materials before launch. Submit material changes before they take effect (lines 124–134).

Use sales-based language throughout. Buy-backs are optional and Adyen may decline them. Report payouts, manual loan repayments and advance buy-back transfers, including returns, in real time. Separate loan repayment from advance fulfillment in dashboards and reports (lines 136–160, 185–203).

> [!warning] Contradiction
> Conflict. On 2026-09-15, lines 115–117 said users accepted Capital user terms once. On 2026-12-27, lines 124–128 require acceptance after configuration for each loan or advance. Adyen determines the required terms type only after grant configuration. Both versions require communicating updates and capturing acceptance information. Prior acceptance cannot substitute for acceptance of the newly configured product.
> 
> The 2026-09-15 example distinguished loans and cash advances, but the general offer, terms and insights instructions used repayment language (lines 59–67, 85–99, 107–113, 138–158). On 2026-12-27, lines 60–72, 90–95, 114–128, 130–160 and 181–203 distinguish the products by contractType, exclude loan-only fields from advances and specify advance disclosures, approval, buy-backs and fulfillment reporting. The fixed maximum remains specific to business loans. The updated example also distinguishes the two time frames (lines 168–179).
> 
> The 2026-12-27 table adds US identification disclosure timing for non-hosted onboarding and UK advance-specific presentation rules (lines 57–72). The 2026-09-15 UK payment-processing row was separate (lines 57–58). Canada’s annual-rate instruction and Ireland’s provider wording, pre-contract notices, offer information and tick box remain (2026-09-15 lines 39–43, 63–79, 112 and 2026-12-27 lines 39–43, 64, 74–84, 121). The December advance vocabulary prohibits interest terminology (line 144). The guide does not resolve its interaction with the Canadian instruction or establish availability there.

## Related

- [[adyen]] · [[adyen-capital]]

## Historical snapshot · 2026-09-15

The following summary and its line numbers refer to the 2026-09-15 capture. Use the December 27, 2026 guidance above for the revised points.

### Overview · 2026-09-15

This Capital user-application and interface guideline (last modified 2023-12-12; captured 2026-09-15) states what Adyen says platforms must present for agreed financial services and Capital offers, terms, consent and ongoing information. It expressly says it is not legal advice. Its “must” language is dated Adyen guidance, not current legal certification, a platform's approval, a user's valid consent, an accepted grant or funding proof. See [[adyen]], [[adyen-capital]] and [[adyen-platforms]].

### Key takeaways · 2026-09-15

- **General interface and identity:** The page calls for an interface to request agreed financial services, supply Adyen-required KYC data, present agreements/disclosures/fees, obtain informed acceptance from an authorized legal representative, keep accepted agreements accessible, and provide free ongoing product/account information. It forbids preselected confirmation options, says the platform must not present itself as a bank, and calls for Adyen-provider disclosure. Hosted onboarding places KYC fields and terms with Adyen; components may embed certain requirements, so implementation paths differ. The page also specifies security measures for Capital access. Its consent procedure states only a natural person who is an Authorized Signatory can give consent to Adyen, and evidence of obtained consents must be retained.
- **Capital offer and terms:** The Capital row names Adyen Capital User Terms and Adyen's Privacy Statement. Offer UI should identify financing contract type, present Adyen-provided dynamic/static offer fields and a maximum repayment period, and show that the user requests Capital before an offer. The guide calls for KYC submission, offer amount, total repayment, percentage, fee and any alternative repayment method, with Terms of Service visible and acceptance captured. It says Capital user terms need acceptance one time and updates communicated; the separate How Capital works guide says grant Terms of Service must be accepted for each new grant, even after earlier business-financing acceptance. Do not use the one-time user-terms sentence to waive grant-specific acceptance.
- **Country-specific presentation:** The Capital fee must appear as an annual interest rate in Canada. For Ireland, the page gives a provider wording for all products and requires specified credit-reporting notices, Capital balance/offer-validity information and a tick-box consent before the user becomes bound by a Capital contract. The UK-only payment-processing row is separate from Capital. These are dated country/product conditions, not universal disclosure text or current legal advice.
- **Ongoing insights versus outcome:** The interface should show Capital balance, repayment requirements, repaid funds and term, and inform users about disbursement and repayment; the page points to grant GET and Capital/Transfer webhooks for data. Displaying a financing offer, accepted-looking screen, grant details or repayment progress does not independently prove grant disbursement, a bank receipt, debt balance or final repayment.

### Detail locators · 2026-09-15

- Legal-advice boundary, general UI, hosted/components variation and authorized representative consent language: pinned raw lines 15–43.
- Product-specific terms and Capital display, Canada and Ireland requirements: pinned raw lines 45–79.
- Offer, KYC, relevant terms and acceptance example: pinned raw lines 81–136.
- Capital insights, API/webhooks and access security: pinned raw lines 138–166.
- Customer disclosure/consent procedure, Authorized Signatory and evidence retention: pinned raw lines 168–202.
- Separate per-grant Terms acceptance in linked How Capital works raw: raw/adyen/docs/capital/how-capital-works/2026-09-15.md lines 90–100.

### Related · 2026-09-15

- [[adyen-capital]] — main Capital concept and reciprocal source route.
- [[adyen-platforms]] — platform context.

## Raw Sources

- [[raw/adyen/docs/capital/user-interface/2026-12-27|December 27, 2026 snapshot]]
- [[raw/adyen/docs/capital/user-interface/2026-09-15|Adyen Capital user-interface guidance, captured 2026-09-15]]
