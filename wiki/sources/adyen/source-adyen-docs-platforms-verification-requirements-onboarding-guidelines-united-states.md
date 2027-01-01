---
title: "Adyen · Platform onboarding guidelines · United States"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/united-states"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/united-states/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ United States onboarding guide explains how to prepare organization, individual and payout bank account information for verification, correct failed checks and obtain supporting documents for manual review.

## Key takeaways

Adyen attempts automatic verification. If it fails, Adyen starts a manual review and may request supporting evidence. Correct mismatches and resubmit first. If verification still fails, ask your user for the appropriate document and wait for Adyen to complete its review, which usually takes 24–48 hours (lines 19–27).

Organization checks cover the registered legal name, nine-digit EIN or applicable TIN, and registered business structure. Additional checks can cover ownership for enhanced due diligence, registered state for issuing capabilities only and registered city for banking capabilities only. Use the full IRS legal name and enter any DBA separately. Onboard a single-member LLC with a distinct EIN as a private company. If accurate information fails automatic verification, your user must provide official IRS evidence showing the legal name and TIN, such as an SS-4 EIN confirmation letter (lines 29–56, 68–72).

Adyen verifies individual and sole proprietor account holders. For organizations it verifies all associated ultimate beneficial owners through control or ownership and at least one signatory. Checks cover full legal name, date of birth, the last four SSN digits or all nine if required, and primary country of residence through the address. Signatories may need a live selfie. Adyen checks a claimed SSN exemption against database records and prompts the individual for valid ID (lines 74–94).

If accurate individual information fails automatic verification, your user must provide ID. Use a clear original image or direct scan, with both sides of an ID card in separate files. Screenshots and photos of screens are unacceptable for ID. The guide lists signed passports and other document options, image requirements and common mismatches (lines 96–135). ID and bank uploads accept JPG, JPEG, PDF or PNG files from 100 KB to 2 MB, with a lower minimum of 1 KB for PDFs (lines 114–119, 173–180).

Adyen verifies the bank account where your user receives payouts (line 139). You can offer recommended instant verification through Plaid using Hosted Onboarding or Transfer instrument components. Your user starts it by logging in to mobile banking (line 145). Account holders who pay out to smaller local banks such as credit unions sometimes need to upload a bank statement because those institutions lack integration with automatic verification (line 147). Adyen also describes checking bank details against national database records. If Adyen cannot verify the account automatically, your user must supply a bank document for manual review (lines 149–155).

Bank evidence must show the matching account holder name, account number and bank identification. The file checklist specifies a visible bank logo. Statements and bank letters need an issue date. Direct deposit forms also need a bank stamp or signature. The guide gives conflicting date instructions for certain other documents (lines 157–189).

The payout account must be held in the onboarded legal entity’s name. Adyen cannot disburse to accounts held by individual UBOs or signatories, subsidiaries or parent companies unless an exception is granted. Sole proprietorships may receive payouts through the owner’s account, and accounts under genuine registered trading names qualify for an exception. Onboard a separate account holder for each legal entity. The guide recommends bank statements or voided checks for their higher verification pass rates (lines 195–196).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 US guide. Lines 161 and 170–171 exempt online banking screenshots and voided checks or deposit slips from the 12-month issuance rule and say no date is required. The general file and rejection lists require a visible issue date and reject documents older than 12 months without restating those exceptions (lines 173–189, 196). The guide does not resolve which rule governs an undated upload.

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/united-states/2026-12-27|December 27, 2026 snapshot]]
