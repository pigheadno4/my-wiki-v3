---
title: "Adyen · Platform onboarding guidelines · Canada"
type: source
date_ingested: 2026-12-28
original_format: webpage
canonical_url: "https://docs.adyen.com/platforms/verification-requirements/onboarding-guidelines/canada"
raw_files:
  - "adyen/docs/platforms/verification-requirements/onboarding-guidelines/canada/2026-12-27.md"
tags: [adyen, platforms, docs]
---

## Overview

Adyen for Platforms’ Canadian onboarding guide explains how to prepare organization, individual and payout bank account information, resolve failed verification checks and obtain supporting documents for manual review (December 27, 2026, lines 15–27, 29–35, 72–85 and 114–128).

## Key takeaways

Adyen attempts automatic verification. If it fails, Adyen starts manual review and may request evidence. Correct discrepancies against the validated data and resubmit. If verification still fails, ask your user for the relevant document and wait for Adyen to complete its review, which usually takes 24–48 hours (lines 19–27).

Adyen verifies the organization’s full legally registered name, registration number and registered business structure. Depending on the entity, provide the CRA’s nine-digit Business Number or the 5–10 digit alphanumeric Provincial Corporation Number. The guide lists organization types, sole proprietorships and unincorporated partnerships. Enhanced due diligence can require ownership information, and listed public companies may need stock data (lines 29–54). Use the full registered name and keep trading names in the separate DBA field. If accurate information fails automatic verification, your user must supply a document showing the legal name and matching registration number. Examples include a CRA document for a Business Number and provincial registration evidence for a Provincial Corporation Number (lines 56–58 and 64–70).

Adyen verifies the identities of individual and sole proprietor account holders. For an organization, Adyen checks all associated ultimate beneficial owners through control or ownership and at least one signatory. Checks cover the full legal name, date of birth and primary country of residence through address details. Adyen attempts to match the name, birth date and address against national records (lines 72–85). If accurate information fails automatic verification, your user must provide an ID document. Preferred options include a passport or both sides of a national identity card or driver’s license. Additional options appear at lines 97–101. Use a clear original image or direct scan with all details visible. Indirect copies cannot be verified. Match the government-issued identification exactly and omit nicknames, abbreviations and titles (lines 87–101 and 107–112).

For your user’s payout account, you can offer Adyen’s recommended instant verification with Plaid through Hosted Onboarding or Transfer instrument components. Your user starts it by logging in to mobile banking. Account holders using smaller local banks such as credit unions sometimes need to upload a bank statement because their institutions lack automatic verification integration. If Adyen cannot verify the details automatically, your user must provide a bank document for manual review (lines 114–128).

Bank evidence must show the account holder name matching the legal name on record, the account number and a licensed financial institution’s name or logo. Statements, bank letters and direct deposit forms must show an issue date within the last 12 months. Direct deposit forms also require a bank stamp or signature. Online banking screenshots, voided checks and deposit slips require no date. Adyen excludes credit card photos, emails and edited or personalized documents (lines 130–144 and 151).

The payout account must be in the onboarded legal entity’s name. Adyen cannot disburse to accounts held by individuals, subsidiaries or parent companies without an exception. The guide allows sole proprietorship payouts to the owner and payouts to accounts held under a genuine registered trading name. Onboard a new account holder for each separate legal entity (line 150).

> [!info] Scope and limitations
> The December 27, 2026 Canadian onboarding guide lists business structures subject to verification without establishing approval for any particular user. Adyen’s usual 24–48-hour manual review period is an estimate and does not guarantee successful verification (lines 19–27 and 40–54).

## Related

- [[adyen]] · [[adyen-platforms]]

## Raw Sources

- [[raw/adyen/docs/platforms/verification-requirements/onboarding-guidelines/canada/2026-12-27|December 27, 2026 snapshot]]
