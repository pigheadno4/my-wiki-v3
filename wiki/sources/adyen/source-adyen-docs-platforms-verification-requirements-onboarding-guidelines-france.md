---
title: "Adyen · Platform onboarding guidelines · France"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/france"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/france/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ France onboarding guide explains how to submit and correct information for organization, individual and payout bank account verification, and which supporting documents users may need when automatic checks fail.

## Key takeaways

Adyen attempts automatic verification and starts a manual review if it fails. When Adyen returns an error, correct discrepancies against the validated data and resubmit. If verification still fails, ask your user for the relevant supporting document and wait for Adyen to complete its review. This usually takes 24–48 hours (lines 19–27).

Use the full legal name registered with the Registre national des entreprises (RNE). Keep the trading name in its separate field. Supply a SIRET for organizations and sole proprietorships or an RNA number for non-profits. Accepted structures include specified company and association forms, EI sole proprietorships and SEP, SCS, SCA and SNC unincorporated partnerships. Onboard a SELARL as a private company (lines 31–46, 72–73).

For an association without a registration number, enter "000s" in the registration number field and submit either articles of association or a constitutional document. Whichever document you submit must show the entity name exactly as submitted and must be signed and stamped by the relevant individuals (line 74).

Additional requirements can include ownership structure for enhanced due diligence, stock data for listed public companies, authorized signatories and legally registered city for banking capabilities only, and source of funds for Issuing or Business Accounts only. If automatic organization verification fails despite accurate information, your user must provide a URSSAF or INSEE document showing the legal name and SIRET or SIREN (lines 48–58).

Adyen verifies individual and sole proprietor account holders. For an organization, it verifies all associated ultimate beneficial owners through control or ownership and at least one signatory. Checks cover full legal name, date of birth and primary country of residence through address details. If automatic verification fails despite accurate information, your user must provide ID. Preferred options are a signed passport or both sides of a national identity card or driver's license. Use a clear original image or direct scan. Adyen also asks for residency proof when the countries of identity and residence differ (lines 78–105, 109–115, 121–122).

French national identity cards issued from January 2, 2004 through December 31, 2013 have five years of additional validity beyond the original expiration date unless the holder was under 18 at issuance (line 107).

For the user's payout bank account, you can offer recommended instant verification with Plaid through Hosted Onboarding or Transfer instrument components. Your user starts it by logging in to mobile banking. Adyen also describes automatic checks against national database records. If Adyen cannot verify the details automatically, your user must provide a bank document for manual review. It must show the matching legal account holder name, visible account number and a licensed financial institution's name or logo (lines 126–147).

The general bank document rule requires issuance within the last 12 months, except for online banking screenshots and voided checks or deposit slips. A Relevé d'Identité Bancaire (RIB) needs no issue date, but any date shown must fall within the last 12 months. Statements and bank letters must show the issue date. For a document rejected as too old, use an unedited, non-personalized document issued or signed within the last 12 months with the date clearly visible (lines 146–157, 168–169).

> [!warning] Contradiction
> Conflict identified by the wiki in the December 27 France guide. The accepted bank document table lists a direct deposit form showing the issue date and a bank stamp or signature (lines 149–155). For an unsupported-document error, the troubleshooting row explicitly advises against direct deposit forms and recommends a bank statement or voided check (line 168). The guide does not establish that a compliant form will pass review.

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/france/2026-12-27|December 27, 2026 snapshot]]
