---
title: "Adyen · Platform onboarding guidelines · United Kingdom"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/united-kingdom"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/united-kingdom/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ United Kingdom onboarding guide explains how to prepare organization, individual and payout bank account information for verification, resolve failed checks and obtain supporting documents from users.

## Key takeaways

Adyen attempts automatic verification and starts a manual review if it fails. Correct mismatches and resubmit the information. If verification still fails, ask your user for supporting evidence. Adyen’s manual review usually takes 24–48 hours (lines 19–27).

Adyen checks the entity name registered with HMRC. Use the full official name and enter any trading name separately. Registration identifiers depend on entity type. Schools need both UKPRN and URN, sole proprietorships need a UTR, and the requirements table lists VAT number or UTR for unincorporated partnerships. Across entity types, provide a VAT number or select the applicable reason for its absence, either earnings below the mandatory indirect tax registration threshold or goods or services exempt from VAT or GST (lines 31–56, 87–90).

The accepted structures include private and listed public companies, incorporated partnerships and associations, non-profits, governmental organizations, sole proprietorships and unincorporated partnerships. Additional checks can include ownership structure for enhanced due diligence, stock data for listed companies and entity directors. Authorized signatories and legally registered city are listed for banking capabilities only, and source of funds for Issuing or Business Accounts only (lines 58–73).

If accurate organization information fails automatic verification, your user must provide an HMRC or Companies House document showing the legal name and company number. UTR forms must be fully visible and electronically signed. Adyen accepts tax calculations downloaded from HMRC and excludes self-filled sole trader tax returns (lines 75–89).

Adyen verifies individual and sole proprietor account holders. For an organization, it verifies all associated ultimate beneficial owners through control or ownership and at least one signatory. Checks cover full legal name, date of birth and primary country of residence through address details. If accurate information fails automatic verification, your user must provide ID. Preferred options are a signed passport or both sides of a driver’s license. Adyen requests residency evidence when the countries of identity and residence differ. Use a clear original image or direct scan, with all details visible (lines 94–136).

For the user’s payout account, you can offer recommended instant verification with Plaid through Hosted Onboarding or Transfer instrument components. The user starts it by logging in to mobile banking. Adyen also describes automatic checks against national records. If Adyen cannot verify the details automatically, the user must provide a bank document for manual review (lines 138–154).

The bank document must show a holder name matching the legal name on record, a visible account number and the name or logo of a licensed financial institution. Statements and bank letters must show the issue date. Direct deposit forms also need a bank stamp or signature. Online banking screenshots are exempt from the 12-month issue limit and need no date. Avoid credit card photos, emails and edited or personalized documents (lines 156–177).

The payout account must belong to the onboarded legal entity. Adyen cannot disburse to individual, subsidiary or parent company accounts unless an exception is granted. The guide allows payouts to the owner of a sole proprietorship and payouts to accounts under a genuine registered trading name. Onboard a separate account holder for each legal entity (line 175).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 UK guide. The registration requirements table lists a company number or UTR for organizations, while the accepted formats table marks only VAT for the organization row. The guide separately requires a VAT number or an applicable absence reason across entity types. The tables do not establish that VAT alone satisfies an organization’s registration requirement (lines 31–56, 90).

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/united-kingdom/2026-12-27|December 27, 2026 snapshot]]
