---
title: "Adyen Capital user application and interface guidelines"
type: source
date_ingested: 2026-10-18
original_format: webpage
canonical_url: "https://docs.adyen.com/capital/user-interface"
date_updated: 2026-12-29
raw_files:
  - "adyen/docs/capital/user-interface/2026-12-27.md"
  - "adyen/docs/capital/user-interface/2026-09-15.md"
tags: [adyen, capital, platforms, user-interface, consent, compliance]
---

## Overview

Adyen’s December 27, 2026 Capital interface guide requires the interface to let users request Capital and clearly show that a request must precede any offer (line 95). Platforms must enable KYC submission, present agreements and provide secure, free ongoing product access. Adyen hosts KYC fields and agreements in hosted onboarding. Only a natural person who is an Authorized Signatory can consent to Adyen. Retain consent evidence. The guide disclaims legal advice (lines 19–39, 95, 112, 205–211, 239–247).

## Key takeaways

Use contractType to distinguish loan from cashAdvance. Show the fixed maximum repayment period for business loans. For advances, omit repayment.term.maximumDays and repayment.threshold from the interface. Show the advance amount, fee, total fulfillment amount, daily earnings deduction and estimated fulfillment period. Prominently disclose Adyen’s purchase of future sales receivables at first offer (lines 60–72, 90–94, 114–122).

Obtain and record acceptance after configuring each loan or advance. For advances, place the confirmation directly above acceptance without a separate acknowledgement checkbox (lines 124–128). Accepting the advance terms acknowledges that the advance is neither a loan nor a credit facility and carries no consumer credit protections (line 128).

Use sales-based language throughout advance communications. Obtain Adyen’s approval of customer-facing materials before launch and submit material changes before they take effect. Direct and indirect extra fees are prohibited. Discounts require prior written approval. Buy-backs are optional and Adyen may decline them (lines 132–150).

Notify users in real time about payouts, manual loan repayments and advance buy-back transfers, including those Adyen returns. Advance payout reports and statements must omit loan repayment lines (lines 185–194).

> [!warning] Contradiction
> Conflict. On 2026-09-15, lines 115–117 said users needed to accept Capital user terms only once. On 2026-12-27, lines 124–128 require acceptance for each business loan or merchant cash advance after configuration. Adyen determines the required Terms of Service type only after grant configuration. Prior acceptance cannot substitute for acceptance of the newly configured product. Both captures require communicating updates and capturing acceptance information.
>
> The 2026-09-15 example distinguished loans and cash advances, but the surrounding offer, terms and insights instructions generally used repayment and balance language (lines 59–67, 85–99, 107–113, 125–136, 140–158). The 2026-12-27 guide uses contractType to distinguish products, bars display of loan-only fields for advances and specifies advance disclosures, materials approval, pricing restrictions, optional buy-backs and fulfillment reporting (lines 60–72, 90–95, 114–160, 185–194). The example now distinguishes repayment terms from fulfillment estimates (lines 168–179). The fixed maximum repayment period remains specific to business loans. December explicitly includes advance buy-back transfers that Adyen returns in real-time user notifications.
>
> The 2026-12-27 table adds US identification disclosure timing for non-hosted onboarding and UK advance presentation requirements (lines 57–72). The separate UK payment-processing row remains (2026-09-15 lines 49, 57–58 and 2026-12-27 lines 49, 57–58). Canada’s annual interest rate instruction and Ireland’s provider wording, pre-contract notices, offer information and tick box remain (2026-09-15 lines 39–43, 63–79, 112 and 2026-12-27 lines 39–43, 64, 74–84, 121). The December advance vocabulary prohibits interest terminology (line 144). The guide does not resolve how that restriction interacts with the Canadian instruction or establish advance availability in Canada.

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
